#!/usr/bin/env python3
"""Compute the exact TFT-R9 target families through cell-query depth three."""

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
from typing import Callable, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit
from tools.probe_tft_hl_depth2 import (
    PROFILES,
    D,
    N,
    U,
    W,
    Z,
    _load_profiles,
    intersect_intervals,
    interval_contains,
    interval_distance,
    interval_size,
    normalize_intervals,
)
from tools.probe_tft_hole_landing import cell_geometry, mass_of_mask, sha256_file

SCHEMA_VERSION = "tft-hl1d3-v1"
DEPTH2_FAMILIES = Path("working_data/target-fiber-testing/TFT-hl1d2-01-families.csv")
DEPTH2_TARGETS = Path("working_data/target-fiber-testing/TFT-hl1d2-01-targets.csv")
EXPECTED_HASHES = {
    PROFILES: "c7d5df54f9b68f40f60876be8f5557b6ba830b0663468e687d667d7a0ec54ea4",
    DEPTH2_FAMILIES: "fd58bb1c0d0bcc79c55b113c13e7f3781c5025a5b174dcd2731182e3e045c45c",
    DEPTH2_TARGETS: "ae89f7e627ee2c966844c867fa415666c3b0db5cdad704dec1392310e61dd831",
}

Interval = tuple[int, int]
Family = tuple[Interval, ...]

STATE_FIELDS = (
    "schema_version",
    "depth_remaining",
    "a_mask",
    "b_mask",
    "free_cells",
    "minimum_mass",
    "maximum_mass",
    "q1_interval_count",
    "q1_phase_count",
    "q2_interval_count",
    "q2_phase_count",
    "q1_firing_queries",
    "q2_firing_queries",
)
ROOT_POLICY_FIELDS = (
    "schema_version",
    "retained_floor",
    "root_cell_label",
    "positive_branch_phase_count",
    "negative_branch_phase_count",
    "intersection_interval_count",
    "intersection_phase_count",
    "minimum_captured_phase",
    "maximum_captured_deficit",
    "contains_zero_phase",
    "contains_gap_alias_phase",
)
FAMILY_FIELDS = (
    "schema_version",
    "retained_floor",
    "depth",
    "interval_index",
    "first_phase",
    "last_phase",
    "phase_count",
    "first_deficit",
    "last_deficit",
    "contains_zero_phase",
    "contains_gap_alias_phase",
)
SUMMARY_FIELDS = (
    "schema_version",
    "retained_floor",
    "depth",
    "interval_count",
    "phase_count",
    "new_phase_count",
    "minimum_phase",
    "maximum_deficit",
    "contains_zero_phase",
    "contains_gap_alias_phase",
)
TARGET_FIELDS = (
    "schema_version",
    "target_label",
    "target_role",
    "target",
    "target_phase",
    "target_deficit",
    "occupied",
    "depth",
    "in_q1_family",
    "in_q2_family",
    "nearest_q1_distance",
    "nearest_q2_distance",
)


@dataclass(frozen=True, slots=True)
class FamilyPair:
    q1: Family
    q2: Family


@dataclass(frozen=True, slots=True)
class StateRecord:
    a_mask: int
    b_mask: int
    depth: int
    family: FamilyPair
    q1_firing_queries: int
    q2_firing_queries: int


class FamilyRecurrence:
    """Exact q=1,2 family recurrence using TFT-R1.4 for properness."""

    def __init__(
        self,
        *,
        weights: tuple[int, ...],
        down_masks: tuple[int, ...],
        up_masks: tuple[int, ...],
        on_state: Callable[[StateRecord], None] | None = None,
    ) -> None:
        if not weights or len(weights) != len(down_masks) or len(weights) != len(up_masks):
            raise ValueError("weights and closure masks must have equal positive length")
        self.weights = weights
        self.down_masks = down_masks
        self.up_masks = up_masks
        self.full_mask = (1 << len(weights)) - 1
        self.total_mass = sum(weights)
        self.on_state = on_state
        self.memo: dict[tuple[int, int, int], FamilyPair] = {}
        self.mass_cache = {0: 0, self.full_mask: self.total_mass}

    def mass(self, mask: int) -> int:
        if mask not in self.mass_cache:
            self.mass_cache[mask] = mass_of_mask(mask, self.weights)
        return self.mass_cache[mask]

    def children(self, a_mask: int, b_mask: int, cell: int) -> tuple[tuple[int, int], tuple[int, int]]:
        bit = 1 << cell
        if not b_mask & bit or a_mask & bit:
            raise ValueError("query cell is not free")
        positive = a_mask | self.down_masks[cell], b_mask
        negative = a_mask, b_mask & ~self.up_masks[cell]
        if positive[0] & ~positive[1] or negative[0] & ~negative[1]:
            raise ArithmeticError("closure produced an inconsistent child")
        return positive, negative

    def miss_family(self, a_mask: int, b_mask: int, *, floor: int) -> Family:
        if floor not in {1, 2}:
            raise ValueError("only retained floors one and two are supported")
        if floor == 2 and a_mask == b_mask:
            return ()
        low = self.mass(a_mask)
        high = self.mass(b_mask)
        return tuple(normalize_intervals([(0, low - 1), (high + 1, self.total_mass)], upper=self.total_mass))

    def family(self, a_mask: int, b_mask: int, depth: int) -> FamilyPair:
        if depth < 0 or a_mask & ~b_mask:
            raise ValueError("invalid recurrence state")
        key = a_mask, b_mask, depth
        if key in self.memo:
            return self.memo[key]
        q1_pieces = list(self.miss_family(a_mask, b_mask, floor=1))
        q2_pieces = list(self.miss_family(a_mask, b_mask, floor=2))
        q1_firing = 0
        q2_firing = 0
        if depth:
            remaining = b_mask & ~a_mask
            while remaining:
                bit = remaining & -remaining
                cell = bit.bit_length() - 1
                remaining ^= bit
                positive, negative = self.children(a_mask, b_mask, cell)
                positive_family = self.family(*positive, depth - 1)
                negative_family = self.family(*negative, depth - 1)
                q1_intersection = intersect_intervals(list(positive_family.q1), list(negative_family.q1))
                q2_intersection = intersect_intervals(list(positive_family.q2), list(negative_family.q2))
                if q1_intersection:
                    q1_firing += 1
                    q1_pieces.extend(q1_intersection)
                if q2_intersection:
                    q2_firing += 1
                    q2_pieces.extend(q2_intersection)
        result = FamilyPair(
            tuple(normalize_intervals(q1_pieces, upper=self.total_mass)),
            tuple(normalize_intervals(q2_pieces, upper=self.total_mass)),
        )
        self.memo[key] = result
        if self.on_state is not None:
            self.on_state(StateRecord(a_mask, b_mask, depth, result, q1_firing, q2_firing))
        return result

    def policy(self, phase: int, a_mask: int, b_mask: int, depth: int, *, floor: int) -> dict[str, object] | None:
        miss = self.miss_family(a_mask, b_mask, floor=floor)
        if interval_contains(list(miss), phase):
            return {
                "kind": "leaf",
                "a_mask": a_mask,
                "b_mask": b_mask,
                "minimum_mass": self.mass(a_mask),
                "maximum_mass": self.mass(b_mask),
            }
        if depth == 0:
            return None
        remaining = b_mask & ~a_mask
        while remaining:
            bit = remaining & -remaining
            cell = bit.bit_length() - 1
            remaining ^= bit
            positive, negative = self.children(a_mask, b_mask, cell)
            positive_family = self.family(*positive, depth - 1)
            negative_family = self.family(*negative, depth - 1)
            positive_floor = positive_family.q1 if floor == 1 else positive_family.q2
            negative_floor = negative_family.q1 if floor == 1 else negative_family.q2
            if interval_contains(list(positive_floor), phase) and interval_contains(list(negative_floor), phase):
                positive_policy = self.policy(phase, *positive, depth - 1, floor=floor)
                negative_policy = self.policy(phase, *negative, depth - 1, floor=floor)
                if positive_policy is None or negative_policy is None:
                    raise ArithmeticError("family membership lacks a policy witness")
                return {
                    "kind": "query",
                    "cell_index": cell,
                    "positive": positive_policy,
                    "negative": negative_policy,
                }
        return None


@dataclass(frozen=True, slots=True)
class OutputPaths:
    states: Path
    root_policies: Path
    families: Path
    summaries: Path
    targets: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.states,
            self.root_policies,
            self.families,
            self.summaries,
            self.targets,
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
    """The probe reached a resource ceiling or received a stop signal."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        states=prefix.with_name(prefix.name + "-states.csv"),
        root_policies=prefix.with_name(prefix.name + "-root-policies.csv"),
        families=prefix.with_name(prefix.name + "-families.csv"),
        summaries=prefix.with_name(prefix.name + "-family-summary.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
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


def _read_depth2_families() -> dict[tuple[int, int], Family]:
    pieces: dict[tuple[int, int], list[Interval]] = {(q, h): [] for q in (1, 2) for h in range(3)}
    with DEPTH2_FAMILIES.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = int(row["retained_floor"]), int(row["depth"])
            pieces[key].append((int(row["first_phase"]), int(row["last_phase"])))
    return {key: tuple(normalize_intervals(intervals)) for key, intervals in pieces.items()}


def _population(a_mask: int, b_mask: int, profile_masks: list[int]) -> int:
    return sum(1 for mask in profile_masks if mask & a_mask == a_mask and mask & ~b_mask == 0)


def _annotate_leaf_populations(policy: dict[str, object], profile_masks: list[int]) -> None:
    if policy["kind"] == "leaf":
        policy["population"] = _population(int(policy["a_mask"]), int(policy["b_mask"]), profile_masks)
        return
    _annotate_leaf_populations(policy["positive"], profile_masks)  # type: ignore[arg-type]
    _annotate_leaf_populations(policy["negative"], profile_masks)  # type: ignore[arg-type]


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    return (
        "# TFT-HL1 Depth-Three Deficit Frontier 01 — Operational Manifest\n\n"
        "Status: complete\n\n"
        f"Disposition: `{state['disposition']}`\n\n"
        f"Command: `{command}`\n\n"
        "Exact domain: complete prime row $(n,u,z,D)=(22,13,9,2{,}599{,}981)$; "
        "$48$ cells, $22{,}610$ legal ideals, depths $0$ through $3$, and retained floors $q=1,2$.\n\n"
        f"Memoized states: {state['states']}.\n\n"
        f"Depth-three $q=1$ phases: {state['depth_three_q1_phases']}.\n\n"
        f"Depth-three $q=2$ phases: {state['depth_three_q2_phases']}.\n\n"
        f"Maximum proper captured deficit: {state['maximum_q2_deficit']}.\n\n"
        "## Artifacts\n\n" + "\n".join(f"- `{path}`" for path in paths.streams()) + "\n"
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
    counters = {"states": 0, "root_policies": 0, "families": 0, "targets": 0, "witnesses": 0}
    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        writers = {
            "states": csv.DictWriter(handles[paths.states], fieldnames=STATE_FIELDS),
            "root_policies": csv.DictWriter(handles[paths.root_policies], fieldnames=ROOT_POLICY_FIELDS),
            "families": csv.DictWriter(handles[paths.families], fieldnames=FAMILY_FIELDS),
            "summaries": csv.DictWriter(handles[paths.summaries], fieldnames=SUMMARY_FIELDS),
            "targets": csv.DictWriter(handles[paths.targets], fieldnames=TARGET_FIELDS),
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

        def progress(stage: str, *, force: bool = False) -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred_stop.signal_name:
                raise ProbeStopped(f"received {deferred_stop.signal_name}")
            if now - start > wall_seconds:
                raise ProbeStopped("wall ceiling reached")
            if force or now - last_heartbeat >= heartbeat_seconds or counters["states"] % checkpoint_interval == 0:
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
                        "elapsed_seconds": round(now - start, 6),
                        **counters,
                    },
                )
                print(
                    f"[heartbeat] stage={stage} states={counters['states']} "
                    f"elapsed={now - start:.1f}s output_mib={output_bytes / 1024**2:.1f}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        cells, weights, down_masks, up_masks, _ = cell_geometry(u=U, z=Z)
        if len(cells) != 48 or sum(weights) != W:
            raise ArithmeticError("row cell geometry failed")
        alpha = inverse_knight_unit(U, Z, D)
        kappa = 24 * (alpha - 1) * pow(2, -N, D) % D
        profile_masks, profile_masses = _load_profiles(cells=cells, cell_masses=weights, kappa=kappa)
        sorted_masses = sorted(profile_masses)
        mass_set = set(profile_masses)
        progress("inputs", force=True)

        def record_state(record: StateRecord) -> None:
            counters["states"] += 1
            writers["states"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "depth_remaining": record.depth,
                    "a_mask": record.a_mask,
                    "b_mask": record.b_mask,
                    "free_cells": (record.b_mask & ~record.a_mask).bit_count(),
                    "minimum_mass": engine.mass(record.a_mask),
                    "maximum_mass": engine.mass(record.b_mask),
                    "q1_interval_count": len(record.family.q1),
                    "q1_phase_count": interval_size(list(record.family.q1)),
                    "q2_interval_count": len(record.family.q2),
                    "q2_phase_count": interval_size(list(record.family.q2)),
                    "q1_firing_queries": record.q1_firing_queries,
                    "q2_firing_queries": record.q2_firing_queries,
                }
            )
            progress("recurrence")

        engine = FamilyRecurrence(weights=weights, down_masks=down_masks, up_masks=up_masks, on_state=record_state)
        root_families = {depth: engine.family(0, engine.full_mask, depth) for depth in range(4)}
        pinned = _read_depth2_families()
        for depth in range(3):
            if root_families[depth].q1 != pinned[(1, depth)] or root_families[depth].q2 != pinned[(2, depth)]:
                raise ArithmeticError("depth-two family replay failed")

        with DEPTH2_TARGETS.open(newline="", encoding="utf-8") as handle:
            targets = list(csv.DictReader(handle))
        if len(targets) != 4:
            raise ArithmeticError("expected four pinned targets")
        zero_phase = int(next(row for row in targets if row["target_label"] == "zero")["target_phase"])
        alias_phase = int(next(row for row in targets if row["target_label"] == "gap_alias")["target_phase"])

        for floor in (1, 2):
            previous: Family = ()
            for depth in range(4):
                family = root_families[depth].q1 if floor == 1 else root_families[depth].q2
                if normalize_intervals(list(previous) + list(family)) != list(family):
                    raise ArithmeticError("depth monotonicity failed")
                new_phases = interval_size(list(family)) - interval_size(list(previous))
                for interval_index, (first, last) in enumerate(family, start=1):
                    position = bisect.bisect_left(sorted_masses, first)
                    if position < len(sorted_masses) and sorted_masses[position] <= last:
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
                            "first_deficit": W - last,
                            "last_deficit": W - first,
                            "contains_zero_phase": int(first <= zero_phase <= last),
                            "contains_gap_alias_phase": int(first <= alias_phase <= last),
                        }
                    )
                    counters["families"] += 1
                writers["summaries"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "retained_floor": floor,
                        "depth": depth,
                        "interval_count": len(family),
                        "phase_count": interval_size(list(family)),
                        "new_phase_count": new_phases,
                        "minimum_phase": "" if not family else family[0][0],
                        "maximum_deficit": "" if not family else W - family[0][0],
                        "contains_zero_phase": int(interval_contains(list(family), zero_phase)),
                        "contains_gap_alias_phase": int(interval_contains(list(family), alias_phase)),
                    }
                )
                previous = family
        for depth in range(4):
            if normalize_intervals(list(root_families[depth].q1) + list(root_families[depth].q2)) != list(
                root_families[depth].q1
            ):
                raise ArithmeticError("retained-floor containment failed")

        for floor in (1, 2):
            for root, cell_label in enumerate(cells):
                positive, negative = engine.children(0, engine.full_mask, root)
                positive_family = engine.family(*positive, 2)
                negative_family = engine.family(*negative, 2)
                p_floor = positive_family.q1 if floor == 1 else positive_family.q2
                n_floor = negative_family.q1 if floor == 1 else negative_family.q2
                intersection = tuple(intersect_intervals(list(p_floor), list(n_floor)))
                writers["root_policies"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "retained_floor": floor,
                        "root_cell_label": cell_label,
                        "positive_branch_phase_count": interval_size(list(p_floor)),
                        "negative_branch_phase_count": interval_size(list(n_floor)),
                        "intersection_interval_count": len(intersection),
                        "intersection_phase_count": interval_size(list(intersection)),
                        "minimum_captured_phase": "" if not intersection else intersection[0][0],
                        "maximum_captured_deficit": "" if not intersection else W - intersection[0][0],
                        "contains_zero_phase": int(interval_contains(list(intersection), zero_phase)),
                        "contains_gap_alias_phase": int(interval_contains(list(intersection), alias_phase)),
                    }
                )
                counters["root_policies"] += 1

        for target in targets:
            phase = int(target["target_phase"])
            occupied = int(phase in mass_set)
            for depth in range(4):
                q1 = root_families[depth].q1
                q2 = root_families[depth].q2
                in_q1 = interval_contains(list(q1), phase)
                in_q2 = interval_contains(list(q2), phase)
                if occupied and (in_q1 or in_q2):
                    raise ArithmeticError("occupied target entered a rejecting family")
                writers["targets"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": target["target_label"],
                        "target_role": target["target_role"],
                        "target": target["target"],
                        "target_phase": phase,
                        "target_deficit": W - phase,
                        "occupied": occupied,
                        "depth": depth,
                        "in_q1_family": int(in_q1),
                        "in_q2_family": int(in_q2),
                        "nearest_q1_distance": interval_distance(list(q1), phase),
                        "nearest_q2_distance": interval_distance(list(q2), phase),
                    }
                )
                counters["targets"] += 1
            for floor in (1, 2):
                family = root_families[3].q1 if floor == 1 else root_families[3].q2
                if not interval_contains(list(family), phase):
                    continue
                policy = engine.policy(phase, 0, engine.full_mask, 3, floor=floor)
                if policy is None:
                    raise ArithmeticError("selected target family lacks a policy")
                _annotate_leaf_populations(policy, profile_masks)
                _jsonl(
                    handles[paths.witnesses],
                    {
                        "schema_version": SCHEMA_VERSION,
                        "witness_role": "selected_target",
                        "target_label": target["target_label"],
                        "phase": phase,
                        "retained_floor": floor,
                        "policy": policy,
                    },
                )
                counters["witnesses"] += 1

        for interval_index, (first, last) in enumerate(root_families[3].q2, start=1):
            phase = (first + last) // 2
            policy = engine.policy(phase, 0, engine.full_mask, 3, floor=2)
            if policy is None:
                raise ArithmeticError("proper frontier interval lacks a policy")
            _annotate_leaf_populations(policy, profile_masks)
            _jsonl(
                handles[paths.witnesses],
                {
                    "schema_version": SCHEMA_VERSION,
                    "witness_role": "frontier_interval",
                    "interval_index": interval_index,
                    "interval": [first, last],
                    "phase": phase,
                    "retained_floor": 2,
                    "policy": policy,
                },
            )
            counters["witnesses"] += 1

        q1_depth_three = root_families[3].q1
        q2_depth_two = root_families[2].q2
        q2_depth_three = root_families[3].q2
        zero_q1 = interval_contains(list(q1_depth_three), zero_phase)
        zero_q2 = interval_contains(list(q2_depth_three), zero_phase)
        alias_q2 = interval_contains(list(q2_depth_three), alias_phase)
        maximum_q2_deficit = 0 if not q2_depth_three else W - q2_depth_three[0][0]
        if zero_q2:
            disposition = "HL-1QZ"
        elif zero_q1:
            disposition = "HL-1QR"
        elif alias_q2:
            disposition = "HL-1QG"
        elif maximum_q2_deficit >= W - zero_phase:
            disposition = "HL-1QM"
        elif q2_depth_three != q2_depth_two:
            disposition = "HL-1QT"
        else:
            disposition = "HL-1QN"

        _flush(tuple(handles.values()))
        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "disposition": disposition,
            **counters,
            "memo_entries": len(engine.memo),
            "depth_three_q1_phases": interval_size(list(q1_depth_three)),
            "depth_three_q2_phases": interval_size(list(q2_depth_three)),
            "new_q2_phases": interval_size(list(q2_depth_three)) - interval_size(list(q2_depth_two)),
            "maximum_q2_deficit": maximum_q2_deficit,
            "zero_deficit": W - zero_phase,
            "zero_q1": int(zero_q1),
            "zero_q2": int(zero_q2),
            "gap_alias_q2": int(alias_q2),
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(handles[paths.events], {"event": "complete", **state}, durable=True)
        _flush(tuple(handles.values()))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} q1={state['depth_three_q1_phases']} "
            f"q2={state['depth_three_q2_phases']} max_deficit={maximum_q2_deficit} "
            f"elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    disposition = "HL-1QX" if isinstance(error, ProbeStopped) else "HL-1QA"
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": disposition,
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
            "# TFT-HL1 Depth-Three Deficit Frontier 01 — Operational Manifest\n\n"
            f"Status: incomplete\n\nDisposition: `{disposition}`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=1800.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_hl1d3_01")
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
        print(f"[failed] error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
