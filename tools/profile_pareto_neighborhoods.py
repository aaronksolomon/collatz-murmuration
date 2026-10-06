"""Profile local neighborhoods around cap-aware Pareto factor witnesses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_floor_cokernel import (
    FloorCokernelRecord,
    floor_cokernel_records,
    parse_row,
    sampled_fixed_row_words,
)
from tools.profile_rho_absorption_shells import binomial_z_score, range_summary, residue_mod
from tools.search_cycle_frontier import ab_shell_words, format_record, mutate_word


@dataclass(frozen=True)
class NeighborhoodSummary:
    """Factor-hit summary for a local word neighborhood."""

    label: str
    count: int
    factor: int
    hits: int
    expected_hits: float
    hit_z_score: float
    floor_range: tuple[float, float, float]
    hit_floor_range: tuple[float, float, float] | None
    best_hit: FloorCokernelRecord | None


def parse_word(text: str) -> tuple[int, ...]:
    """Parse a parity word string."""
    if not text or any(character not in "01" for character in text):
        raise argparse.ArgumentTypeError("word must be a nonempty 0/1 string")
    return tuple(int(character) for character in text)


def one_swap_neighbors(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Return all fixed-weight one-swap neighbors."""
    ones = [index for index, bit in enumerate(word) if bit]
    zeros = [index for index, bit in enumerate(word) if not bit]
    neighbors = []
    for one_index in ones:
        for zero_index in zeros:
            bits = list(word)
            bits[one_index] = 0
            bits[zero_index] = 1
            neighbors.append(tuple(bits))
    return tuple(neighbors)


def sampled_swap_neighbors(
    word: tuple[int, ...],
    *,
    swaps: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return sampled fixed-weight swap-neighborhood words."""
    return tuple(mutate_word(word, swaps=swaps, rng=rng, canonical=False) for _ in range(samples))


def best_factor_hit(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    factor: int,
) -> FloorCokernelRecord | None:
    """Return highest-floor word that hits factor."""
    records = floor_cokernel_records(words, denominator=denominator, ab_weight=ab_weight)
    hits = tuple(record for record in records if residue_mod(record.word, factor) == 0)
    if not hits:
        return None
    return max(hits, key=lambda record: (record.floor_ratio, record.absorbed_bits))


def summarize_neighborhood(
    label: str,
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    ab_weight: float,
    factor: int,
) -> NeighborhoodSummary:
    """Return factor-hit summary for neighborhood words."""
    records = floor_cokernel_records(words, denominator=denominator, ab_weight=ab_weight)
    if not records:
        raise ValueError("cannot summarize empty neighborhood")
    hits = tuple(record for record in records if residue_mod(record.word, factor) == 0)
    probability = 1 / factor
    return NeighborhoodSummary(
        label=label,
        count=len(records),
        factor=factor,
        hits=len(hits),
        expected_hits=len(records) * probability,
        hit_z_score=binomial_z_score(
            observed=len(hits),
            trials=len(records),
            probability=probability,
        ),
        floor_range=range_summary(record.floor_ratio for record in records),
        hit_floor_range=range_summary(record.floor_ratio for record in hits) if hits else None,
        best_hit=max(hits, key=lambda record: (record.floor_ratio, record.absorbed_bits))
        if hits
        else None,
    )


def format_range(values: tuple[float, float, float] | None) -> str:
    """Format min/median/max range."""
    if values is None:
        return "-"
    low, center, high = values
    return f"{low:.3f}/{center:.3f}/{high:.3f}"


def print_summary(summary: NeighborhoodSummary, *, denominator_bits: float) -> None:
    """Print one neighborhood summary row."""
    hit_rate = summary.hits / summary.count
    print(
        f"| {summary.label} | {summary.factor} | {summary.count} | "
        f"{summary.hits} | {summary.expected_hits:.2f} | {summary.hit_z_score:.2f} | "
        f"{hit_rate:.6g} | {format_range(summary.floor_range)} | "
        f"{format_range(summary.hit_floor_range)} | "
        f"{format_record(summary.best_hit, denominator_bits=denominator_bits)} |"
    )


def discover_witness(
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    ab_weight: float,
    factor: int,
    samples: int,
    swaps: int,
    rng: random.Random,
) -> FloorCokernelRecord:
    """Discover a high-floor factor witness from random and AB-shell streams."""
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    streams = (
        sampled_fixed_row_words(length, odd_steps, samples=samples, rng=rng),
        ab_shell_words(
            ab_word=ab_word,
            samples=samples,
            swaps=swaps,
            rng=rng,
            canonical=False,
        ),
    )
    hits = tuple(
        hit
        for stream in streams
        if (
            hit := best_factor_hit(
                stream,
                denominator=denominator,
                ab_weight=ab_weight,
                factor=factor,
            )
        )
        is not None
    )
    if not hits:
        raise SystemExit("no factor witness found; increase --discover-samples")
    return max(hits, key=lambda record: (record.floor_ratio, record.absorbed_bits))


def validate_word(word: tuple[int, ...], *, length: int, odd_steps: int) -> None:
    """Reject words outside the requested fixed row."""
    if len(word) != length or sum(word) != odd_steps:
        raise SystemExit("witness word must match --row length and odd-step count")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--factor", type=int, required=True)
    parser.add_argument("--word", type=parse_word)
    parser.add_argument("--discover-samples", type=int, default=20_000)
    parser.add_argument("--discover-swaps", type=int, default=4)
    parser.add_argument("--sampled-swaps", action="append", type=int, default=[2, 3])
    parser.add_argument("--sampled-neighbors", type=int, default=20_000)
    parser.add_argument("--seed", type=int, default=20260523)
    args = parser.parse_args()

    length, odd_steps = args.row
    signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if signed_denominator <= 0:
        raise SystemExit("row must have positive cycle denominator")
    denominator = abs(signed_denominator)
    if args.factor <= 1 or denominator % args.factor != 0:
        raise SystemExit("--factor must divide D")
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    denominator_bits = denominator.bit_length()
    rng = random.Random(args.seed)

    start = perf_counter()
    if args.word is None:
        witness = discover_witness(
            length=length,
            odd_steps=odd_steps,
            denominator=denominator,
            ab_weight=ab_weight,
            factor=args.factor,
            samples=args.discover_samples,
            swaps=args.discover_swaps,
            rng=rng,
        )
    else:
        validate_word(args.word, length=length, odd_steps=odd_steps)
        witness = floor_cokernel_records(
            (args.word,),
            denominator=denominator,
            ab_weight=ab_weight,
        )[0]
        if residue_mod(witness.word, args.factor) != 0:
            raise SystemExit("provided witness word does not hit --factor")

    neighborhoods = [
        ("witness", (witness.word,)),
        ("one-swap", one_swap_neighbors(witness.word)),
    ]
    for swaps in args.sampled_swaps:
        neighborhoods.append(
            (
                f"{swaps}-swap sample",
                sampled_swap_neighbors(
                    witness.word,
                    swaps=swaps,
                    samples=args.sampled_neighbors,
                    rng=rng,
                ),
            )
        )

    print("# Pareto Witness Neighborhood Profile")
    print()
    print(f"row=({length},{odd_steps}) factor={args.factor} elapsed={perf_counter() - start:.3f}s")
    print(f"witness {format_record(witness, denominator_bits=denominator_bits)}")
    print()
    print(
        "| neighborhood | q | words | hits | expected | hit z | hit rate | "
        "floor min/med/max | hit floor min/med/max | best hit |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for label, words in neighborhoods:
        print_summary(
            summarize_neighborhood(
                label,
                words,
                denominator=denominator,
                ab_weight=ab_weight,
                factor=args.factor,
            ),
            denominator_bits=denominator_bits,
        )


if __name__ == "__main__":
    main()
