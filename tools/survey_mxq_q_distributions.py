"""Survey q-value distributions in pressure-ranked mx+q rows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import gzip
import random
from collections import Counter
from dataclasses import dataclass
from math import log2
from pathlib import Path
from statistics import mean
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.classify_primitive_cycles import is_primitive_word
from tools.probe_low_q_mxq_random import (
    CandidateRow,
    build_candidate_rows,
    q_abs_for_word,
    random_fixed_row_word,
)


@dataclass(frozen=True)
class RowDistribution:
    """q-distribution summary for one sampled row."""

    row: CandidateRow
    tested: int
    min_q: int | None
    mean_log2_q: float | None
    threshold_counts: tuple[tuple[int, int], ...]


@dataclass(frozen=True)
class MultiplierDistribution:
    """Aggregated q-distribution summary for one multiplier."""

    multiplier: int
    row_count: int
    tested: int
    q_values: tuple[int, ...]
    rows: tuple[RowDistribution, ...]
    threshold_counts: tuple[tuple[int, int], ...]


def quantile(sorted_values: tuple[float, ...], probability: float) -> float | None:
    """Return an interpolated quantile from sorted values."""
    if not sorted_values:
        return None
    if not 0 <= probability <= 1:
        raise ValueError("probability must be in [0, 1]")
    if len(sorted_values) == 1:
        return sorted_values[0]
    position = probability * (len(sorted_values) - 1)
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    fraction = position - lower
    return sorted_values[lower] * (1 - fraction) + sorted_values[upper] * fraction


def optional_float_text(value: float | None, *, digits: int = 2) -> str:
    """Return table text for an optional float."""
    return "-" if value is None else f"{value:.{digits}f}"


def optional_int_text(value: int | None) -> str:
    """Return table text for an optional int."""
    return "-" if value is None else str(value)


def sample_row_distribution(
    row: CandidateRow,
    *,
    row_rank: int,
    samples: int,
    rng: random.Random,
    thresholds: tuple[int, ...],
    q_writer: csv.DictWriter[str] | None = None,
) -> tuple[RowDistribution, tuple[int, ...]]:
    """Sample one row and return row summary plus q values."""
    q_values: list[int] = []
    attempts = 0
    while attempts < samples:
        attempts += 1
        word = random_fixed_row_word(row.length, row.odd_steps, rng)
        if not is_primitive_word(word):
            continue
        q_abs, _absorbed = q_abs_for_word(word, row)
        q_values.append(q_abs)
        if q_writer is not None:
            q_writer.writerow(
                {
                    "multiplier": row.multiplier,
                    "row_rank": row_rank,
                    "length": row.length,
                    "odd_steps": row.odd_steps,
                    "denominator": row.denominator,
                    "pressure": f"{row.pressure:.17g}",
                    "sample_index": len(q_values),
                    "q_abs": q_abs,
                    "log2_q": f"{log2(q_abs):.17g}",
                }
            )

    log_values = [log2(value) for value in q_values]
    threshold_counts = tuple(
        (threshold, sum(value <= threshold for value in q_values))
        for threshold in thresholds
    )
    return (
        RowDistribution(
            row=row,
            tested=len(q_values),
            min_q=min(q_values) if q_values else None,
            mean_log2_q=mean(log_values) if log_values else None,
            threshold_counts=threshold_counts,
        ),
        tuple(q_values),
    )


def survey_multiplier(
    *,
    multiplier: int,
    max_length: int,
    min_length: int,
    pressure_offset: int,
    rows_per_multiplier: int,
    samples_per_row: int,
    seed: int,
    thresholds: tuple[int, ...],
    q_writer: csv.DictWriter[str] | None = None,
) -> MultiplierDistribution:
    """Survey pressure-ranked rows for one multiplier."""
    rows = build_candidate_rows(
        max_multiplier=multiplier,
        multipliers=(multiplier,),
        max_length=max_length,
        max_offset=pressure_offset,
        min_length=min_length,
        offset_sign="positive",
    )[:rows_per_multiplier]
    rng = random.Random(seed + 1000003 * multiplier)
    row_summaries: list[RowDistribution] = []
    q_values: list[int] = []
    for row_rank, row in enumerate(rows, start=1):
        summary, row_q_values = sample_row_distribution(
            row,
            row_rank=row_rank,
            samples=samples_per_row,
            rng=rng,
            thresholds=thresholds,
            q_writer=q_writer,
        )
        row_summaries.append(summary)
        q_values.extend(row_q_values)
    threshold_counts = tuple(
        (threshold, sum(value <= threshold for value in q_values))
        for threshold in thresholds
    )
    return MultiplierDistribution(
        multiplier=multiplier,
        row_count=len(rows),
        tested=len(q_values),
        q_values=tuple(q_values),
        rows=tuple(row_summaries),
        threshold_counts=threshold_counts,
    )


def print_multiplier_summary(
    results: tuple[MultiplierDistribution, ...],
    thresholds: tuple[int, ...],
) -> None:
    """Print aggregate distribution summary."""
    print("## Aggregate q Distribution\n")
    header = (
        "| m | rows | sampled words | min q | mean log2 q | "
        "p01 | p05 | p10 | p25 | p50 | p75 | p90 | p95 | p99 | "
        + " | ".join(f"q<={threshold}" for threshold in thresholds)
        + " |"
    )
    print(header)
    print(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:"
        + "|---:" * len(thresholds)
        + "|"
    )
    for result in results:
        log_values = tuple(sorted(log2(value) for value in result.q_values))
        threshold_parts = [str(count) for _threshold, count in result.threshold_counts]
        print(
            f"| {result.multiplier} | {result.row_count} | {result.tested} | "
            f"{optional_int_text(min(result.q_values) if result.q_values else None)} | "
            f"{optional_float_text(mean(log_values) if log_values else None)} | "
            f"{optional_float_text(quantile(log_values, 0.01))} | "
            f"{optional_float_text(quantile(log_values, 0.05))} | "
            f"{optional_float_text(quantile(log_values, 0.10))} | "
            f"{optional_float_text(quantile(log_values, 0.25))} | "
            f"{optional_float_text(quantile(log_values, 0.50))} | "
            f"{optional_float_text(quantile(log_values, 0.75))} | "
            f"{optional_float_text(quantile(log_values, 0.90))} | "
            f"{optional_float_text(quantile(log_values, 0.95))} | "
            f"{optional_float_text(quantile(log_values, 0.99))} | "
            + " | ".join(threshold_parts)
            + " |"
        )
    print()


def print_best_rows(
    results: tuple[MultiplierDistribution, ...],
    thresholds: tuple[int, ...],
    top: int,
) -> None:
    """Print best sampled rows per multiplier."""
    print("## Best Sampled Rows By Multiplier\n")
    for result in results:
        print(f"### m={result.multiplier}\n")
        threshold_header = " | ".join(f"q<={threshold}" for threshold in thresholds)
        print(
            "| rank | n | u | D | pressure | tested | min q | mean log2 q | "
            f"{threshold_header} |"
        )
        print("|---:|---:|---:|---:|---:|---:|---:|---:" + "|---:" * len(thresholds) + "|")
        ordered = sorted(
            result.rows,
            key=lambda item: (
                item.min_q if item.min_q is not None else 10**100,
                item.mean_log2_q if item.mean_log2_q is not None else float("inf"),
                -item.row.length,
            ),
        )
        for rank, item in enumerate(ordered[:top], start=1):
            row = item.row
            threshold_parts = [str(count) for _threshold, count in item.threshold_counts]
            print(
                f"| {rank} | {row.length} | {row.odd_steps} | {row.denominator} | "
                f"{row.pressure:.3e} | {item.tested} | {optional_int_text(item.min_q)} | "
                f"{optional_float_text(item.mean_log2_q)} | "
                + " | ".join(threshold_parts)
                + " |"
            )
        print()


def print_length_histograms(
    results: tuple[MultiplierDistribution, ...],
    thresholds: tuple[int, ...],
) -> None:
    """Print threshold hit counts by multiplier and length."""
    print("## Threshold Counts By Length\n")
    for result in results:
        print(f"### m={result.multiplier}\n")
        by_length: dict[int, Counter[int]] = {}
        for row in result.rows:
            counts = Counter({threshold: count for threshold, count in row.threshold_counts})
            if any(counts.values()):
                by_length.setdefault(row.row.length, Counter()).update(counts)
        print("| n | " + " | ".join(f"q<={threshold}" for threshold in thresholds) + " |")
        print("|---:" + "|---:" * len(thresholds) + "|")
        for length in sorted(by_length):
            counts = by_length[length]
            count_text = " | ".join(str(counts[threshold]) for threshold in thresholds)
            print(f"| {length} | {count_text} |")
        print()


def parse_thresholds(text: str) -> tuple[int, ...]:
    """Parse comma-separated thresholds."""
    values = tuple(int(part.strip()) for part in text.split(",") if part.strip())
    if not values or any(value <= 0 for value in values):
        raise argparse.ArgumentTypeError("thresholds must be positive integers")
    return tuple(sorted(set(values)))


def open_text_output(path: Path) -> TextIO:
    """Open a plain or gzipped text output path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix == ".gz":
        return gzip.open(path, "wt", newline="")
    return path.open("w", newline="")


def q_value_fieldnames() -> tuple[str, ...]:
    """Return raw q-value CSV field names."""
    return (
        "multiplier",
        "row_rank",
        "length",
        "odd_steps",
        "denominator",
        "pressure",
        "sample_index",
        "q_abs",
        "log2_q",
    )


def main() -> None:
    """Run q-distribution survey."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--multiplier", action="append", type=int, required=True)
    parser.add_argument("--max-length", type=int, default=100)
    parser.add_argument("--min-length", type=int, default=25)
    parser.add_argument("--pressure-offset", type=int, default=999)
    parser.add_argument("--rows-per-multiplier", type=int, default=200)
    parser.add_argument("--samples-per-row", type=int, default=5000)
    parser.add_argument(
        "--thresholds",
        type=parse_thresholds,
        default=parse_thresholds("25,299,999"),
    )
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--top-rows", type=int, default=20)
    parser.add_argument("--q-values-csv", type=Path)
    args = parser.parse_args()

    multipliers = tuple(args.multiplier)
    if any(multiplier <= 0 or multiplier % 2 == 0 for multiplier in multipliers):
        raise SystemExit("--multiplier values must be positive odd integers")
    if args.q_values_csv is None:
        results = tuple(
            survey_multiplier(
                multiplier=multiplier,
                max_length=args.max_length,
                min_length=args.min_length,
                pressure_offset=args.pressure_offset,
                rows_per_multiplier=args.rows_per_multiplier,
                samples_per_row=args.samples_per_row,
                seed=args.seed,
                thresholds=args.thresholds,
                q_writer=None,
            )
            for multiplier in multipliers
        )
    else:
        with open_text_output(args.q_values_csv) as handle:
            writer = csv.DictWriter(handle, fieldnames=q_value_fieldnames())
            writer.writeheader()
            results = tuple(
                survey_multiplier(
                    multiplier=multiplier,
                    max_length=args.max_length,
                    min_length=args.min_length,
                    pressure_offset=args.pressure_offset,
                    rows_per_multiplier=args.rows_per_multiplier,
                    samples_per_row=args.samples_per_row,
                    seed=args.seed,
                    thresholds=args.thresholds,
                    q_writer=writer,
                )
                for multiplier in multipliers
            )

    print("# mx+q q-Distribution Survey\n")
    print(
        f"- multipliers: `{multipliers}`\n"
        f"- row selection: top `{args.rows_per_multiplier}` pressure-ranked rows per multiplier "
        f"using `q<={args.pressure_offset}` divisors\n"
        f"- bounds: `{args.min_length}<=n<={args.max_length}`\n"
        f"- samples per row: `{args.samples_per_row}`, seed: `{args.seed}`\n"
        f"- thresholds: `{args.thresholds}`"
    )
    if args.q_values_csv is not None:
        print(f"- raw q values: `{args.q_values_csv}`")
    print()
    print_multiplier_summary(results, args.thresholds)
    print_best_rows(results, args.thresholds, top=args.top_rows)
    print_length_histograms(results, args.thresholds)


if __name__ == "__main__":
    main()
