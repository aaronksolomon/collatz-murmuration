"""Compare fixed-row floor height with cyclic cokernel absorption."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import gcd, log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import (
    all_words_with_u,
    canonical_parity_vector,
    cycle_denominator,
    uniform_ab_parity_vector,
)
from tools.probe_cycle_obstructions import factor_string, primitive_period


@dataclass(frozen=True)
class FloorCokernelRecord:
    """One word's floor-height and cokernel-absorption data."""

    word: tuple[int, ...]
    floor_ratio: float
    absorbed_gcd: int
    missing_denominator: int

    @property
    def absorbed_bits(self) -> float:
        """Return log2 of the absorbed denominator factor."""
        return log2(self.absorbed_gcd)

    @property
    def missing_bits(self) -> int:
        """Return bit length of the remaining denominator."""
        return self.missing_denominator.bit_length()


@dataclass(frozen=True)
class FloorBucketSummary:
    """Summary for one floor-ratio bucket."""

    label: str
    count: int
    nontrivial_count: int
    exact_count: int
    floor_ratio_range: tuple[float, float, float]
    absorbed_bits_range: tuple[float, float, float]
    missing_bits_range: tuple[float, float, float]
    best_gcd: int
    best_missing: int


def parse_row(text: str) -> tuple[int, int]:
    """Parse one row written as ``N,U``."""
    try:
        length_text, odd_text = text.split(",", maxsplit=1)
        length, odd_steps = int(length_text), int(odd_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form N,U") from exc
    if length <= 0 or not 0 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("rows require N > 0 and 0 <= U <= N")
    return length, odd_steps


def as_word(word: tuple[int, ...]) -> str:
    """Return compact parity word text."""
    return "".join(str(bit) for bit in word)


def exact_necklaces(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
) -> tuple[tuple[int, ...], ...]:
    """Return canonical fixed-row necklaces."""
    seen: set[tuple[int, ...]] = set()
    words = []
    for word in all_words_with_u(length, odd_steps):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_only and primitive_period(canonical) != length:
            continue
        words.append(canonical)
    return tuple(words)


def sampled_fixed_row_words(
    length: int,
    odd_steps: int,
    *,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return deterministic random fixed-row words."""
    words = []
    for _ in range(samples):
        one_positions = set(rng.sample(range(length), odd_steps))
        words.append(tuple(int(position in one_positions) for position in range(length)))
    return tuple(words)


def cokernel_gcd(denominator: int, word: tuple[int, ...]) -> int:
    """Return denominator gcd for the cyclic numerator class.

    Rotation changes cyclic numerators by units modulo the odd denominator, so
    this rooted gcd equals the full-vector gcd.
    """
    remaining_ones = sum(word)
    inverse_three = pow(3, -1, denominator)
    three_suffix = pow(3, remaining_ones, denominator)
    two_prefix = 1
    residue = 0
    for bit in word:
        if bit:
            remaining_ones -= 1
            three_suffix = (three_suffix * inverse_three) % denominator
            residue = (residue + two_prefix * three_suffix) % denominator
        two_prefix = (two_prefix * 2) % denominator
    return gcd(denominator, residue)


def floor_cokernel_records(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
) -> tuple[FloorCokernelRecord, ...]:
    """Return floor/cokernel records for one row."""
    records = []
    for word in words:
        absorbed = cokernel_gcd(denominator, word)
        records.append(
            FloorCokernelRecord(
                word=word,
                floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
                absorbed_gcd=absorbed,
                missing_denominator=denominator // absorbed,
            )
        )
    return tuple(records)


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max for numeric values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def summarize_bucket(label: str, records: tuple[FloorCokernelRecord, ...]) -> FloorBucketSummary:
    """Summarize one bucket of floor/cokernel records."""
    if not records:
        raise ValueError("cannot summarize empty bucket")
    best = max(records, key=lambda record: (record.absorbed_gcd, -record.missing_denominator))
    return FloorBucketSummary(
        label=label,
        count=len(records),
        nontrivial_count=sum(record.absorbed_gcd > 1 for record in records),
        exact_count=sum(record.missing_denominator == 1 for record in records),
        floor_ratio_range=range_summary(record.floor_ratio for record in records),
        absorbed_bits_range=range_summary(record.absorbed_bits for record in records),
        missing_bits_range=range_summary(record.missing_bits for record in records),
        best_gcd=best.absorbed_gcd,
        best_missing=best.missing_denominator,
    )


def bucket_records(
    records: tuple[FloorCokernelRecord, ...],
    *,
    thresholds: tuple[float, ...],
    top_count: int,
) -> tuple[FloorBucketSummary, ...]:
    """Return ambient, threshold, and top-floor bucket summaries."""
    summaries = [summarize_bucket("all", records)]
    for threshold in thresholds:
        retained = tuple(record for record in records if record.floor_ratio >= threshold)
        if retained:
            summaries.append(summarize_bucket(f"floor >= {threshold:g}", retained))
    if top_count > 0:
        top_records = tuple(
            sorted(records, key=lambda record: record.floor_ratio, reverse=True)[:top_count]
        )
        if top_records:
            summaries.append(summarize_bucket(f"top floor {len(top_records)}", top_records))
    return tuple(summaries)


def format_range(values: tuple[float, float, float], digits: int = 2) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def denominator_display(value: int) -> str:
    """Return factors for modest denominators and a size label otherwise."""
    if value.bit_length() > 64:
        return f"{value.bit_length()} bits"
    return factor_string(value)


def print_row_summary(
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    source: str,
    summaries: tuple[FloorBucketSummary, ...],
) -> None:
    """Print one row's bucket summaries."""
    print()
    print(
        f"## row ({length},{odd_steps}) D={denominator} "
        f"factors={denominator_display(denominator)} source={source}"
    )
    print(
        "| bucket | words | gcd>1 | exact | floor min/med/max | "
        "absorbed bits min/med/max | missing bits min/med/max | best gcd | best missing |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| {summary.label} | {summary.count} | {summary.nontrivial_count} | "
            f"{summary.exact_count} | {format_range(summary.floor_ratio_range, 3)} | "
            f"{format_range(summary.absorbed_bits_range)} | "
            f"{format_range(summary.missing_bits_range)} | "
            f"{summary.best_gcd} | {summary.best_missing} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid arguments."""
    if args.samples < 0:
        raise SystemExit("--samples must be non-negative")
    if args.top_count < 0:
        raise SystemExit("--top-count must be non-negative")
    if any(threshold < 0 for threshold in args.threshold):
        raise SystemExit("--threshold values must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260523)
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument("--threshold", action="append", type=float, default=[0.25, 0.5, 0.75, 0.9])
    parser.add_argument("--top-count", type=int, default=10)
    args = parser.parse_args()
    validate_args(args)

    rows = args.row or [(15, 9), (18, 11), (20, 12), (23, 14), (24, 15), (26, 16)]
    rng = random.Random(args.seed)
    print("# Floor/Cokernel Compatibility Probe")
    print()
    print(
        "Buckets compare same-row minimum reciprocal-prefix weight against "
        "the AB control, then measure cyclic cokernel absorption."
    )
    for length, odd_steps in rows:
        signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
        denominator = abs(signed_denominator)
        if signed_denominator <= 0:
            print(f"\n## row ({length},{odd_steps}) skipped: non-positive denominator")
            continue
        try:
            ab_word = uniform_ab_parity_vector(length, odd_steps)
        except ValueError:
            print(f"\n## row ({length},{odd_steps}) skipped: no AB control")
            continue
        ab_weight = minimum_reciprocal_prefix_weight(ab_word)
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
        records = floor_cokernel_records(words, denominator=denominator, ab_weight=ab_weight)
        summaries = bucket_records(
            records,
            thresholds=tuple(args.threshold),
            top_count=args.top_count,
        )
        print_row_summary(
            length=length,
            odd_steps=odd_steps,
            denominator=denominator,
            source=source,
            summaries=summaries,
        )


if __name__ == "__main__":
    main()
