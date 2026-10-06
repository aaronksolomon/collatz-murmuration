"""Profile rho residues inside fixed-row floor-loss shells."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from collections import Counter
from dataclasses import dataclass
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import (
    canonical_parity_vector,
    cycle_denominator,
    uniform_ab_parity_vector,
)
from tools.probe_cycle_obstructions import factor_string, prime_factorization
from tools.probe_floor_cokernel import (
    FloorCokernelRecord,
    as_word,
    exact_necklaces,
    floor_cokernel_records,
    parse_row,
    sampled_fixed_row_words,
)
from tools.search_cycle_frontier import ab_shell_words


@dataclass(frozen=True)
class ShellFactorSummary:
    """Residue and absorption summary for one source/factor pair."""

    source: str
    factor: int
    generated: int
    unique: int
    floor_range: tuple[float, float, float]
    hit_count: int
    expected_hits: float
    hit_rate: float
    random_hit_rate: float
    hit_z_score: float
    residue_count: int
    most_common_residue_share: float
    best_hit: FloorCokernelRecord | None


def range_summary(values: Iterable[float]) -> tuple[float, float, float]:
    """Return min/median/max for numeric values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    center = (
        ordered[len(ordered) // 2]
        if len(ordered) % 2
        else (ordered[len(ordered) // 2 - 1] + ordered[len(ordered) // 2]) / 2
    )
    return ordered[0], center, ordered[-1]


def normalize_factors(denominator: int, requested: tuple[int, ...]) -> tuple[int, ...]:
    """Return target factors, defaulting to prime factors of denominator."""
    if requested:
        factors = requested
    else:
        if denominator.bit_length() > 80:
            raise SystemExit("large D requires explicit --factor values")
        factors = tuple(prime for prime, _ in prime_factorization(denominator))
    invalid = [factor for factor in factors if factor <= 1 or denominator % factor != 0]
    if invalid:
        raise SystemExit(f"target factors must divide D; invalid: {invalid}")
    return tuple(dict.fromkeys(factors))


def binomial_z_score(*, observed: int, trials: int, probability: float) -> float:
    """Return signed binomial normal-score for an observed hit count."""
    variance = trials * probability * (1.0 - probability)
    if variance <= 0:
        return 0.0
    return (observed - trials * probability) / variance**0.5


def unique_words(
    words: Iterable[tuple[int, ...]],
    *,
    canonical: bool,
) -> tuple[int, tuple[tuple[int, ...], ...]]:
    """Optionally deduplicate words by canonical necklace."""
    if not canonical:
        retained = tuple(words)
        return len(retained), retained

    generated = 0
    seen: set[tuple[int, ...]] = set()
    retained = []
    for word in words:
        generated += 1
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        retained.append(canonical)
    return generated, tuple(retained)


def residue_mod(word: tuple[int, ...], factor: int) -> int:
    """Return rooted cyclic numerator modulo factor."""
    remaining_ones = sum(word)
    inverse_three = pow(3, -1, factor)
    three_suffix = pow(3, remaining_ones, factor)
    two_prefix = 1
    residue = 0
    for bit in word:
        if bit:
            remaining_ones -= 1
            three_suffix = (three_suffix * inverse_three) % factor
            residue = (residue + two_prefix * three_suffix) % factor
        two_prefix = (two_prefix * 2) % factor
    return residue


def summarize_factor(
    *,
    source: str,
    generated: int,
    records: tuple[FloorCokernelRecord, ...],
    factor: int,
) -> ShellFactorSummary:
    """Summarize factor hit rates for scored records."""
    if not records:
        raise ValueError("cannot summarize empty records")
    residue_records = tuple((residue_mod(record.word, factor), record) for record in records)
    residues = Counter(residue for residue, _record in residue_records)
    hits = tuple(record for residue, record in residue_records if residue == 0)
    random_hit_rate = 1 / factor
    best_hit = (
        max(hits, key=lambda record: (record.floor_ratio, record.absorbed_bits)) if hits else None
    )
    return ShellFactorSummary(
        source=source,
        factor=factor,
        generated=generated,
        unique=len(records),
        floor_range=range_summary(record.floor_ratio for record in records),
        hit_count=len(hits),
        expected_hits=len(records) * random_hit_rate,
        hit_rate=len(hits) / len(records),
        random_hit_rate=random_hit_rate,
        hit_z_score=binomial_z_score(
            observed=len(hits),
            trials=len(records),
            probability=random_hit_rate,
        ),
        residue_count=len(residues),
        most_common_residue_share=residues.most_common(1)[0][1] / len(records),
        best_hit=best_hit,
    )


def scored_records(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    canonical: bool,
) -> tuple[int, tuple[FloorCokernelRecord, ...]]:
    """Deduplicate and score generated words."""
    generated, retained = unique_words(words, canonical=canonical)
    records = floor_cokernel_records(retained, denominator=denominator, ab_weight=ab_weight)
    return generated, records


def filter_floor_cap(
    records: tuple[FloorCokernelRecord, ...],
    *,
    cap_bits: float,
) -> tuple[FloorCokernelRecord, ...]:
    """Return records satisfying floor_ratio >= 2^-cap_bits."""
    threshold = 2.0 ** (-cap_bits)
    return tuple(record for record in records if record.floor_ratio >= threshold)


def word_display(record: FloorCokernelRecord | None) -> str:
    """Return compact best-hit display."""
    if record is None:
        return "-"
    word = as_word(record.word)
    if len(word) > 36:
        word = word[:36] + "..."
    return (
        f"floor={record.floor_ratio:.3f} "
        f"gcd={record.absorbed_gcd} "
        f"abs={record.absorbed_bits:.2f} "
        f"`{word}`"
    )


def print_summaries(
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    summaries: tuple[ShellFactorSummary, ...],
    elapsed_seconds: float,
) -> None:
    """Print factor shell profile."""
    factor_text = (
        factor_string(denominator)
        if denominator.bit_length() <= 80
        else f"{denominator.bit_length()} bits"
    )
    print()
    print(f"## row ({length},{odd_steps}) D={denominator} factors={factor_text}")
    print(f"elapsed {elapsed_seconds:.3f}s")
    print(
        "| source | q | generated | retained in cap | floor min/med/max | "
        "hits | expected | hit z | hit rate | random 1/q | rate / random | "
        "residues | max residue share | best hit |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for summary in summaries:
        ratio = summary.hit_rate / summary.random_hit_rate if summary.random_hit_rate else 0.0
        floor_low, floor_mid, floor_high = summary.floor_range
        print(
            f"| {summary.source} | {summary.factor} | {summary.generated} | {summary.unique} | "
            f"{floor_low:.3f}/{floor_mid:.3f}/{floor_high:.3f} | "
            f"{summary.hit_count} | {summary.expected_hits:.2f} | "
            f"{summary.hit_z_score:.2f} | {summary.hit_rate:.6g} | "
            f"{summary.random_hit_rate:.6g} | {ratio:.2f} | "
            f"{summary.residue_count} | {summary.most_common_residue_share:.3f} | "
            f"{word_display(summary.best_hit)} |"
        )


def profile_row(length: int, odd_steps: int, args: argparse.Namespace, rng: random.Random) -> None:
    """Profile configured shells for one row."""
    signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if signed_denominator <= 0:
        print(f"\n## row ({length},{odd_steps}) skipped: non-positive denominator")
        return
    denominator = abs(signed_denominator)
    factors = normalize_factors(denominator, tuple(args.factor or ()))
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    start = perf_counter()
    summaries = []

    streams = []
    if args.exact:
        streams.append(
            (
                "primitive necklaces" if args.primitive_only else "necklaces",
                exact_necklaces(length, odd_steps, primitive_only=args.primitive_only),
            )
        )
    if args.random_samples:
        streams.append(
            (
                "random",
                sampled_fixed_row_words(
                    length,
                    odd_steps,
                    samples=args.random_samples,
                    rng=rng,
                ),
            )
        )
    for swaps in args.ab_shell_swaps:
        if args.ab_shell_samples:
            streams.append(
                (
                    f"ab-shell-{swaps}",
                    ab_shell_words(
                        ab_word=ab_word,
                        samples=args.ab_shell_samples,
                        swaps=swaps,
                        rng=rng,
                        canonical=args.unique,
                    ),
                )
            )

    for source, words in streams:
        generated, records = scored_records(
            words,
            denominator=denominator,
            ab_weight=ab_weight,
            canonical=args.unique,
        )
        for cap in args.floor_cap_bits:
            retained = filter_floor_cap(records, cap_bits=cap)
            if not retained:
                continue
            label = f"{source} cap<={cap:g}b"
            for factor in factors:
                summaries.append(
                    summarize_factor(
                        source=label,
                        generated=generated,
                        records=retained,
                        factor=factor,
                    )
                )

    print_summaries(
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        summaries=tuple(summaries),
        elapsed_seconds=perf_counter() - start,
    )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid arguments."""
    if args.ab_shell_swaps is None:
        args.ab_shell_swaps = [4, 8, 12]
    if args.floor_cap_bits is None:
        args.floor_cap_bits = [1.0, 2.0, 4.0]
    if args.random_samples < 0:
        raise SystemExit("--random-samples must be non-negative")
    if args.ab_shell_samples < 0:
        raise SystemExit("--ab-shell-samples must be non-negative")
    if any(swaps <= 0 for swaps in args.ab_shell_swaps):
        raise SystemExit("--ab-shell-swaps must be positive")
    if any(cap < 0 for cap in args.floor_cap_bits):
        raise SystemExit("--floor-cap-bits must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--factor", action="append", type=int)
    parser.add_argument("--random-samples", type=int, default=20_000)
    parser.add_argument("--ab-shell-samples", type=int, default=20_000)
    parser.add_argument("--ab-shell-swaps", action="append", type=int)
    parser.add_argument("--floor-cap-bits", action="append", type=float)
    parser.add_argument("--seed", type=int, default=20260523)
    parser.add_argument("--unique", action="store_true")
    parser.add_argument("--exact", action="store_true")
    parser.add_argument("--primitive-only", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    rows = args.row or [(401, 253)]
    rng = random.Random(args.seed)
    print("# Rho Absorption Shell Profile")
    print()
    print(
        "Profiles factor-specific rho residues inside floor-loss shells. "
        "A hit means rho == 0 mod q."
    )
    for length, odd_steps in rows:
        profile_row(length, odd_steps, args, rng)


if __name__ == "__main__":
    main()
