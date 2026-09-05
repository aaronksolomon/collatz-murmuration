#!/usr/bin/env python3
"""Audit exact residual holes and TFT-R7 one-cell gap families."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import os
import shlex
import signal
import sys
import time
from collections.abc import Callable
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge, inverse_knight_unit
from tools.probe_ia142_nd0 import positive_cell_mass
from tools.probe_tft1_edge import frobenius_cells
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "tft-hl0-v1"
T0_ROWS = Path("working_data/target-fiber-testing/TFT-t0-01-rows.csv")
T0_PROFILES = Path("working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv")
RP0_ROWS = Path("working_data/target-fiber-testing/TFT-rp0-01-rows.csv")
T1E2_PROFILES = Path("working_data/target-fiber-testing/TFT-t1e-02-profiles.csv")
EXPECTED_HASHES = {
    T0_ROWS: "402a658fdfec6779f8ab5fab8978799ba22c657a525afdadfe4c1ff2d9c1dff5",
    T0_PROFILES: "db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60",
    RP0_ROWS: "78c4c77340604d7f2e4357055a85a6ddc6bc436ce13f0afafe7326ff567c15eb",
    T1E2_PROFILES: "bf85137da982267243c0655934853b7ad66ebb717a6029331cd9a6b2c26b89a2",
}
PRIMARY_ROW = (22, 13, 9)
LARGE_ROW = (27, 14, 13)

PROFILE_CHECK_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "source",
    "accepted_profiles",
    "expected_profiles",
    "running_minimum_mass",
    "running_maximum_mass",
    "final",
)
CELL_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "cell_index",
    "cell_label",
    "cell_mass",
    "downset_size",
    "upset_size",
    "incomparable_size",
    "downset_mass",
    "upset_mass",
    "incomparable_mass",
    "gap_first_phase",
    "gap_last_phase",
    "gap_size",
    "dominance_gap_size",
    "yes_leaf_ideals",
    "no_leaf_ideals",
    "minimum_leaf_ideals",
    "proper",
)
GAP_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "gap_index",
    "occupied_left_mass",
    "occupied_right_mass",
    "first_missing_phase",
    "last_missing_phase",
    "gap_size",
    "proper_cell_covered_phases",
    "fully_covered_by_proper_cells",
    "contains_zero_phase",
)
MERGED_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "union_index",
    "first_phase",
    "last_phase",
    "family_size",
    "witness_cell_labels_json",
    "maximum_leaf_floor",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "root_width",
    "cells",
    "profiles",
    "residual_gap_runs",
    "residual_holes",
    "nonempty_cell_gaps",
    "proper_cell_gaps",
    "proper_union_runs",
    "proper_union_phases",
    "proper_residual_coverage_fraction",
    "zero_phase",
    "zero_root_reject",
    "zero_in_proper_cell_gap",
)
TARGET_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "target_label",
    "target_role",
    "target",
    "target_phase",
    "occupied",
    "root_reject",
    "cell_gap_witnesses",
    "proper_cell_gap_witnesses",
    "maximum_leaf_floor",
    "nearest_proper_gap_distance",
    "witness_cell_labels_json",
)


@dataclass(frozen=True, slots=True)
class RowSpec:
    n: int
    u: int
    z: int
    denominator: int
    width: int
    kappa: int
    profiles: int
    source: str

    @property
    def key(self) -> tuple[int, int, int]:
        return self.n, self.u, self.z


@dataclass(frozen=True, slots=True)
class CellGap:
    label: int
    first: int
    last: int
    size: int
    leaf_floor: int

    @property
    def proper(self) -> bool:
        return self.size > 0 and self.leaf_floor >= 2


@dataclass(frozen=True, slots=True)
class OutputPaths:
    profile_checks: Path
    cells: Path
    residual_gaps: Path
    merged: Path
    rows: Path
    targets: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profile_checks,
            self.cells,
            self.residual_gaps,
            self.merged,
            self.rows,
            self.targets,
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
        profile_checks=prefix.with_name(prefix.name + "-profile-checks.csv"),
        cells=prefix.with_name(prefix.name + "-cells.csv"),
        residual_gaps=prefix.with_name(prefix.name + "-residual-gaps.csv"),
        merged=prefix.with_name(prefix.name + "-merged.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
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


def _output_bytes(paths: tuple[Path, ...]) -> int:
    return sum(path.stat().st_size for path in paths if path.exists())


def _semigroup_values(u: int, z: int, maximum: int) -> frozenset[int]:
    values: set[int] = set()
    for a_value in range(maximum // u + 1):
        base = a_value * u
        for b_value in range((maximum - base) // z + 1):
            values.add(base + b_value * z)
    return frozenset(values)


def cell_geometry(
    *, u: int, z: int
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Return labels, masses, down masks, up masks, and incomparable masks."""
    cells = frobenius_cells(u, z)
    semigroup = _semigroup_values(u, z, max(cells, default=0))
    masses = tuple(positive_cell_mass(label, u=u, z=z) for label in cells)
    down_masks: list[int] = []
    up_masks: list[int] = []
    incomparable_masks: list[int] = []
    full_mask = (1 << len(cells)) - 1
    for index, label in enumerate(cells):
        down_mask = sum(1 << j for j, other in enumerate(cells) if label - other in semigroup)
        up_mask = sum(1 << j for j, other in enumerate(cells) if other - label in semigroup)
        if down_mask & up_mask != 1 << index:
            raise ArithmeticError("principal sets do not intersect only at their cell")
        down_masks.append(down_mask)
        up_masks.append(up_mask)
        incomparable_masks.append(full_mask ^ (down_mask | up_mask))
    return cells, masses, tuple(down_masks), tuple(up_masks), tuple(incomparable_masks)


def mass_of_mask(mask: int, masses: tuple[int, ...]) -> int:
    total = 0
    remaining = mask
    while remaining:
        bit = remaining & -remaining
        total += masses[bit.bit_length() - 1]
        remaining ^= bit
    return total


def inclusion_counts(masks: list[int], cell_count: int) -> tuple[int, ...]:
    counts = [0] * cell_count
    for mask in masks:
        remaining = mask
        while remaining:
            bit = remaining & -remaining
            counts[bit.bit_length() - 1] += 1
            remaining ^= bit
    return tuple(counts)


def residual_intervals(sorted_masses: list[int], width: int) -> list[tuple[int, int, int, int]]:
    """Return (occupied left, occupied right, first miss, last miss)."""
    if not sorted_masses or sorted_masses[0] != 0 or sorted_masses[-1] != width:
        raise ArithmeticError("mass image does not have the expected endpoints")
    intervals: list[tuple[int, int, int, int]] = []
    for left, right in zip(sorted_masses, sorted_masses[1:]):
        if right > left + 1:
            intervals.append((left, right, left + 1, right - 1))
    return intervals


def merge_cell_gaps(gaps: list[CellGap]) -> list[tuple[int, int, tuple[int, ...], int]]:
    """Merge proper cell gaps and retain all intersecting cell labels."""
    proper = sorted((gap for gap in gaps if gap.proper), key=lambda gap: (gap.first, gap.last, gap.label))
    merged: list[tuple[int, int, tuple[int, ...], int]] = []
    for gap in proper:
        if not merged or gap.first > merged[-1][1] + 1:
            merged.append((gap.first, gap.last, (gap.label,), gap.leaf_floor))
            continue
        first, last, labels, floor = merged[-1]
        merged[-1] = (
            first,
            max(last, gap.last),
            labels + (gap.label,),
            max(floor, gap.leaf_floor),
        )
    return merged


def interval_coverage(first: int, last: int, merged: list[tuple[int, int, tuple[int, ...], int]]) -> int:
    return sum(max(0, min(last, right) - max(first, left) + 1) for left, right, _, _ in merged)


def nearest_interval_distance(phase: int, gaps: list[CellGap], *, proper_only: bool) -> int | None:
    selected = [gap for gap in gaps if gap.size and (gap.proper or not proper_only)]
    if not selected:
        return None
    return min(
        gap.first - phase if phase < gap.first else phase - gap.last if phase > gap.last else 0 for gap in selected
    )


def _row_specs() -> list[RowSpec]:
    with RP0_ROWS.open(newline="", encoding="utf-8") as handle:
        rp_rows = {(int(row["n"]), int(row["u"]), int(row["z"])): row for row in csv.DictReader(handle)}
    selected: list[RowSpec] = []
    with T0_ROWS.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = int(row["n"]), int(row["u"]), int(row["z"])
            rp = rp_rows[key]
            denominator = int(rp["denominator"])
            width = int(rp["root_width"])
            if width < denominator:
                selected.append(
                    RowSpec(
                        *key,
                        denominator,
                        width,
                        int(rp["kappa"]),
                        int(row["profiles"]),
                        "TFT-t0-01",
                    )
                )
    if len(selected) != 17:
        raise ArithmeticError("expected exactly seventeen TFT-0 subcritical rows")
    rp = rp_rows[LARGE_ROW]
    selected.append(
        RowSpec(
            *LARGE_ROW,
            int(rp["denominator"]),
            int(rp["root_width"]),
            int(rp["kappa"]),
            742_900,
            "TFT-t1e-02",
        )
    )
    if len({row.key for row in selected}) != 18:
        raise ArithmeticError("row panel is not distinct")
    return selected


def _t0_phases(specs: list[RowSpec]) -> dict[tuple[int, int, int], list[int]]:
    by_key = {row.key: row for row in specs if row.source == "TFT-t0-01"}
    phases = {key: [] for key in by_key}
    inverses = {key: pow(row.kappa, -1, row.denominator) for key, row in by_key.items()}
    with T0_PROFILES.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            key = int(record["n"]), int(record["u"]), int(record["z"])
            if key not in by_key:
                continue
            row = by_key[key]
            phase = (int(record["flat_endpoint"]) - 1) * inverses[key] % row.denominator
            if phase > row.width:
                raise ArithmeticError("subcritical pinned endpoint has phase above root width")
            phases[key].append(phase)
    for key, values in phases.items():
        if len(values) != by_key[key].profiles:
            raise ArithmeticError(f"pinned TFT-0 population mismatch on {key}")
    return phases


def _masses_and_masks(  # noqa: C901
    spec: RowSpec,
    *,
    cells: tuple[int, ...],
    cell_masses: tuple[int, ...],
    pinned_t0_phases: dict[tuple[int, int, int], list[int]],
    progress: Callable[[str, int, int | None], None],
    profile_writer: csv.DictWriter,
    checkpoint_interval: int,
) -> tuple[list[int], list[int]]:
    masses: list[int] = []
    masks: list[int] = []
    cell_index = {label: index for index, label in enumerate(cells)}
    running_minimum: int | None = None
    running_maximum: int | None = None

    def accept(index: int, mask: int, mass: int) -> None:
        nonlocal running_minimum, running_maximum
        if mask < 0 or mask >= 1 << len(cells):
            raise ArithmeticError("ideal mask exceeds the Frobenius-cell domain")
        masses.append(mass)
        masks.append(mask)
        running_minimum = mass if running_minimum is None else min(running_minimum, mass)
        running_maximum = mass if running_maximum is None else max(running_maximum, mass)
        if index % checkpoint_interval == 0:
            profile_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "source": spec.source,
                    "accepted_profiles": index,
                    "expected_profiles": spec.profiles,
                    "running_minimum_mass": running_minimum,
                    "running_maximum_mass": running_maximum,
                    "final": 0,
                }
            )
            progress("profiles", index, spec.profiles)

    if spec.source == "TFT-t0-01":
        for index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
            ideal = ideal_from_bridge(spec.u, spec.z, bridge)
            mask = sum(1 << cell_index[label] for label in ideal)
            accept(index, mask, mass_of_mask(mask, cell_masses))
        if sorted(masses) != sorted(pinned_t0_phases[spec.key]):
            raise ArithmeticError("regenerated masses disagree with pinned TFT-0 phases")
    else:
        with T1E2_PROFILES.open(newline="", encoding="utf-8") as handle:
            for record in csv.DictReader(handle):
                key = int(record["n"]), int(record["u"]), int(record["z"])
                if key != spec.key:
                    raise ArithmeticError("unexpected row in TFT-1E2 profile stream")
                index = int(record["profile_index"])
                if index != len(masses) + 1:
                    raise ArithmeticError("nonsequential TFT-1E2 profile index")
                mask = int(record["ideal_mask"])
                mass = int(record["positive_mass"])
                if mass_of_mask(mask, cell_masses) != mass:
                    raise ArithmeticError("TFT-1E2 mask and positive mass disagree")
                if (1 + spec.kappa * mass) % spec.denominator != int(record["flat_endpoint"]):
                    raise ArithmeticError("TFT-1E2 mass and endpoint disagree")
                accept(index, mask, mass)
    if len(masses) != spec.profiles:
        raise ArithmeticError("regenerated profile population mismatch")
    profile_writer.writerow(
        {
            "schema_version": SCHEMA_VERSION,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "source": spec.source,
            "accepted_profiles": len(masses),
            "expected_profiles": spec.profiles,
            "running_minimum_mass": running_minimum,
            "running_maximum_mass": running_maximum,
            "final": 1,
        }
    )
    if len(set(masses)) != spec.profiles or min(masses) != 0 or max(masses) != spec.width:
        raise ArithmeticError("positive masses fail injectivity or root endpoint audit")
    return masses, masks


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    return (
        f"""# TFT-HL0 One-Cell Hole-Family Audit 01 — Operational Manifest

Status: complete

Disposition: `{state["disposition"]}`

Command: `{command}`

Rows: {state["rows"]}; profiles: {state["profiles"]}; residual holes:
{state["residual_holes"]}; proper one-cell family phases:
{state["proper_union_phases"]}.

Primary zero proper witnesses: {state["primary_zero_proper_witnesses"]}.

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
    paths.rows.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    for path, expected in EXPECTED_HASHES.items():
        if sha256_file(path) != expected:
            raise ArithmeticError(f"pinned input hash mismatch: {path}")

    specs = _row_specs()
    pinned_t0_phases = _t0_phases(specs)
    start = time.monotonic()
    last_heartbeat = start
    output_limit = int(output_gib * 1024**3)
    totals = {
        "rows": 0,
        "profiles": 0,
        "cells": 0,
        "residual_gap_runs": 0,
        "residual_holes": 0,
        "proper_union_phases": 0,
    }

    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        writers = {
            "profile_checks": csv.DictWriter(handles[paths.profile_checks], fieldnames=PROFILE_CHECK_FIELDS),
            "cells": csv.DictWriter(handles[paths.cells], fieldnames=CELL_FIELDS),
            "residual_gaps": csv.DictWriter(handles[paths.residual_gaps], fieldnames=GAP_FIELDS),
            "merged": csv.DictWriter(handles[paths.merged], fieldnames=MERGED_FIELDS),
            "rows": csv.DictWriter(handles[paths.rows], fieldnames=ROW_FIELDS),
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

        def progress(stage: str, accepted: int, expected: int | None, *, force: bool = False) -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred_stop.signal_name:
                raise ProbeStopped(f"received {deferred_stop.signal_name}")
            if now - start > wall_seconds:
                raise ProbeStopped("wall ceiling reached")
            if force or now - last_heartbeat >= heartbeat_seconds or accepted % checkpoint_interval == 0:
                _flush(tuple(handles.values()))
                if _output_bytes(paths.streams()) > output_limit:
                    raise ProbeStopped("output ceiling reached")
                checkpoint = {
                    "schema_version": SCHEMA_VERSION,
                    "status": "running",
                    "stage": stage,
                    "accepted": accepted,
                    "expected": expected,
                    "elapsed_seconds": round(now - start, 6),
                    **totals,
                }
                _write_atomic(paths.checkpoint, checkpoint)
                suffix = "?" if expected is None else str(expected)
                print(
                    f"[heartbeat] stage={stage} accepted={accepted}/{suffix} "
                    f"elapsed={now - start:.1f}s output_mib={_output_bytes(paths.streams()) / 1024**2:.1f}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        primary_zero_all_witnesses = 0
        primary_zero_proper_witnesses = 0
        primary_has_proper_gap = False
        primary_target_rows: list[dict[str, object]] = []

        for row_index, spec in enumerate(specs, start=1):
            if spec.width >= spec.denominator:
                raise ArithmeticError("HL-0 row violates the subcritical-width gate")
            alpha = inverse_knight_unit(spec.u, spec.z, spec.denominator)
            computed_kappa = 24 * (alpha - 1) * pow(2, -spec.n, spec.denominator) % spec.denominator
            if computed_kappa != spec.kappa:
                raise ArithmeticError("stored kappa disagrees with canonical computation")
            cells, cell_masses, down_masks, up_masks, incomparable_masks = cell_geometry(u=spec.u, z=spec.z)
            if sum(cell_masses) != spec.width:
                raise ArithmeticError("cell masses do not sum to the root width")
            masses, masks = _masses_and_masks(
                spec,
                cells=cells,
                cell_masses=cell_masses,
                pinned_t0_phases=pinned_t0_phases,
                progress=progress,
                profile_writer=writers["profile_checks"],
                checkpoint_interval=checkpoint_interval,
            )
            totals["profiles"] += len(masses)
            counts = inclusion_counts(masks, len(cells))
            sorted_masses = sorted(masses)
            gaps: list[CellGap] = []
            nonempty_cell_gaps = 0
            proper_cell_gaps = 0
            for index, label in enumerate(cells):
                down_mass = mass_of_mask(down_masks[index], cell_masses)
                up_mass = mass_of_mask(up_masks[index], cell_masses)
                incomparable_mass = mass_of_mask(incomparable_masks[index], cell_masses)
                first = spec.width - up_mass + 1
                last = down_mass - 1
                size = max(0, last - first + 1)
                dominance_size = max(0, cell_masses[index] - incomparable_mass - 1)
                if size != dominance_size:
                    raise ArithmeticError("TFT-R7 gap identities disagree")
                yes_count = counts[index]
                no_count = len(masks) - yes_count
                leaf_floor = min(yes_count, no_count)
                cell_gap = CellGap(label, first, last, size, leaf_floor)
                gaps.append(cell_gap)
                if size:
                    nonempty_cell_gaps += 1
                    left_index = bisect.bisect_left(sorted_masses, first)
                    if left_index < len(sorted_masses) and sorted_masses[left_index] <= last:
                        raise ArithmeticError("one-cell family contains an occupied mass")
                if cell_gap.proper:
                    proper_cell_gaps += 1
                writers["cells"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "cell_index": index,
                        "cell_label": label,
                        "cell_mass": cell_masses[index],
                        "downset_size": down_masks[index].bit_count(),
                        "upset_size": up_masks[index].bit_count(),
                        "incomparable_size": incomparable_masks[index].bit_count(),
                        "downset_mass": down_mass,
                        "upset_mass": up_mass,
                        "incomparable_mass": incomparable_mass,
                        "gap_first_phase": first if size else "",
                        "gap_last_phase": last if size else "",
                        "gap_size": size,
                        "dominance_gap_size": dominance_size,
                        "yes_leaf_ideals": yes_count,
                        "no_leaf_ideals": no_count,
                        "minimum_leaf_ideals": leaf_floor,
                        "proper": int(cell_gap.proper),
                    }
                )
            totals["cells"] += len(cells)

            merged = merge_cell_gaps(gaps)
            proper_union_phases = 0
            for union_index, (first, last, labels, maximum_floor) in enumerate(merged, start=1):
                family_size = last - first + 1
                proper_union_phases += family_size
                writers["merged"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "union_index": union_index,
                        "first_phase": first,
                        "last_phase": last,
                        "family_size": family_size,
                        "witness_cell_labels_json": json.dumps(labels, separators=(",", ":")),
                        "maximum_leaf_floor": maximum_floor,
                    }
                )

            residuals = residual_intervals(sorted_masses, spec.width)
            residual_holes = spec.width + 1 - spec.profiles
            if sum(last - first + 1 for _, _, first, last in residuals) != residual_holes:
                raise ArithmeticError("residual gaps do not cover the residual-hole count")
            covered_total = 0
            zero_phase = (-pow(spec.kappa, -1, spec.denominator)) % spec.denominator
            for gap_index, (left, right, first, last) in enumerate(residuals, start=1):
                covered = interval_coverage(first, last, merged)
                covered_total += covered
                writers["residual_gaps"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "gap_index": gap_index,
                        "occupied_left_mass": left,
                        "occupied_right_mass": right,
                        "first_missing_phase": first,
                        "last_missing_phase": last,
                        "gap_size": last - first + 1,
                        "proper_cell_covered_phases": covered,
                        "fully_covered_by_proper_cells": int(covered == last - first + 1),
                        "contains_zero_phase": int(first <= zero_phase <= last),
                    }
                )
                progress("residual_gaps", gap_index, len(residuals))
            if covered_total != proper_union_phases:
                raise ArithmeticError("proper cell union is not exactly contained in residual holes")

            zero_proper = any(gap.proper and gap.first <= zero_phase <= gap.last for gap in gaps)
            writers["rows"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "root_width": spec.width,
                    "cells": len(cells),
                    "profiles": spec.profiles,
                    "residual_gap_runs": len(residuals),
                    "residual_holes": residual_holes,
                    "nonempty_cell_gaps": nonempty_cell_gaps,
                    "proper_cell_gaps": proper_cell_gaps,
                    "proper_union_runs": len(merged),
                    "proper_union_phases": proper_union_phases,
                    "proper_residual_coverage_fraction": format(
                        proper_union_phases / residual_holes if residual_holes else 0.0, ".17g"
                    ),
                    "zero_phase": zero_phase,
                    "zero_root_reject": int(zero_phase > spec.width),
                    "zero_in_proper_cell_gap": int(zero_proper),
                }
            )

            if spec.key == PRIMARY_ROW:
                target_specs = (
                    ("zero", "primary_missing", 0, 0),
                    ("gap_alias", "matched_missing", spec.denominator - 228, 0),
                    ("occupied_left", "occupied_control", spec.denominator - 229, 1),
                    ("anchor", "occupied_control", 1, 1),
                )
                mass_set = set(masses)
                inverse_kappa = pow(spec.kappa, -1, spec.denominator)
                for label, role, target, expected_occupied in target_specs:
                    phase = (target - 1) * inverse_kappa % spec.denominator
                    all_witnesses = [gap for gap in gaps if gap.size and gap.first <= phase <= gap.last]
                    proper_witnesses = [gap for gap in all_witnesses if gap.proper]
                    occupied = int(phase in mass_set)
                    if occupied != expected_occupied:
                        raise ArithmeticError(f"primary target occupancy failed for {label}")
                    if occupied and all_witnesses:
                        raise ArithmeticError("occupied control lies in a certified cell gap")
                    record = {
                        "schema_version": SCHEMA_VERSION,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "target_label": label,
                        "target_role": role,
                        "target": target,
                        "target_phase": phase,
                        "occupied": occupied,
                        "root_reject": int(phase > spec.width),
                        "cell_gap_witnesses": len(all_witnesses),
                        "proper_cell_gap_witnesses": len(proper_witnesses),
                        "maximum_leaf_floor": max((gap.leaf_floor for gap in proper_witnesses), default=0),
                        "nearest_proper_gap_distance": (
                            nearest_interval_distance(phase, gaps, proper_only=True) if proper_cell_gaps else ""
                        ),
                        "witness_cell_labels_json": json.dumps(
                            [gap.label for gap in proper_witnesses], separators=(",", ":")
                        ),
                    }
                    writers["targets"].writerow(record)
                    primary_target_rows.append(record)
                zero_record = next(row for row in primary_target_rows if row["target_label"] == "zero")
                primary_zero_all_witnesses = int(zero_record["cell_gap_witnesses"])
                primary_zero_proper_witnesses = int(zero_record["proper_cell_gap_witnesses"])
                primary_has_proper_gap = proper_cell_gaps > 0

            totals["rows"] += 1
            totals["residual_gap_runs"] += len(residuals)
            totals["residual_holes"] += residual_holes
            totals["proper_union_phases"] += proper_union_phases
            progress("rows", row_index, len(specs), force=True)

        if primary_zero_proper_witnesses:
            disposition = "HL-0Z"
        elif primary_zero_all_witnesses:
            disposition = "HL-0R"
        elif primary_has_proper_gap:
            disposition = "HL-0G"
        else:
            disposition = "HL-0N"

        _flush(tuple(handles.values()))
        replay_rows = sum(1 for _ in csv.DictReader(paths.rows.open(newline="", encoding="utf-8")))
        replay_targets = list(csv.DictReader(paths.targets.open(newline="", encoding="utf-8")))
        replay_cells = 0
        with paths.cells.open(newline="", encoding="utf-8") as handle:
            for record in csv.DictReader(handle):
                replay_cells += 1
                if int(record["gap_size"]) != int(record["dominance_gap_size"]):
                    raise ArithmeticError("streamed cell formula replay failed")
                if int(record["proper"]) and int(record["minimum_leaf_ideals"]) < 2:
                    raise ArithmeticError("streamed cell properness replay failed")
        if replay_rows != 18 or replay_cells != totals["cells"] or len(replay_targets) != 4:
            raise ArithmeticError("streamed output population replay failed")

        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "disposition": disposition,
            **totals,
            "primary_zero_all_witnesses": primary_zero_all_witnesses,
            "primary_zero_proper_witnesses": primary_zero_proper_witnesses,
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(
            handles[paths.events],
            {"schema_version": SCHEMA_VERSION, "event": "complete", **state},
            durable=True,
        )
        _flush(tuple(handles.values()))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} rows={totals['rows']} "
            f"profiles={totals['profiles']} elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": "HL-0A",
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
            "# TFT-HL0 One-Cell Hole-Family Audit 01 — Operational Manifest\n\n"
            "Status: incomplete\n\nDisposition: `HL-0A`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=5_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=900.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_hl0_01")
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
        print(f"[failed] disposition=HL-0A error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
