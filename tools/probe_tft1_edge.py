#!/usr/bin/env python3
"""Audit TFT-R5 rejecting incident edges on one complete prime row."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import deque
from contextlib import ExitStack
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge, inverse_knight_unit
from tools.probe_ia142_ar0a import RowSpec
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_ia142_nd0 import positive_cell_mass
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "tft-t1e-v1"
PRODUCTION_ROW = RowSpec(22, 13, 9, 2_599_981, 22_610)
PINNED_PROFILES = Path("working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv")
PINNED_TARGETS = Path("working_data/target-fiber-testing/TFT-t0-01-targets.csv")
EXPECTED_PROFILE_HASH = "db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60"
EXPECTED_TARGET_HASH = "4bc36b72dca0b2a3536f0b650e6b3629f3bce144d899cecb5a4a71eb520f329f"

PROFILE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge_json",
    "ideal_mask",
    "ideal_labels_json",
    "ideal_size",
    "positive_mass",
    "flat_endpoint",
    "pinned_endpoint",
)
EDGE_BASE_FIELDS = (
    "schema_version",
    "edge_index",
    "lower_profile_index",
    "upper_profile_index",
    "lower_mask",
    "upper_mask",
    "cell_index",
    "cell_label",
    "cell_mass",
    "lower_mass",
    "upper_mass",
)
VERTEX_FIELDS = (
    "schema_version",
    "target_label",
    "target",
    "target_phase",
    "profile_index",
    "ideal_mask",
    "ideal_size",
    "positive_mass",
    "flat_endpoint",
    "incident_edges",
    "rejecting_edges",
    "minimum_rejecting_cell_mass",
    "minimum_rejecting_margin",
    "target_bearing",
    "uncovered",
)
TARGET_FIELDS = (
    "schema_version",
    "target_label",
    "target_role",
    "target",
    "target_phase",
    "expected_multiplicity",
    "observed_multiplicity",
    "vertices",
    "edges",
    "rejecting_edges",
    "uncovered_vertices",
    "target_bearing_vertices",
    "minimum_incident_edges",
    "maximum_incident_edges",
    "minimum_rejecting_incident_edges",
    "maximum_rejecting_incident_edges",
    "maximum_matching_size",
    "minimum_edge_cover_size",
    "local_disposition",
)
COVER_FIELDS = (
    "schema_version",
    "target_label",
    "cover_index",
    "edge_index",
    "left_profile_index",
    "right_profile_index",
    "cell_label",
)


@dataclass(frozen=True, slots=True)
class TargetSpec:
    label: str
    role: str
    value: int
    expected_multiplicity: int


@dataclass(frozen=True, slots=True)
class Profile:
    index: int
    bridge: tuple[int, ...]
    ideal: frozenset[int]
    mask: int
    mass: int
    endpoint: int


@dataclass(frozen=True, slots=True)
class Edge:
    index: int
    lower: int
    upper: int
    cell_label: int


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    edges: Path
    vertices: Path
    targets: Path
    covers: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.edges,
            self.vertices,
            self.targets,
            self.covers,
            self.witnesses,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredStop:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """The probe reached its wall ceiling or received a stop signal."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        vertices=prefix.with_name(prefix.name + "-vertices.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        covers=prefix.with_name(prefix.name + "-covers.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handles: tuple[TextIO, ...]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    if durable:
        _flush((handle,))


def _is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def _in_semigroup(value: int, *, u: int, z: int) -> bool:
    if value < 0:
        return False
    return any((value - coefficient * u) % z == 0 for coefficient in range(value // u + 1))


def frobenius_cells(u: int, z: int) -> tuple[int, ...]:
    maximum = u * z - u - z
    return tuple(value for value in range(maximum + 1) if not _in_semigroup(value, u=u, z=z))


def production_targets(denominator: int) -> tuple[TargetSpec, ...]:
    return (
        TargetSpec("zero", "primary_missing", 0, 0),
        TargetSpec("gap_alias", "matched_missing", denominator - 228, 0),
        TargetSpec("occupied_left", "occupied_control", denominator - 229, 1),
        TargetSpec("anchor", "occupied_control", 1, 1),
    )


def edge_fields(targets: tuple[TargetSpec, ...]) -> tuple[str, ...]:
    fields = list(EDGE_BASE_FIELDS)
    for target in targets:
        fields.extend(
            (
                f"{target.label}_phase_offset",
                f"{target.label}_reject",
                f"{target.label}_margin",
            )
        )
    return tuple(fields)


def edge_rejects(*, target_phase: int, lower_mass: int, cell_mass: int, denominator: int) -> tuple[int, int, int]:
    """Return phase offset, reject bit, and signed margin for TFT-R5.2."""
    phase_offset = (target_phase - lower_mass) % denominator
    margin = phase_offset - cell_mass
    return phase_offset, int(margin > 0), margin


def _load_pinned_profiles(path: Path, spec: RowSpec) -> tuple[int, dict[int, int]]:
    row_indexes: set[int] = set()
    endpoints: dict[int, int] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if (int(record["n"]), int(record["u"]), int(record["z"]), int(record["denominator"])) != (
                spec.n,
                spec.u,
                spec.z,
                spec.denominator,
            ):
                continue
            row_indexes.add(int(record["row_index"]))
            index = int(record["profile_index"])
            if index in endpoints:
                raise ArithmeticError("pinned TFT-0 profile index is duplicated")
            endpoints[index] = int(record["flat_endpoint"])
    if len(row_indexes) != 1 or len(endpoints) != spec.expected_profiles:
        raise ArithmeticError("pinned TFT-0 profile row has the wrong identity or population")
    if set(endpoints) != set(range(1, spec.expected_profiles + 1)):
        raise ArithmeticError("pinned TFT-0 profile indexes are not contiguous")
    return next(iter(row_indexes)), endpoints


def _audit_pinned_targets(path: Path, spec: RowSpec, targets: tuple[TargetSpec, ...]) -> None:
    observed: dict[int, int] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if (int(record["n"]), int(record["u"]), int(record["z"]), int(record["denominator"])) != (
                spec.n,
                spec.u,
                spec.z,
                spec.denominator,
            ):
                continue
            value = int(record["target"])
            if value in {target.value for target in targets}:
                observed[value] = int(record["multiplicity"])
    expected = {target.value: target.expected_multiplicity for target in targets}
    if observed != expected:
        raise ArithmeticError(f"pinned TFT-0 target statuses disagree: {observed!r} != {expected!r}")


def _maximum_matching_and_cover(  # noqa: C901
    profiles: list[Profile], edges: list[Edge], rejected: list[bool]
) -> tuple[int, tuple[Edge, ...]]:
    """Return a Hopcroft--Karp maximum matching and derived minimum edge cover."""
    by_index = {profile.index: profile for profile in profiles}
    edge_by_pair: dict[tuple[int, int], Edge] = {}
    adjacency: dict[int, list[int]] = {}
    incident: dict[int, list[Edge]] = {profile.index: [] for profile in profiles}
    for edge, keep in zip(edges, rejected, strict=True):
        if not keep:
            continue
        left, right = edge.lower, edge.upper
        if len(by_index[left].ideal) % 2:
            left, right = right, left
        adjacency.setdefault(left, []).append(right)
        edge_by_pair[(left, right)] = edge
        incident[edge.lower].append(edge)
        incident[edge.upper].append(edge)
    if any(not incident[profile.index] for profile in profiles):
        raise ArithmeticError("minimum edge cover requested for a graph with an isolated vertex")

    left_vertices = tuple(sorted(adjacency))
    pair_left: dict[int, int | None] = {left: None for left in left_vertices}
    pair_right: dict[int, int | None] = {}
    distance: dict[int, int] = {}

    def breadth_first() -> bool:
        queue: deque[int] = deque()
        found = False
        for left in left_vertices:
            if pair_left[left] is None:
                distance[left] = 0
                queue.append(left)
            else:
                distance[left] = -1
        while queue:
            left = queue.popleft()
            for right in adjacency[left]:
                mate = pair_right.get(right)
                if mate is None:
                    found = True
                elif distance[mate] < 0:
                    distance[mate] = distance[left] + 1
                    queue.append(mate)
        return found

    def depth_first(left: int) -> bool:
        for right in adjacency[left]:
            mate = pair_right.get(right)
            if mate is None or (distance.get(mate) == distance[left] + 1 and depth_first(mate)):
                pair_left[left] = right
                pair_right[right] = left
                return True
        distance[left] = -1
        return False

    matching = 0
    while breadth_first():
        for left in left_vertices:
            if pair_left[left] is None and depth_first(left):
                matching += 1

    selected: dict[int, Edge] = {}
    covered: set[int] = set()
    for left, right in pair_left.items():
        if right is None:
            continue
        edge = edge_by_pair[(left, right)]
        selected[edge.index] = edge
        covered.update((edge.lower, edge.upper))
    for profile in profiles:
        if profile.index in covered:
            continue
        edge = min(incident[profile.index], key=lambda item: item.index)
        selected[edge.index] = edge
        covered.update((edge.lower, edge.upper))
    cover = tuple(selected[index] for index in sorted(selected))
    if len(covered) != len(profiles) or len(cover) != len(profiles) - matching:
        raise ArithmeticError("derived edge cover failed its minimum-size audit")
    return matching, cover


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    targets = state["target_summaries"]
    assert isinstance(targets, list)
    lines = [
        "# TFT-1E Incident-Edge Audit 01 — Operational Manifest",
        "",
        f"Status: {state['status']}",
        "",
        f"Disposition: `{state['panel_disposition']}`",
        "",
        f"Command: `{command}`",
        "",
        f"Row: `(n,u,z,D)=({state['n']},{state['u']},{state['z']},{state['denominator']})`",
        "",
        f"Profiles: {state['profiles']}; cells: {state['cells']}; Hasse edges: {state['edges']}.",
        "",
        "## Target Counters",
        "",
        "| Target | Residue | Multiplicity | Rejecting edges | Uncovered vertices | Minimum edge cover |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for item in targets:
        assert isinstance(item, dict)
        cover = item["minimum_edge_cover_size"]
        lines.append(
            f"| `{item['target_label']}` | {item['target']} | {item['observed_multiplicity']} | "
            f"{item['rejecting_edges']} | {item['uncovered_vertices']} | {cover if cover != '' else 'n/a'} |"
        )
    lines.extend(
        [
            "",
            "## Artifacts",
            "",
            *[f"- `{path}`" for path in paths.all_paths() if path != paths.summary],
            "",
            "Scope: exact finite TFT-R5 audit on the declared row and certificate class only.",
            "",
        ]
    )
    return "\n".join(lines)


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    targets: tuple[TargetSpec, ...],
    pinned_profiles_path: Path,
    pinned_targets_path: Path,
    output_prefix: Path,
    expected_profile_hash: str | None,
    expected_target_hash: str | None,
    expected_cells: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    checkpoint_interval: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    deferred_stop: DeferredStop | None = None,
) -> dict[str, object]:
    """Run the exact row regeneration, edge audit, replay, and cover audit."""
    if len(targets) != 4 or len({target.label for target in targets}) != 4:
        raise ValueError("the audit requires four uniquely labelled targets")
    if targets[0].role != "primary_missing" or targets[1].role != "matched_missing":
        raise ValueError("the first two targets must be primary and matched missing targets")
    if not _is_prime(spec.denominator):
        raise ArithmeticError("the declared determinant is not prime")
    if expected_profile_hash is not None and sha256_file(pinned_profiles_path) != expected_profile_hash:
        raise ArithmeticError("pinned TFT-0 profile hash mismatch")
    if expected_target_hash is not None and sha256_file(pinned_targets_path) != expected_target_hash:
        raise ArithmeticError("pinned TFT-0 target hash mismatch")
    row_index, pinned_endpoints = _load_pinned_profiles(pinned_profiles_path, spec)
    _audit_pinned_targets(pinned_targets_path, spec, targets)

    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite probe outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    cells = frobenius_cells(spec.u, spec.z)
    if len(cells) != expected_cells or len(cells) != (spec.u - 1) * (spec.z - 1) // 2:
        raise ArithmeticError("Frobenius-cell population failed")
    cell_index = {label: index for index, label in enumerate(cells)}
    cell_mass = {label: positive_cell_mass(label, u=spec.u, z=spec.z) for label in cells}
    alpha = inverse_knight_unit(spec.u, spec.z, spec.denominator)
    kappa = 24 * (alpha - 1) * pow(2, -spec.n, spec.denominator) % spec.denominator
    if math.gcd(kappa, spec.denominator) != 1:
        raise ArithmeticError("canonical positive-mass multiplier is not a unit")
    inverse_kappa = pow(kappa, -1, spec.denominator)
    phases = tuple((inverse_kappa * (target.value - 1)) % spec.denominator for target in targets)

    start = time.monotonic()
    last_report = start
    counts: dict[str, object] = {"stage": "initializing", "accepted": 0}
    opened: list[TextIO] = []

    def checkpoint(stage: str, accepted: int, total: int | None = None, *, force: bool = False) -> None:
        nonlocal last_report
        now = time.monotonic()
        if deferred_stop is not None and deferred_stop.signal_name is not None:
            raise ProbeStopped(f"received {deferred_stop.signal_name}")
        if now - start > wall_seconds:
            raise ProbeStopped("wall ceiling reached")
        due = force or accepted % checkpoint_interval == 0 or now - last_report >= heartbeat_seconds
        if not due:
            return
        _flush(tuple(opened))
        counts.update({"stage": stage, "accepted": accepted, "total": total, "elapsed_seconds": round(now - start, 6)})
        _write_atomic(paths.checkpoint, counts)
        total_text = "?" if total is None else str(total)
        print(
            f"[heartbeat] stage={stage} accepted={accepted}/{total_text} elapsed={now - start:.2f}s",
            file=out,
            flush=True,
        )
        last_report = now

    profile_fields = PROFILE_FIELDS
    current_edge_fields = edge_fields(targets)
    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        opened.extend(handles.values())
        writers = {
            "profiles": csv.DictWriter(handles[paths.profiles], fieldnames=profile_fields),
            "edges": csv.DictWriter(handles[paths.edges], fieldnames=current_edge_fields),
            "vertices": csv.DictWriter(handles[paths.vertices], fieldnames=VERTEX_FIELDS),
            "targets": csv.DictWriter(handles[paths.targets], fieldnames=TARGET_FIELDS),
            "covers": csv.DictWriter(handles[paths.covers], fieldnames=COVER_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "event": "start",
                "schema_version": SCHEMA_VERSION,
                "command": command,
                "session_name": session_name,
                "log_path": str(log_path),
                "row_index": row_index,
                "spec": asdict(spec),
                "targets": [asdict(target) for target in targets],
                "input_hashes": {
                    str(pinned_profiles_path): sha256_file(pinned_profiles_path),
                    str(pinned_targets_path): sha256_file(pinned_targets_path),
                },
            },
            durable=True,
        )

        profiles: list[Profile] = []
        by_mask: dict[int, Profile] = {}
        endpoint_counts: dict[int, int] = {}
        masses: set[int] = set()
        for index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
            compact, _ = _profile_from_bridge(spec, index, bridge)
            ideal = ideal_from_bridge(spec.u, spec.z, bridge)
            if not ideal <= set(cells):
                raise ArithmeticError("legal bridge produced a non-Frobenius ideal cell")
            mask = sum(1 << cell_index[label] for label in ideal)
            mass = sum(cell_mass[label] for label in ideal)
            endpoint = (1 + kappa * mass) % spec.denominator
            if endpoint != compact.endpoint or endpoint != pinned_endpoints.get(index):
                raise ArithmeticError(f"profile endpoint/mass replay failed at profile {index}")
            if mask in by_mask:
                raise ArithmeticError("two legal bridges produced the same ideal mask")
            profile = Profile(index, tuple(bridge), ideal, mask, mass, endpoint)
            profiles.append(profile)
            by_mask[mask] = profile
            masses.add(mass)
            endpoint_counts[endpoint] = endpoint_counts.get(endpoint, 0) + 1
            writers["profiles"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profile_index": index,
                    "bridge_json": json.dumps(bridge, separators=(",", ":")),
                    "ideal_mask": mask,
                    "ideal_labels_json": json.dumps(sorted(ideal), separators=(",", ":")),
                    "ideal_size": len(ideal),
                    "positive_mass": mass,
                    "flat_endpoint": endpoint,
                    "pinned_endpoint": pinned_endpoints[index],
                }
            )
            checkpoint("profiles", index, spec.expected_profiles)
        if len(profiles) != spec.expected_profiles or len(by_mask) != spec.expected_profiles:
            raise ArithmeticError("regenerated profile population failed")
        if len(masses) != len(profiles) or len(endpoint_counts) != len(profiles):
            raise ArithmeticError("mass or endpoint injectivity failed on the declared row")
        observed_multiplicities = tuple(endpoint_counts.get(target.value, 0) for target in targets)
        if observed_multiplicities != tuple(target.expected_multiplicity for target in targets):
            raise ArithmeticError("regenerated target statuses disagree with the preregistration")
        checkpoint("profiles", len(profiles), len(profiles), force=True)

        profile_by_index = {profile.index: profile for profile in profiles}
        incident = [0] * (len(profiles) + 1)
        rejecting = [[0] * (len(profiles) + 1) for _ in targets]
        minimum_cell: list[list[int | None]] = [[None] * (len(profiles) + 1) for _ in targets]
        minimum_margin: list[list[int | None]] = [[None] * (len(profiles) + 1) for _ in targets]
        rejecting_edge_totals = [0] * len(targets)
        rejected_flags: list[list[bool]] = [[] for _ in targets]
        edges: list[Edge] = []
        for lower in profiles:
            for bit, label in enumerate(cells):
                if lower.mask & (1 << bit):
                    continue
                upper = by_mask.get(lower.mask | (1 << bit))
                if upper is None:
                    continue
                width = upper.mass - lower.mass
                if width != cell_mass[label] or len(upper.ideal) != len(lower.ideal) + 1:
                    raise ArithmeticError("Hasse edge failed its one-cell mass audit")
                edge = Edge(len(edges) + 1, lower.index, upper.index, label)
                edges.append(edge)
                incident[lower.index] += 1
                incident[upper.index] += 1
                record: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "edge_index": edge.index,
                    "lower_profile_index": lower.index,
                    "upper_profile_index": upper.index,
                    "lower_mask": lower.mask,
                    "upper_mask": upper.mask,
                    "cell_index": bit,
                    "cell_label": label,
                    "cell_mass": width,
                    "lower_mass": lower.mass,
                    "upper_mass": upper.mass,
                }
                for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
                    offset, reject, margin = edge_rejects(
                        target_phase=phase,
                        lower_mass=lower.mass,
                        cell_mass=width,
                        denominator=spec.denominator,
                    )
                    record[f"{target.label}_phase_offset"] = offset
                    record[f"{target.label}_reject"] = reject
                    record[f"{target.label}_margin"] = margin
                    rejected_flags[target_number].append(bool(reject))
                    if reject:
                        rejecting_edge_totals[target_number] += 1
                        for vertex in (lower.index, upper.index):
                            rejecting[target_number][vertex] += 1
                            old_cell = minimum_cell[target_number][vertex]
                            old_margin = minimum_margin[target_number][vertex]
                            minimum_cell[target_number][vertex] = width if old_cell is None else min(old_cell, width)
                            minimum_margin[target_number][vertex] = (
                                margin if old_margin is None else min(old_margin, margin)
                            )
                writers["edges"].writerow(record)
                checkpoint("edges", edge.index, None)
        if not edges or sum(incident) != 2 * len(edges):
            raise ArithmeticError("Hasse edge incidence audit failed")
        checkpoint("edges", len(edges), len(edges), force=True)

        # Recompute every edge predicate and incidence counter from the durable CSV.
        _flush((handles[paths.edges],))
        replay_incident = [0] * (len(profiles) + 1)
        replay_rejecting = [[0] * (len(profiles) + 1) for _ in targets]
        replay_edges = 0
        with paths.edges.open(newline="", encoding="utf-8") as replay_handle:
            for record in csv.DictReader(replay_handle):
                replay_edges += 1
                lower = profile_by_index[int(record["lower_profile_index"])]
                upper = profile_by_index[int(record["upper_profile_index"])]
                label = int(record["cell_label"])
                if int(record["lower_mask"]) != lower.mask or int(record["upper_mask"]) != upper.mask:
                    raise ArithmeticError("streamed edge mask replay failed")
                width = upper.mass - lower.mass
                if width != int(record["cell_mass"]) or label not in upper.ideal - lower.ideal:
                    raise ArithmeticError("streamed edge mass replay failed")
                replay_incident[lower.index] += 1
                replay_incident[upper.index] += 1
                for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
                    offset, reject, margin = edge_rejects(
                        target_phase=phase,
                        lower_mass=lower.mass,
                        cell_mass=width,
                        denominator=spec.denominator,
                    )
                    if (
                        int(record[f"{target.label}_phase_offset"]) != offset
                        or int(record[f"{target.label}_reject"]) != reject
                        or int(record[f"{target.label}_margin"]) != margin
                    ):
                        raise ArithmeticError("streamed edge target flag replay failed")
                    if reject:
                        replay_rejecting[target_number][lower.index] += 1
                        replay_rejecting[target_number][upper.index] += 1
                checkpoint("edge_replay", replay_edges, len(edges))
        if replay_edges != len(edges) or replay_incident != incident or replay_rejecting != rejecting:
            raise ArithmeticError("streamed edge counter replay failed")
        checkpoint("edge_replay", replay_edges, replay_edges, force=True)

        target_summaries: list[dict[str, object]] = []
        vertex_records = 0
        uncovered_by_target: list[list[Profile]] = []
        for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
            uncovered: list[Profile] = []
            target_bearing = 0
            for profile in profiles:
                vertex_records += 1
                bears_target = profile.endpoint == target.value
                is_uncovered = rejecting[target_number][profile.index] == 0
                if bears_target:
                    target_bearing += 1
                    if not is_uncovered:
                        raise ArithmeticError("an incident interval rejected its target-bearing vertex")
                if is_uncovered:
                    uncovered.append(profile)
                writers["vertices"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": target.label,
                        "target": target.value,
                        "target_phase": phase,
                        "profile_index": profile.index,
                        "ideal_mask": profile.mask,
                        "ideal_size": len(profile.ideal),
                        "positive_mass": profile.mass,
                        "flat_endpoint": profile.endpoint,
                        "incident_edges": incident[profile.index],
                        "rejecting_edges": rejecting[target_number][profile.index],
                        "minimum_rejecting_cell_mass": minimum_cell[target_number][profile.index] or "",
                        "minimum_rejecting_margin": minimum_margin[target_number][profile.index] or "",
                        "target_bearing": int(bears_target),
                        "uncovered": int(is_uncovered),
                    }
                )
                checkpoint("vertices", vertex_records, len(profiles) * len(targets))
            if target_bearing != target.expected_multiplicity:
                raise ArithmeticError("target-bearing vertex count failed")
            uncovered_by_target.append(uncovered)
            if uncovered:
                least = min(uncovered, key=lambda profile: profile.index)
                minimum_mass = min(uncovered, key=lambda profile: (profile.mass, profile.index))
                _jsonl(
                    handles[paths.witnesses],
                    {
                        "kind": "uncovered_extrema",
                        "target_label": target.label,
                        "target": target.value,
                        "uncovered_vertices": len(uncovered),
                        "least_profile": {
                            "profile_index": least.index,
                            "ideal_mask": least.mask,
                            "ideal_labels": sorted(least.ideal),
                            "positive_mass": least.mass,
                            "flat_endpoint": least.endpoint,
                            "incident_edges": incident[least.index],
                        },
                        "minimum_mass_profile": {
                            "profile_index": minimum_mass.index,
                            "ideal_mask": minimum_mass.mask,
                            "ideal_labels": sorted(minimum_mass.ideal),
                            "positive_mass": minimum_mass.mass,
                            "flat_endpoint": minimum_mass.endpoint,
                        },
                    },
                )
        checkpoint("vertices", vertex_records, vertex_records, force=True)

        covers: list[tuple[int | str, int | str]] = []
        for target_number, target in enumerate(targets):
            matching_size: int | str = ""
            cover_size: int | str = ""
            if not uncovered_by_target[target_number]:
                matching_size, cover = _maximum_matching_and_cover(profiles, edges, rejected_flags[target_number])
                cover_size = len(cover)
                for cover_index, edge in enumerate(cover, start=1):
                    writers["covers"].writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "target_label": target.label,
                            "cover_index": cover_index,
                            "edge_index": edge.index,
                            "left_profile_index": edge.lower,
                            "right_profile_index": edge.upper,
                            "cell_label": edge.cell_label,
                        }
                    )
            covers.append((matching_size, cover_size))

        zero_uncovered = bool(uncovered_by_target[0])
        alias_uncovered = bool(uncovered_by_target[1])
        if zero_uncovered:
            panel_disposition = "TFT-1ER"
        elif alias_uncovered:
            panel_disposition = "TFT-1EU"
        else:
            panel_disposition = "TFT-1EG"

        for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
            uncovered_count = len(uncovered_by_target[target_number])
            if target.role == "primary_missing":
                local = "value_one_reconstruction_boundary" if uncovered_count else "edge_covered"
            elif target.role == "matched_missing":
                local = "value_one_reconstruction_boundary" if uncovered_count else "edge_covered"
            else:
                local = "occupied_soundness_control"
            summary = {
                "schema_version": SCHEMA_VERSION,
                "target_label": target.label,
                "target_role": target.role,
                "target": target.value,
                "target_phase": phase,
                "expected_multiplicity": target.expected_multiplicity,
                "observed_multiplicity": observed_multiplicities[target_number],
                "vertices": len(profiles),
                "edges": len(edges),
                "rejecting_edges": rejecting_edge_totals[target_number],
                "uncovered_vertices": uncovered_count,
                "target_bearing_vertices": observed_multiplicities[target_number],
                "minimum_incident_edges": min(incident[1:]),
                "maximum_incident_edges": max(incident[1:]),
                "minimum_rejecting_incident_edges": min(rejecting[target_number][1:]),
                "maximum_rejecting_incident_edges": max(rejecting[target_number][1:]),
                "maximum_matching_size": covers[target_number][0],
                "minimum_edge_cover_size": covers[target_number][1],
                "local_disposition": local,
            }
            writers["targets"].writerow(summary)
            target_summaries.append(summary)

        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "panel_disposition": panel_disposition,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "denominator": spec.denominator,
            "row_index": row_index,
            "prime": True,
            "cells": len(cells),
            "profiles": len(profiles),
            "distinct_endpoints": len(endpoint_counts),
            "collision_excess": len(profiles) - len(endpoint_counts),
            "edges": len(edges),
            "kappa": kappa,
            "elapsed_seconds": round(elapsed, 6),
            "target_summaries": target_summaries,
        }
        _jsonl(
            handles[paths.events],
            {"event": "complete", "panel_disposition": panel_disposition, "elapsed_seconds": round(elapsed, 6)},
            durable=True,
        )
        _flush(tuple(opened))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={panel_disposition} profiles={len(profiles)} "
            f"edges={len(edges)} elapsed={elapsed:.2f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": "TFT-1EA",
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    paths.failures.parent.mkdir(parents=True, exist_ok=True)
    with paths.failures.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {"status": "failed", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-1E Incident-Edge Audit 01 — Operational Manifest\n\n"
            "Status: failed\n\nDisposition: `TFT-1EA`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pinned-profiles-path", type=Path, default=PINNED_PROFILES)
    parser.add_argument("--pinned-targets-path", type=Path, default=PINNED_TARGETS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--expected-profile-hash", default=EXPECTED_PROFILE_HASH)
    parser.add_argument("--expected-target-hash", default=EXPECTED_TARGET_HASH)
    parser.add_argument("--expected-cells", type=int, default=48)
    parser.add_argument("--checkpoint-interval", type=int, default=2_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=900.0)
    parser.add_argument("--session-name", default="tft_t1e_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            spec=PRODUCTION_ROW,
            targets=production_targets(PRODUCTION_ROW.denominator),
            pinned_profiles_path=args.pinned_profiles_path,
            pinned_targets_path=args.pinned_targets_path,
            output_prefix=args.output_prefix,
            expected_profile_hash=args.expected_profile_hash,
            expected_target_hash=args.expected_target_hash,
            expected_cells=args.expected_cells,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            checkpoint_interval=args.checkpoint_interval,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except BaseException as error:  # preserve every audit or interruption disposition
        _record_failure(args.output_prefix, error, command)
        print(f"[failed] disposition=TFT-1EA error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
