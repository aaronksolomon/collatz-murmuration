"""Profile denominator-factor absorption in fixed generalized cycle rows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd
from statistics import median
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    all_words_with_u,
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_denominator,
    cyclic_numerator,
)
from tools.probe_cycle_obstructions import factor_string, prime_factorization, primitive_period
from tools.search_generalized_cycle_hits import CycleHit, maybe_hit


@dataclass(frozen=True)
class FactorAbsorptionRecord:
    """One primitive necklace scored by rooted denominator absorption."""

    word: tuple[int, ...]
    rho: int
    absorbed_gcd: int
    missing_offset: int
    absorbed_prime_powers: tuple[int, ...]
    local_minima: int
    extra_zeros: int
    max_one_run: int
    max_zero_run: int
    block_alphabet: tuple[tuple[int, int], ...]
    hit: CycleHit | None


@dataclass(frozen=True)
class MissingOffsetSummary:
    """Block and hit summary for one missing-offset bucket."""

    missing_offset: int
    count: int
    hits: int
    local_minima: tuple[float, float, float]
    extra_zeros: tuple[float, float, float]
    max_one_run: tuple[float, float, float]
    max_zero_run: tuple[float, float, float]


def parse_row(text: str) -> tuple[int, int]:
    """Parse a fixed row written as ``N,U``."""
    try:
        length_text, odd_text = text.split(",", maxsplit=1)
        length, odd_steps = int(length_text), int(odd_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form N,U") from exc
    if length <= 0 or not 0 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("rows require N > 0 and 0 <= U <= N")
    return length, odd_steps


def as_word(word: tuple[int, ...]) -> str:
    """Return a compact binary word string."""
    return "".join(str(bit) for bit in word)


def prime_power_factors(value: int) -> tuple[int, ...]:
    """Return prime-power factors of a positive denominator."""
    return tuple(prime**exponent for prime, exponent in prime_factorization(value))


def primitive_necklaces(length: int, odd_steps: int) -> tuple[tuple[int, ...], ...]:
    """Return canonical primitive necklaces in one fixed row."""
    seen: set[tuple[int, ...]] = set()
    necklaces: list[tuple[int, ...]] = []
    for word in all_words_with_u(length, odd_steps):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_period(canonical) == length:
            necklaces.append(canonical)
    return tuple(necklaces)


def factor_absorption_record(
    word: tuple[int, ...],
    *,
    denominator: int,
    multiplier: int,
    max_offset: int,
    sign: str,
) -> FactorAbsorptionRecord:
    """Score one word by denominator absorption and verified cycle realization."""
    rho = cyclic_numerator(word, multiplier=multiplier)
    absorbed_gcd = gcd(denominator, abs(rho))
    missing_offset = denominator // absorbed_gcd
    prime_powers = prime_power_factors(denominator)
    run_pairs = boundary_run_pairs(word)
    zero_steps = len(word) - sum(word)
    hit = maybe_hit(word, multiplier=multiplier, max_offset=max_offset, sign=sign)
    return FactorAbsorptionRecord(
        word=word,
        rho=rho,
        absorbed_gcd=absorbed_gcd,
        missing_offset=missing_offset,
        absorbed_prime_powers=tuple(
            factor for factor in prime_powers if absorbed_gcd % factor == 0
        ),
        local_minima=len(run_pairs),
        extra_zeros=zero_steps - len(run_pairs),
        max_one_run=max((ones for ones, _zeros in run_pairs), default=0),
        max_zero_run=max((zeros for _ones, zeros in run_pairs), default=0),
        block_alphabet=tuple(sorted(set(run_pairs))),
        hit=hit,
    )


def row_records(
    *,
    multiplier: int,
    length: int,
    odd_steps: int,
    max_offset: int,
    sign: str,
) -> tuple[int, tuple[FactorAbsorptionRecord, ...]]:
    """Enumerate primitive-necklace absorption records for one row."""
    denominator = abs(
        cycle_denominator(
            (1,) * odd_steps + (0,) * (length - odd_steps),
            multiplier=multiplier,
        )
    )
    records = tuple(
        factor_absorption_record(
            word,
            denominator=denominator,
            multiplier=multiplier,
            max_offset=max_offset,
            sign=sign,
        )
        for word in primitive_necklaces(length, odd_steps)
    )
    return denominator, records


def range_summary(values: Iterable[int | float]) -> tuple[float, float, float]:
    """Return min/median/max for numeric values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def summarize_missing_offsets(
    records: Iterable[FactorAbsorptionRecord],
) -> tuple[MissingOffsetSummary, ...]:
    """Group records by missing denominator factor."""
    groups: dict[int, list[FactorAbsorptionRecord]] = {}
    for record in records:
        groups.setdefault(record.missing_offset, []).append(record)

    summaries = []
    for missing_offset, group in sorted(groups.items()):
        summaries.append(
            MissingOffsetSummary(
                missing_offset=missing_offset,
                count=len(group),
                hits=sum(record.hit is not None for record in group),
                local_minima=range_summary(record.local_minima for record in group),
                extra_zeros=range_summary(record.extra_zeros for record in group),
                max_one_run=range_summary(record.max_one_run for record in group),
                max_zero_run=range_summary(record.max_zero_run for record in group),
            )
        )
    return tuple(summaries)


def format_range(values: tuple[float, float, float], digits: int = 1) -> str:
    """Return compact min/median/max display."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def format_factors(factors: tuple[int, ...]) -> str:
    """Return compact absorbed-factor display."""
    return "1" if not factors else "*".join(str(factor) for factor in factors)


def print_factor_profile(
    *,
    multiplier: int,
    length: int,
    odd_steps: int,
    denominator: int,
    records: tuple[FactorAbsorptionRecord, ...],
    top: int,
    elapsed_seconds: float,
) -> None:
    """Print a markdown factor-absorption profile."""
    print(f"# Generalized Factor Absorption Profile: m={multiplier}, row=({length},{odd_steps})")
    print()
    print(
        f"D = {denominator} = {factor_string(denominator)}; "
        f"primitive necklaces = {len(records)}; elapsed = {elapsed_seconds:.3f}s"
    )
    print()

    prime_powers = prime_power_factors(denominator)
    print("## Prime-Power Absorption")
    print()
    print("| factor | hits rho=0 mod factor | rate | random rate |")
    print("|---:|---:|---:|---:|")
    for factor in prime_powers:
        hit_count = sum(record.absorbed_gcd % factor == 0 for record in records)
        print(f"| {factor} | {hit_count} | {hit_count / len(records):.3f} | {1 / factor:.3f} |")
    print()

    print("## Missing-Offset Buckets")
    print()
    print(
        "| d_min | count | verified hits | blocks min/med/max | +0 min/med/max | "
        "max 1-run | max 0-run |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summarize_missing_offsets(records):
        print(
            f"| {summary.missing_offset} | {summary.count} | {summary.hits} | "
            f"{format_range(summary.local_minima)} | {format_range(summary.extra_zeros)} | "
            f"{format_range(summary.max_one_run)} | {format_range(summary.max_zero_run)} |"
        )
    print()

    print("## Lowest-Offset Examples")
    print()
    print("| d_min | gcd | absorbed | blocks | +0 | max runs | hit | word |")
    print("|---:|---:|---|---:|---:|---|---|---|")
    examples = sorted(
        records,
        key=lambda record: (
            record.missing_offset,
            -record.absorbed_gcd,
            record.local_minima,
            record.max_zero_run,
            as_word(record.word),
        ),
    )[:top]
    for record in examples:
        word = as_word(record.word)
        hit_text = "-" if record.hit is None else f"{record.hit.sign}; d={record.hit.offset}"
        print(
            f"| {record.missing_offset} | {record.absorbed_gcd} | "
            f"{format_factors(record.absorbed_prime_powers)} | {record.local_minima} | "
            f"{record.extra_zeros} | {record.max_one_run}/{record.max_zero_run} | "
            f"{hit_text} | `{word}` |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--multiplier", type=int, default=5)
    parser.add_argument("--row", type=parse_row, default=(14, 6))
    parser.add_argument("--max-offset", type=int, default=101)
    parser.add_argument(
        "--sign",
        choices=["positive", "negative", "zero", "mixed", "any"],
        default="positive",
    )
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()

    if args.multiplier <= 1 or args.multiplier % 2 == 0:
        raise SystemExit("--multiplier must be an odd integer greater than 1")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be a positive odd integer")
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    length, odd_steps = args.row
    start = perf_counter()
    denominator, records = row_records(
        multiplier=args.multiplier,
        length=length,
        odd_steps=odd_steps,
        max_offset=args.max_offset,
        sign=args.sign,
    )
    if not records:
        raise SystemExit("row has no primitive necklaces")
    print_factor_profile(
        multiplier=args.multiplier,
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        records=records,
        top=args.top,
        elapsed_seconds=perf_counter() - start,
    )


if __name__ == "__main__":
    main()
