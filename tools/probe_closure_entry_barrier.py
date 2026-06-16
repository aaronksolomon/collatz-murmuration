"""Probe the closure-cocycle entry barrier for AB-like word classes.

This is a Gate 1 companion to ``probe_closure_cocycle_local_response.py``.
It uses the same exact rooted closure scorer, but makes cylinder entry the
primary observable:

- minimum positive entry bits ``min_j log2 R_j``;
- row-scale entry deficit ``n - min_entry_bits``;
- cap margin ``min_entry_bits - B``;
- retained floor and Green loss by source class.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_closure_cocycle_local_response import (
    ProbeRecord,
    generated_records,
    read_word_csvs,
)
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class EntrySummary:
    """Summary of one source group under the entry-barrier observable."""

    row: tuple[int, int]
    cap_bits: int
    group: str
    count: int
    floor_top: float
    floor_q90: float
    green_q50: float
    green_q90: float
    min_entry_min: float
    min_entry_q10: float
    min_entry_q50: float
    entry_deficit_q50: float
    entry_deficit_top: float
    cap_margin_min: float
    low_entry_records: int


def parse_int_tuple(values: list[int] | None, default: tuple[int, ...]) -> tuple[int, ...]:
    """Return CLI integer tuple with a default."""
    return tuple(values) if values is not None else default


def finite_values(values: tuple[float, ...]) -> tuple[float, ...]:
    """Return finite values in sorted order."""
    return tuple(sorted(value for value in values if isfinite(value)))


def quantile(values: tuple[float, ...], q: float) -> float:
    """Return nearest-rank quantile for an already finite sample."""
    ordered = finite_values(values)
    if not ordered:
        return float("nan")
    return ordered[round(q * (len(ordered) - 1))]


def top(values: tuple[float, ...]) -> float:
    """Return max finite value."""
    ordered = finite_values(values)
    return float("nan") if not ordered else ordered[-1]


def bottom(values: tuple[float, ...]) -> float:
    """Return min finite value."""
    ordered = finite_values(values)
    return float("nan") if not ordered else ordered[0]


def q50(values: tuple[float, ...]) -> float:
    """Return median finite value."""
    ordered = finite_values(values)
    return float("nan") if not ordered else median(ordered)


def summarize_group(
    records: tuple[ProbeRecord, ...],
    *,
    row: tuple[int, int],
    cap_bits: int,
    group: str,
) -> EntrySummary:
    """Summarize one row/group."""
    selected = tuple(
        record
        for record in records
        if record.row == row and record.cap_bits == cap_bits and record.group == group
    )
    deficits = tuple(row[0] - record.min_entry_bits for record in selected)
    cap_margins = tuple(record.min_entry_bits - cap_bits for record in selected)
    return EntrySummary(
        row=row,
        cap_bits=cap_bits,
        group=group,
        count=len(selected),
        floor_top=top(tuple(record.floor_ratio for record in selected)),
        floor_q90=quantile(tuple(record.floor_ratio for record in selected), 0.9),
        green_q50=q50(tuple(record.green_loss_bits for record in selected)),
        green_q90=quantile(tuple(record.green_loss_bits for record in selected), 0.9),
        min_entry_min=bottom(tuple(record.min_entry_bits for record in selected)),
        min_entry_q10=quantile(tuple(record.min_entry_bits for record in selected), 0.1),
        min_entry_q50=q50(tuple(record.min_entry_bits for record in selected)),
        entry_deficit_q50=q50(deficits),
        entry_deficit_top=top(deficits),
        cap_margin_min=bottom(cap_margins),
        low_entry_records=sum(1 for record in selected if record.low_entry_root_count > 0),
    )


def summarize(records: tuple[ProbeRecord, ...]) -> tuple[EntrySummary, ...]:
    """Return all row/group summaries."""
    keys = sorted({(record.row, record.cap_bits, record.group) for record in records})
    return tuple(
        summarize_group(records, row=row, cap_bits=cap_bits, group=group)
        for row, cap_bits, group in keys
    )


def write_records(path: Path, records: tuple[ProbeRecord, ...]) -> None:
    """Write entry-focused record CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "source",
        "floor_ratio",
        "green_loss_bits",
        "min_entry_bits",
        "entry_deficit_bits",
        "cap_margin_bits",
        "low_entry_root_count",
        "best_all_k_bits",
        "best_all_residue_bits",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.group,
                    record.source,
                    f"{record.floor_ratio:.17g}",
                    f"{record.green_loss_bits:.17g}",
                    f"{record.min_entry_bits:.17g}",
                    f"{record.row[0] - record.min_entry_bits:.17g}",
                    f"{record.min_entry_bits - record.cap_bits:.17g}",
                    record.low_entry_root_count,
                    f"{record.best_all_k_bits:.17g}",
                    f"{record.best_all_residue_bits:.17g}",
                )
            )


def write_summary(path: Path, summaries: tuple[EntrySummary, ...]) -> None:
    """Write entry-focused summary CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "group",
        "count",
        "floor_top",
        "floor_q90",
        "green_q50",
        "green_q90",
        "min_entry_min",
        "min_entry_q10",
        "min_entry_q50",
        "entry_deficit_q50",
        "entry_deficit_top",
        "cap_margin_min",
        "low_entry_records",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for summary in summaries:
            writer.writerow(
                (
                    summary.row[0],
                    summary.row[1],
                    summary.cap_bits,
                    summary.group,
                    summary.count,
                    f"{summary.floor_top:.17g}",
                    f"{summary.floor_q90:.17g}",
                    f"{summary.green_q50:.17g}",
                    f"{summary.green_q90:.17g}",
                    f"{summary.min_entry_min:.17g}",
                    f"{summary.min_entry_q10:.17g}",
                    f"{summary.min_entry_q50:.17g}",
                    f"{summary.entry_deficit_q50:.17g}",
                    f"{summary.entry_deficit_top:.17g}",
                    f"{summary.cap_margin_min:.17g}",
                    summary.low_entry_records,
                )
            )


def fmt(value: float) -> str:
    """Format compact finite float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def print_summary(summaries: tuple[EntrySummary, ...]) -> None:
    """Print compact Markdown summary."""
    print("# Closure Entry-Barrier Probe")
    print()
    print(
        "| row | cap | group | count | floor top/q90 | Green q50/q90 | "
        "entry bits min/q10/q50 | deficit q50/top | cap margin min | low-entry records |"
    )
    print("|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    for item in summaries:
        print(
            f"| ({item.row[0]},{item.row[1]}) | {item.cap_bits} | `{item.group}` | "
            f"{item.count} | {fmt(item.floor_top)}/{fmt(item.floor_q90)} | "
            f"{fmt(item.green_q50)}/{fmt(item.green_q90)} | "
            f"{fmt(item.min_entry_min)}/{fmt(item.min_entry_q10)}/{fmt(item.min_entry_q50)} | "
            f"{fmt(item.entry_deficit_q50)}/{fmt(item.entry_deficit_top)} | "
            f"{fmt(item.cap_margin_min)} | {item.low_entry_records} |"
        )


def main() -> None:
    """Run the entry-barrier probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--max-h2", type=int)
    parser.add_argument("--skip-h2", action="store_true")
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=0)
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--word-csv", action="append", type=Path)
    parser.add_argument("--word-group", default="csv")
    parser.add_argument("--seed", type=int, default=20260616)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    args = parser.parse_args()

    all_records = []
    imported_sources = read_word_csvs(tuple(args.word_csv or ()), group=args.word_group)
    for row in args.row:
        all_records.extend(
            generated_records(
                row,
                cap_bits=args.cap_bits,
                max_h2=args.max_h2,
                skip_h2=args.skip_h2,
                swap_depths=parse_int_tuple(args.swap_depth, ()),
                samples_per_depth=args.samples_per_depth,
                random_samples=args.random_samples,
                imported_sources=imported_sources,
                seed=args.seed,
                progress_every=args.progress_every,
            )
        )
    records = tuple(all_records)
    summaries = summarize(records)
    print_summary(summaries)
    if args.record_csv is not None:
        write_records(args.record_csv, records)
    if args.summary_csv is not None:
        write_summary(args.summary_csv, summaries)


if __name__ == "__main__":
    main()
