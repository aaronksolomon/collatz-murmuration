"""Find fixed-row candidates that balance floor height and cokernel absorption."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_cycle_obstructions import factor_string
from tools.probe_floor_cokernel import (
    FloorCokernelRecord,
    as_word,
    exact_necklaces,
    floor_cokernel_records,
    parse_row,
    sampled_fixed_row_words,
)


@dataclass(frozen=True)
class CandidateSetSummary:
    """Summary for one selected candidate set."""

    label: str
    count: int
    floor_range: tuple[float, float, float]
    absorbed_bits_range: tuple[float, float, float]
    missing_bits_range: tuple[float, float, float]
    pressure_range: tuple[float, float, float]
    best_word: str
    best_floor: float
    best_gcd: int
    best_missing: int
    baseline_absorbed_bits_range: tuple[float, float, float] | None
    baseline_pressure_range: tuple[float, float, float] | None


def range_summary(values) -> tuple[float, float, float]:
    """Return min/median/max for numeric values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def pressure_score(record: FloorCokernelRecord, *, denominator_bits: float) -> float:
    """Return a combined high-floor / low-missing-denominator score."""
    floor_bits = log2(record.floor_ratio) if record.floor_ratio > 0 else float("-inf")
    return floor_bits + record.absorbed_bits - denominator_bits


def pareto_frontier(
    records: tuple[FloorCokernelRecord, ...],
    *,
    denominator_bits: float,
) -> tuple[FloorCokernelRecord, ...]:
    """Return records not dominated by floor, absorption, and pressure."""
    frontier = []
    scored = [
        (record, pressure_score(record, denominator_bits=denominator_bits)) for record in records
    ]
    for record, score in scored:
        dominated = False
        for other, other_score in scored:
            if other is record:
                continue
            at_least = (
                other.floor_ratio >= record.floor_ratio
                and other.absorbed_bits >= record.absorbed_bits
                and other_score >= score
            )
            better = (
                other.floor_ratio > record.floor_ratio
                or other.absorbed_bits > record.absorbed_bits
                or other_score > score
            )
            if at_least and better:
                dominated = True
                break
        if not dominated:
            frontier.append(record)
    return tuple(frontier)


def top_by(
    records: tuple[FloorCokernelRecord, ...],
    *,
    count: int,
    key,
) -> tuple[FloorCokernelRecord, ...]:
    """Return top records by a ranking key."""
    if count <= 0:
        return ()
    return tuple(sorted(records, key=key, reverse=True)[:count])


def same_size_baseline(
    records: tuple[FloorCokernelRecord, ...],
    *,
    sample_size: int,
    samples: int,
    rng: random.Random,
    denominator_bits: float,
) -> tuple[tuple[float, float], ...]:
    """Return max absorbed bits and max pressure for random same-size subsets."""
    if sample_size <= 0 or samples <= 0 or sample_size > len(records):
        return ()
    baseline = []
    indices = range(len(records))
    for _ in range(samples):
        subset = [records[index] for index in rng.sample(indices, sample_size)]
        baseline.append(
            (
                max(record.absorbed_bits for record in subset),
                max(pressure_score(record, denominator_bits=denominator_bits) for record in subset),
            )
        )
    return tuple(baseline)


def summarize_candidate_set(
    label: str,
    records: tuple[FloorCokernelRecord, ...],
    *,
    all_records: tuple[FloorCokernelRecord, ...],
    denominator_bits: float,
    baseline_samples: int,
    rng: random.Random,
) -> CandidateSetSummary:
    """Return one selected-set summary."""
    if not records:
        raise ValueError("cannot summarize empty candidate set")
    best = max(
        records,
        key=lambda record: (
            pressure_score(record, denominator_bits=denominator_bits),
            record.absorbed_bits,
            record.floor_ratio,
        ),
    )
    baseline = same_size_baseline(
        all_records,
        sample_size=len(records),
        samples=baseline_samples,
        rng=rng,
        denominator_bits=denominator_bits,
    )
    baseline_absorbed = range_summary(value for value, _ in baseline) if baseline else None
    baseline_pressure = range_summary(value for _, value in baseline) if baseline else None
    return CandidateSetSummary(
        label=label,
        count=len(records),
        floor_range=range_summary(record.floor_ratio for record in records),
        absorbed_bits_range=range_summary(record.absorbed_bits for record in records),
        missing_bits_range=range_summary(record.missing_bits for record in records),
        pressure_range=range_summary(
            pressure_score(record, denominator_bits=denominator_bits) for record in records
        ),
        best_word=as_word(best.word),
        best_floor=best.floor_ratio,
        best_gcd=best.absorbed_gcd,
        best_missing=best.missing_denominator,
        baseline_absorbed_bits_range=baseline_absorbed,
        baseline_pressure_range=baseline_pressure,
    )


def selected_sets(
    records: tuple[FloorCokernelRecord, ...],
    *,
    top_count: int,
    denominator_bits: float,
    large_factor_share: float,
) -> dict[str, tuple[FloorCokernelRecord, ...]]:
    """Return named frontier candidate sets."""
    large_factor_bits = large_factor_share * denominator_bits
    return {
        "top floor": top_by(records, count=top_count, key=lambda record: record.floor_ratio),
        "top absorption": top_by(records, count=top_count, key=lambda record: record.absorbed_bits),
        "top pressure": top_by(
            records,
            count=top_count,
            key=lambda record: pressure_score(record, denominator_bits=denominator_bits),
        ),
        "large factor": tuple(
            record for record in records if record.absorbed_bits >= large_factor_bits
        ),
        "pareto": pareto_frontier(records, denominator_bits=denominator_bits),
    }


def format_range(values: tuple[float, float, float] | None, digits: int = 2) -> str:
    """Format min/median/max ranges."""
    if values is None:
        return "-"
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def print_frontier(
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    source: str,
    summaries: tuple[CandidateSetSummary, ...],
    sets: dict[str, tuple[FloorCokernelRecord, ...]],
) -> None:
    """Print one row frontier report."""
    factor_text = (
        factor_string(denominator)
        if denominator.bit_length() <= 64
        else f"{denominator.bit_length()} bits"
    )
    print()
    print(f"## row ({length},{odd_steps}) D={denominator} factors={factor_text} source={source}")
    print(
        "| set | count | floor min/med/max | absorbed bits min/med/max | "
        "missing bits min/med/max | pressure min/med/max | baseline absorbed max q10/50/90 | "
        "baseline pressure max q10/50/90 | best floor | best gcd | best missing | best word |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for summary in summaries:
        word = summary.best_word if len(summary.best_word) <= 32 else summary.best_word[:32] + "..."
        print(
            f"| {summary.label} | {summary.count} | "
            f"{format_range(summary.floor_range, 3)} | "
            f"{format_range(summary.absorbed_bits_range)} | "
            f"{format_range(summary.missing_bits_range)} | "
            f"{format_range(summary.pressure_range)} | "
            f"{format_range(summary.baseline_absorbed_bits_range)} | "
            f"{format_range(summary.baseline_pressure_range)} | "
            f"{summary.best_floor:.3f} | {summary.best_gcd} | {summary.best_missing} | "
            f"`{word}` |"
        )
    print()
    print("overlaps:")
    labels = tuple(sets)
    for left_index, left in enumerate(labels):
        left_set = set(sets[left])
        if not left_set:
            continue
        parts = []
        for right in labels[left_index + 1 :]:
            right_set = set(sets[right])
            if right_set:
                parts.append(f"{right}={len(left_set & right_set)}")
        if parts:
            print(f"- {left}: " + ", ".join(parts))


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid arguments."""
    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top_count <= 0:
        raise SystemExit("--top-count must be positive")
    if args.baseline_samples < 0:
        raise SystemExit("--baseline-samples must be non-negative")
    if not 0 <= args.large_factor_share <= 1:
        raise SystemExit("--large-factor-share must be between 0 and 1")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260523)
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument("--top-count", type=int, default=10)
    parser.add_argument("--baseline-samples", type=int, default=200)
    parser.add_argument("--large-factor-share", type=float, default=0.25)
    args = parser.parse_args()
    validate_args(args)

    rows = args.row or [(18, 11), (20, 12), (23, 14), (24, 15)]
    rng = random.Random(args.seed)
    print("# Cycle Candidate Frontier")
    print()
    print(
        "Frontiers compare floor height, cokernel absorption, missing denominator, "
        "and a combined pressure score."
    )
    for length, odd_steps in rows:
        signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
        if signed_denominator <= 0:
            print(f"\n## row ({length},{odd_steps}) skipped: non-positive denominator")
            continue
        denominator = abs(signed_denominator)
        try:
            ab_word = uniform_ab_parity_vector(length, odd_steps)
        except ValueError:
            print(f"\n## row ({length},{odd_steps}) skipped: no AB control")
            continue
        if args.samples:
            words = sampled_fixed_row_words(
                length,
                odd_steps,
                samples=args.samples,
                rng=rng,
            )
            source = f"{args.samples} fixed-row samples"
        else:
            words = exact_necklaces(length, odd_steps, primitive_only=args.primitive_only)
            source = "primitive necklaces" if args.primitive_only else "necklaces"
        records = floor_cokernel_records(
            words,
            denominator=denominator,
            ab_weight=minimum_reciprocal_prefix_weight(ab_word),
        )
        denominator_bits = log2(denominator)
        sets = selected_sets(
            records,
            top_count=args.top_count,
            denominator_bits=denominator_bits,
            large_factor_share=args.large_factor_share,
        )
        summaries = tuple(
            summarize_candidate_set(
                label,
                candidate_records,
                all_records=records,
                denominator_bits=denominator_bits,
                baseline_samples=args.baseline_samples,
                rng=rng,
            )
            for label, candidate_records in sets.items()
            if candidate_records
        )
        print_frontier(
            length=length,
            odd_steps=odd_steps,
            denominator=denominator,
            source=source,
            summaries=summaries,
            sets=sets,
        )


if __name__ == "__main__":
    main()
