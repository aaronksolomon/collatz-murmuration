#!/usr/bin/env python3
"""Audit the absolute flat-endpoint phase near one hard legal bridge."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import os
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import gaps_from_bridge  # noqa: E402
from tools.probe_cbr_r5_residual import score_r5_record  # noqa: E402
from tools.probe_cbr_r7_low_height import cyclic_sign_changes, inverse_boundary  # noqa: E402
from tools.probe_central_bridge_falsification import (  # noqa: E402
    boundary_polynomial,
    repayment_product,
)
from tools.probe_ia11_endpoint_audit import (  # noqa: E402
    flat_endpoint,
    ideal_from_bridge,
    inverse_knight_unit,
)

SEED_SHA256 = "f37af95f59c4ceddf5a93da8480377fc179482c6346e50bc8e3b19835c138094"
PL0_SHA256 = "e9c74dea5524a3bfa567dfdbd561ed02caab0a4811a024159cb978f90514d336"
EXPECTED_COUNTS = (1, 42, 900, 13_105)

NODE_FIELDS = (
    "ordinal",
    "distance",
    "parent_ordinal",
    "move_phase",
    "move_delta",
    "bridge",
    "rooted_gaps",
    "ideal_area",
    "endpoint",
    "signed_endpoint",
    "endpoint_fiber_size_at_radius",
    "M_height",
    "K",
    "boundary_support",
    "boundary_l1",
    "max_source_gap",
    "r5_profile_margin",
    "r5_profile_log2_ratio",
    "r5_profile_excluded",
    "r7_applicable",
    "response_positive",
    "response_sign_changes",
    "response_negative_coefficients",
    "response_zero_coefficients",
    "octave_ordered",
    "positivity_octave_equivalence_ok",
)

RADIUS_FIELDS = (
    "radius",
    "bridge_count",
    "new_bridge_count",
    "distinct_phase_count",
    "collision_excess",
    "max_phase_fiber",
    "endpoint_injective",
    "zero_occupied",
    "zero_gap",
    "zero_left_phase",
    "zero_right_phase",
    "control_defined_count",
    "control_undefined_count",
    "control_lt_zero_gap",
    "control_eq_zero_gap",
    "control_gt_zero_gap",
    "empty_control_lt",
    "empty_control_eq",
    "empty_control_gt",
    "occupied_control_lt",
    "occupied_control_eq",
    "occupied_control_gt",
    "control_max_gap",
    "control_max_target",
    "control_max_type",
    "overlap_target",
    "overlap_type",
    "zero_strictly_separated",
    "spacing_sum",
    "max_phase_spacing",
    "r5_survivors",
    "r7_applicable_count",
    "r7_positive_count",
)


@dataclass(frozen=True)
class ParentMove:
    parent: tuple[int, ...] | None
    phase: int
    delta: int


@dataclass(frozen=True)
class GapAudit:
    zero_occupied: bool
    zero_gap: int
    zero_left: int
    zero_right: int
    defined_controls: int
    undefined_controls: int
    empty_lt: int
    empty_eq: int
    empty_gt: int
    occupied_lt: int
    occupied_eq: int
    occupied_gt: int
    control_max_gap: int
    control_max_target: int
    control_max_type: str
    overlap_target: int
    overlap_type: str
    spacing_sum: int
    max_spacing: int


def sha256(path: Path) -> str:
    """Return a file's SHA-256 digest."""
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def signed_residue(value: int, modulus: int) -> int:
    """Return the signed least representative, choosing positive at a tie."""
    residue = value % modulus
    return residue if residue <= modulus // 2 else residue - modulus


def legal_hasse_neighbors(bridge: tuple[int, ...], *, z: int) -> Iterable[tuple[tuple[int, ...], int, int]]:
    """Yield deterministic legal one-cell neighbors of a bridge."""
    for phase in range(1, len(bridge) - 1):
        for delta in (-1, 1):
            values = list(bridge)
            values[phase] += delta
            if values[phase] < 0:
                continue
            candidate = tuple(values)
            try:
                gaps_from_bridge(candidate, z=z)
            except ValueError:
                continue
            yield candidate, phase, delta


def enumerate_hasse_ball(
    seed: tuple[int, ...], *, z: int, max_radius: int, max_nodes: int
) -> tuple[dict[tuple[int, ...], int], dict[tuple[int, ...], ParentMove], list[list[tuple[int, ...]]]]:
    """Enumerate an exact legal Hasse ball by deterministic breadth-first search."""
    distances = {seed: 0}
    parents = {seed: ParentMove(None, 0, 0)}
    layers = [[seed]]
    frontier = [seed]
    for radius in range(1, max_radius + 1):
        candidates: dict[tuple[int, ...], ParentMove] = {}
        for bridge in frontier:
            for neighbor, phase, delta in legal_hasse_neighbors(bridge, z=z):
                if neighbor in distances or neighbor in candidates:
                    continue
                candidates[neighbor] = ParentMove(bridge, phase, delta)
        frontier = sorted(candidates)
        if len(distances) + len(frontier) > max_nodes:
            raise RuntimeError(f"node ceiling exceeded before radius {radius}")
        for bridge in frontier:
            distances[bridge] = radius
            parents[bridge] = candidates[bridge]
        layers.append(frontier)
    return distances, parents, layers


def _interior_ge(spacing: int, threshold: int) -> int:
    if threshold <= 0:
        return max(0, spacing - 1)
    return max(0, spacing - 2 * threshold + 1)


def _best_nonzero_interior(start: int, spacing: int, modulus: int) -> tuple[int, int] | None:
    if spacing <= 1:
        return None
    middle = spacing // 2
    candidates = {1, spacing - 1, middle, middle + 1, middle - 1, middle + 2}
    scored = []
    for offset in candidates:
        if not 1 <= offset < spacing:
            continue
        target = (start + offset) % modulus
        if target == 0:
            continue
        scored.append((min(offset, spacing - offset), target))
    if not scored:
        return None
    return max(scored, key=lambda item: (item[0], -item[1]))


def _comparison(value: int, target: int) -> tuple[int, int, int]:
    return (int(value < target), int(value == target), int(value > target))


def audit_target_gaps(phases: Iterable[int], modulus: int) -> GapAudit:  # noqa: C901
    """Compare zero with every nonzero translated target using cyclic spacings."""
    ordered = sorted(set(value % modulus for value in phases))
    if not ordered:
        raise ValueError("phase set must be nonempty")
    count = len(ordered)
    zero_index = bisect.bisect_left(ordered, 0)
    zero_occupied = zero_index < count and ordered[zero_index] == 0
    if zero_occupied:
        if count < 2:
            raise ValueError("zero gap is undefined for a singleton zero phase")
        left = ordered[-1]
        right = ordered[1]
        zero_gap = min((0 - left) % modulus, (right - 0) % modulus)
    else:
        right_index = zero_index % count
        left_index = (right_index - 1) % count
        left = ordered[left_index]
        right = ordered[right_index]
        zero_gap = min((0 - left) % modulus, (right - 0) % modulus)

    empty_lt = empty_eq = empty_gt = 0
    occupied_lt = occupied_eq = occupied_gt = 0
    undefined = 0
    spacing_sum = 0
    max_spacing = 0
    max_gap = -1
    max_target = -1
    max_type = ""
    overlap_target = -1
    overlap_type = ""

    spacings = []
    for index, start in enumerate(ordered):
        end = ordered[(index + 1) % count]
        spacing = modulus if count == 1 else (end - start) % modulus
        if spacing <= 0:
            raise ArithmeticError("distinct cyclic phases must have positive spacings")
        spacings.append(spacing)
        spacing_sum += spacing
        max_spacing = max(max_spacing, spacing)

        ge = _interior_ge(spacing, zero_gap)
        gt = _interior_ge(spacing, zero_gap + 1)
        eq = ge - gt
        lt = spacing - 1 - ge
        zero_is_interior = not zero_occupied and (0 - start) % modulus in range(1, spacing)
        if zero_is_interior:
            zero_distance = min((0 - start) % modulus, (end - 0) % modulus)
            if zero_distance != zero_gap:
                raise ArithmeticError("zero target and phase-neighbor gap disagree")
            eq -= 1
        empty_lt += lt
        empty_eq += eq
        empty_gt += gt

        best = _best_nonzero_interior(start, spacing, modulus)
        if best is not None and (best[0], -best[1]) > (max_gap, -max_target):
            max_gap, max_target, max_type = best[0], best[1], "empty"
        if overlap_target < 0 and ge:
            low = zero_gap
            high = spacing - zero_gap
            if low <= high:
                for offset in (low, low + 1, high):
                    if 1 <= offset < spacing:
                        candidate = (start + offset) % modulus
                        if candidate != 0:
                            overlap_target, overlap_type = candidate, "empty"
                            break

    if spacing_sum != modulus:
        raise ArithmeticError("cyclic phase spacings do not sum to the modulus")

    if count == 1:
        if ordered[0] != 0:
            undefined = 1
    else:
        for index, phase in enumerate(ordered):
            if phase == 0:
                continue
            value = min(spacings[index - 1], spacings[index])
            lt, eq, gt = _comparison(value, zero_gap)
            occupied_lt += lt
            occupied_eq += eq
            occupied_gt += gt
            if (value, -phase) > (max_gap, -max_target):
                max_gap, max_target, max_type = value, phase, "occupied"
            if overlap_target < 0 and value >= zero_gap:
                overlap_target, overlap_type = phase, "occupied"

    defined = empty_lt + empty_eq + empty_gt + occupied_lt + occupied_eq + occupied_gt
    if defined + undefined != modulus - 1:
        raise ArithmeticError("nonzero control accounting is incomplete")
    if max_gap < 0:
        raise ArithmeticError("no nonzero translated control was defined")
    return GapAudit(
        zero_occupied=zero_occupied,
        zero_gap=zero_gap,
        zero_left=left,
        zero_right=right,
        defined_controls=defined,
        undefined_controls=undefined,
        empty_lt=empty_lt,
        empty_eq=empty_eq,
        empty_gt=empty_gt,
        occupied_lt=occupied_lt,
        occupied_eq=occupied_eq,
        occupied_gt=occupied_gt,
        control_max_gap=max_gap,
        control_max_target=max_target,
        control_max_type=max_type,
        overlap_target=overlap_target,
        overlap_type=overlap_type,
        spacing_sum=spacing_sum,
        max_spacing=max_spacing,
    )


def _write_atomic(path: Path, payload: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    if isinstance(payload, str):
        temporary.write_text(payload, encoding="utf-8")
    else:
        temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _flush(stream: TextIO) -> None:
    stream.flush()
    os.fsync(stream.fileno())


def _event(stream: TextIO, kind: str, **payload: object) -> None:
    stream.write(json.dumps({"event": kind, **payload}, sort_keys=True, separators=(",", ":")) + "\n")
    _flush(stream)


def load_seed(path: Path) -> tuple[int, ...]:
    """Load and audit the unique frozen PL-1 seed record."""
    matches = []
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["n"] == "116" and row["u"] == "73" and row["class"] == "h2_reset" and row["sample_index"] == "74":
                matches.append(row)
    if len(matches) != 1:
        raise ArithmeticError(f"expected one frozen seed, found {len(matches)}")
    row = matches[0]
    bridge = tuple(int(value) for value in json.loads(row["bridge"]))
    gaps_from_bridge(bridge, z=43)
    if max(bridge) != 2 or row["K"] != "29" or row["response_positive"] != "1":
        raise ArithmeticError("frozen seed invariants disagree")
    if abs(float(row["r5_profile_log2_ratio"]) - 0.00065100860396682947) > 1e-15:
        raise ArithmeticError("frozen seed CBR-R5 ratio disagrees")
    return bridge


def verify_pl0(path: Path, determinant: int) -> None:
    """Verify the frozen conditional-prime row selection."""
    with path.open(newline="", encoding="utf-8") as stream:
        matches = [row for row in csv.DictReader(stream) if row["n"] == "116" and row["u"] == "73"]
    if len(matches) != 1:
        raise ArithmeticError("PL-0 row is missing or duplicated")
    row = matches[0]
    if int(row["determinant"]) != determinant or row["primality_status"] != "probable_prime":
        raise ArithmeticError("PL-0 determinant or conditional-prime status disagrees")


def _score_node(bridge: tuple[int, ...], *, n: int, u: int, z: int, determinant: int, alpha: int) -> dict[str, object]:
    gaps = gaps_from_bridge(bridge, z=z)
    ideal = ideal_from_bridge(u, z, bridge)
    if len(ideal) != sum(bridge):
        raise ArithmeticError("bridge area and ideal cardinality disagree")
    endpoint = flat_endpoint(ideal, alpha=alpha, modulus=determinant)
    boundary = boundary_polynomial(bridge, u=u, z=z)
    r5 = score_r5_record(
        {
            "ordinal": "0",
            "n": str(n),
            "u": str(u),
            "z": str(z),
            "class": "pl1_hasse",
            "K": str(boundary.plateau_count),
            "M_height": str(boundary.max_height),
            "bridge": json.dumps(bridge),
        }
    )
    r7_applicable = boundary.max_height <= 2
    response_positive = response_sign_changes = response_negative = response_zero = octave_ordered = equivalence = ""
    if r7_applicable:
        product = repayment_product(boundary.coefficients, u=u, z=z)
        response_positive_bool = all(value > 0 for value in product)
        knight_response = tuple(product[(phase * z) % u] for phase in range(u))
        scaled = inverse_boundary(product)
        octave_ordered_bool = (
            all(scaled[index] < scaled[index + 1] for index in range(u - 1)) and scaled[-1] < 2 * scaled[0]
        )
        response_positive = int(response_positive_bool)
        response_sign_changes = cyclic_sign_changes(knight_response)
        response_negative = sum(value < 0 for value in product)
        response_zero = sum(value == 0 for value in product)
        octave_ordered = int(octave_ordered_bool)
        equivalence = int(response_positive_bool == octave_ordered_bool)
        if not equivalence:
            raise ArithmeticError("CBR-R7 positivity/octave equivalence failed")
    return {
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "rooted_gaps": json.dumps(gaps, separators=(",", ":")),
        "ideal_area": len(ideal),
        "endpoint": endpoint,
        "signed_endpoint": signed_residue(endpoint, determinant),
        "M_height": boundary.max_height,
        "K": boundary.plateau_count,
        "boundary_support": sum(value != 0 for value in boundary.coefficients),
        "boundary_l1": r5["boundary_l1"],
        "max_source_gap": r5["max_source_gap"],
        "r5_profile_margin": r5["r5_profile_margin"],
        "r5_profile_log2_ratio": r5["r5_profile_log2_ratio"],
        "r5_profile_excluded": r5["r5_profile_excluded"],
        "r7_applicable": int(r7_applicable),
        "response_positive": response_positive,
        "response_sign_changes": response_sign_changes,
        "response_negative_coefficients": response_negative,
        "response_zero_coefficients": response_zero,
        "octave_ordered": octave_ordered,
        "positivity_octave_equivalence_ok": equivalence,
    }


def _summary(metadata: dict[str, object]) -> str:
    radius_rows = metadata["radius_rows"]
    lines = [
        "# IA15 PL-1 Absolute-Phase Neighborhood",
        "",
        f"- Status: `{metadata['status']}`",
        "- Conditional row: `(n,u,z)=(116,73,43)`; determinant tagged GMP probable prime by PL-0",
        f"- Exact bridges: `{metadata['bridge_count']}` through radius `{metadata['completed_radius']}`",
        f"- Disposition: `{metadata['disposition']}`",
        f"- Nodes: `{metadata['nodes_path']}`",
        f"- Radius audits: `{metadata['radii_path']}`",
        f"- Events: `{metadata['events_path']}`",
        f"- Checkpoint: `{metadata['checkpoint_path']}`",
        f"- Combined log: `{metadata['log_path']}`",
        f"- Detached session: `{metadata['session_name']}` (completed)",
        "- Detached launch: `screen -dmS ia15_pl1_01 /bin/zsh tools/run_ia15_pl1.zsh`",
        f"- Status check: `tail -n 40 {metadata['log_path']}`",
        f"- Command: `{metadata['command']}`",
        f"- Elapsed seconds: `{metadata['elapsed_seconds']}`",
        "",
        "| radius | bridges | phases | zero gap | control max | controls >= zero | separated |",
        "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in radius_rows:
        controls_ge = int(row["control_eq_zero_gap"]) + int(row["control_gt_zero_gap"])
        lines.append(
            f"| {row['radius']} | {row['bridge_count']} | {row['distinct_phase_count']} | "
            f"{row['zero_gap']} | {row['control_max_gap']} | {controls_ge} | "
            f"{row['zero_strictly_separated']} |"
        )
    lines.extend(
        [
            "",
            "Controls are all nonzero target translations; occupied targets use full-fiber deletion.",
            "The panel is local and conditional and does not test the exact cycle window or scale transfer.",
        ]
    )
    return "\n".join(lines) + "\n"


def run(  # noqa: C901, PLR0913, PLR0915
    *,
    seed_path: Path,
    pl0_path: Path,
    output_prefix: Path,
    max_radius: int,
    max_nodes: int,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
) -> dict[str, object]:
    """Run the exact PL-1 neighborhood and complete translation audit."""
    start = time.monotonic()
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "nodes": output_prefix.with_name(output_prefix.name + "-nodes.csv"),
        "radii": output_prefix.with_name(output_prefix.name + "-radii.csv"),
        "events": output_prefix.with_name(output_prefix.name + "-events.jsonl"),
        "checkpoint": output_prefix.with_name(output_prefix.name + "-checkpoint.json"),
        "summary": output_prefix.with_name(output_prefix.name + "-summary.md"),
    }
    n, u, z = 116, 73, 43
    determinant = (1 << n) - 3**u
    if sha256(seed_path) != SEED_SHA256 or sha256(pl0_path) != PL0_SHA256:
        raise ArithmeticError("frozen input SHA-256 audit failed")
    verify_pl0(pl0_path, determinant)
    seed = load_seed(seed_path)
    alpha = inverse_knight_unit(u, z, determinant)
    distances, parents, layers = enumerate_hasse_ball(seed, z=z, max_radius=max_radius, max_nodes=max_nodes)
    actual_counts = tuple(sum(len(layer) for layer in layers[: radius + 1]) for radius in range(max_radius + 1))
    if max_radius <= 3 and actual_counts != EXPECTED_COUNTS[: max_radius + 1]:
        raise ArithmeticError(f"Hasse counts disagree: {actual_counts}")

    command = (
        f"uv run python tools/probe_ia15_pl1.py --max-radius {max_radius} --max-nodes {max_nodes} "
        f"--output-prefix {output_prefix}"
    )
    ordinal_by_bridge: dict[tuple[int, ...], int] = {}
    scored_by_radius: list[list[dict[str, object]]] = []
    phase_counts: dict[int, int] = {}
    radius_rows: list[dict[str, object]] = []
    last_heartbeat = start
    ordinal = 0

    with (
        paths["nodes"].open("w", newline="", encoding="utf-8") as node_stream,
        paths["radii"].open("w", newline="", encoding="utf-8") as radius_stream,
        paths["events"].open("w", encoding="utf-8") as event_stream,
    ):
        node_writer = csv.DictWriter(node_stream, fieldnames=NODE_FIELDS)
        radius_writer = csv.DictWriter(radius_stream, fieldnames=RADIUS_FIELDS)
        node_writer.writeheader()
        radius_writer.writeheader()
        _flush(node_stream)
        _flush(radius_stream)
        _event(event_stream, "start", n=n, u=u, z=z, determinant=str(determinant), max_radius=max_radius)

        for radius, layer in enumerate(layers):
            layer_records = []
            for bridge in layer:
                if time.monotonic() - start > wall_seconds:
                    raise TimeoutError("wall-time ceiling exceeded")
                scored = _score_node(bridge, n=n, u=u, z=z, determinant=determinant, alpha=alpha)
                parent = parents[bridge]
                parent_ordinal = "" if parent.parent is None else ordinal_by_bridge[parent.parent]
                record = {
                    "ordinal": ordinal,
                    "distance": radius,
                    "parent_ordinal": parent_ordinal,
                    "move_phase": "" if parent.parent is None else parent.phase,
                    "move_delta": "" if parent.parent is None else parent.delta,
                    **scored,
                    "endpoint_fiber_size_at_radius": "",
                }
                layer_records.append(record)
                ordinal_by_bridge[bridge] = ordinal
                phase_counts[int(scored["endpoint"])] = phase_counts.get(int(scored["endpoint"]), 0) + 1
                ordinal += 1
                if ordinal % checkpoint_every == 0:
                    _write_atomic(
                        paths["checkpoint"],
                        {
                            "status": "running",
                            "radius": radius,
                            "nodes": ordinal,
                            "elapsed_seconds": time.monotonic() - start,
                        },
                    )
                    _flush(node_stream)
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    print(f"[heartbeat] radius={radius} nodes={ordinal} elapsed={now - start:.3f}s", flush=True)
                    _event(event_stream, "progress", radius=radius, nodes=ordinal, elapsed_seconds=now - start)
                    last_heartbeat = now

            scored_by_radius.append(layer_records)
            for records in scored_by_radius:
                for record in records:
                    record["endpoint_fiber_size_at_radius"] = phase_counts[int(record["endpoint"])]
            # Rows are emitted once, at their discovery radius. Fiber sizes are therefore
            # the cumulative sizes at that radius; the radius table carries final counts.
            for record in layer_records:
                node_writer.writerow(record)
            _flush(node_stream)

            audit = audit_target_gaps(phase_counts, determinant)
            collision_excess = ordinal - len(phase_counts)
            r5_survivors = sum(
                int(record["r5_profile_excluded"]) == 0 for records in scored_by_radius for record in records
            )
            r7_records = [record for records in scored_by_radius for record in records if int(record["r7_applicable"])]
            row = {
                "radius": radius,
                "bridge_count": ordinal,
                "new_bridge_count": len(layer),
                "distinct_phase_count": len(phase_counts),
                "collision_excess": collision_excess,
                "max_phase_fiber": max(phase_counts.values()),
                "endpoint_injective": int(collision_excess == 0),
                "zero_occupied": int(audit.zero_occupied),
                "zero_gap": audit.zero_gap,
                "zero_left_phase": audit.zero_left,
                "zero_right_phase": audit.zero_right,
                "control_defined_count": audit.defined_controls,
                "control_undefined_count": audit.undefined_controls,
                "control_lt_zero_gap": audit.empty_lt + audit.occupied_lt,
                "control_eq_zero_gap": audit.empty_eq + audit.occupied_eq,
                "control_gt_zero_gap": audit.empty_gt + audit.occupied_gt,
                "empty_control_lt": audit.empty_lt,
                "empty_control_eq": audit.empty_eq,
                "empty_control_gt": audit.empty_gt,
                "occupied_control_lt": audit.occupied_lt,
                "occupied_control_eq": audit.occupied_eq,
                "occupied_control_gt": audit.occupied_gt,
                "control_max_gap": audit.control_max_gap,
                "control_max_target": audit.control_max_target,
                "control_max_type": audit.control_max_type,
                "overlap_target": audit.overlap_target,
                "overlap_type": audit.overlap_type,
                "zero_strictly_separated": int(audit.control_max_gap < audit.zero_gap),
                "spacing_sum": audit.spacing_sum,
                "max_phase_spacing": audit.max_spacing,
                "r5_survivors": r5_survivors,
                "r7_applicable_count": len(r7_records),
                "r7_positive_count": sum(int(record["response_positive"]) for record in r7_records),
            }
            radius_rows.append(row)
            radius_writer.writerow(row)
            _flush(radius_stream)
            _event(event_stream, "radius_complete", **row)
            _write_atomic(
                paths["checkpoint"],
                {
                    "status": "running",
                    "radius": radius,
                    "nodes": ordinal,
                    "radius_row": row,
                    "elapsed_seconds": time.monotonic() - start,
                },
            )
            print(
                f"[radius] r={radius} bridges={ordinal} phases={len(phase_counts)} "
                f"zero_gap={audit.zero_gap} control_max={audit.control_max_gap}",
                flush=True,
            )

    separated = [row for row in radius_rows if int(row["zero_strictly_separated"])]
    disposition = "PL-1S" if separated else "PL-1X"
    elapsed = time.monotonic() - start
    metadata: dict[str, object] = {
        "status": "complete",
        "disposition": disposition,
        "bridge_count": ordinal,
        "completed_radius": max_radius,
        "radius_rows": radius_rows,
        "nodes_path": str(paths["nodes"]),
        "radii_path": str(paths["radii"]),
        "events_path": str(paths["events"]),
        "checkpoint_path": str(paths["checkpoint"]),
        "summary_path": str(paths["summary"]),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "elapsed_seconds": f"{elapsed:.6f}",
    }
    _write_atomic(paths["checkpoint"], metadata)
    _write_atomic(paths["summary"], _summary(metadata))
    with paths["events"].open("a", encoding="utf-8") as event_stream:
        _event(event_stream, "complete", disposition=disposition, nodes=ordinal, elapsed_seconds=elapsed)
    print(f"[complete] disposition={disposition} nodes={ordinal} elapsed={elapsed:.3f}s", flush=True)
    return metadata


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--seed-path",
        type=Path,
        default=Path("working_data/central_bridge/cbr_r7_low_height_n40_n300_20260719_records.csv"),
    )
    parser.add_argument("--pl0-path", type=Path, default=Path("working_data/cross-row-structure/IA15-pl0-01-rows.csv"))
    parser.add_argument("--output-prefix", type=Path, default=Path("working_data/cross-row-structure/IA15-pl1-01"))
    parser.add_argument("--max-radius", type=int, default=3)
    parser.add_argument("--max-nodes", type=int, default=200_000)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=7200.0)
    parser.add_argument("--session-name", default="ia15_pl1_01")
    parser.add_argument("--log-path", type=Path, default=Path("working_data/cross-row-structure/IA15-pl1-01.log"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not 0 <= args.max_radius <= 3:
        raise ValueError("this preregistered panel requires 0 <= max-radius <= 3")
    run(
        seed_path=args.seed_path,
        pl0_path=args.pl0_path,
        output_prefix=args.output_prefix,
        max_radius=args.max_radius,
        max_nodes=args.max_nodes,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
