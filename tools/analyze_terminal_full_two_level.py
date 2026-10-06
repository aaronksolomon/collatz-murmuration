#!/usr/bin/env python3
"""Audit two-level orbit structure in terminal-full transversal census rows."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from datetime import date
from pathlib import Path
from typing import Iterable

CSV_FIELDS = [
    "source_csv",
    "source_stage",
    "m",
    "N",
    "d",
    "u",
    "tau",
    "z",
    "t",
    "z_divisible_by_2m",
    "t_equals_N_minus_1",
    "candidate_primitive",
    "audit_matches_orientation",
    "least_period",
    "column_two_level",
    "column_two_level_diff_2",
    "column_high_interval",
    "column_low_levels",
    "column_high_levels",
    "column_high_lengths",
    "high_length_set",
    "column_words",
]


def _least_period(values: tuple[int, ...]) -> int:
    u = len(values)
    for period in range(1, u):
        if u % period == 0 and all(values[index] == values[(index + period) % u] for index in range(u)):
            return period
    return u


def _orbit_indices(u: int, tau: int, residue: int, n: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n))


def _is_cyclic_interval(indices: set[int], n: int) -> bool:
    if len(indices) in (0, n):
        return True
    for start in range(n):
        for length in range(1, n):
            candidate = {(start + offset) % n for offset in range(length)}
            if candidate == indices:
                return True
    return False


def _bool(value: str) -> bool:
    return value == "True"


def _iter_input_rows(paths: Iterable[Path]) -> Iterable[tuple[Path, dict[str, str]]]:
    for path in paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if row.get("candidate_g") and row["candidate_g"] != "[]":
                    yield path, row


def _audit_row(path: Path, row: dict[str, str]) -> dict[str, object]:
    g = tuple(int(value) for value in json.loads(row["candidate_g"]))
    m = int(row["m"])
    n = int(row["N"])
    u = int(row["u"])
    tau = int(row["tau"])
    z = sum(g)
    columns = [[g[index] for index in _orbit_indices(u, tau, residue, n)] for residue in range(m)]

    low_levels: list[int] = []
    high_levels: list[int] = []
    high_lengths: list[int] = []
    column_two_level = True
    column_diff_2 = True
    column_interval = True
    for column in columns:
        values = sorted(set(column))
        if len(values) > 2:
            column_two_level = False
            column_diff_2 = False
            column_interval = False
            low_levels.append(values[0])
            high_levels.append(values[-1])
            high_lengths.append(sum(value == values[-1] for value in column))
            continue
        low = values[0]
        high = values[-1]
        low_levels.append(low)
        high_levels.append(high)
        if len(values) == 2 and high - low != 2:
            column_diff_2 = False
        high_set = {index for index, value in enumerate(column) if value == high}
        high_lengths.append(len(high_set))
        if not _is_cyclic_interval(high_set, n):
            column_interval = False

    z_divisible = z % (2 * m) == 0
    t_value = z // (2 * m) if z_divisible else ""
    return {
        "source_csv": str(path),
        "source_stage": row["stage"],
        "m": m,
        "N": n,
        "d": int(row["d"]),
        "u": u,
        "tau": tau,
        "z": z,
        "t": t_value,
        "z_divisible_by_2m": z_divisible,
        "t_equals_N_minus_1": bool(z_divisible and t_value == n - 1),
        "candidate_primitive": _bool(row["candidate_primitive"]),
        "audit_matches_orientation": _bool(row["audit_matches_orientation"]),
        "least_period": _least_period(g),
        "column_two_level": column_two_level,
        "column_two_level_diff_2": column_diff_2,
        "column_high_interval": column_interval,
        "column_low_levels": json.dumps(low_levels),
        "column_high_levels": json.dumps(high_levels),
        "column_high_lengths": json.dumps(high_lengths),
        "high_length_set": json.dumps(sorted(set(high_lengths))),
        "column_words": json.dumps(columns),
    }


def _write_summary(output_md: Path, output_csv: Path, rows: list[dict[str, object]]) -> None:
    stage_counts = Counter(str(row["source_stage"]) for row in rows)
    stage_n_counts = Counter((str(row["source_stage"]), int(row["N"])) for row in rows)
    full_rows = [row for row in rows if row["source_stage"] == "aperiodic_constant_B_full_plateau_survivor"]
    imprimitive_rows = [row for row in rows if row["source_stage"] == "valid_imprimitive"]
    pre_rows = [row for row in rows if row["source_stage"] == "aperiodic_constant_B_pre_plateau_survivor"]

    def count(rows_in: list[dict[str, object]], key: str) -> int:
        return sum(1 for row in rows_in if bool(row[key]))

    lines = [
        "# Terminal-Full Two-Level Orbit Audit",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- rows analyzed: `{len(rows)}`",
        "",
        "## Stage Counts",
        "",
        "```text",
        *[f"{key}: {stage_counts[key]}" for key in sorted(stage_counts)],
        "```",
        "",
        "## Stage / N Counts",
        "",
        "```text",
        *[f"{key}: {stage_n_counts[key]}" for key in sorted(stage_n_counts)],
        "```",
        "",
        "## Structural Checks",
        "",
        "```text",
        f"full survivors: {len(full_rows)}",
        f"full with z divisible by 2m: {count(full_rows, 'z_divisible_by_2m')}",
        f"full with t=N-1: {count(full_rows, 't_equals_N_minus_1')}",
        f"full with two-level columns: {count(full_rows, 'column_two_level')}",
        f"full with two-level diff 2: {count(full_rows, 'column_two_level_diff_2')}",
        f"full with cyclic interval highs: {count(full_rows, 'column_high_interval')}",
        f"imprimitive controls: {len(imprimitive_rows)}",
        f"imprimitive with t=N-1: {count(imprimitive_rows, 't_equals_N_minus_1')}",
        f"pre-plateau survivors: {len(pre_rows)}",
        f"pre-plateau with t=N-1: {count(pre_rows, 't_equals_N_minus_1')}",
        "```",
    ]
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    start = time.monotonic()
    last = start
    with args.output_csv.open("w", newline="") as output_handle:
        writer = csv.DictWriter(output_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        output_handle.flush()
        for path, input_row in _iter_input_rows(args.input_csv):
            row = _audit_row(path, input_row)
            rows.append(row)
            writer.writerow(row)
            output_handle.flush()
            now = time.monotonic()
            if len(rows) % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(f"PROGRESS analyzed={len(rows)} elapsed={now - start:.2f}s", flush=True)
                last = now
    _write_summary(args.output_md, args.output_csv, rows)
    print("=" * 72, flush=True)
    print(f"Rows analyzed: {len(rows)}", flush=True)
    print(f"Wrote CSV:     {args.output_csv}", flush=True)
    print(f"Wrote summary: {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, nargs="+", required=True)
    parser.add_argument("--output-csv", type=Path, required=True)
    parser.add_argument("--output-md", type=Path, required=True)
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    return parser.parse_args()


def main() -> None:
    run(_parse_args())


if __name__ == "__main__":
    main()
