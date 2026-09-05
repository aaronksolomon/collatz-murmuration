#!/usr/bin/env python3
"""Compute exact TFT-R9 target families through cell-query depth two."""

from __future__ import annotations

import argparse
import bisect
import csv
import json
import os
import shlex
import signal
import sys
import time
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit
from tools.probe_tft_hole_landing import (
    cell_geometry,
    inclusion_counts,
    interval_coverage,
    mass_of_mask,
    sha256_file,
)

SCHEMA_VERSION = "tft-hl1d2-v1"
N = 22
U = 13
Z = 9
D = 2_599_981
W = 1_649_727
PROFILE_COUNT = 22_610
PROFILES = Path("working_data/target-fiber-testing/TFT-t1e-01-profiles.csv")
HL0_CELLS = Path("working_data/target-fiber-testing/TFT-hl0-01-cells.csv")
HL0_GAPS = Path("working_data/target-fiber-testing/TFT-hl0-01-residual-gaps.csv")
HL0_TARGETS = Path("working_data/target-fiber-testing/TFT-hl0-01-targets.csv")
EXPECTED_HASHES = {
    PROFILES: "c7d5df54f9b68f40f60876be8f5557b6ba830b0663468e687d667d7a0ec54ea4",
    HL0_CELLS: "e0492cc4c4c7ce7b1868c14d9eeb7fa6119cdce4e82a5ebeb78ae7e7751e2ea8",
    HL0_GAPS: "26ed6db7a7525e80f75306f36c7ea59b06101085da4606f67de513d123ad7ba8",
    HL0_TARGETS: "9785104dc328390ca30c26ecbdfc9e5f3d3926596c83954da1a53a54221fa878",
}

Interval = tuple[int, int]

STATE_FIELDS = (
    "schema_version",
    "retained_floor",
    "root_cell_label",
    "root_response",
    "state_population",
    "state_minimum_mass",
    "state_maximum_mass",
    "free_cells",
    "captured_interval_count",
    "captured_phase_count",
    "contains_zero_phase",
    "nearest_zero_distance",
)
QUERY_FIELDS = (
    "schema_version",
    "retained_floor",
    "root_cell_label",
    "root_response",
    "second_cell_label",
    "positive_leaf_population",
    "negative_leaf_population",
    "positive_leaf_minimum_mass",
    "positive_leaf_maximum_mass",
    "negative_leaf_minimum_mass",
    "negative_leaf_maximum_mass",
    "captured_interval_count",
    "captured_phase_count",
    "contains_zero_phase",
)
POLICY_FIELDS = (
    "schema_version",
    "retained_floor",
    "root_cell_label",
    "positive_branch_phase_count",
    "negative_branch_phase_count",
    "intersection_interval_count",
    "intersection_phase_count",
    "contains_zero_phase",
    "nearest_zero_distance",
)
FAMILY_FIELDS = (
    "schema_version",
    "retained_floor",
    "depth",
    "interval_index",
    "first_phase",
    "last_phase",
    "phase_count",
    "contains_zero_phase",
    "contains_gap_alias_phase",
)
GAP_FIELDS = (
    "schema_version",
    "gap_index",
    "first_missing_phase",
    "last_missing_phase",
    "gap_size",
    "depth_two_q1_covered_phases",
    "depth_two_q2_covered_phases",
    "q1_fully_covered",
    "q2_fully_covered",
    "contains_zero_phase",
)
TARGET_FIELDS = (
    "schema_version",
    "target_label",
    "target_role",
    "target",
    "target_phase",
    "occupied",
    "depth_zero_value",
    "depth_one_value",
    "depth_two_value",
    "depth_two_root_cell_label",
    "positive_branch_second_cell_label",
    "negative_branch_second_cell_label",
    "in_depth_two_q1_family",
    "in_depth_two_q2_family",
    "nearest_depth_two_q2_distance",
)
SUMMARY_FIELDS = (
    "schema_version",
    "retained_floor",
    "depth",
    "intervals",
    "captured_phases",
    "captured_residual_holes",
    "residual_hole_coverage_fraction",
    "contains_zero_phase",
    "contains_gap_alias_phase",
)


@dataclass(frozen=True, slots=True)
class State:
    a_mask: int
    b_mask: int
    population: int


@dataclass(frozen=True, slots=True)
class RootBranch:
    state: State
    free_mask: int


@dataclass(frozen=True, slots=True)
class OutputPaths:
    states: Path
    queries: Path
    policies: Path
    families: Path
    gaps: Path
    targets: Path
    summaries: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.states,
            self.queries,
            self.policies,
            self.families,
            self.gaps,
            self.targets,
            self.summaries,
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
    """The probe reached a resource ceiling or received a stop signal."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        states=prefix.with_name(prefix.name + "-states.csv"),
        queries=prefix.with_name(prefix.name + "-queries.csv"),
        policies=prefix.with_name(prefix.name + "-policies.csv"),
        families=prefix.with_name(prefix.name + "-families.csv"),
        gaps=prefix.with_name(prefix.name + "-gaps.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        summaries=prefix.with_name(prefix.name + "-family-summary.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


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


def normalize_intervals(intervals: list[Interval], *, lower: int = 0, upper: int = W) -> list[Interval]:
    clipped = sorted(
        (max(lower, left), min(upper, right)) for left, right in intervals if right >= lower and left <= upper
    )
    merged: list[Interval] = []
    for left, right in clipped:
        if left > right:
            continue
        if not merged or left > merged[-1][1] + 1:
            merged.append((left, right))
        else:
            merged[-1] = merged[-1][0], max(merged[-1][1], right)
    return merged


def intersect_intervals(left: list[Interval], right: list[Interval]) -> list[Interval]:
    intersections: list[Interval] = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        start = max(left[i][0], right[j][0])
        end = min(left[i][1], right[j][1])
        if start <= end:
            intersections.append((start, end))
        if left[i][1] < right[j][1]:
            i += 1
        else:
            j += 1
    return normalize_intervals(intersections)


def interval_size(intervals: list[Interval]) -> int:
    return sum(right - left + 1 for left, right in intervals)


def interval_contains(intervals: list[Interval], phase: int) -> bool:
    return any(left <= phase <= right for left, right in intervals)


def interval_distance(intervals: list[Interval], phase: int) -> int | None:
    if not intervals:
        return None
    return min(left - phase if phase < left else phase - right if phase > right else 0 for left, right in intervals)


def miss_family(state: State, *, floor: int, mask_mass: dict[int, int]) -> list[Interval]:
    if state.population < floor:
        return []
    low = mask_mass[state.a_mask]
    high = mask_mass[state.b_mask]
    return normalize_intervals([(0, low - 1), (high + 1, W)])


def _load_profiles(*, cells: tuple[int, ...], cell_masses: tuple[int, ...], kappa: int) -> tuple[list[int], list[int]]:
    masks: list[int] = []
    masses: list[int] = []
    with PROFILES.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if (int(record["n"]), int(record["u"]), int(record["z"]), int(record["denominator"])) != (
                N,
                U,
                Z,
                D,
            ):
                raise ArithmeticError("profile stream has the wrong row")
            if int(record["profile_index"]) != len(masks) + 1:
                raise ArithmeticError("profile indices are not sequential")
            mask = int(record["ideal_mask"])
            mass = int(record["positive_mass"])
            if mask < 0 or mask >= 1 << len(cells) or mass_of_mask(mask, cell_masses) != mass:
                raise ArithmeticError("profile mask and mass disagree")
            if (1 + kappa * mass) % D != int(record["flat_endpoint"]):
                raise ArithmeticError("profile mass and endpoint disagree")
            masks.append(mask)
            masses.append(mass)
    if len(masks) != PROFILE_COUNT or len(set(masses)) != PROFILE_COUNT or min(masses) != 0 or max(masses) != W:
        raise ArithmeticError("profile population or mass image failed")
    return masks, masses


def _pair_counts(masks: list[int], cell_count: int) -> list[list[int]]:
    counts = [[0] * cell_count for _ in range(cell_count)]
    for mask in masks:
        indices: list[int] = []
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            indices.append(bit.bit_length() - 1)
            remaining ^= bit
        for i in indices:
            row = counts[i]
            for j in indices:
                row[j] += 1
    return counts


def root_branch(
    root: int,
    response: int,
    *,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
    one_counts: tuple[int, ...],
) -> RootBranch:
    if response:
        return RootBranch(
            State(down_masks[root], full_mask, one_counts[root]),
            full_mask ^ down_masks[root],
        )
    return RootBranch(
        State(0, full_mask ^ up_masks[root], PROFILE_COUNT - one_counts[root]),
        full_mask ^ up_masks[root],
    )


def second_children(
    root: int,
    response: int,
    second: int,
    *,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
    one_counts: tuple[int, ...],
    pair_counts: list[list[int]],
) -> tuple[State, State]:
    both = pair_counts[root][second]
    if response:
        positive_population = both
        negative_population = one_counts[root] - both
        return (
            State(down_masks[root] | down_masks[second], full_mask, positive_population),
            State(down_masks[root], full_mask ^ up_masks[second], negative_population),
        )
    positive_population = one_counts[second] - both
    negative_population = PROFILE_COUNT - one_counts[root] - one_counts[second] + both
    return (
        State(down_masks[second], full_mask ^ up_masks[root], positive_population),
        State(0, full_mask ^ (up_masks[root] | up_masks[second]), negative_population),
    )


def state_depth_one_family(
    root: int,
    response: int,
    *,
    floor: int,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
    one_counts: tuple[int, ...],
    pair_counts: list[list[int]],
    mask_mass: dict[int, int],
) -> tuple[list[Interval], list[dict[str, int]]]:
    branch = root_branch(
        root,
        response,
        full_mask=full_mask,
        down_masks=down_masks,
        up_masks=up_masks,
        one_counts=one_counts,
    )
    families = miss_family(branch.state, floor=floor, mask_mass=mask_mass)
    query_records: list[dict[str, int]] = []
    remaining = branch.free_mask
    while remaining:
        bit = remaining & -remaining
        second = bit.bit_length() - 1
        remaining ^= bit
        positive, negative = second_children(
            root,
            response,
            second,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
            pair_counts=pair_counts,
        )
        positive_family = miss_family(positive, floor=floor, mask_mass=mask_mass)
        negative_family = miss_family(negative, floor=floor, mask_mass=mask_mass)
        query_family = intersect_intervals(positive_family, negative_family)
        families.extend(query_family)
        query_records.append(
            {
                "second": second,
                "positive_population": positive.population,
                "negative_population": negative.population,
                "positive_low": mask_mass[positive.a_mask],
                "positive_high": mask_mass[positive.b_mask],
                "negative_low": mask_mass[negative.a_mask],
                "negative_high": mask_mass[negative.b_mask],
                "interval_count": len(query_family),
                "phase_count": interval_size(query_family),
            }
        )
    return normalize_intervals(families), query_records


def scalar_branch_value(
    root: int,
    response: int,
    phase: int,
    *,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
    one_counts: tuple[int, ...],
    pair_counts: list[list[int]],
    mask_mass: dict[int, int],
) -> tuple[int, int | None]:
    branch = root_branch(
        root,
        response,
        full_mask=full_mask,
        down_masks=down_masks,
        up_masks=up_masks,
        one_counts=one_counts,
    )
    if phase < mask_mass[branch.state.a_mask] or phase > mask_mass[branch.state.b_mask]:
        return branch.state.population, None
    best_value = 0
    best_second: int | None = None
    remaining = branch.free_mask
    while remaining:
        bit = remaining & -remaining
        second = bit.bit_length() - 1
        remaining ^= bit
        positive, negative = second_children(
            root,
            response,
            second,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
            pair_counts=pair_counts,
        )
        positive_value = (
            positive.population if phase < mask_mass[positive.a_mask] or phase > mask_mass[positive.b_mask] else 0
        )
        negative_value = (
            negative.population if phase < mask_mass[negative.a_mask] or phase > mask_mass[negative.b_mask] else 0
        )
        value = min(positive_value, negative_value)
        if value > best_value:
            best_value = value
            best_second = second
    return best_value, best_second


def scalar_root_values(
    phase: int,
    *,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
    one_counts: tuple[int, ...],
    pair_counts: list[list[int]],
    mask_mass: dict[int, int],
) -> tuple[int, int, int | None, int | None, int | None]:
    depth_one = 0
    depth_two = 0
    best_root: int | None = None
    best_positive_second: int | None = None
    best_negative_second: int | None = None
    for root in range(len(down_masks)):
        positive = root_branch(
            root,
            1,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
        ).state
        negative = root_branch(
            root,
            0,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
        ).state
        positive_d1 = (
            positive.population if phase < mask_mass[positive.a_mask] or phase > mask_mass[positive.b_mask] else 0
        )
        negative_d1 = (
            negative.population if phase < mask_mass[negative.a_mask] or phase > mask_mass[negative.b_mask] else 0
        )
        depth_one = max(depth_one, min(positive_d1, negative_d1))
        positive_value, positive_second = scalar_branch_value(
            root,
            1,
            phase,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
            pair_counts=pair_counts,
            mask_mass=mask_mass,
        )
        negative_value, negative_second = scalar_branch_value(
            root,
            0,
            phase,
            full_mask=full_mask,
            down_masks=down_masks,
            up_masks=up_masks,
            one_counts=one_counts,
            pair_counts=pair_counts,
            mask_mass=mask_mass,
        )
        value = min(positive_value, negative_value)
        if value > depth_two:
            depth_two = value
            best_root = root
            best_positive_second = positive_second
            best_negative_second = negative_second
    return depth_one, depth_two, best_root, best_positive_second, best_negative_second


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    return (
        f"""# TFT-HL1 Depth-Two Family Audit 01 — Operational Manifest

Status: complete

Disposition: `{state["disposition"]}`

Command: `{command}`

Depth-two $q=1$ phases: {state["depth_two_q1_phases"]}.

Depth-two $q=2$ phases: {state["depth_two_q2_phases"]}.

Zero depth-two value: {state["zero_depth_two_value"]}.

## Artifacts

"""
        + "\n".join(f"- `{path}`" for path in paths.streams())
        + "\n"
    )


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    output_prefix: Path,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_gib: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_stop: DeferredStop,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if checkpoint_interval < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0 or output_gib <= 0:
        raise ValueError("resource controls must be positive")
    paths = output_paths(output_prefix)
    paths.states.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    for path, expected in EXPECTED_HASHES.items():
        if sha256_file(path) != expected:
            raise ArithmeticError(f"pinned input hash mismatch: {path}")

    start = time.monotonic()
    last_heartbeat = start
    output_limit = int(output_gib * 1024**3)
    counters = {"states": 0, "queries": 0, "policies": 0, "families": 0, "gaps": 0}
    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        writers = {
            "states": csv.DictWriter(handles[paths.states], fieldnames=STATE_FIELDS),
            "queries": csv.DictWriter(handles[paths.queries], fieldnames=QUERY_FIELDS),
            "policies": csv.DictWriter(handles[paths.policies], fieldnames=POLICY_FIELDS),
            "families": csv.DictWriter(handles[paths.families], fieldnames=FAMILY_FIELDS),
            "gaps": csv.DictWriter(handles[paths.gaps], fieldnames=GAP_FIELDS),
            "targets": csv.DictWriter(handles[paths.targets], fieldnames=TARGET_FIELDS),
            "summaries": csv.DictWriter(handles[paths.summaries], fieldnames=SUMMARY_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "session_name": session_name,
                "log_path": str(log_path),
                "command": command,
            },
            durable=True,
        )

        def progress(stage: str, accepted: int, expected: int | None, *, force: bool = False) -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred_stop.signal_name:
                raise ProbeStopped(f"received {deferred_stop.signal_name}")
            if now - start > wall_seconds:
                raise ProbeStopped("wall ceiling reached")
            if force or now - last_heartbeat >= heartbeat_seconds or accepted % checkpoint_interval == 0:
                _flush(tuple(handles.values()))
                output_bytes = sum(path.stat().st_size for path in paths.streams())
                if output_bytes > output_limit:
                    raise ProbeStopped("output ceiling reached")
                _write_atomic(
                    paths.checkpoint,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "status": "running",
                        "stage": stage,
                        "accepted": accepted,
                        "expected": expected,
                        "elapsed_seconds": round(now - start, 6),
                        **counters,
                    },
                )
                suffix = "?" if expected is None else str(expected)
                print(
                    f"[heartbeat] stage={stage} accepted={accepted}/{suffix} "
                    f"elapsed={now - start:.1f}s output_mib={output_bytes / 1024**2:.1f}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        cells, cell_masses, down_masks, up_masks, _ = cell_geometry(u=U, z=Z)
        if len(cells) != 48 or sum(cell_masses) != W:
            raise ArithmeticError("row cell geometry failed")
        alpha = inverse_knight_unit(U, Z, D)
        kappa = 24 * (alpha - 1) * pow(2, -N, D) % D
        masks, masses = _load_profiles(cells=cells, cell_masses=cell_masses, kappa=kappa)
        sorted_masses = sorted(masses)
        mass_set = set(masses)
        one_counts = inclusion_counts(masks, len(cells))
        pair_counts = _pair_counts(masks, len(cells))
        full_mask = (1 << len(cells)) - 1
        mask_mass: dict[int, int] = {0: 0, full_mask: W}
        for mask in (*down_masks, *up_masks):
            mask_mass.setdefault(mask, mass_of_mask(mask, cell_masses))
            mask_mass.setdefault(full_mask ^ mask, W - mask_mass[mask])
        for i in range(len(cells)):
            for j in range(len(cells)):
                for mask in (
                    down_masks[i] | down_masks[j],
                    full_mask ^ up_masks[j],
                    full_mask ^ up_masks[i],
                    full_mask ^ (up_masks[i] | up_masks[j]),
                ):
                    mask_mass.setdefault(mask, mass_of_mask(mask, cell_masses))
        progress("inputs", PROFILE_COUNT, PROFILE_COUNT, force=True)

        families: dict[tuple[int, int], list[Interval]] = {}
        zero_phase = (-pow(kappa, -1, D)) % D
        with HL0_TARGETS.open(newline="", encoding="utf-8") as handle:
            target_inputs = [row for row in csv.DictReader(handle) if int(row["n"]) == N]
        if len(target_inputs) != 4:
            raise ArithmeticError("expected four primary target records")
        gap_alias_phase = int(next(row for row in target_inputs if row["target_label"] == "gap_alias")["target_phase"])

        root_state = State(0, full_mask, PROFILE_COUNT)
        for floor in (1, 2):
            families[(floor, 0)] = miss_family(root_state, floor=floor, mask_mass=mask_mass)
            depth_one_pieces: list[Interval] = list(families[(floor, 0)])
            depth_two_pieces: list[Interval] = list(families[(floor, 0)])
            for root in range(len(cells)):
                branch_families: dict[int, list[Interval]] = {}
                for response in (1, 0):
                    branch = root_branch(
                        root,
                        response,
                        full_mask=full_mask,
                        down_masks=down_masks,
                        up_masks=up_masks,
                        one_counts=one_counts,
                    )
                    branch_family, query_records = state_depth_one_family(
                        root,
                        response,
                        floor=floor,
                        full_mask=full_mask,
                        down_masks=down_masks,
                        up_masks=up_masks,
                        one_counts=one_counts,
                        pair_counts=pair_counts,
                        mask_mass=mask_mass,
                    )
                    branch_families[response] = branch_family
                    writers["states"].writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "retained_floor": floor,
                            "root_cell_label": cells[root],
                            "root_response": response,
                            "state_population": branch.state.population,
                            "state_minimum_mass": mask_mass[branch.state.a_mask],
                            "state_maximum_mass": mask_mass[branch.state.b_mask],
                            "free_cells": branch.free_mask.bit_count(),
                            "captured_interval_count": len(branch_family),
                            "captured_phase_count": interval_size(branch_family),
                            "contains_zero_phase": int(interval_contains(branch_family, zero_phase)),
                            "nearest_zero_distance": interval_distance(branch_family, zero_phase),
                        }
                    )
                    counters["states"] += 1
                    for query in query_records:
                        second = query["second"]
                        query_record = {
                            "schema_version": SCHEMA_VERSION,
                            "retained_floor": floor,
                            "root_cell_label": cells[root],
                            "root_response": response,
                            "second_cell_label": cells[second],
                            "positive_leaf_population": query["positive_population"],
                            "negative_leaf_population": query["negative_population"],
                            "positive_leaf_minimum_mass": query["positive_low"],
                            "positive_leaf_maximum_mass": query["positive_high"],
                            "negative_leaf_minimum_mass": query["negative_low"],
                            "negative_leaf_maximum_mass": query["negative_high"],
                            "captured_interval_count": query["interval_count"],
                            "captured_phase_count": query["phase_count"],
                            "contains_zero_phase": 0,
                        }
                        if query["phase_count"]:
                            positive, negative = second_children(
                                root,
                                response,
                                second,
                                full_mask=full_mask,
                                down_masks=down_masks,
                                up_masks=up_masks,
                                one_counts=one_counts,
                                pair_counts=pair_counts,
                            )
                            query_family = intersect_intervals(
                                miss_family(positive, floor=floor, mask_mass=mask_mass),
                                miss_family(negative, floor=floor, mask_mass=mask_mass),
                            )
                            query_record["contains_zero_phase"] = int(interval_contains(query_family, zero_phase))
                        writers["queries"].writerow(query_record)
                        counters["queries"] += 1
                        progress("queries", counters["queries"], None)
                positive_base = miss_family(
                    root_branch(
                        root,
                        1,
                        full_mask=full_mask,
                        down_masks=down_masks,
                        up_masks=up_masks,
                        one_counts=one_counts,
                    ).state,
                    floor=floor,
                    mask_mass=mask_mass,
                )
                negative_base = miss_family(
                    root_branch(
                        root,
                        0,
                        full_mask=full_mask,
                        down_masks=down_masks,
                        up_masks=up_masks,
                        one_counts=one_counts,
                    ).state,
                    floor=floor,
                    mask_mass=mask_mass,
                )
                depth_one_pieces.extend(intersect_intervals(positive_base, negative_base))
                root_family = intersect_intervals(branch_families[1], branch_families[0])
                depth_two_pieces.extend(root_family)
                writers["policies"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "retained_floor": floor,
                        "root_cell_label": cells[root],
                        "positive_branch_phase_count": interval_size(branch_families[1]),
                        "negative_branch_phase_count": interval_size(branch_families[0]),
                        "intersection_interval_count": len(root_family),
                        "intersection_phase_count": interval_size(root_family),
                        "contains_zero_phase": int(interval_contains(root_family, zero_phase)),
                        "nearest_zero_distance": interval_distance(root_family, zero_phase),
                    }
                )
                counters["policies"] += 1
            families[(floor, 1)] = normalize_intervals(depth_one_pieces)
            families[(floor, 2)] = normalize_intervals(depth_two_pieces)

        for floor in (1, 2):
            for depth in (0, 1, 2):
                family = families[(floor, depth)]
                if depth and interval_size(family) < interval_size(families[(floor, depth - 1)]):
                    raise ArithmeticError("bounded-depth family is not monotone")
                for interval_index, (first, last) in enumerate(family, start=1):
                    index = bisect.bisect_left(sorted_masses, first)
                    if index < len(sorted_masses) and sorted_masses[index] <= last:
                        raise ArithmeticError("certified family contains an occupied mass")
                    writers["families"].writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "retained_floor": floor,
                            "depth": depth,
                            "interval_index": interval_index,
                            "first_phase": first,
                            "last_phase": last,
                            "phase_count": last - first + 1,
                            "contains_zero_phase": int(first <= zero_phase <= last),
                            "contains_gap_alias_phase": int(first <= gap_alias_phase <= last),
                        }
                    )
                    counters["families"] += 1
                captured = interval_size(family)
                writers["summaries"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "retained_floor": floor,
                        "depth": depth,
                        "intervals": len(family),
                        "captured_phases": captured,
                        "captured_residual_holes": captured,
                        "residual_hole_coverage_fraction": format(captured / 1_627_118, ".17g"),
                        "contains_zero_phase": int(interval_contains(family, zero_phase)),
                        "contains_gap_alias_phase": int(interval_contains(family, gap_alias_phase)),
                    }
                )
        for depth in (0, 1, 2):
            q1 = families[(1, depth)]
            q2 = families[(2, depth)]
            if normalize_intervals(q1 + q2) != q1:
                raise ArithmeticError("retained-floor family containment failed")

        q1_depth_two = families[(1, 2)]
        q2_depth_two = families[(2, 2)]
        gap_rows = 0
        gap_holes = 0
        with HL0_GAPS.open(newline="", encoding="utf-8") as handle:
            for record in csv.DictReader(handle):
                if (int(record["n"]), int(record["u"]), int(record["z"])) != (N, U, Z):
                    continue
                gap_rows += 1
                first = int(record["first_missing_phase"])
                last = int(record["last_missing_phase"])
                size = last - first + 1
                gap_holes += size
                q1_covered = interval_coverage(first, last, [(a, b, (), 0) for a, b in q1_depth_two])
                q2_covered = interval_coverage(first, last, [(a, b, (), 0) for a, b in q2_depth_two])
                writers["gaps"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "gap_index": gap_rows,
                        "first_missing_phase": first,
                        "last_missing_phase": last,
                        "gap_size": size,
                        "depth_two_q1_covered_phases": q1_covered,
                        "depth_two_q2_covered_phases": q2_covered,
                        "q1_fully_covered": int(q1_covered == size),
                        "q2_fully_covered": int(q2_covered == size),
                        "contains_zero_phase": int(first <= zero_phase <= last),
                    }
                )
                counters["gaps"] += 1
                progress("gaps", gap_rows, 22_498)
        if gap_rows != 22_498 or gap_holes != 1_627_118:
            raise ArithmeticError("HL-0 residual-gap calibration failed")

        target_outputs: list[dict[str, object]] = []
        for target in target_inputs:
            phase = int(target["target_phase"])
            depth_one_value, depth_two_value, root, positive_second, negative_second = scalar_root_values(
                phase,
                full_mask=full_mask,
                down_masks=down_masks,
                up_masks=up_masks,
                one_counts=one_counts,
                pair_counts=pair_counts,
                mask_mass=mask_mass,
            )
            depth_zero_value = PROFILE_COUNT if phase > W else 0
            q1_member = interval_contains(q1_depth_two, phase)
            q2_member = interval_contains(q2_depth_two, phase)
            if q1_member != (depth_two_value >= 1) or q2_member != (depth_two_value >= 2):
                raise ArithmeticError("family and scalar recurrence disagree")
            occupied = int(phase in mass_set)
            if occupied and any((depth_zero_value, depth_one_value, depth_two_value)):
                raise ArithmeticError("occupied control received a rejecting tree")
            output_record: dict[str, object] = {
                "schema_version": SCHEMA_VERSION,
                "target_label": target["target_label"],
                "target_role": target["target_role"],
                "target": target["target"],
                "target_phase": phase,
                "occupied": occupied,
                "depth_zero_value": depth_zero_value,
                "depth_one_value": depth_one_value,
                "depth_two_value": depth_two_value,
                "depth_two_root_cell_label": "" if root is None else cells[root],
                "positive_branch_second_cell_label": "" if positive_second is None else cells[positive_second],
                "negative_branch_second_cell_label": "" if negative_second is None else cells[negative_second],
                "in_depth_two_q1_family": int(q1_member),
                "in_depth_two_q2_family": int(q2_member),
                "nearest_depth_two_q2_distance": interval_distance(q2_depth_two, phase),
            }
            writers["targets"].writerow(output_record)
            target_outputs.append(output_record)

        zero_output = next(record for record in target_outputs if record["target_label"] == "zero")
        alias_output = next(record for record in target_outputs if record["target_label"] == "gap_alias")
        if int(zero_output["in_depth_two_q2_family"]):
            disposition = "HL-1D2Z"
        elif int(zero_output["in_depth_two_q1_family"]):
            disposition = "HL-1D2R"
        elif int(alias_output["in_depth_two_q2_family"]):
            disposition = "HL-1D2G"
        elif interval_size(q2_depth_two):
            disposition = "HL-1D2F"
        else:
            disposition = "HL-1D2N"

        _flush(tuple(handles.values()))
        with paths.targets.open(newline="", encoding="utf-8") as handle:
            if sum(1 for _ in csv.DictReader(handle)) != 4:
                raise ArithmeticError("target output replay failed")
        with paths.policies.open(newline="", encoding="utf-8") as handle:
            if sum(1 for _ in csv.DictReader(handle)) != 96:
                raise ArithmeticError("policy output replay failed")

        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "disposition": disposition,
            **counters,
            "depth_two_q1_phases": interval_size(q1_depth_two),
            "depth_two_q2_phases": interval_size(q2_depth_two),
            "zero_depth_two_value": zero_output["depth_two_value"],
            "gap_alias_depth_two_value": alias_output["depth_two_value"],
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(handles[paths.events], {"event": "complete", **state}, durable=True)
        _flush(tuple(handles.values()))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} q1={state['depth_two_q1_phases']} "
            f"q2={state['depth_two_q2_phases']} zero_v2={state['zero_depth_two_value']} "
            f"elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": "HL-1D2A",
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    paths.failures.parent.mkdir(parents=True, exist_ok=True)
    with paths.failures.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {"status": "incomplete", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-HL1 Depth-Two Family Audit 01 — Operational Manifest\n\n"
            "Status: incomplete\n\nDisposition: `HL-1D2A`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=900.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_hl1d2_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            output_prefix=args.output_prefix,
            checkpoint_interval=args.checkpoint_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            output_gib=args.output_gib,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except BaseException as error:
        _record_failure(args.output_prefix, error, command)
        print(f"[failed] disposition=HL-1D2A error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
