"""Compare high-rho fixed-row profiles with integer-realized windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, min_rho, uniform_ab_parity_vector
from tools.probe_floor_cokernel import parse_row
from tools.profile_hercher_integer_windows import profile_paths
from tools.profile_run_block_bridge import BlockBridgeRecord, block_bridge_record, select_words


@dataclass(frozen=True)
class BridgeCohortSummary:
    """Shared summary fields for one Hercher-rho bridge cohort."""

    label: str
    count: int
    floor_range: tuple[float, float, float]
    rho_ratio_range: tuple[float, float, float]
    load_range: tuple[float, float, float]
    local_minima_range: tuple[float, float, float]
    max_one_run_range: tuple[float, float, float]
    max_zero_run_range: tuple[float, float, float]
    residual_density_range: tuple[float, float, float]
    term_share_range: tuple[float, float, float] | None


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max for a non-empty iterable."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize an empty cohort")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def summarize_fixed_records(
    label: str,
    records: tuple[BlockBridgeRecord, ...],
) -> BridgeCohortSummary:
    """Summarize exact or sampled fixed-row block records."""
    return BridgeCohortSummary(
        label=label,
        count=len(records),
        floor_range=range_summary(record.floor_ratio for record in records),
        rho_ratio_range=range_summary(record.min_rho_ratio for record in records),
        load_range=range_summary(record.reciprocal_load for record in records),
        local_minima_range=range_summary(record.local_minima for record in records),
        max_one_run_range=range_summary(record.max_one_run for record in records),
        max_zero_run_range=range_summary(record.max_zero_run for record in records),
        residual_density_range=range_summary(record.residual_density_bits for record in records),
        term_share_range=range_summary(record.largest_block_term_share for record in records),
    )


def summarize_integer_profiles(
    label: str,
    row: tuple[int, int],
    paths: tuple[Path, ...],
) -> BridgeCohortSummary | None:
    """Summarize saved integer near-return profiles for one row."""
    profiles = tuple(
        profile
        for summary in profile_paths(paths)
        if summary.row == row
        for profile in summary.profiles
    )
    if not profiles:
        return None
    return BridgeCohortSummary(
        label=label,
        count=len(profiles),
        floor_range=range_summary(profile.window.floor_ratio for profile in profiles),
        rho_ratio_range=range_summary(profile.window.floor_ratio for profile in profiles),
        load_range=range_summary(
            float(profile.rational_normalized_odd_load) for profile in profiles
        ),
        local_minima_range=range_summary(profile.local_minima for profile in profiles),
        max_one_run_range=range_summary(profile.max_one_run for profile in profiles),
        max_zero_run_range=range_summary(profile.max_zero_run for profile in profiles),
        residual_density_range=range_summary(profile.residual_density_bits for profile in profiles),
        term_share_range=None,
    )


def print_summary(row: tuple[int, int], summaries: tuple[BridgeCohortSummary, ...]) -> None:
    """Print bridge cohort summary table."""
    length, odd_steps = row
    print(f"# Hercher-Rho Bridge Cohorts: row=({length},{odd_steps})")
    print()
    print(
        "| cohort | count | floor/rho-min | load | m | max k | max ell | "
        "resid/2^n bits | term share |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        term_share = (
            "-"
            if summary.term_share_range is None
            else format_range(summary.term_share_range)
        )
        print(
            f"| {summary.label} | {summary.count} | "
            f"{format_range(summary.rho_ratio_range)} | "
            f"{format_range(summary.load_range)} | "
            f"{format_range(summary.local_minima_range, 1)} | "
            f"{format_range(summary.max_one_run_range, 1)} | "
            f"{format_range(summary.max_zero_run_range, 1)} | "
            f"{format_range(summary.residual_density_range)} | "
            f"{term_share} |"
        )


def main() -> None:
    """Run the bridge cohort comparison."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, default=(65, 41))
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260524)
    parser.add_argument("--top", type=int, default=50)
    parser.add_argument("--integer-report", action="append", type=Path, default=[])
    parser.add_argument("--primitive-only", action="store_true", default=True)
    args = parser.parse_args()

    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    length, odd_steps = args.row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive cycle denominator")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    ab_min_rho = min_rho(ab_word)
    _source, words = select_words(
        length=length,
        odd_steps=odd_steps,
        samples=args.samples,
        seed=args.seed,
        primitive_only=args.primitive_only,
    )
    records = tuple(
        block_bridge_record(
            word,
            denominator=denominator,
            ab_weight=ab_weight,
            ab_min_rho=ab_min_rho,
        )
        for word in words
    )
    top_records = tuple(
        sorted(records, key=lambda record: record.min_rho_ratio, reverse=True)[: args.top]
    )
    summaries = [
        summarize_fixed_records("fixed-row sample", records),
        summarize_fixed_records(f"top {len(top_records)} rho-min", top_records),
    ]
    if args.integer_report:
        integer_summary = summarize_integer_profiles(
            "integer windows",
            args.row,
            tuple(args.integer_report),
        )
        if integer_summary is not None:
            summaries.append(integer_summary)
    print_summary(args.row, tuple(summaries))


if __name__ == "__main__":
    main()
