"""Compare integer near-return windows with fixed-row rho frontiers."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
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
from collatz.cycles import boundary_run_pairs, uniform_ab_parity_vector
from collatz.hercher_analysis import run_pair_offset_terms
from tools.probe_floor_cokernel import parse_row, sampled_fixed_row_words
from tools.profile_hercher_integer_windows import discover_paths, profile_paths


@dataclass(frozen=True)
class BaselineRecord:
    """One sampled fixed-row record."""

    floor_ratio: float
    local_minima: int
    max_one_run: int
    max_zero_run: int
    largest_term_share: float


@dataclass(frozen=True)
class IntegerWindowRank:
    """One integer window ranked against a fixed-row baseline."""

    source: Path
    row: tuple[int, int]
    conditional_count: int
    peer_count: int
    floor_ratio: float
    floor_percentile: float
    conditional_floor_percentile: float
    peer_floor_percentile: float
    load: float
    local_minima: int
    local_minima_percentile: float
    max_one_run: int
    max_one_run_percentile: float
    conditional_max_one_run_percentile: float
    max_zero_run: int
    max_zero_run_percentile: float
    conditional_max_zero_run_percentile: float
    largest_term_share: float
    largest_term_share_percentile: float
    conditional_largest_term_share_percentile: float
    residual_density_bits: float


def percentile_leq(sorted_values: tuple[float, ...], value: float) -> float:
    """Return the empirical percentile `P(sample <= value)`."""
    if not sorted_values:
        raise ValueError("cannot rank against an empty baseline")
    lo = 0
    hi = len(sorted_values)
    while lo < hi:
        mid = (lo + hi) // 2
        if sorted_values[mid] <= value:
            lo = mid + 1
        else:
            hi = mid
    return lo / len(sorted_values)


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


def largest_term_share(word: tuple[int, ...]) -> float:
    """Return the largest run-block contribution as a share of rho."""
    terms = run_pair_offset_terms(boundary_run_pairs(word))
    total = sum(terms)
    if total == 0:
        return 0.0
    return max(terms) / total


def baseline_records(
    row: tuple[int, int],
    *,
    samples: int,
    seed: int,
) -> tuple[BaselineRecord, ...]:
    """Return sampled fixed-row baseline records."""
    length, odd_steps = row
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    records = []
    for word in sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng):
        run_pairs = boundary_run_pairs(word)
        records.append(
            BaselineRecord(
                floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
                local_minima=len(run_pairs),
                max_one_run=max(one_run for one_run, _ in run_pairs),
                max_zero_run=max(zero_run for _, zero_run in run_pairs),
                largest_term_share=largest_term_share(word),
            )
        )
    return tuple(records)


def rank_integer_windows(
    paths: tuple[Path, ...],
    *,
    samples: int,
    seed: int,
    row_filter: tuple[int, int] | None,
    m_radius: int,
    k_radius: int,
    ell_radius: int,
    term_radius: float,
) -> tuple[IntegerWindowRank, ...]:
    """Rank saved integer windows against sampled fixed-row baselines."""
    summaries = profile_paths(discover_paths(paths))
    baseline_by_row: dict[tuple[int, int], tuple[BaselineRecord, ...]] = {}
    ranks = []
    for summary in summaries:
        if row_filter is not None and summary.row != row_filter:
            continue
        baseline = baseline_by_row.setdefault(
            summary.row,
            baseline_records(summary.row, samples=samples, seed=seed),
        )
        floor_values = tuple(sorted(record.floor_ratio for record in baseline))
        minima_values = tuple(sorted(float(record.local_minima) for record in baseline))
        max_one_values = tuple(sorted(float(record.max_one_run) for record in baseline))
        max_zero_values = tuple(sorted(float(record.max_zero_run) for record in baseline))
        term_share_values = tuple(sorted(record.largest_term_share for record in baseline))
        for profile in summary.profiles:
            load = float(profile.rational_normalized_odd_load)
            term_share = largest_term_share(profile.window.word)
            conditional = tuple(
                record
                for record in baseline
                if abs(record.local_minima - profile.local_minima) <= m_radius
            )
            if not conditional:
                conditional = baseline
            conditional_floor_values = tuple(
                sorted(record.floor_ratio for record in conditional)
            )
            conditional_max_one_values = tuple(
                sorted(float(record.max_one_run) for record in conditional)
            )
            conditional_max_zero_values = tuple(
                sorted(float(record.max_zero_run) for record in conditional)
            )
            conditional_term_share_values = tuple(
                sorted(record.largest_term_share for record in conditional)
            )
            peers = tuple(
                record
                for record in conditional
                if abs(record.max_one_run - profile.max_one_run) <= k_radius
                and abs(record.max_zero_run - profile.max_zero_run) <= ell_radius
                and abs(record.largest_term_share - term_share) <= term_radius
            )
            if not peers:
                peers = conditional
            peer_floor_values = tuple(sorted(record.floor_ratio for record in peers))
            ranks.append(
                IntegerWindowRank(
                    source=summary.source,
                    row=summary.row,
                    conditional_count=len(conditional),
                    peer_count=len(peers),
                    floor_ratio=profile.window.floor_ratio,
                    floor_percentile=percentile_leq(
                        floor_values,
                        profile.window.floor_ratio,
                    ),
                    conditional_floor_percentile=percentile_leq(
                        conditional_floor_values,
                        profile.window.floor_ratio,
                    ),
                    peer_floor_percentile=percentile_leq(
                        peer_floor_values,
                        profile.window.floor_ratio,
                    ),
                    load=load,
                    local_minima=profile.local_minima,
                    local_minima_percentile=percentile_leq(
                        minima_values,
                        float(profile.local_minima),
                    ),
                    max_one_run=profile.max_one_run,
                    max_one_run_percentile=percentile_leq(
                        max_one_values,
                        float(profile.max_one_run),
                    ),
                    conditional_max_one_run_percentile=percentile_leq(
                        conditional_max_one_values,
                        float(profile.max_one_run),
                    ),
                    max_zero_run=profile.max_zero_run,
                    max_zero_run_percentile=percentile_leq(
                        max_zero_values,
                        float(profile.max_zero_run),
                    ),
                    conditional_max_zero_run_percentile=percentile_leq(
                        conditional_max_zero_values,
                        float(profile.max_zero_run),
                    ),
                    largest_term_share=term_share,
                    largest_term_share_percentile=percentile_leq(
                        term_share_values,
                        term_share,
                    ),
                    conditional_largest_term_share_percentile=percentile_leq(
                        conditional_term_share_values,
                        term_share,
                    ),
                    residual_density_bits=profile.residual_density_bits,
                )
            )
    return tuple(ranks)


def source_text(path: Path) -> str:
    """Return compact source path."""
    return path.as_posix().removeprefix("tmp/integer_near_cycles/")


def print_rank_summary(ranks: tuple[IntegerWindowRank, ...]) -> None:
    """Print rank summaries grouped by source and row."""
    print("# Hercher-Rho Integer Admissibility Rank Probe")
    print()
    print(
        "| source | row | windows | cond n | peer n | floor | floor pct | "
        "cond floor pct | peer floor pct | load | "
        "m | m pct | term share | term pct | cond term pct | max k pct | "
        "cond max k pct | max ell pct | cond max ell pct | resid bits |"
    )
    print(
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    by_key: dict[tuple[Path, tuple[int, int]], list[IntegerWindowRank]] = {}
    for rank in ranks:
        by_key.setdefault((rank.source, rank.row), []).append(rank)
    for (source, row), items in sorted(by_key.items(), key=lambda item: (item[0][1], item[0][0])):
        term_percentile = format_range(
            range_summary(item.largest_term_share_percentile for item in items)
        )
        conditional_term_percentile = format_range(
            range_summary(item.conditional_largest_term_share_percentile for item in items)
        )
        print(
            f"| `{source_text(source)}` | ({row[0]},{row[1]}) | {len(items)} | "
            f"{format_range(range_summary(item.conditional_count for item in items), 1)} | "
            f"{format_range(range_summary(item.peer_count for item in items), 1)} | "
            f"{format_range(range_summary(item.floor_ratio for item in items))} | "
            f"{format_range(range_summary(item.floor_percentile for item in items))} | "
            f"{format_range(range_summary(item.conditional_floor_percentile for item in items))} | "
            f"{format_range(range_summary(item.peer_floor_percentile for item in items))} | "
            f"{format_range(range_summary(item.load for item in items))} | "
            f"{format_range(range_summary(item.local_minima for item in items), 1)} | "
            f"{format_range(range_summary(item.local_minima_percentile for item in items))} | "
            f"{format_range(range_summary(item.largest_term_share for item in items))} | "
            f"{term_percentile} | "
            f"{conditional_term_percentile} | "
            f"{format_range(range_summary(item.max_one_run_percentile for item in items))} | "
            f"{format_range(range_summary(
                item.conditional_max_one_run_percentile for item in items
            ))} | "
            f"{format_range(range_summary(item.max_zero_run_percentile for item in items))} | "
            f"{format_range(range_summary(
                item.conditional_max_zero_run_percentile for item in items
            ))} | "
            f"{format_range(range_summary(item.residual_density_bits for item in items))} |"
        )


def main() -> None:
    """Run the integer admissibility rank probe."""
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path, default=[Path("tmp/integer_near_cycles")])
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260529)
    parser.add_argument("--row", type=parse_row, default=None)
    parser.add_argument("--m-radius", type=int, default=2)
    parser.add_argument("--k-radius", type=int, default=2)
    parser.add_argument("--ell-radius", type=int, default=1)
    parser.add_argument("--term-radius", type=float, default=0.05)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.m_radius < 0:
        raise SystemExit("--m-radius must be non-negative")
    if args.k_radius < 0:
        raise SystemExit("--k-radius must be non-negative")
    if args.ell_radius < 0:
        raise SystemExit("--ell-radius must be non-negative")
    if args.term_radius < 0:
        raise SystemExit("--term-radius must be non-negative")
    ranks = rank_integer_windows(
        tuple(args.paths),
        samples=args.samples,
        seed=args.seed,
        row_filter=args.row,
        m_radius=args.m_radius,
        k_radius=args.k_radius,
        ell_radius=args.ell_radius,
        term_radius=args.term_radius,
    )
    if not ranks:
        raise SystemExit("no integer windows found")
    print_rank_summary(ranks)


if __name__ == "__main__":
    main()
