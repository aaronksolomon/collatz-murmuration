#!/usr/bin/env python3
"""Exhaust the first SSR adversarial quick-fail gates on small exact rows.

The probe enumerates nonzero legal rooted bridges, reconstructs their exact
canonical residual towers, and evaluates the four baseline activity words in
SSR Directions 01.  QF0 tests endpoint-fiber factorization rowwise.  QF1
tests unrestricted unit-capacity charging to the exact superlevel boundary.

Finite rowwise constancy is not reported as a general factorization theorem.
A nonterminal bridge is never reported as terminal evidence.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_pseudocycles import transfer_character
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)
from tools.probe_sza_residual_tower import BridgeTower, apply_transfer, canonical_tower

CANDIDATES = ("class", "full", "residual", "carry")

DETAIL_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "ordinal",
    "bridge",
    "height",
    "area",
    "boundary_budget",
    "endpoint_class",
    "terminal_hit",
    "kappa_classes",
    "kappa_orders",
    "class_signature",
    "class_activity",
    "class_qf1_deficit",
    "full_signature",
    "full_activity",
    "full_qf1_deficit",
    "residual_signature",
    "residual_activity",
    "residual_qf1_deficit",
    "carry_signature",
    "carry_activity",
    "carry_qf1_deficit",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges_including_zero",
    "expected_legal_bridges_including_zero",
    "positive_bridges",
    "terminal_hits",
    "distinct_endpoint_classes",
    "endpoint_collision_pairs",
    "maximum_endpoint_fiber_size",
    *(f"{candidate}_variable_endpoint_fibers" for candidate in CANDIDATES),
    *(f"{candidate}_different_signature_pairs" for candidate in CANDIDATES),
    *(f"{candidate}_qf1_failures" for candidate in CANDIDATES),
    *(f"{candidate}_maximum_qf1_deficit" for candidate in CANDIDATES),
)

QF0_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "candidate",
    "endpoint_class",
    "left_bridge",
    "left_signature",
    "right_bridge",
    "right_signature",
)

QF1_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "candidate",
    "ordinal",
    "bridge",
    "height",
    "boundary_budget",
    "activity_count",
    "deficit",
    "signature",
)


@dataclass(frozen=True)
class BridgeData:
    """Exact SSR data needed by QF0 and QF1."""

    bridge: tuple[int, ...]
    tower: BridgeTower
    boundary_budget: int
    endpoint_class: int
    kappa_classes: tuple[int, ...]
    kappa_orders: tuple[int, ...]
    signatures: dict[str, tuple[int, ...]]

    @property
    def terminal_hit(self) -> bool:
        return not any(self.tower.levels[-1].residual)


@dataclass
class FiberState:
    """Streaming endpoint-fiber counts and first QF0 witnesses."""

    size: int
    signature_counts: dict[str, Counter[tuple[int, ...]]]
    first_by_signature: dict[str, dict[tuple[int, ...], tuple[int, ...]]]


def atlas_rows(max_n: int) -> tuple[tuple[int, int, int], ...]:
    """Return all common-context coprime rows with ``u + z <= max_n``."""
    if max_n < 1:
        raise ValueError("max_n must be positive")
    rows = []
    for u in range(2, max_n):
        for z in range(1, u):
            denominator = row_denominator(u, z)
            if u + z <= max_n and denominator > 1 and math.gcd(u, z) == 1:
                rows.append((u, z, denominator))
    return tuple(sorted(rows, key=lambda row: (row[0] + row[1], row[0], row[1])))


def boundary_events(bridge: Sequence[int], *, u: int, z: int) -> tuple[tuple[int, int], ...]:
    """Return the exact ``(height, Knight coordinate)`` boundary events."""
    if len(bridge) != u + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have zero endpoints and length u + 1")
    events = []
    for height in range(1, max(bridge) + 1):
        mask = tuple(int(bridge[phase] >= height) for phase in range(u))
        for phase in range(u):
            if mask[phase] != mask[(phase - 1) % u]:
                events.append((height, (phase * z) % u))
    return tuple(events)


def additive_order(value: int, modulus: int) -> int:
    """Return the additive order of ``value`` in ``Z/modulus Z``."""
    return modulus // math.gcd(modulus, value)


def _character(vector: Sequence[int], increments: Sequence[int], denominator: int) -> int:
    return transfer_character(vector, increments, 0) % denominator


def bridge_data(  # noqa: C901
    bridge: tuple[int, ...], *, u: int, z: int, denominator: int
) -> BridgeData:
    """Reconstruct and independently verify one legal positive bridge."""
    increments = lower_mechanical_increments(u, z)
    legal_gap_word(bridge, increments)
    height = max(bridge)
    if height < 1 or height > z:
        raise ValueError("bridge must have positive height at most z")
    tower = canonical_tower(bridge, increments=increments, denominator=denominator)
    events = boundary_events(bridge, u=u, z=z)
    rise = sum(max(0, bridge[phase + 1] - bridge[phase]) for phase in range(u))
    if len(events) != 2 * rise or len(events) > 2 * z:
        raise ArithmeticError("superlevel boundary and coarea counts disagree")

    one_class = _character((1,) * u, increments, denominator)
    kappa = [(-one_class) % denominator]
    mask_classes = []
    source_formula = [(1,) * u]
    for h in range(1, height + 1):
        mask = tower.levels[h].mask
        mask_class = _character(mask, increments, denominator)
        mask_classes.append(mask_class)
        kappa.append((mask_class + 2 * kappa[-1]) % denominator)
        expected_source = tuple(2 * value - mask[phase] for phase, value in enumerate(source_formula[-1]))
        if expected_source != tower.levels[h].source:
            raise ArithmeticError("weighted mask source reconstruction failed")
        source_formula.append(expected_source)

    endpoint_class = _character(tower.levels[-1].source, increments, denominator)
    expanded_endpoint = (
        (pow(2, height, denominator) * one_class)
        - sum(pow(2, height - h, denominator) * mask_classes[h - 1] for h in range(1, height + 1))
    ) % denominator
    if expanded_endpoint != endpoint_class or kappa[-1] != (-endpoint_class) % denominator:
        raise ArithmeticError("endpoint class and mask expansion disagree")

    for h, level in enumerate(tower.levels):
        residual_class = _character(level.residual, increments, denominator)
        if residual_class != kappa[h]:
            raise ArithmeticError("canonical residual and cokernel walk disagree")
    if (endpoint_class == 0) != (not any(tower.levels[-1].residual)):
        raise ArithmeticError("zero endpoint class and terminal residual disagree")

    for h in range(1, height + 1):
        numerator = tuple(
            tower.levels[h].mask[phase] + 2 * tower.levels[h - 1].residual[phase] - tower.levels[h].residual[phase]
            for phase in range(u)
        )
        if apply_transfer(tower.steps[h - 1], increments) != numerator:
            raise ArithmeticError("carry reconstruction failed")

    kappa_classes = tuple(kappa[1:])
    kappa_orders = tuple(additive_order(value, denominator) for value in kappa_classes)
    class_signature = tuple(int(value != 0) for value in mask_classes)
    full_signature = tuple(int(order == denominator) for order in kappa_orders)
    residual_signature = tuple(
        int(tower.levels[h].residual != tuple(2 * value for value in tower.levels[h - 1].residual))
        for h in range(1, height + 1)
    )
    carry_signature = tuple(int(tower.steps[h - 1][phase] != 0) for h in range(1, height + 1) for phase in range(u))
    return BridgeData(
        bridge=bridge,
        tower=tower,
        boundary_budget=len(events),
        endpoint_class=endpoint_class,
        kappa_classes=kappa_classes,
        kappa_orders=kappa_orders,
        signatures={
            "class": class_signature,
            "full": full_signature,
            "residual": residual_signature,
            "carry": carry_signature,
        },
    )


def _json_tuple(values: Sequence[object]) -> str:
    return json.dumps(tuple(values), separators=(",", ":"))


def detail_record(data: BridgeData, *, u: int, z: int, denominator: int, ordinal: int) -> dict[str, object]:
    """Return one streamed bridge record."""
    record: dict[str, object] = {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "ordinal": ordinal,
        "bridge": _json_tuple(data.bridge),
        "height": data.tower.height,
        "area": sum(data.bridge),
        "boundary_budget": data.boundary_budget,
        "endpoint_class": data.endpoint_class,
        "terminal_hit": int(data.terminal_hit),
        "kappa_classes": _json_tuple(data.kappa_classes),
        "kappa_orders": _json_tuple(data.kappa_orders),
    }
    for candidate in CANDIDATES:
        signature = data.signatures[candidate]
        activity = sum(signature)
        record[f"{candidate}_signature"] = _json_tuple(signature)
        record[f"{candidate}_activity"] = activity
        record[f"{candidate}_qf1_deficit"] = activity - data.boundary_budget
    return record


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_event(handle: TextIO, event: dict[str, object]) -> None:
    handle.write(json.dumps(event, sort_keys=True) + "\n")
    handle.flush()


def _summary_text(metadata: dict[str, object]) -> str:
    return "\n".join(
        [
            "# SSR QF0--QF1 Probe Summary",
            "",
            f"Status: {metadata['status']}",
            "",
            f"- maximum row size: `n <= {metadata['max_n']}`",
            f"- rows scheduled: `{metadata['scheduled_rows']}`",
            f"- rows completed: `{metadata['completed_rows']}`",
            f"- legal bridges including zero visited: `{metadata['legal_bridges_including_zero']}`",
            f"- positive bridges analyzed: `{metadata['positive_bridges']}`",
            f"- terminal hits: `{metadata['terminal_hits']}`",
            f"- QF0 witnesses: `{metadata['qf0_witnesses']}`",
            f"- QF1 failing bridges: `{json.dumps(metadata['qf1_failures'], sort_keys=True)}`",
            f"- detail CSV: `{metadata['detail_path']}`",
            f"- row CSV: `{metadata['row_path']}`",
            f"- QF0 witness CSV: `{metadata['qf0_path']}`",
            f"- QF1 witness CSV: `{metadata['qf1_path']}`",
            f"- checkpoint: `{metadata['checkpoint_path']}`",
            f"- events: `{metadata['events_path']}`",
            f"- log: `{metadata['log_path']}`",
            f"- session: `{metadata['session_name']}`",
            f"- command: `{metadata['command']}`",
            "",
            "This file records a finite probe outcome. Rowwise QF0 constancy is not a general factorization theorem,",
            "and nonterminal bridges are not terminal evidence.",
            "",
        ]
    )


def _checkpoint(metadata: dict[str, object], *, checkpoint_path: Path, summary_path: Path) -> None:
    _write_json_atomic(checkpoint_path, metadata)
    summary_path.write_text(_summary_text(metadata), encoding="utf-8")


def _new_fiber() -> FiberState:
    return FiberState(
        size=0,
        signature_counts={candidate: Counter() for candidate in CANDIDATES},
        first_by_signature={candidate: {} for candidate in CANDIDATES},
    )


def _row_summary(
    *,
    u: int,
    z: int,
    denominator: int,
    legal_count: int,
    positive_count: int,
    terminal_hits: int,
    fibers: dict[int, FiberState],
    qf1_failures: Counter[str],
    qf1_max_deficit: dict[str, int],
) -> dict[str, object]:
    expected = math.comb(u + z, u) // (u + z)
    if legal_count != expected:
        raise ArithmeticError("legal population disagrees with rational-Catalan count")
    record: dict[str, object] = {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "legal_bridges_including_zero": legal_count,
        "expected_legal_bridges_including_zero": expected,
        "positive_bridges": positive_count,
        "terminal_hits": terminal_hits,
        "distinct_endpoint_classes": len(fibers),
        "endpoint_collision_pairs": sum(math.comb(fiber.size, 2) for fiber in fibers.values()),
        "maximum_endpoint_fiber_size": max((fiber.size for fiber in fibers.values()), default=0),
    }
    for candidate in CANDIDATES:
        record[f"{candidate}_variable_endpoint_fibers"] = sum(
            len(fiber.signature_counts[candidate]) > 1 for fiber in fibers.values()
        )
        record[f"{candidate}_different_signature_pairs"] = sum(
            math.comb(fiber.size, 2) - sum(math.comb(count, 2) for count in fiber.signature_counts[candidate].values())
            for fiber in fibers.values()
        )
        record[f"{candidate}_qf1_failures"] = qf1_failures[candidate]
        record[f"{candidate}_maximum_qf1_deficit"] = qf1_max_deficit[candidate]
    return record


def run_probe(  # noqa: C901
    *,
    max_n: int,
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None,
) -> dict[str, object]:
    """Run the exact QF0--QF1 atlas with streaming durable output."""
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    rows = atlas_rows(max_n)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    detail_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    qf0_path = output_prefix.with_name(output_prefix.name + "_qf0_witnesses.csv")
    qf1_path = output_prefix.with_name(output_prefix.name + "_qf1_worst.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (detail_path, row_path, qf0_path, qf1_path, events_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    metadata: dict[str, object] = {
        "status": "running",
        "max_n": max_n,
        "scheduled_rows": len(rows),
        "completed_rows": 0,
        "legal_bridges_including_zero": 0,
        "positive_bridges": 0,
        "terminal_hits": 0,
        "qf0_witnesses": 0,
        "qf1_failures": {candidate: 0 for candidate in CANDIDATES},
        "current": None,
        "detail_path": str(detail_path),
        "row_path": str(row_path),
        "qf0_path": str(qf0_path),
        "qf1_path": str(qf1_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)

    with (
        detail_path.open("w", newline="", encoding="utf-8") as detail_handle,
        row_path.open("w", newline="", encoding="utf-8") as row_handle,
        qf0_path.open("w", newline="", encoding="utf-8") as qf0_handle,
        qf1_path.open("w", newline="", encoding="utf-8") as qf1_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        detail_writer = csv.DictWriter(detail_handle, fieldnames=DETAIL_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        qf0_writer = csv.DictWriter(qf0_handle, fieldnames=QF0_FIELDS)
        qf1_writer = csv.DictWriter(qf1_handle, fieldnames=QF1_FIELDS)
        for writer in (detail_writer, row_writer, qf0_writer, qf1_writer):
            writer.writeheader()
        for handle in (detail_handle, row_handle, qf0_handle, qf1_handle):
            handle.flush()

        for u, z, denominator in rows:
            n = u + z
            if out is not None:
                print(f"[progress] row=({n},{u}) z={z} D={denominator} start", file=out, flush=True)
            _write_event(event_handle, {"event": "row_start", "n": n, "u": u, "z": z})
            fibers: dict[int, FiberState] = defaultdict(_new_fiber)
            qf1_failures: Counter[str] = Counter()
            qf1_max_deficit = {candidate: 0 for candidate in CANDIDATES}
            qf1_worst: dict[str, dict[str, object] | None] = {candidate: None for candidate in CANDIDATES}
            qf0_written: set[tuple[str, int]] = set()
            legal_count = positive_count = terminal_hits = 0
            last_heartbeat = time.monotonic()

            for legal_count, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                metadata["legal_bridges_including_zero"] = int(metadata["legal_bridges_including_zero"]) + 1
                if max(bridge) == 0:
                    continue
                positive_count += 1
                metadata["positive_bridges"] = int(metadata["positive_bridges"]) + 1
                data = bridge_data(bridge, u=u, z=z, denominator=denominator)
                terminal_hits += int(data.terminal_hit)
                metadata["terminal_hits"] = int(metadata["terminal_hits"]) + int(data.terminal_hit)
                detail_writer.writerow(detail_record(data, u=u, z=z, denominator=denominator, ordinal=legal_count))

                fiber = fibers[data.endpoint_class]
                fiber.size += 1
                for candidate in CANDIDATES:
                    signature = data.signatures[candidate]
                    prior = fiber.first_by_signature[candidate]
                    if prior and signature not in prior and (candidate, data.endpoint_class) not in qf0_written:
                        left_signature, left_bridge = next(iter(prior.items()))
                        qf0_writer.writerow(
                            {
                                "n": n,
                                "u": u,
                                "z": z,
                                "denominator": denominator,
                                "candidate": candidate,
                                "endpoint_class": data.endpoint_class,
                                "left_bridge": _json_tuple(left_bridge),
                                "left_signature": _json_tuple(left_signature),
                                "right_bridge": _json_tuple(bridge),
                                "right_signature": _json_tuple(signature),
                            }
                        )
                        qf0_handle.flush()
                        qf0_written.add((candidate, data.endpoint_class))
                        metadata["qf0_witnesses"] = int(metadata["qf0_witnesses"]) + 1
                    prior.setdefault(signature, bridge)
                    fiber.signature_counts[candidate][signature] += 1

                    activity = sum(signature)
                    deficit = activity - data.boundary_budget
                    if deficit > 0:
                        qf1_failures[candidate] += 1
                        cast_failures = metadata["qf1_failures"]
                        if not isinstance(cast_failures, dict):
                            raise TypeError("qf1 failure metadata lost dictionary type")
                        cast_failures[candidate] = int(cast_failures[candidate]) + 1
                    if qf1_worst[candidate] is None or deficit > int(qf1_worst[candidate]["deficit"]):
                        qf1_max_deficit[candidate] = deficit
                        qf1_worst[candidate] = {
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "candidate": candidate,
                            "ordinal": legal_count,
                            "bridge": _json_tuple(bridge),
                            "height": data.tower.height,
                            "boundary_budget": data.boundary_budget,
                            "activity_count": activity,
                            "deficit": deficit,
                            "signature": _json_tuple(signature),
                        }

                if positive_count % checkpoint_every == 0:
                    detail_handle.flush()
                    metadata["current"] = {
                        "row": [n, u],
                        "legal_bridges_including_zero": legal_count,
                        "positive_bridges": positive_count,
                    }
                    _checkpoint(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
                now = time.monotonic()
                if now - last_heartbeat >= heartbeat_seconds:
                    detail_handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] row=({n},{u}) legal={legal_count} positive={positive_count}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now

            row_record = _row_summary(
                u=u,
                z=z,
                denominator=denominator,
                legal_count=legal_count,
                positive_count=positive_count,
                terminal_hits=terminal_hits,
                fibers=fibers,
                qf1_failures=qf1_failures,
                qf1_max_deficit=qf1_max_deficit,
            )
            row_writer.writerow(row_record)
            for candidate in CANDIDATES:
                if qf1_worst[candidate] is not None:
                    qf1_writer.writerow(qf1_worst[candidate])
            for handle in (detail_handle, row_handle, qf0_handle, qf1_handle):
                handle.flush()
            metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
            metadata["current"] = {"row": [n, u], "stage": "complete"}
            _checkpoint(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
            _write_event(event_handle, {"event": "row_complete", **row_record})
            if out is not None:
                print(
                    f"[row-complete] row=({n},{u}) legal={legal_count} positive={positive_count} "
                    f"terminal={terminal_hits} qf1={dict(qf1_failures)}",
                    file=out,
                    flush=True,
                )

    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["completed_unix"] = time.time()
    _checkpoint(metadata, checkpoint_path=checkpoint_path, summary_path=summary_path)
    if out is not None:
        print(
            f"[complete] rows={metadata['completed_rows']} positive={metadata['positive_bridges']} "
            f"qf1={metadata['qf1_failures']}",
            file=out,
            flush=True,
        )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", default="ssr_qf01_n18")
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    command = " ".join(sys.argv)
    run_probe(
        max_n=args.max_n,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
