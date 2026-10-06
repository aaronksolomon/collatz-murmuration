"""Summarize closure entry-barrier records into candidate theorem frontiers.

The entry-barrier theorem target is naturally conditional:

    high floor and low Green loss => small row-scale entry deficit.

This utility reads records from ``probe_closure_entry_barrier.py`` and reports,
for selected floor/Green thresholds, the largest observed entry deficit and
smallest cap margin in each row/group.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class EntryRecord:
    """One entry-barrier record."""

    row: tuple[int, int]
    cap_bits: int
    group: str
    source: str
    floor_ratio: float
    green_loss_bits: float
    min_entry_bits: float
    entry_deficit_bits: float
    cap_margin_bits: float
    low_entry_root_count: int


@dataclass(frozen=True)
class FrontierSummary:
    """One conditional entry-frontier summary."""

    row: tuple[int, int]
    cap_bits: int
    group: str
    floor_min: float
    green_max: float
    total: int
    passing: int
    deficit_q50: float
    deficit_q90: float
    deficit_top: float
    cap_margin_min: float
    floor_top: float
    lowest_entry_source: str


def parse_float(value: str) -> float:
    """Parse a float, allowing missing values."""
    return float(value) if value else float("nan")


def read_records(paths: tuple[Path, ...]) -> tuple[EntryRecord, ...]:
    """Read one or more entry-barrier record CSVs."""
    records: list[EntryRecord] = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                records.append(
                    EntryRecord(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        cap_bits=int(row["cap_bits"]),
                        group=row["group"],
                        source=row["source"],
                        floor_ratio=parse_float(row["floor_ratio"]),
                        green_loss_bits=parse_float(row["green_loss_bits"]),
                        min_entry_bits=parse_float(row["min_entry_bits"]),
                        entry_deficit_bits=parse_float(row["entry_deficit_bits"]),
                        cap_margin_bits=parse_float(row["cap_margin_bits"]),
                        low_entry_root_count=int(row["low_entry_root_count"]),
                    )
                )
    return tuple(records)


def finite_sorted(values: tuple[float, ...]) -> tuple[float, ...]:
    """Return sorted finite values."""
    return tuple(sorted(value for value in values if isfinite(value)))


def q(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    ordered = finite_sorted(values)
    if not ordered:
        return float("nan")
    return ordered[round(fraction * (len(ordered) - 1))]


def max_finite(values: tuple[float, ...]) -> float:
    """Return maximum finite value."""
    ordered = finite_sorted(values)
    return float("nan") if not ordered else ordered[-1]


def min_finite(values: tuple[float, ...]) -> float:
    """Return minimum finite value."""
    ordered = finite_sorted(values)
    return float("nan") if not ordered else ordered[0]


def summarize_one(
    records: tuple[EntryRecord, ...],
    *,
    row: tuple[int, int],
    cap_bits: int,
    group: str,
    floor_min: float,
    green_max: float,
) -> FrontierSummary:
    """Summarize one conditional frontier cell."""
    selected = tuple(
        record
        for record in records
        if record.row == row and record.cap_bits == cap_bits and record.group == group
    )
    passing = tuple(
        record
        for record in selected
        if record.floor_ratio >= floor_min and record.green_loss_bits <= green_max
    )
    lowest_entry = min(
        passing,
        key=lambda record: (record.min_entry_bits, -record.floor_ratio, record.green_loss_bits),
        default=None,
    )
    deficits = tuple(record.entry_deficit_bits for record in passing)
    cap_margins = tuple(record.cap_margin_bits for record in passing)
    return FrontierSummary(
        row=row,
        cap_bits=cap_bits,
        group=group,
        floor_min=floor_min,
        green_max=green_max,
        total=len(selected),
        passing=len(passing),
        deficit_q50=float("nan") if not passing else median(finite_sorted(deficits)),
        deficit_q90=q(deficits, 0.9),
        deficit_top=max_finite(deficits),
        cap_margin_min=min_finite(cap_margins),
        floor_top=max_finite(tuple(record.floor_ratio for record in passing)),
        lowest_entry_source="" if lowest_entry is None else lowest_entry.source,
    )


def summarize(
    records: tuple[EntryRecord, ...],
    *,
    floor_thresholds: tuple[float, ...],
    green_thresholds: tuple[float, ...],
) -> tuple[FrontierSummary, ...]:
    """Return all conditional frontier summaries."""
    keys = sorted({(record.row, record.cap_bits, record.group) for record in records})
    summaries = []
    for row, cap_bits, group in keys:
        for floor_min in floor_thresholds:
            for green_max in green_thresholds:
                summaries.append(
                    summarize_one(
                        records,
                        row=row,
                        cap_bits=cap_bits,
                        group=group,
                        floor_min=floor_min,
                        green_max=green_max,
                    )
                )
    return tuple(summaries)


def fmt(value: float) -> str:
    """Format compact float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def print_summary(summaries: tuple[FrontierSummary, ...]) -> None:
    """Print Markdown summary."""
    print("# Closure Entry Frontier")
    print()
    print(
        "| row | cap | group | f min | G max | pass/total | "
        "deficit q50/q90/top | cap margin min | floor top | lowest-entry source |"
    )
    print("|---:|---:|---|---:|---:|---:|---:|---:|---:|---|")
    for item in summaries:
        if item.passing == 0:
            continue
        print(
            f"| ({item.row[0]},{item.row[1]}) | {item.cap_bits} | `{item.group}` | "
            f"{item.floor_min:g} | {item.green_max:g} | {item.passing}/{item.total} | "
            f"{fmt(item.deficit_q50)}/{fmt(item.deficit_q90)}/{fmt(item.deficit_top)} | "
            f"{fmt(item.cap_margin_min)} | {fmt(item.floor_top)} | "
            f"`{item.lowest_entry_source}` |"
        )


def write_summary(path: Path, summaries: tuple[FrontierSummary, ...]) -> None:
    """Write summary CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "floor_min",
        "green_max",
        "total",
        "passing",
        "deficit_q50",
        "deficit_q90",
        "deficit_top",
        "cap_margin_min",
        "floor_top",
        "lowest_entry_source",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in summaries:
            writer.writerow(
                (
                    item.row[0],
                    item.row[1],
                    item.cap_bits,
                    item.group,
                    f"{item.floor_min:.17g}",
                    f"{item.green_max:.17g}",
                    item.total,
                    item.passing,
                    f"{item.deficit_q50:.17g}",
                    f"{item.deficit_q90:.17g}",
                    f"{item.deficit_top:.17g}",
                    f"{item.cap_margin_min:.17g}",
                    f"{item.floor_top:.17g}",
                    item.lowest_entry_source,
                )
            )


def parse_float_tuple(values: list[float] | None, default: tuple[float, ...]) -> tuple[float, ...]:
    """Return CLI float tuple with defaults."""
    return tuple(values) if values is not None else default


def main() -> None:
    """Run the frontier summarizer."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-csv", action="append", type=Path, required=True)
    parser.add_argument("--floor-min", action="append", type=float)
    parser.add_argument("--green-max", action="append", type=float)
    parser.add_argument("--summary-csv", type=Path)
    args = parser.parse_args()

    records = read_records(tuple(args.record_csv))
    summaries = summarize(
        records,
        floor_thresholds=parse_float_tuple(args.floor_min, (0.5, 0.7, 0.9)),
        green_thresholds=parse_float_tuple(args.green_max, (1.0, 1.5, 2.0)),
    )
    print_summary(summaries)
    if args.summary_csv is not None:
        write_summary(args.summary_csv, summaries)


if __name__ == "__main__":
    main()
