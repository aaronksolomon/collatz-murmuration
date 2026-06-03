"""Test whether Hercher-like filters suppress block-contribution concentration."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, cycle_denominator, uniform_ab_parity_vector
from collatz.hercher_analysis import (
    normalized_odd_reciprocal_load,
    parity_from_run_pairs,
    run_pair_offset_terms,
)
from tools.probe_cycle_obstructions import primitive_period
from tools.probe_floor_cokernel import as_word, exact_necklaces, parse_row, sampled_fixed_row_words


@dataclass(frozen=True)
class DiffusionFilterRecord:
    """One word with Hercher-shape fields and diffusion outcomes."""

    word: tuple[int, ...]
    local_minima: int
    max_one_run: int
    max_zero_run: int
    reciprocal_load: float
    floor_ratio: float
    top_block_share: float
    effective_ratio: float


@dataclass(frozen=True)
class CohortSummary:
    """Summary of one filter cohort."""

    label: str
    count: int
    local_minima: str
    max_one_run: str
    max_zero_run: str
    reciprocal_load: str
    floor_ratio: str
    effective_ratio: str
    top_block_share: str


def range_text(values: Iterable[float], *, digits: int = 3) -> str:
    """Return min/median/max text for values."""
    ordered = sorted(values)
    if not ordered:
        return "-"
    return f"{ordered[0]:.{digits}f}/{median(ordered):.{digits}f}/{ordered[-1]:.{digits}f}"


def quantile(values: Iterable[float], fraction: float) -> float:
    """Return a simple nearest-rank quantile."""
    if not 0 <= fraction <= 1:
        raise ValueError("fraction must be between 0 and 1")
    ordered = sorted(values)
    if not ordered:
        raise ValueError("cannot compute quantile of empty values")
    index = round(fraction * (len(ordered) - 1))
    return ordered[index]


def block_term_shares(run_pairs: tuple[tuple[int, int], ...]) -> tuple[float, ...]:
    """Return sorted block contribution shares."""
    terms = run_pair_offset_terms(run_pairs)
    total = sum(terms)
    if total <= 0:
        return ()
    return tuple(sorted((term / total for term in terms), reverse=True))


def effective_block_ratio(run_pairs: tuple[tuple[int, int], ...]) -> float:
    """Return inverse-Simpson effective block count normalized by local minima."""
    shares = block_term_shares(run_pairs)
    if not shares:
        return 0.0
    effective = 1 / sum(share * share for share in shares)
    return effective / len(shares)


def record_for_word(
    word: tuple[int, ...],
    *,
    ab_weight: float,
) -> DiffusionFilterRecord:
    """Return Hercher-shape and diffusion fields for one word."""
    run_pairs = boundary_run_pairs(word)
    if not run_pairs:
        raise ValueError("word must contain both one-runs and zero-runs")
    rooted = parity_from_run_pairs(run_pairs)
    shares = block_term_shares(run_pairs)
    return DiffusionFilterRecord(
        word=rooted,
        local_minima=len(run_pairs),
        max_one_run=max(one_run for one_run, _zero_run in run_pairs),
        max_zero_run=max(zero_run for _one_run, zero_run in run_pairs),
        reciprocal_load=float(normalized_odd_reciprocal_load(rooted)),
        floor_ratio=minimum_reciprocal_prefix_weight(rooted) / ab_weight,
        top_block_share=shares[0],
        effective_ratio=effective_block_ratio(run_pairs),
    )


def select_records(
    *,
    row: tuple[int, int],
    samples: int,
    seed: int,
    primitive_only: bool,
) -> tuple[str, tuple[DiffusionFilterRecord, ...]]:
    """Return records for a fixed row."""
    length, odd_steps = row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive cycle denominator")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    if samples:
        rng = random.Random(seed)
        source = f"sampled {samples} seed={seed}"
        words = sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng)
    else:
        source = "exact necklaces"
        words = exact_necklaces(length, odd_steps, primitive_only=primitive_only)
    records = []
    seen = set()
    for word in words:
        if primitive_only and primitive_period(word) != len(word):
            continue
        record = record_for_word(word, ab_weight=ab_weight)
        if record.word in seen:
            continue
        seen.add(record.word)
        records.append(record)
    return source, tuple(records)


def summarize(label: str, records: tuple[DiffusionFilterRecord, ...]) -> CohortSummary:
    """Summarize one cohort."""
    return CohortSummary(
        label=label,
        count=len(records),
        local_minima=range_text((record.local_minima for record in records), digits=1),
        max_one_run=range_text((record.max_one_run for record in records), digits=1),
        max_zero_run=range_text((record.max_zero_run for record in records), digits=1),
        reciprocal_load=range_text((record.reciprocal_load for record in records)),
        floor_ratio=range_text((record.floor_ratio for record in records)),
        effective_ratio=range_text((record.effective_ratio for record in records)),
        top_block_share=range_text((record.top_block_share for record in records)),
    )


def filtered_cohorts(
    records: tuple[DiffusionFilterRecord, ...],
    *,
    m_quantile: float,
    run_quantile: float,
    load_quantile: float,
) -> tuple[tuple[str, tuple[DiffusionFilterRecord, ...]], dict[str, float]]:
    """Return progressive Hercher-like filter cohorts."""
    m_min = quantile((record.local_minima for record in records), m_quantile)
    max_one_cap = quantile((record.max_one_run for record in records), run_quantile)
    max_zero_cap = quantile((record.max_zero_run for record in records), run_quantile)
    load_min = quantile((record.reciprocal_load for record in records), load_quantile)

    high_m = tuple(record for record in records if record.local_minima >= m_min)
    short_runs = tuple(
        record
        for record in high_m
        if record.max_one_run <= max_one_cap and record.max_zero_run <= max_zero_cap
    )
    high_load = tuple(record for record in records if record.reciprocal_load >= load_min)
    combined = tuple(record for record in short_runs if record.reciprocal_load >= load_min)
    return (
        (
            ("all primitive", records),
            (f"m >= q{m_quantile:g}", high_m),
            (f"m high, max runs <= q{run_quantile:g}", short_runs),
            (f"load >= q{load_quantile:g}", high_load),
            ("combined non-diffusion filters", combined),
        ),
        {
            "m_min": m_min,
            "max_one_cap": max_one_cap,
            "max_zero_cap": max_zero_cap,
            "load_min": load_min,
        },
    )


def print_report(
    *,
    row: tuple[int, int],
    source: str,
    cohorts: tuple[tuple[str, tuple[DiffusionFilterRecord, ...]], ...],
    thresholds: dict[str, float],
    top: int,
) -> None:
    """Print a markdown report."""
    print(f"# Hercher Diffusion Filter Probe: row={row}")
    print()
    print(f"source={source}")
    print(
        "thresholds: "
        f"m_min={thresholds['m_min']:.3g}, "
        f"max_one_cap={thresholds['max_one_cap']:.3g}, "
        f"max_zero_cap={thresholds['max_zero_cap']:.3g}, "
        f"load_min={thresholds['load_min']:.3g}"
    )
    print()
    print("## Cohort Summary")
    print()
    print("| cohort | count | m | max k | max ell | load | floor | E/m | top share |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, records in cohorts:
        summary = summarize(label, records)
        print(
            f"| {summary.label} | {summary.count} | {summary.local_minima} | "
            f"{summary.max_one_run} | {summary.max_zero_run} | "
            f"{summary.reciprocal_load} | {summary.floor_ratio} | "
            f"{summary.effective_ratio} | {summary.top_block_share} |"
        )

    final_records = cohorts[-1][1]
    if not final_records:
        return
    print()
    print("## Lowest-Diffusion Survivors")
    print()
    print("| rank | E/m | top share | m | max runs | load | floor | word |")
    print("|---:|---:|---:|---:|---|---:|---:|---|")
    for index, record in enumerate(
        sorted(final_records, key=lambda item: (item.effective_ratio, -item.top_block_share))[:top],
        start=1,
    ):
        print(
            f"| {index} | {record.effective_ratio:.3f} | "
            f"{record.top_block_share:.3f} | {record.local_minima} | "
            f"{record.max_one_run}/{record.max_zero_run} | "
            f"{record.reciprocal_load:.3f} | {record.floor_ratio:.3f} | "
            f"`{as_word(record.word)}` |"
        )


def main() -> None:
    """Run the Hercher diffusion filter probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(65, 41))
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=20260602)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--m-quantile", type=float, default=0.75)
    parser.add_argument("--run-quantile", type=float, default=0.5)
    parser.add_argument("--load-quantile", type=float, default=0.75)
    parser.add_argument("--include-imprimitive", action="store_true")
    args = parser.parse_args()

    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    source, records = select_records(
        row=args.row,
        samples=args.samples,
        seed=args.seed,
        primitive_only=not args.include_imprimitive,
    )
    if not records:
        raise SystemExit("no records selected")
    cohorts, thresholds = filtered_cohorts(
        records,
        m_quantile=args.m_quantile,
        run_quantile=args.run_quantile,
        load_quantile=args.load_quantile,
    )
    print_report(
        row=args.row,
        source=source,
        cohorts=cohorts,
        thresholds=thresholds,
        top=args.top,
    )


if __name__ == "__main__":
    main()
