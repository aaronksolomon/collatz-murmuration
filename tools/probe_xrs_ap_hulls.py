#!/usr/bin/env python3
"""Audit arithmetic-progression hulls of exact temporal defect channels."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__:
    from tools.probe_xrs_attainable_defects import (
        PROFILE_IDENTITY,
        ChannelValue,
        enumerate_segment,
        file_identity,
        integer_box_zero,
        mechanical_increments,
    )
else:
    from probe_xrs_attainable_defects import (  # type: ignore[no-redef]
        PROFILE_IDENTITY,
        ChannelValue,
        enumerate_segment,
        file_identity,
        integer_box_zero,
        mechanical_increments,
    )

SCHEMA_VERSION = 1


@dataclass(frozen=True)
class TemporalRow:
    n: int
    u: int
    expected_profiles: int

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def determinant(self) -> int:
        return 2**self.n - 3**self.u


PANEL_ROWS = (
    TemporalRow(5, 3, 2),
    TemporalRow(7, 4, 5),
    TemporalRow(8, 5, 7),
    TemporalRow(9, 5, 14),
    TemporalRow(11, 6, 42),
    TemporalRow(12, 7, 66),
    TemporalRow(13, 7, 132),
    TemporalRow(13, 8, 99),
)
GATE_CUTS = {(5, 3): (1,), (8, 5): (3,)}


@dataclass(frozen=True)
class ProgressionHull:
    minimum: int
    maximum: int
    residue: int
    step: int

    @classmethod
    def from_values(cls, values: Iterable[int]) -> ProgressionHull:
        ordered = sorted(set(values))
        if not ordered:
            raise ValueError("cannot hull an empty set")
        if len(ordered) == 1:
            return cls(ordered[0], ordered[0], ordered[0], 0)
        step = 0
        for value in ordered[1:]:
            step = math.gcd(step, value - ordered[0])
        if step <= 0:
            raise ArithmeticError("non-singleton progression has zero step")
        return cls(ordered[0], ordered[-1], ordered[0] % step, step)

    @property
    def size(self) -> int:
        if self.step == 0:
            return 1
        return (self.maximum - self.minimum) // self.step + 1

    def contains(self, value: int) -> bool:
        if not self.minimum <= value <= self.maximum:
            return False
        if self.step == 0:
            return value == self.minimum
        return value % self.step == self.residue

    def as_dict(self) -> dict[str, int]:
        return {
            "minimum": self.minimum,
            "maximum": self.maximum,
            "residue": self.residue,
            "step": self.step,
            "size": self.size,
        }


@dataclass(frozen=True)
class OutputPaths:
    cuts: Path
    targets: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.cuts,
            self.targets,
            self.witnesses,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        cuts=prefix.with_name(prefix.name + "-cuts.csv"),
        targets=prefix.with_name(prefix.name + "-targets.jsonl"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _ceil_div(value: int, divisor: int) -> int:
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    return -((-value) // divisor)


def _parameter_bounds(base: int, step: int, low: int, high: int) -> tuple[int, int]:
    if step > 0:
        return _ceil_div(low - base, step), (high - base) // step
    if step < 0:
        positive = -step
        return _ceil_div(base - high, positive), (base - low) // positive
    if low <= base <= high:
        return -(10**100), 10**100
    return 1, 0


def _extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    return old_r, old_s, old_t


def progression_zero(
    left: ProgressionHull,
    right: ProgressionHull,
    left_weight: int,
    right_weight: int,
) -> tuple[int, int] | None:
    """Return a bounded AP pair solving ``w1*d1+w2*d2=0``."""
    if left_weight <= 0 or right_weight <= 0:
        raise ValueError("weights must be positive")
    if left.step == 0:
        numerator = -left_weight * left.minimum
        if numerator % right_weight:
            return None
        right_value = numerator // right_weight
        return (left.minimum, right_value) if right.contains(right_value) else None
    if right.step == 0:
        numerator = -right_weight * right.minimum
        if numerator % left_weight:
            return None
        left_value = numerator // left_weight
        return (left_value, right.minimum) if left.contains(left_value) else None

    coefficient_left = left_weight * left.step
    coefficient_right = right_weight * right.step
    constant = -(left_weight * left.minimum + right_weight * right.minimum)
    divisor, bezout_left, bezout_right = _extended_gcd(coefficient_left, coefficient_right)
    if constant % divisor:
        return None
    scale = constant // divisor
    left_index = bezout_left * scale
    right_index = bezout_right * scale
    left_stride = coefficient_right // divisor
    right_stride = -(coefficient_left // divisor)
    left_bounds = _parameter_bounds(left_index, left_stride, 0, left.size - 1)
    right_bounds = _parameter_bounds(right_index, right_stride, 0, right.size - 1)
    lower = max(left_bounds[0], right_bounds[0])
    upper = min(left_bounds[1], right_bounds[1])
    if lower > upper:
        return None
    parameter = min(max(0, lower), upper)
    left_value = left.minimum + left.step * (left_index + left_stride * parameter)
    right_value = right.minimum + right.step * (right_index + right_stride * parameter)
    if not left.contains(left_value) or not right.contains(right_value):
        raise ArithmeticError("bounded progression solver returned an invalid pair")
    if left_weight * left_value + right_weight * right_value:
        raise ArithmeticError("bounded progression solver returned a nonzero pair")
    return left_value, right_value


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _checkpoint(
    path: Path,
    *,
    status: str,
    stage: str,
    cuts_complete: int,
    target_records: int,
    witnesses: int,
    last_cut: tuple[int, int, int] | None,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "stage": stage,
            "cuts_complete": cuts_complete,
            "target_records": target_records,
            "witnesses": witnesses,
            "last_cut": last_cut,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _load_pinned_bridges(
    path: Path,
) -> dict[tuple[int, int], set[tuple[int, ...]]]:
    expected = {(row.n, row.u): row.expected_profiles for row in PANEL_ROWS}
    result = {key: set() for key in expected}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"n", "u", "z", "denominator", "bridge"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("profile input schema mismatch")
        for record in reader:
            key = (int(record["n"]), int(record["u"]))
            if key not in result:
                continue
            n, u = key
            if int(record["z"]) != n - u or int(record["denominator"]) != 2**n - 3**u:
                raise ArithmeticError("pinned profile row metadata mismatch")
            result[key].add(tuple(int(value) for value in json.loads(record["bridge"])))
    for key, count in expected.items():
        if len(result[key]) != count:
            raise ArithmeticError(f"pinned profile count mismatch at {key}")
    return result


def _validate_row(row: TemporalRow) -> None:
    if math.gcd(row.n, row.u) != 1 or row.determinant <= 1:
        raise ArithmeticError("panel row is not positive and coprime")


def _full_channel(
    row: TemporalRow,
    pinned: set[tuple[int, ...]],
) -> tuple[tuple[int, ...], dict[int, ChannelValue]]:
    _validate_row(row)
    increments = mechanical_increments(row.u, row.z)
    full = enumerate_segment(increments, start_height=0, end_height=0)
    if sum(value.count for value in full.values()) != row.expected_profiles:
        raise ArithmeticError("direct profile count mismatch")
    if {value.heights for value in full.values()} != pinned:
        raise ArithmeticError("direct bridges do not reconcile with pinned stream")
    if any(len(value.word) != row.n or value.word.count("1") != row.u for value in full.values()):
        raise ArithmeticError("full word type mismatch")
    return increments, full


def _exact_nearest(
    left: dict[int, ChannelValue],
    right: dict[int, ChannelValue],
    *,
    x: int,
    left_determinant: int,
    right_determinant: int,
    left_weight: int,
    right_weight: int,
) -> dict[str, object]:
    best: tuple[int, int, int] | None = None
    for left_rho in left:
        left_defect = left_rho - x * left_determinant
        for right_rho in right:
            right_defect = right_rho - x * right_determinant
            combined = left_weight * left_defect + right_weight * right_defect
            candidate = abs(combined), left_rho, right_rho
            if best is None or candidate < best:
                best = candidate
    if best is None:
        raise ArithmeticError("empty exact channel")
    _, left_rho, right_rho = best
    left_defect = left_rho - x * left_determinant
    right_defect = right_rho - x * right_determinant
    return {
        "left_rho": left_rho,
        "right_rho": right_rho,
        "left_defect": left_defect,
        "right_defect": right_defect,
        "combined_defect": left_weight * left_defect + right_weight * right_defect,
        "left_word": left[left_rho].word,
        "right_word": right[right_rho].word,
    }


def _cut_channels(
    row: TemporalRow,
    cut: int,
    increments: Sequence[int],
    full: dict[int, ChannelValue],
) -> tuple[
    dict[int, tuple[dict[int, ChannelValue], dict[int, ChannelValue], int, int, int, int]],
    int,
]:
    if not 1 <= cut < row.u:
        raise ValueError("cut is outside the temporal word")
    heights = sorted({value.heights[cut] for value in full.values()})
    channels = {}
    composed: dict[int, int] = {}
    channel_states = 0
    for height in heights:
        left = enumerate_segment(increments[:cut], start_height=0, end_height=height)
        right = enumerate_segment(increments[cut:], start_height=height, end_height=0)
        if not left or not right:
            raise ArithmeticError("feasible seam height has an empty channel")
        left_n = cut + sum(increments[:cut]) - height
        right_n = (row.u - cut) + sum(increments[cut:]) + height
        left_determinant = 2**left_n - 3**cut
        right_determinant = 2**right_n - 3 ** (row.u - cut)
        left_weight = 3 ** (row.u - cut)
        right_weight = 2**left_n
        if left_weight * left_determinant + right_weight * right_determinant != row.determinant:
            raise ArithmeticError("temporal determinant composition failed")
        if any(len(value.word) != left_n for value in left.values()) or any(
            len(value.word) != right_n for value in right.values()
        ):
            raise ArithmeticError("temporal block length identity failed")
        channels[height] = (
            left,
            right,
            left_determinant,
            right_determinant,
            left_weight,
            right_weight,
        )
        channel_states += len(left) + len(right)
        for left_rho, left_value in left.items():
            for right_rho, right_value in right.items():
                combined = left_weight * left_rho + right_weight * right_rho
                composed[combined] = composed.get(combined, 0) + left_value.count * right_value.count
    if composed != {rho: value.count for rho, value in full.items()}:
        raise ArithmeticError("XRS-R19 exact channel composition failed")
    return channels, channel_states


def _analyze_cut(  # noqa: C901, PLR0915
    *,
    stage: str,
    row: TemporalRow,
    cut: int,
    increments: Sequence[int],
    full: dict[int, ChannelValue],
    target_handle: TextIO,
    witness_handle: TextIO,
    heartbeat: TextIO,
) -> tuple[dict[str, object], dict[str, int]]:
    channels, channel_states = _cut_channels(row, cut, increments, full)
    minimum_rho = min(full)
    maximum_rho = max(full)
    x_min = max(1, _ceil_div(minimum_rho, row.determinant))
    x_max = maximum_rho // row.determinant
    totals = {
        "targets": 0,
        "exact_zeros": 0,
        "ap_zero_states": 0,
        "false_ap_zero_states": 0,
        "false_ap_zero_channels": 0,
        "false_integer_box_zeros": 0,
        "false_real_interval_zeros": 0,
        "false_seam_collapse_zeros": 0,
        "witnesses": 0,
    }
    last_heartbeat = time.monotonic()
    for x in range(x_min, x_max + 1):
        exact_zero = x * row.determinant in full
        ap_heights: list[int] = []
        integer_zero = False
        real_zero = False
        combined_ranges: list[tuple[int, tuple[int, int]]] = []
        for height, channel in sorted(channels.items()):
            left, right, left_determinant, right_determinant, left_weight, right_weight = channel
            left_defects = tuple(sorted(rho - x * left_determinant for rho in left))
            right_defects = tuple(sorted(rho - x * right_determinant for rho in right))
            left_hull = ProgressionHull.from_values(left_defects)
            right_hull = ProgressionHull.from_values(right_defects)
            if not all(left_hull.contains(value) for value in left_defects) or not all(
                right_hull.contains(value) for value in right_defects
            ):
                raise ArithmeticError("arithmetic-progression hull lost an exact value")
            ap_pair = progression_zero(left_hull, right_hull, left_weight, right_weight)
            left_range = (left_hull.minimum, left_hull.maximum)
            right_range = (right_hull.minimum, right_hull.maximum)
            combined_range = (
                left_weight * left_range[0] + right_weight * right_range[0],
                left_weight * left_range[1] + right_weight * right_range[1],
            )
            box_pair = integer_box_zero(left_range, right_range, left_weight, right_weight)
            channel_real_zero = combined_range[0] <= 0 <= combined_range[1]
            integer_zero |= box_pair is not None
            real_zero |= channel_real_zero
            combined_ranges.append((height, combined_range))
            if ap_pair is None:
                continue
            ap_heights.append(height)
            if exact_zero:
                continue
            left_exact = set(left_defects)
            right_exact = set(right_defects)
            nearest = _exact_nearest(
                left,
                right,
                x=x,
                left_determinant=left_determinant,
                right_determinant=right_determinant,
                left_weight=left_weight,
                right_weight=right_weight,
            )
            _write_json_line(
                witness_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "stage": stage,
                    "n": row.n,
                    "u": row.u,
                    "D": row.determinant,
                    "cut": cut,
                    "height": height,
                    "x": x,
                    "left_weight": left_weight,
                    "right_weight": right_weight,
                    "left_hull": left_hull.as_dict(),
                    "right_hull": right_hull.as_dict(),
                    "ap_zero_pair": ap_pair,
                    "left_zero_absent": int(ap_pair[0] not in left_exact),
                    "right_zero_absent": int(ap_pair[1] not in right_exact),
                    "left_exact_defects": left_defects,
                    "right_exact_defects": right_defects,
                    "nearest_exact": nearest,
                },
            )
            totals["false_ap_zero_channels"] += 1
            totals["witnesses"] += 1
        collapsed_range = (
            min(bounds[0] for _, bounds in combined_ranges),
            max(bounds[1] for _, bounds in combined_ranges),
        )
        collapsed_zero = collapsed_range[0] <= 0 <= collapsed_range[1]
        false_ap = bool(ap_heights) and not exact_zero
        seam_collapse_only = collapsed_zero and not real_zero and not exact_zero
        totals["targets"] += 1
        totals["exact_zeros"] += int(exact_zero)
        totals["ap_zero_states"] += int(bool(ap_heights))
        totals["false_ap_zero_states"] += int(false_ap)
        totals["false_integer_box_zeros"] += int(integer_zero and not exact_zero)
        totals["false_real_interval_zeros"] += int(real_zero and not exact_zero)
        totals["false_seam_collapse_zeros"] += int(seam_collapse_only)
        _write_json_line(
            target_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "stage": stage,
                "n": row.n,
                "u": row.u,
                "D": row.determinant,
                "cut": cut,
                "x": x,
                "exact_zero": int(exact_zero),
                "ap_zero": int(bool(ap_heights)),
                "false_ap_zero": int(false_ap),
                "ap_zero_heights": ap_heights,
                "integer_box_zero": int(integer_zero),
                "real_interval_zero": int(real_zero),
                "seam_collapsed_real_zero": int(collapsed_zero),
            },
        )
        now = time.monotonic()
        if now - last_heartbeat >= 3:
            print(
                f"[heartbeat] stage={stage} row=({row.n},{row.u}) cut={cut} "
                f"targets={totals['targets']} false_ap={totals['false_ap_zero_states']}",
                file=heartbeat,
                flush=True,
            )
            last_heartbeat = now
    record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "stage": stage,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "D": row.determinant,
        "cut": cut,
        "feasible_heights": json.dumps(sorted(channels), separators=(",", ":")),
        "profiles": row.expected_profiles,
        "channel_states": channel_states,
        **totals,
    }
    return record, totals


def _summary_text(
    *,
    status: str,
    termination: str,
    profiles_path: Path,
    paths: OutputPaths,
    cuts: int,
    targets: int,
    witnesses: int,
    command: str,
    session_name: str,
) -> str:
    return f"""# XRS Arithmetic-Progression Hull 01 — Operational Manifest

Status: {status}

Termination: {termination}

## Exact Domain

- completed cuts: {cuts}
- target/cut records: {targets}
- false-zero channel witnesses: {witnesses}

## Input

- `{profiles_path}` — SHA-256 `{PROFILE_IDENTITY[0]}`, {PROFILE_IDENTITY[1]} physical lines

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- cut totals: `{paths.cuts}`
- target classifications: `{paths.targets}`
- exact false-zero witnesses: `{paths.witnesses}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is an exact finite arithmetic-progression-hull audit. Stage G covers two
typed temporal Farey seams; Stage T, if entered, is only a temporal-control
panel. It is not an asymptotic result, a non-temporal seam result, or cycle
exclusion.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    profiles_path: Path,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if file_identity(profiles_path) != PROFILE_IDENTITY:
        raise ArithmeticError("profile input identity mismatch")
    pinned = _load_pinned_bridges(profiles_path)
    row_by_key = {(row.n, row.u): row for row in PANEL_ROWS}
    cache: dict[tuple[int, int], tuple[tuple[int, ...], dict[int, ChannelValue]]] = {}
    cut_records: list[dict[str, object]] = []
    totals = {"cuts": 0, "targets": 0, "witnesses": 0}
    status = "running"
    stage = "G"
    termination = "running"
    started = time.monotonic()

    def channel_for(row: TemporalRow) -> tuple[tuple[int, ...], dict[int, ChannelValue]]:
        key = (row.n, row.u)
        if key not in cache:
            cache[key] = _full_channel(row, pinned[key])
        return cache[key]

    def commit_cut(record: dict[str, object], event_handle: TextIO) -> None:
        cut_records.append(record)
        totals["cuts"] += 1
        totals["targets"] += int(record["targets"])
        totals["witnesses"] += int(record["witnesses"])
        _write_json_line(event_handle, {"event": "cut_complete", "time": time.time(), **record})
        _checkpoint(
            paths.checkpoint,
            status=status,
            stage=stage,
            cuts_complete=totals["cuts"],
            target_records=totals["targets"],
            witnesses=totals["witnesses"],
            last_cut=(int(record["n"]), int(record["u"]), int(record["cut"])),
            command=command,
            session_name=session_name,
        )
        print(
            f"[cut-complete] stage={record['stage']} row=({record['n']},{record['u']}) "
            f"cut={record['cut']} targets={record['targets']} "
            f"false_ap={record['false_ap_zero_states']}",
            file=out,
            flush=True,
        )

    with (
        paths.targets.open("x", encoding="utf-8") as target_handle,
        paths.witnesses.open("x", encoding="utf-8") as witness_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        try:
            _write_json_line(event_handle, {"event": "start", "time": time.time(), "command": command})
            _checkpoint(
                paths.checkpoint,
                status=status,
                stage=stage,
                cuts_complete=0,
                target_records=0,
                witnesses=0,
                last_cut=None,
                command=command,
                session_name=session_name,
            )
            gate_totals = {
                "targets": 0,
                "exact_zeros": 0,
                "false_ap_zero_states": 0,
                "false_integer_box_zeros": 0,
                "false_real_interval_zeros": 0,
                "false_seam_collapse_zeros": 0,
            }
            for key in ((5, 3), (8, 5)):
                row = row_by_key[key]
                increments, full = channel_for(row)
                for cut in GATE_CUTS[key]:
                    record, cut_totals = _analyze_cut(
                        stage=stage,
                        row=row,
                        cut=cut,
                        increments=increments,
                        full=full,
                        target_handle=target_handle,
                        witness_handle=witness_handle,
                        heartbeat=out,
                    )
                    commit_cut(record, event_handle)
                    for name in gate_totals:
                        gate_totals[name] += cut_totals[name]
            expected_gate = {
                "targets": 9,
                "exact_zeros": 0,
                "false_integer_box_zeros": 1,
                "false_real_interval_zeros": 9,
                "false_seam_collapse_zeros": 0,
            }
            for name, expected in expected_gate.items():
                if gate_totals[name] != expected:
                    raise ArithmeticError(f"prior gate control mismatch for {name}: {gate_totals[name]} != {expected}")
            _write_json_line(event_handle, {"event": "gate_complete", "time": time.time(), **gate_totals})
            if gate_totals["false_ap_zero_states"]:
                termination = "gate_false_ap_zero"
            else:
                stage = "T"
                stopped = False
                for row in PANEL_ROWS:
                    increments, full = channel_for(row)
                    row_false = 0
                    gate_cuts = set(GATE_CUTS.get((row.n, row.u), ()))
                    for cut in range(1, row.u):
                        if cut in gate_cuts:
                            continue
                        if time.monotonic() - started >= 600:
                            termination = "wall_ceiling_before_cut"
                            status = "partial"
                            stopped = True
                            break
                        record, _ = _analyze_cut(
                            stage=stage,
                            row=row,
                            cut=cut,
                            increments=increments,
                            full=full,
                            target_handle=target_handle,
                            witness_handle=witness_handle,
                            heartbeat=out,
                        )
                        commit_cut(record, event_handle)
                        row_false += int(record["false_ap_zero_states"])
                    if stopped:
                        break
                    if row_false:
                        termination = f"row_false_ap_zero_({row.n},{row.u})"
                        stopped = True
                        break
                if not stopped:
                    termination = "finite_panel_survived"
            if status == "running":
                status = "complete"
            with paths.cuts.open("x", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=tuple(cut_records[0]))
                writer.writeheader()
                writer.writerows(cut_records)
            _write_json_line(
                event_handle,
                {
                    "event": "complete",
                    "time": time.time(),
                    "status": status,
                    "termination": termination,
                    **totals,
                },
            )
            _checkpoint(
                paths.checkpoint,
                status=status,
                stage=stage,
                cuts_complete=totals["cuts"],
                target_records=totals["targets"],
                witnesses=totals["witnesses"],
                last_cut=(
                    int(cut_records[-1]["n"]),
                    int(cut_records[-1]["u"]),
                    int(cut_records[-1]["cut"]),
                ),
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            _write_json_line(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            _checkpoint(
                paths.checkpoint,
                status="failed",
                stage=stage,
                cuts_complete=totals["cuts"],
                target_records=totals["targets"],
                witnesses=totals["witnesses"],
                last_cut=(
                    int(cut_records[-1]["n"]),
                    int(cut_records[-1]["u"]),
                    int(cut_records[-1]["cut"]),
                )
                if cut_records
                else None,
                command=command,
                session_name=session_name,
            )
            raise
    paths.summary.write_text(
        _summary_text(
            status=status,
            termination=termination,
            profiles_path=profiles_path,
            paths=paths,
            cuts=totals["cuts"],
            targets=totals["targets"],
            witnesses=totals["witnesses"],
            command=command,
            session_name=session_name,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] status={status} termination={termination} cuts={totals['cuts']} "
        f"targets={totals['targets']} witnesses={totals['witnesses']}",
        file=out,
        flush=True,
    )
    return {"status": status, "termination": termination, **totals}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="xrs_aphull_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    run_probe(
        profiles_path=args.profiles,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
