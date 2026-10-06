"""Probe Knight/Christoffel structure in integer near-return windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import inf, log2
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    cyclic_rotations,
    uniform_ab_parity_vector,
)
from collatz.hercher_analysis import run_pair_offset_terms
from tools.probe_floor_cokernel import parse_row, sampled_fixed_row_words
from tools.profile_parity_cylinders import profile_cylinder
from tools.rescore_integer_near_cycle_frontiers import (
    RescoredWindow,
    parse_saved_records,
    rescore_record,
)


@dataclass(frozen=True)
class KnightPanelRecord:
    """One word measured against the high-cycle/Christoffel diagnostics."""

    word: tuple[int, ...]
    row: tuple[int, int]
    floor_ratio: float | None
    relative_gap: float | None
    christoffel_distance: int
    christoffel_distance_share: float
    reverse_distance: int
    reverse_distance_share: float
    forward_return_bits: float
    reverse_return_bits: float
    reverse_return_delta: float


@dataclass(frozen=True)
class RankedWindow:
    """One saved integer window ranked against a sampled fixed-row baseline."""

    source: Path
    record: KnightPanelRecord
    baseline_count: int
    christoffel_distance_percentile: float
    reverse_distance_percentile: float
    forward_return_percentile: float
    reverse_delta_percentile: float


def cyclic_hamming_distance(
    word: tuple[int, ...],
    target: tuple[int, ...],
) -> int:
    """Return the minimum Hamming distance over cyclic rotations of target."""
    if len(word) != len(target):
        raise ValueError("words must have the same length")
    return min(
        sum(left != right for left, right in zip(word, rotation, strict=True))
        for rotation in cyclic_rotations(target)
    )


def return_bits(word: tuple[int, ...]) -> float:
    """Return nearest-cylinder return bits for a word."""
    gap = profile_cylinder(word, radius=1).best_relative_gap
    if gap == 0:
        return inf
    return -log2(float(gap))


def panel_record(
    word: tuple[int, ...],
    *,
    floor_ratio: float | None = None,
    relative_gap: float | None = None,
) -> KnightPanelRecord:
    """Return Knight-facing diagnostics for one fixed-row word."""
    row = (len(word), sum(word))
    christoffel = canonical_parity_vector(uniform_ab_parity_vector(*row))
    canonical_word = canonical_parity_vector(word)
    reversed_word = tuple(reversed(canonical_word))
    christoffel_distance = cyclic_hamming_distance(canonical_word, christoffel)
    reverse_distance = cyclic_hamming_distance(canonical_word, reversed_word)
    forward = return_bits(canonical_word)
    reverse = return_bits(reversed_word)
    reverse_delta = 0.0 if forward == inf and reverse == inf else reverse - forward
    return KnightPanelRecord(
        word=canonical_word,
        row=row,
        floor_ratio=floor_ratio,
        relative_gap=relative_gap,
        christoffel_distance=christoffel_distance,
        christoffel_distance_share=christoffel_distance / len(word),
        reverse_distance=reverse_distance,
        reverse_distance_share=reverse_distance / len(word),
        forward_return_bits=forward,
        reverse_return_bits=reverse,
        reverse_return_delta=reverse_delta,
    )


def percentile_leq(sorted_values: tuple[float, ...], value: float) -> float:
    """Return empirical percentile `P(sample <= value)`."""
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


def baseline_records(
    row: tuple[int, int],
    *,
    samples: int,
    seed: int,
) -> tuple[KnightPanelRecord, ...]:
    """Return sampled fixed-row baseline records."""
    rng = random.Random(seed)
    length, odd_steps = row
    return tuple(
        panel_record(word)
        for word in sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)
    )


def discover_windows(paths: tuple[Path, ...]) -> tuple[tuple[Path, RescoredWindow], ...]:
    """Return rescored positive-denominator windows from files/directories."""
    discovered = []
    for path in paths:
        if path.is_dir():
            discovered.extend(sorted(path.glob("*.md")))
        elif path.exists():
            discovered.append(path)
    windows = []
    for path in discovered:
        for saved in parse_saved_records(path):
            window = rescore_record(saved)
            if window is not None:
                windows.append((path, window))
    return tuple(windows)


def rank_windows(
    windows: tuple[tuple[Path, RescoredWindow], ...],
    *,
    samples: int,
    seed: int,
    row_filter: tuple[int, int] | None,
) -> tuple[RankedWindow, ...]:
    """Rank saved windows against row-matched sampled baselines."""
    baseline_by_row: dict[tuple[int, int], tuple[KnightPanelRecord, ...]] = {}
    ranked = []
    for source, window in windows:
        if row_filter is not None and window.row != row_filter:
            continue
        record = panel_record(
            window.word,
            floor_ratio=window.floor_ratio,
            relative_gap=window.relative_gap,
        )
        baseline = baseline_by_row.setdefault(
            record.row,
            baseline_records(record.row, samples=samples, seed=seed),
        )
        christoffel_distances = tuple(
            sorted(item.christoffel_distance_share for item in baseline)
        )
        reverse_distances = tuple(sorted(item.reverse_distance_share for item in baseline))
        forward_returns = tuple(sorted(item.forward_return_bits for item in baseline))
        reverse_deltas = tuple(sorted(item.reverse_return_delta for item in baseline))
        ranked.append(
            RankedWindow(
                source=source,
                record=record,
                baseline_count=len(baseline),
                christoffel_distance_percentile=percentile_leq(
                    christoffel_distances,
                    record.christoffel_distance_share,
                ),
                reverse_distance_percentile=percentile_leq(
                    reverse_distances,
                    record.reverse_distance_share,
                ),
                forward_return_percentile=percentile_leq(
                    forward_returns,
                    record.forward_return_bits,
                ),
                reverse_delta_percentile=percentile_leq(
                    reverse_deltas,
                    record.reverse_return_delta,
                ),
            )
        )
    return tuple(ranked)


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def mean(values: tuple[float, ...]) -> float:
    """Return arithmetic mean."""
    if not values:
        raise ValueError("cannot average empty values")
    return sum(values) / len(values)


def pearson(xs: Iterable[float], ys: Iterable[float]) -> float | None:
    """Return Pearson correlation, or None for degenerate inputs."""
    x_values = tuple(float(value) for value in xs)
    y_values = tuple(float(value) for value in ys)
    if len(x_values) != len(y_values):
        raise ValueError("correlation inputs must have equal length")
    if len(x_values) < 2:
        return None
    x_mean = mean(x_values)
    y_mean = mean(y_values)
    x_centered = tuple(value - x_mean for value in x_values)
    y_centered = tuple(value - y_mean for value in y_values)
    x_norm = sum(value * value for value in x_centered)
    y_norm = sum(value * value for value in y_centered)
    if x_norm == 0 or y_norm == 0:
        return None
    return sum(
        left * right for left, right in zip(x_centered, y_centered, strict=True)
    ) / (x_norm * y_norm) ** 0.5


def format_corr(value: float | None) -> str:
    """Format a possibly-degenerate correlation."""
    if value is None:
        return "-"
    return f"{value:.3f}"


def source_text(path: Path) -> str:
    """Return compact source path."""
    return path.as_posix().removeprefix("tmp/integer_near_cycles/")


def print_rank_summary(ranked: tuple[RankedWindow, ...]) -> None:
    """Print grouped Knight near-frontier summaries."""
    print("# Knight/Christoffel Near-Frontier Probe")
    print()
    print(
        "| source | row | windows | baseline | floor | gap | dist C | dist C pct | "
        "rev dist | rev dist pct | fwd ret | fwd ret pct | rev ret | rev-fwd | "
        "rev delta pct |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    by_key: dict[tuple[Path, tuple[int, int]], list[RankedWindow]] = {}
    for item in ranked:
        by_key.setdefault((item.source, item.record.row), []).append(item)
    for (source, row), items in sorted(by_key.items(), key=lambda item: (item[0][1], item[0][0])):
        records = [item.record for item in items]
        print(
            f"| `{source_text(source)}` | ({row[0]},{row[1]}) | {len(items)} | "
            f"{items[0].baseline_count} | "
            f"{format_range(range_summary(record.floor_ratio or 0.0 for record in records))} | "
            f"{format_range(range_summary(record.relative_gap or 0.0 for record in records))} | "
            f"{format_range(range_summary(
                record.christoffel_distance_share for record in records
            ))} | "
            f"{format_range(range_summary(
                item.christoffel_distance_percentile for item in items
            ))} | "
            f"{format_range(range_summary(record.reverse_distance_share for record in records))} | "
            f"{format_range(range_summary(item.reverse_distance_percentile for item in items))} | "
            f"{format_range(range_summary(record.forward_return_bits for record in records))} | "
            f"{format_range(range_summary(item.forward_return_percentile for item in items))} | "
            f"{format_range(range_summary(record.reverse_return_bits for record in records))} | "
            f"{format_range(range_summary(record.reverse_return_delta for record in records))} | "
            f"{format_range(range_summary(item.reverse_delta_percentile for item in items))} |"
        )


def print_correlation_summary(ranked: tuple[RankedWindow, ...]) -> None:
    """Print within-cohort correlations for the Knight panel."""
    print()
    print("## Correlations")
    print()
    print(
        "| source | row | windows | floor~dist C | floor~rev dist | "
        "dist C~rev dist | floor~rev-C |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|")
    by_key: dict[tuple[Path, tuple[int, int]], list[RankedWindow]] = {}
    for item in ranked:
        by_key.setdefault((item.source, item.record.row), []).append(item)
    for (source, row), items in sorted(by_key.items(), key=lambda item: (item[0][1], item[0][0])):
        records = [item.record for item in items]
        floors = tuple(record.floor_ratio or 0.0 for record in records)
        christoffel = tuple(record.christoffel_distance_share for record in records)
        reverse = tuple(record.reverse_distance_share for record in records)
        reverse_minus_christoffel = tuple(
            record.reverse_distance_share - record.christoffel_distance_share
            for record in records
        )
        print(
            f"| `{source_text(source)}` | ({row[0]},{row[1]}) | {len(items)} | "
            f"{format_corr(pearson(floors, christoffel))} | "
            f"{format_corr(pearson(floors, reverse))} | "
            f"{format_corr(pearson(christoffel, reverse))} | "
            f"{format_corr(pearson(floors, reverse_minus_christoffel))} |"
        )


def largest_block_term_share(word: tuple[int, ...]) -> float:
    """Return largest run-block contribution as a share of rho."""
    terms = run_pair_offset_terms(boundary_run_pairs(word))
    total = sum(terms)
    if total == 0:
        return 0.0
    return max(terms) / total


def print_block_contrast_summary(ranked: tuple[RankedWindow, ...]) -> None:
    """Print correlations between Knight contrast and block features."""
    print()
    print("## Block Contrast")
    print()
    print(
        "| source | row | windows | contrast~floor | contrast~m | "
        "contrast~max k | contrast~max ell | contrast~term share |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    by_key: dict[tuple[Path, tuple[int, int]], list[RankedWindow]] = {}
    for item in ranked:
        by_key.setdefault((item.source, item.record.row), []).append(item)
    for (source, row), items in sorted(by_key.items(), key=lambda item: (item[0][1], item[0][0])):
        contrasts = tuple(
            item.reverse_distance_percentile - item.christoffel_distance_percentile
            for item in items
        )
        floors = tuple(item.record.floor_ratio or 0.0 for item in items)
        run_pairs = tuple(boundary_run_pairs(item.record.word) for item in items)
        local_minima = tuple(float(len(pairs)) for pairs in run_pairs)
        max_k = tuple(float(max(one_run for one_run, _zero_run in pairs)) for pairs in run_pairs)
        max_ell = tuple(float(max(zero_run for _one_run, zero_run in pairs)) for pairs in run_pairs)
        term_share = tuple(largest_block_term_share(item.record.word) for item in items)
        print(
            f"| `{source_text(source)}` | ({row[0]},{row[1]}) | {len(items)} | "
            f"{format_corr(pearson(contrasts, floors))} | "
            f"{format_corr(pearson(contrasts, local_minima))} | "
            f"{format_corr(pearson(contrasts, max_k))} | "
            f"{format_corr(pearson(contrasts, max_ell))} | "
            f"{format_corr(pearson(contrasts, term_share))} |"
        )


def print_detail_rows(ranked: tuple[RankedWindow], *, limit: int) -> None:
    """Print the strongest individual Christoffel/reversal percentile contrasts."""
    print()
    print("## Strongest Reverse-minus-Christoffel Percentile Contrasts")
    print()
    print(
        "| source | row | floor | dist C | dist C pct | rev dist | rev dist pct | "
        "pct gap | raw gap | return bits | word |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    ordered = sorted(
        ranked,
        key=lambda item: (
            item.reverse_distance_percentile - item.christoffel_distance_percentile,
            item.record.floor_ratio or 0.0,
        ),
        reverse=True,
    )
    for item in ordered[:limit]:
        record = item.record
        word = "".join(str(bit) for bit in record.word)
        if len(word) > 64:
            word = word[:64] + "..."
        print(
            f"| `{source_text(item.source)}` | ({record.row[0]},{record.row[1]}) | "
            f"{(record.floor_ratio or 0.0):.3f} | "
            f"{record.christoffel_distance_share:.3f} | "
            f"{item.christoffel_distance_percentile:.3f} | "
            f"{record.reverse_distance_share:.3f} | "
            f"{item.reverse_distance_percentile:.3f} | "
            f"{item.reverse_distance_percentile - item.christoffel_distance_percentile:.3f} | "
            f"{record.reverse_distance_share - record.christoffel_distance_share:.3f} | "
            f"{record.forward_return_bits:.3f} | `{word}` |"
        )


def main() -> None:
    """Run Knight near-frontier diagnostics."""
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", type=Path, default=[Path("tmp/integer_near_cycles")])
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260529)
    parser.add_argument("--row", type=parse_row, default=None)
    parser.add_argument("--details", type=int, default=0)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    ranked = rank_windows(
        discover_windows(tuple(args.paths)),
        samples=args.samples,
        seed=args.seed,
        row_filter=args.row,
    )
    if not ranked:
        raise SystemExit("no integer windows found")
    print_rank_summary(ranked)
    print_correlation_summary(ranked)
    print_block_contrast_summary(ranked)
    if args.details > 0:
        print_detail_rows(ranked, limit=args.details)


if __name__ == "__main__":
    main()
