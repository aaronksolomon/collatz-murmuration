#!/usr/bin/env python3
"""Audit exact full-D fibers and temporal state complexity across pinned rows."""

from __future__ import annotations

import argparse
import csv
import gc
import json
import math
import resource
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__:
    from tools.probe_xrs_ap_hulls import (
        ProgressionHull,
        _cut_channels,
        _exact_nearest,
        progression_zero,
    )
    from tools.probe_xrs_attainable_defects import (
        PROFILE_IDENTITY,
        ChannelValue,
        enumerate_segment,
        file_identity,
        mechanical_increments,
        numerator,
    )
else:
    from probe_xrs_ap_hulls import (  # type: ignore[no-redef]
        ProgressionHull,
        _cut_channels,
        _exact_nearest,
        progression_zero,
    )
    from probe_xrs_attainable_defects import (  # type: ignore[no-redef]
        PROFILE_IDENTITY,
        ChannelValue,
        enumerate_segment,
        file_identity,
        mechanical_increments,
        numerator,
    )

SCHEMA_VERSION = 1
WALL_CEILING_SECONDS = 30 * 60
RSS_CEILING_BYTES = 4 * 1024**3


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def determinant(self) -> int:
        return 2**self.n - 3**self.u

    @property
    def profiles(self) -> int:
        return math.comb(self.n, self.u) // self.n


ROWS = tuple(
    RowSpec(n, u)
    for n, u in (
        (5, 3),
        (7, 4),
        (8, 5),
        (9, 5),
        (11, 6),
        (12, 7),
        (13, 7),
        (13, 8),
        (15, 8),
        (16, 9),
        (17, 9),
        (17, 10),
        (18, 11),
        (19, 10),
        (19, 11),
        (20, 11),
        (21, 11),
        (21, 13),
        (22, 13),
        (23, 12),
        (23, 13),
        (23, 14),
    )
)

ROOT_FIELDS = (
    "schema_version",
    "n",
    "u",
    "profile_index",
    "rotation",
    "rho",
    "residue",
)
FIBER_FIELDS = (
    "schema_version",
    "n",
    "u",
    "residue",
    "rooted_multiplicity",
    "canonical_multiplicity",
)
CHANNEL_FIELDS = (
    "schema_version",
    "n",
    "u",
    "cut",
    "height",
    "side",
    "block_n",
    "block_u",
    "determinant",
    "weight",
    "distinct_values",
    "path_count",
    "minimum",
    "maximum",
    "ap_step",
    "ap_size",
    "ap_run_count",
    "ap_largest_hole",
    "ap_inflation",
)
CUT_FIELDS = (
    "schema_version",
    "n",
    "u",
    "cut",
    "feasible_heights",
    "target_states",
    "exact_zeros",
    "false_ap_zero_states",
    "false_ap_zero_channels",
    "channel_records",
    "max_ap_size",
    "max_ap_run_count",
    "max_ap_largest_hole",
    "max_ap_inflation",
    "minimum_false_margin",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "profiles",
    "rooted_words",
    "occupied_canonical_fibers",
    "occupied_rooted_fibers",
    "canonical_zero_count",
    "rooted_zero_count",
    "max_canonical_multiplicity",
    "max_rooted_multiplicity",
    "max_canonical_residue_count",
    "max_rooted_residue_count",
    "canonical_delta0",
    "rooted_delta0",
    "canonical_delta0_over_D",
    "rooted_delta0_over_D",
    "theta",
    "epsilon",
    "log2_D_over_n",
    "log2_N_over_D_over_n",
    "cuts",
    "channel_records",
    "false_ap_zero_states",
    "false_ap_zero_channels",
    "max_ap_run_count",
    "max_ap_largest_hole",
    "max_ap_inflation",
    "minimum_false_margin",
)


@dataclass(frozen=True)
class OutputPaths:
    roots: Path
    fibers: Path
    channels: Path
    cuts: Path
    false_zeros: Path
    failure_channels: Path
    witnesses: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.roots,
            self.fibers,
            self.channels,
            self.cuts,
            self.false_zeros,
            self.failure_channels,
            self.witnesses,
            self.rows,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        roots=prefix.with_name(prefix.name + "-roots.csv"),
        fibers=prefix.with_name(prefix.name + "-fibers.csv"),
        channels=prefix.with_name(prefix.name + "-channels.csv"),
        cuts=prefix.with_name(prefix.name + "-cuts.csv"),
        false_zeros=prefix.with_name(prefix.name + "-false-zeros.jsonl"),
        failure_channels=prefix.with_name(prefix.name + "-failure-channels.jsonl"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


@dataclass(frozen=True)
class APStats:
    hull: ProgressionHull
    run_count: int
    largest_hole: int
    distinct_values: int

    @property
    def inflation(self) -> float:
        return self.hull.size / self.distinct_values


def ap_stats(values: Iterable[int]) -> APStats:
    ordered = sorted(set(values))
    hull = ProgressionHull.from_values(ordered)
    if hull.step == 0:
        return APStats(hull, 1, 0, 1)
    indices = [(value - hull.minimum) // hull.step for value in ordered]
    gaps = [right - left - 1 for left, right in zip(indices, indices[1:])]
    return APStats(
        hull=hull,
        run_count=1 + sum(gap > 0 for gap in gaps),
        largest_hole=max(gaps, default=0),
        distinct_values=len(ordered),
    )


def centered_residue(residue: int, modulus: int) -> int:
    if not 0 <= residue < modulus or modulus <= 0:
        raise ValueError("invalid residue or modulus")
    return residue if residue <= modulus // 2 else residue - modulus


def rotations(word: str) -> tuple[str, ...]:
    return tuple(word[offset:] + word[:offset] for offset in range(len(word)))


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def max_rss_bytes() -> int:
    value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return value if sys.platform == "darwin" else value * 1024


def _checkpoint(
    path: Path,
    *,
    status: str,
    phase: str,
    rows_complete: int,
    roots: int,
    fibers: int,
    cuts: int,
    channels: int,
    false_zeros: int,
    current_row: tuple[int, int] | None,
    current_profile: int,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "phase": phase,
            "rows_complete": rows_complete,
            "root_records": roots,
            "fiber_records": fibers,
            "cuts_complete": cuts,
            "channel_records": channels,
            "false_zero_records": false_zeros,
            "current_row": current_row,
            "current_profile": current_profile,
            "max_rss_bytes": max_rss_bytes(),
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _validate_rows() -> None:
    for row in ROWS:
        if not (0 < row.z < row.u):
            raise ArithmeticError("row is outside 0 < z < u")
        if math.gcd(row.n, row.u) != 1 or row.determinant <= 1:
            raise ArithmeticError("row is not positive and coprime")
        if row.profiles * row.n != math.comb(row.n, row.u):
            raise ArithmeticError("Catalan necklace count is not integral")


def _load_pinned_bridges(path: Path) -> dict[tuple[int, int], set[tuple[int, ...]]]:
    expected = {(row.n, row.u): row for row in ROWS}
    result = {key: set() for key in expected}
    row_records = Counter()
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"n", "u", "z", "denominator", "bridge"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("profile input schema mismatch")
        for record in reader:
            key = int(record["n"]), int(record["u"])
            if key not in expected:
                raise ArithmeticError(f"unexpected pinned row {key}")
            row = expected[key]
            if int(record["z"]) != row.z or int(record["denominator"]) != row.determinant:
                raise ArithmeticError("pinned row metadata mismatch")
            bridge = tuple(int(value) for value in json.loads(record["bridge"]))
            if len(bridge) != row.u + 1:
                raise ArithmeticError("pinned bridge length mismatch")
            result[key].add(bridge)
            row_records[key] += 1
    for key, row in expected.items():
        if row_records[key] != row.profiles or len(result[key]) != row.profiles:
            raise ArithmeticError(f"pinned Catalan count mismatch at {key}")
    return result


def _full_channel(
    row: RowSpec,
    pinned: set[tuple[int, ...]],
) -> tuple[tuple[int, ...], dict[int, ChannelValue]]:
    increments = mechanical_increments(row.u, row.z)
    full = enumerate_segment(increments, start_height=0, end_height=0)
    if sum(value.count for value in full.values()) != row.profiles:
        raise ArithmeticError("direct Catalan count mismatch")
    if any(value.count != 1 for value in full.values()):
        raise ArithmeticError("full canonical numerator is not injective")
    if {value.heights for value in full.values()} != pinned:
        raise ArithmeticError("direct bridge set does not match pinned input")
    return increments, full


def _channel_csv_record(
    *,
    row: RowSpec,
    cut: int,
    height: int,
    side: str,
    block_n: int,
    block_u: int,
    determinant: int,
    weight: int,
    values: dict[int, ChannelValue],
) -> tuple[dict[str, object], APStats]:
    stats = ap_stats(values)
    record = {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "cut": cut,
        "height": height,
        "side": side,
        "block_n": block_n,
        "block_u": block_u,
        "determinant": determinant,
        "weight": weight,
        "distinct_values": len(values),
        "path_count": sum(value.count for value in values.values()),
        "minimum": stats.hull.minimum,
        "maximum": stats.hull.maximum,
        "ap_step": stats.hull.step,
        "ap_size": stats.hull.size,
        "ap_run_count": stats.run_count,
        "ap_largest_hole": stats.largest_hole,
        "ap_inflation": f"{stats.inflation:.17g}",
    }
    return record, stats


def _failure_channel_record(
    *,
    row: RowSpec,
    cut: int,
    height: int,
    channel: tuple[dict[int, ChannelValue], dict[int, ChannelValue], int, int, int, int],
) -> dict[str, object]:
    left, right, left_determinant, right_determinant, left_weight, right_weight = channel

    def encode(values: dict[int, ChannelValue]) -> list[dict[str, object]]:
        return [
            {
                "rho": rho,
                "count": value.count,
                "word": value.word,
                "heights": value.heights,
            }
            for rho, value in sorted(values.items())
        ]

    return {
        "schema_version": SCHEMA_VERSION,
        "channel_id": f"{row.n}:{row.u}:{cut}:{height}",
        "n": row.n,
        "u": row.u,
        "D": row.determinant,
        "cut": cut,
        "height": height,
        "left_determinant": left_determinant,
        "right_determinant": right_determinant,
        "left_weight": left_weight,
        "right_weight": right_weight,
        "left_values": encode(left),
        "right_values": encode(right),
    }


def _nearest_update(
    current: tuple[int, tuple[object, ...], dict[str, object]] | None,
    *,
    distance: int,
    tie_key: tuple[object, ...],
    payload: dict[str, object],
) -> tuple[int, tuple[object, ...], dict[str, object]]:
    candidate = distance, tie_key, payload
    return candidate if current is None or candidate[:2] < current[:2] else current


def _root_fibers(  # noqa: C901, PLR0915
    row: RowSpec,
    full: dict[int, ChannelValue],
    *,
    roots_writer: csv.DictWriter,
    roots_handle: TextIO,
    event_handle: TextIO,
    checkpoint_path: Path,
    totals: dict[str, int],
    rows_complete: int,
    command: str,
    session_name: str,
    out: TextIO,
) -> tuple[Counter[int], Counter[int], dict[str, object], dict[str, object]]:
    canonical = Counter()
    rooted = Counter()
    nearest_canonical: tuple[int, tuple[object, ...], dict[str, object]] | None = None
    nearest_rooted: tuple[int, tuple[object, ...], dict[str, object]] | None = None
    heartbeat_at = time.monotonic()
    for profile_index, (rho, value) in enumerate(sorted(full.items()), start=1):
        word_rotations = rotations(value.word)
        if len(set(word_rotations)) != row.n:
            raise ArithmeticError("canonical word is not primitive")
        for rotation, rotated_word in enumerate(word_rotations):
            rotated_rho = numerator(rotated_word)
            residue = rotated_rho % row.determinant
            roots_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": row.n,
                    "u": row.u,
                    "profile_index": profile_index,
                    "rotation": rotation,
                    "rho": rotated_rho,
                    "residue": residue,
                }
            )
            rooted[residue] += 1
            totals["roots"] += 1
            distance = abs(centered_residue(residue, row.determinant))
            root_payload = {
                "kind": "rooted_nearest",
                "n": row.n,
                "u": row.u,
                "D": row.determinant,
                "profile_index": profile_index,
                "rotation": rotation,
                "canonical_word": value.word,
                "rotated_word": rotated_word,
                "rho": rotated_rho,
                "residue": residue,
                "centered_residue": centered_residue(residue, row.determinant),
            }
            nearest_rooted = _nearest_update(
                nearest_rooted,
                distance=distance,
                tie_key=(residue, profile_index, rotation),
                payload=root_payload,
            )
            if rotation == 0:
                if rotated_rho != rho:
                    raise ArithmeticError("canonical rotation numerator mismatch")
                canonical[residue] += 1
                canonical_payload = {
                    "kind": "canonical_nearest",
                    "n": row.n,
                    "u": row.u,
                    "D": row.determinant,
                    "profile_index": profile_index,
                    "word": value.word,
                    "gaps": value.gaps,
                    "heights": value.heights,
                    "rho": rho,
                    "residue": residue,
                    "centered_residue": centered_residue(residue, row.determinant),
                }
                nearest_canonical = _nearest_update(
                    nearest_canonical,
                    distance=distance,
                    tie_key=(residue, profile_index),
                    payload=canonical_payload,
                )
        now = time.monotonic()
        if profile_index % 1000 == 0 or now - heartbeat_at >= 3:
            roots_handle.flush()
            _checkpoint(
                checkpoint_path,
                status="running",
                phase="rooted_fibers",
                rows_complete=rows_complete,
                roots=totals["roots"],
                fibers=totals["fibers"],
                cuts=totals["cuts"],
                channels=totals["channels"],
                false_zeros=totals["false_zeros"],
                current_row=(row.n, row.u),
                current_profile=profile_index,
                command=command,
                session_name=session_name,
            )
            print(
                f"[heartbeat] row=({row.n},{row.u}) phase=roots "
                f"profiles={profile_index}/{row.profiles} roots={totals['roots']}",
                file=out,
                flush=True,
            )
            heartbeat_at = now
    roots_handle.flush()
    if sum(canonical.values()) != row.profiles:
        raise ArithmeticError("canonical fiber total mismatch")
    if sum(rooted.values()) != math.comb(row.n, row.u):
        raise ArithmeticError("rooted fiber total mismatch")
    if nearest_canonical is None or nearest_rooted is None:
        raise ArithmeticError("nearest-target witness is missing")
    _write_json_line(
        event_handle,
        {
            "event": "rooted_fibers_complete",
            "time": time.time(),
            "n": row.n,
            "u": row.u,
            "rooted_words": sum(rooted.values()),
            "occupied_fibers": len(rooted),
        },
    )
    return canonical, rooted, nearest_canonical[2], nearest_rooted[2]


def _write_fibers(
    row: RowSpec,
    canonical: Counter[int],
    rooted: Counter[int],
    *,
    writer: csv.DictWriter,
    handle: TextIO,
    totals: dict[str, int],
) -> None:
    for residue in sorted(rooted):
        writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "n": row.n,
                "u": row.u,
                "residue": residue,
                "rooted_multiplicity": rooted[residue],
                "canonical_multiplicity": canonical[residue],
            }
        )
        totals["fibers"] += 1
    handle.flush()


def _temporal_row(  # noqa: C901, PLR0915
    row: RowSpec,
    increments: Sequence[int],
    full: dict[int, ChannelValue],
    *,
    channels_writer: csv.DictWriter,
    channels_handle: TextIO,
    cuts_writer: csv.DictWriter,
    cuts_handle: TextIO,
    false_handle: TextIO,
    failure_handle: TextIO,
    event_handle: TextIO,
    totals: dict[str, int],
    prior_controls: set[tuple[int, int, int, int, int]],
    out: TextIO,
) -> dict[str, object]:
    target_min = max(1, -(-(min(full)) // row.determinant))
    target_max = max(full) // row.determinant
    targets = tuple(range(target_min, target_max + 1))
    row_false_states = 0
    row_false_channels = 0
    row_channel_records = 0
    row_max_runs = 0
    row_max_hole = 0
    row_max_inflation = 1.0
    row_min_margin: int | None = None
    failure_channels_written: set[tuple[int, int]] = set()
    for cut in range(1, row.u):
        channels, _ = _cut_channels(row, cut, increments, full)
        cut_false_states = 0
        cut_false_channels = 0
        cut_channel_records = 0
        cut_max_size = 1
        cut_max_runs = 1
        cut_max_hole = 0
        cut_max_inflation = 1.0
        cut_min_margin: int | None = None
        for height, channel in sorted(channels.items()):
            left, right, left_determinant, right_determinant, left_weight, right_weight = channel
            left_n = cut + sum(increments[:cut]) - height
            right_n = row.n - left_n
            for side, block_n, block_u, determinant, weight, values in (
                ("left", left_n, cut, left_determinant, left_weight, left),
                ("right", right_n, row.u - cut, right_determinant, right_weight, right),
            ):
                record, stats = _channel_csv_record(
                    row=row,
                    cut=cut,
                    height=height,
                    side=side,
                    block_n=block_n,
                    block_u=block_u,
                    determinant=determinant,
                    weight=weight,
                    values=values,
                )
                channels_writer.writerow(record)
                totals["channels"] += 1
                row_channel_records += 1
                cut_channel_records += 1
                cut_max_size = max(cut_max_size, stats.hull.size)
                cut_max_runs = max(cut_max_runs, stats.run_count)
                cut_max_hole = max(cut_max_hole, stats.largest_hole)
                cut_max_inflation = max(cut_max_inflation, stats.inflation)
        channels_handle.flush()
        for x in targets:
            exact_zero = x * row.determinant in full
            target_false = False
            for height, channel in sorted(channels.items()):
                left, right, left_determinant, right_determinant, left_weight, right_weight = channel
                left_defects = tuple(rho - x * left_determinant for rho in left)
                right_defects = tuple(rho - x * right_determinant for rho in right)
                left_hull = ProgressionHull.from_values(left_defects)
                right_hull = ProgressionHull.from_values(right_defects)
                ap_pair = progression_zero(left_hull, right_hull, left_weight, right_weight)
                if ap_pair is None or exact_zero:
                    continue
                target_false = True
                nearest = _exact_nearest(
                    left,
                    right,
                    x=x,
                    left_determinant=left_determinant,
                    right_determinant=right_determinant,
                    left_weight=left_weight,
                    right_weight=right_weight,
                )
                margin = abs(int(nearest["combined_defect"]))
                if margin == 0:
                    raise ArithmeticError("false AP zero has an exact channel zero")
                cut_min_margin = margin if cut_min_margin is None else min(cut_min_margin, margin)
                cut_false_channels += 1
                totals["false_zeros"] += 1
                key = row.n, row.u, cut, height, x
                if key in {(8, 5, 1, 0, 19), (8, 5, 1, 0, 23)}:
                    prior_controls.add(key)
                left_exact = set(left_defects)
                right_exact = set(right_defects)
                _write_json_line(
                    false_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "channel_id": f"{row.n}:{row.u}:{cut}:{height}",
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
                        "nearest_exact": nearest,
                    },
                )
                channel_key = cut, height
                if channel_key not in failure_channels_written:
                    _write_json_line(
                        failure_handle,
                        _failure_channel_record(
                            row=row,
                            cut=cut,
                            height=height,
                            channel=channel,
                        ),
                    )
                    failure_channels_written.add(channel_key)
            cut_false_states += int(target_false)
        totals["cuts"] += 1
        row_false_states += cut_false_states
        row_false_channels += cut_false_channels
        row_max_runs = max(row_max_runs, cut_max_runs)
        row_max_hole = max(row_max_hole, cut_max_hole)
        row_max_inflation = max(row_max_inflation, cut_max_inflation)
        if cut_min_margin is not None:
            row_min_margin = cut_min_margin if row_min_margin is None else min(row_min_margin, cut_min_margin)
        cuts_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "n": row.n,
                "u": row.u,
                "cut": cut,
                "feasible_heights": json.dumps(sorted(channels), separators=(",", ":")),
                "target_states": len(targets),
                "exact_zeros": sum(x * row.determinant in full for x in targets),
                "false_ap_zero_states": cut_false_states,
                "false_ap_zero_channels": cut_false_channels,
                "channel_records": cut_channel_records,
                "max_ap_size": cut_max_size,
                "max_ap_run_count": cut_max_runs,
                "max_ap_largest_hole": cut_max_hole,
                "max_ap_inflation": f"{cut_max_inflation:.17g}",
                "minimum_false_margin": "" if cut_min_margin is None else cut_min_margin,
            }
        )
        cuts_handle.flush()
        _write_json_line(
            event_handle,
            {
                "event": "cut_complete",
                "time": time.time(),
                "n": row.n,
                "u": row.u,
                "cut": cut,
                "false_ap_zero_states": cut_false_states,
                "false_ap_zero_channels": cut_false_channels,
            },
        )
        print(
            f"[cut-complete] row=({row.n},{row.u}) cut={cut}/{row.u - 1} "
            f"false_states={cut_false_states} max_runs={cut_max_runs}",
            file=out,
            flush=True,
        )
    return {
        "cuts": row.u - 1,
        "channel_records": row_channel_records,
        "false_ap_zero_states": row_false_states,
        "false_ap_zero_channels": row_false_channels,
        "max_ap_run_count": row_max_runs,
        "max_ap_largest_hole": row_max_hole,
        "max_ap_inflation": row_max_inflation,
        "minimum_false_margin": row_min_margin,
    }


def _row_record(
    row: RowSpec,
    canonical: Counter[int],
    rooted: Counter[int],
    canonical_witness: dict[str, object],
    rooted_witness: dict[str, object],
    temporal: dict[str, object],
) -> dict[str, object]:
    max_canonical = max(canonical.values())
    max_rooted = max(rooted.values())
    canonical_delta = abs(int(canonical_witness["centered_residue"]))
    rooted_delta = abs(int(rooted_witness["centered_residue"]))
    return {
        "schema_version": SCHEMA_VERSION,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "D": row.determinant,
        "profiles": row.profiles,
        "rooted_words": math.comb(row.n, row.u),
        "occupied_canonical_fibers": len(canonical),
        "occupied_rooted_fibers": len(rooted),
        "canonical_zero_count": canonical[0],
        "rooted_zero_count": rooted[0],
        "max_canonical_multiplicity": max_canonical,
        "max_rooted_multiplicity": max_rooted,
        "max_canonical_residue_count": sum(value == max_canonical for value in canonical.values()),
        "max_rooted_residue_count": sum(value == max_rooted for value in rooted.values()),
        "canonical_delta0": canonical_delta,
        "rooted_delta0": rooted_delta,
        "canonical_delta0_over_D": f"{canonical_delta / row.determinant:.17g}",
        "rooted_delta0_over_D": f"{rooted_delta / row.determinant:.17g}",
        "theta": f"{row.u / row.n:.17g}",
        "epsilon": f"{row.n - row.u * math.log2(3):.17g}",
        "log2_D_over_n": f"{math.log2(row.determinant) / row.n:.17g}",
        "log2_N_over_D_over_n": f"{(math.log2(row.profiles) - math.log2(row.determinant)) / row.n:.17g}",
        **{
            key: "" if value is None else (f"{value:.17g}" if isinstance(value, float) else value)
            for key, value in temporal.items()
        },
    }


def _summary_text(
    *,
    status: str,
    termination: str,
    profiles_path: Path,
    paths: OutputPaths,
    rows_complete: int,
    totals: dict[str, int],
    command: str,
    session_name: str,
) -> str:
    return f"""# EIS Row Transition 01 — Operational Manifest

Status: {status}

Termination: {termination}

## Exact Domain And Counters

- completed pinned rows: {rows_complete}/{len(ROWS)}
- streamed rooted-word records: {totals["roots"]}
- sparse occupied-fiber records: {totals["fibers"]}
- completed temporal cuts: {totals["cuts"]}
- temporal channel records: {totals["channels"]}
- false AP-hull channel/target records: {totals["false_zeros"]}

The exact completed row list and all rowwise counters are in `{paths.rows}`.

## Input

- `{profiles_path}` — SHA-256 `{PROFILE_IDENTITY[0]}`, {PROFILE_IDENTITY[1]} physical lines

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- streamed rooted words: `{paths.roots}`
- complete sparse rooted fibers: `{paths.fibers}`
- temporal channel summaries: `{paths.channels}`
- cut summaries: `{paths.cuts}`
- false AP zeros: `{paths.false_zeros}`
- exact failing channels: `{paths.failure_channels}`
- nearest-target witnesses: `{paths.witnesses}`
- row totals: `{paths.rows}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is an exhaustive finite RT-0 calibration on the completed pinned rows.
It proves no eventual transition, target-specific asymptotic law, or cycle
exclusion beyond any exact finite-row multiplicity criterion stated in the
row table.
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
    _validate_rows()
    if file_identity(profiles_path) != PROFILE_IDENTITY:
        raise ArithmeticError("profile input identity mismatch")
    pinned = _load_pinned_bridges(profiles_path)
    totals = {"roots": 0, "fibers": 0, "cuts": 0, "channels": 0, "false_zeros": 0}
    rows_complete = 0
    status = "running"
    phase = "startup"
    termination = "running"
    started = time.monotonic()
    prior_controls: set[tuple[int, int, int, int, int]] = set()
    with (
        paths.roots.open("x", newline="", encoding="utf-8") as roots_handle,
        paths.fibers.open("x", newline="", encoding="utf-8") as fibers_handle,
        paths.channels.open("x", newline="", encoding="utf-8") as channels_handle,
        paths.cuts.open("x", newline="", encoding="utf-8") as cuts_handle,
        paths.rows.open("x", newline="", encoding="utf-8") as rows_handle,
        paths.false_zeros.open("x", encoding="utf-8") as false_handle,
        paths.failure_channels.open("x", encoding="utf-8") as failure_handle,
        paths.witnesses.open("x", encoding="utf-8") as witness_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        roots_writer = csv.DictWriter(roots_handle, fieldnames=ROOT_FIELDS)
        fibers_writer = csv.DictWriter(fibers_handle, fieldnames=FIBER_FIELDS)
        channels_writer = csv.DictWriter(channels_handle, fieldnames=CHANNEL_FIELDS)
        cuts_writer = csv.DictWriter(cuts_handle, fieldnames=CUT_FIELDS)
        rows_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
        for writer in (roots_writer, fibers_writer, channels_writer, cuts_writer, rows_writer):
            writer.writeheader()
        for handle in (roots_handle, fibers_handle, channels_handle, cuts_handle, rows_handle):
            handle.flush()
        try:
            _write_json_line(event_handle, {"event": "start", "time": time.time(), "command": command})
            _checkpoint(
                paths.checkpoint,
                status=status,
                phase=phase,
                rows_complete=0,
                roots=0,
                fibers=0,
                cuts=0,
                channels=0,
                false_zeros=0,
                current_row=None,
                current_profile=0,
                command=command,
                session_name=session_name,
            )
            for row in ROWS:
                if time.monotonic() - started >= WALL_CEILING_SECONDS or max_rss_bytes() >= RSS_CEILING_BYTES:
                    status = "partial"
                    termination = "resource_ceiling_before_row"
                    break
                phase = "full_channel"
                increments, full = _full_channel(row, pinned[(row.n, row.u)])
                phase = "rooted_fibers"
                canonical, rooted, canonical_witness, rooted_witness = _root_fibers(
                    row,
                    full,
                    roots_writer=roots_writer,
                    roots_handle=roots_handle,
                    event_handle=event_handle,
                    checkpoint_path=paths.checkpoint,
                    totals=totals,
                    rows_complete=rows_complete,
                    command=command,
                    session_name=session_name,
                    out=out,
                )
                phase = "sparse_fibers"
                _write_fibers(
                    row,
                    canonical,
                    rooted,
                    writer=fibers_writer,
                    handle=fibers_handle,
                    totals=totals,
                )
                _write_json_line(witness_handle, canonical_witness)
                _write_json_line(witness_handle, rooted_witness)
                phase = "temporal_channels"
                temporal = _temporal_row(
                    row,
                    increments,
                    full,
                    channels_writer=channels_writer,
                    channels_handle=channels_handle,
                    cuts_writer=cuts_writer,
                    cuts_handle=cuts_handle,
                    false_handle=false_handle,
                    failure_handle=failure_handle,
                    event_handle=event_handle,
                    totals=totals,
                    prior_controls=prior_controls,
                    out=out,
                )
                record = _row_record(row, canonical, rooted, canonical_witness, rooted_witness, temporal)
                rows_writer.writerow(record)
                rows_handle.flush()
                rows_complete += 1
                _write_json_line(event_handle, {"event": "row_complete", "time": time.time(), **record})
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    phase="row_complete",
                    rows_complete=rows_complete,
                    roots=totals["roots"],
                    fibers=totals["fibers"],
                    cuts=totals["cuts"],
                    channels=totals["channels"],
                    false_zeros=totals["false_zeros"],
                    current_row=(row.n, row.u),
                    current_profile=row.profiles,
                    command=command,
                    session_name=session_name,
                )
                print(
                    f"[row-complete] row=({row.n},{row.u}) profiles={row.profiles} "
                    f"root_max={record['max_rooted_multiplicity']} "
                    f"delta0={record['rooted_delta0']} false_ap={record['false_ap_zero_channels']}",
                    file=out,
                    flush=True,
                )
                del canonical, rooted, full
                gc.collect()
            expected_controls = {(8, 5, 1, 0, 19), (8, 5, 1, 0, 23)}
            if rows_complete >= 3 and not expected_controls <= prior_controls:
                raise ArithmeticError("prior AP false-zero controls did not reproduce")
            if status == "running":
                status = "complete"
                termination = "full_pinned_panel_complete"
            _write_json_line(
                event_handle,
                {
                    "event": "complete",
                    "time": time.time(),
                    "status": status,
                    "termination": termination,
                    "rows_complete": rows_complete,
                    **totals,
                },
            )
            _checkpoint(
                paths.checkpoint,
                status=status,
                phase="complete",
                rows_complete=rows_complete,
                roots=totals["roots"],
                fibers=totals["fibers"],
                cuts=totals["cuts"],
                channels=totals["channels"],
                false_zeros=totals["false_zeros"],
                current_row=(ROWS[rows_complete - 1].n, ROWS[rows_complete - 1].u) if rows_complete else None,
                current_profile=ROWS[rows_complete - 1].profiles if rows_complete else 0,
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            _write_json_line(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            _checkpoint(
                paths.checkpoint,
                status="failed",
                phase=phase,
                rows_complete=rows_complete,
                roots=totals["roots"],
                fibers=totals["fibers"],
                cuts=totals["cuts"],
                channels=totals["channels"],
                false_zeros=totals["false_zeros"],
                current_row=None,
                current_profile=0,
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
            rows_complete=rows_complete,
            totals=totals,
            command=command,
            session_name=session_name,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] status={status} termination={termination} rows={rows_complete} "
        f"roots={totals['roots']} fibers={totals['fibers']} false_ap={totals['false_zeros']}",
        file=out,
        flush=True,
    )
    return {"status": status, "termination": termination, "rows": rows_complete, **totals}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_rowtrans_01")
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
