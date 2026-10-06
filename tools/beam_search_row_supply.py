"""Beam-search integer seeds for long near-critical row supply."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from tools.survey_integer_near_cycles import (
    best_target_row_window,
    parse_row,
)


@dataclass(frozen=True)
class BeamSeedScore:
    """One scored seed in a row-supply beam search."""

    seed: int
    survival_steps: int
    returned_below_floor: bool
    best_progress: float
    best_prefix_error: float
    best_return_bits: float | None
    best_row: tuple[int, int] | None
    best_pair: tuple[int, int] | None
    best_relative_gap: float | None

    @property
    def sort_key(self) -> tuple[float, float, float, int, int]:
        """Return descending sort coordinates for beam retention."""
        return_bits = self.best_return_bits if self.best_return_bits is not None else -1.0
        hit = 1.0 if self.best_return_bits is not None else 0.0
        return (
            hit,
            return_bits,
            self.best_progress,
            -self.best_prefix_error,
            self.survival_steps,
        )


def parse_bit_range(text: str) -> tuple[int, int]:
    """Parse ``MIN:MAX`` seed-bit range."""
    try:
        low, high = (int(part) for part in text.split(":", maxsplit=1))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("bit range must have form MIN:MAX") from exc
    if low < 1 or high < low:
        raise argparse.ArgumentTypeError("bit range requires 1 <= MIN <= MAX")
    return low, high


def random_seed_in_bits(min_bits: int, max_bits: int, rng: random.Random) -> int:
    """Return a random odd seed in ``[2^(min_bits-1), 2^max_bits)``."""
    bit_length = rng.randint(min_bits, max_bits)
    return ((1 << (bit_length - 1)) | rng.getrandbits(bit_length - 1)) | 1


def mutate_seed(seed: int, *, min_bits: int, max_bits: int, rng: random.Random) -> int:
    """Return an odd nearby seed mutation inside the requested bit range."""
    lower = 1 << (min_bits - 1)
    upper = 1 << max_bits
    mode = rng.randrange(4)
    if mode == 0:
        bit = rng.randrange(max_bits)
        candidate = seed ^ (1 << bit)
    elif mode == 1:
        span = rng.randrange(1, min(max_bits, 24) + 1)
        candidate = seed + rng.choice((-1, 1)) * (rng.getrandbits(span) | 1)
    elif mode == 2:
        width = rng.randrange(1, min(max_bits, 32) + 1)
        mask = (1 << width) - 1
        candidate = (seed & ~mask) | (rng.getrandbits(width) | 1)
    else:
        candidate = random_seed_in_bits(min_bits, max_bits, rng)
    candidate = max(lower, min(upper - 1, candidate)) | 1
    if candidate >= upper:
        candidate -= 2
    return candidate


def prefix_error(bits: tuple[int, ...], row: tuple[int, int]) -> tuple[float, float]:
    """Return progress and odd-ratio error against one target row."""
    length, odd_steps = row
    prefix_length = min(len(bits), length)
    if prefix_length == 0:
        return 0.0, 1.0
    odd_count = sum(bits[:prefix_length])
    progress = prefix_length / length
    error = abs(odd_count / prefix_length - odd_steps / length)
    return progress, error


def score_seed(
    seed: int,
    *,
    target_rows: tuple[tuple[int, int], ...],
    max_steps: int,
    floor_bits: int,
) -> BeamSeedScore:
    """Score one seed by target-row supply, return quality, and partial progress."""
    floor = 1 << floor_bits
    values, returned_below_floor = accelerated_integer_excursion(
        seed,
        max_steps=max_steps,
        stop_below=floor,
    )
    candidate_values = values[:-1] if returned_below_floor else values
    bits = tuple(value & 1 for value in candidate_values[:-1])

    best_progress = 0.0
    best_prefix_error = 1.0
    for row in target_rows:
        progress, error = prefix_error(bits, row)
        if (progress, -error) > (best_progress, -best_prefix_error):
            best_progress = progress
            best_prefix_error = error

    best_return_bits = None
    best_row = None
    best_pair = None
    best_relative_gap = None
    if any(length < len(candidate_values) for length, _ in target_rows):
        window = best_target_row_window(
            candidate_values,
            target_rows=target_rows,
            rank_by="return",
        )
        if window is not None:
            near_return, word = window
            best_return_bits = near_return.return_bits
            best_row = (len(word), sum(word))
            best_pair = (near_return.left_value, near_return.right_value)
            best_relative_gap = near_return.relative_distance

    return BeamSeedScore(
        seed=seed,
        survival_steps=len(bits),
        returned_below_floor=returned_below_floor,
        best_progress=best_progress,
        best_prefix_error=best_prefix_error,
        best_return_bits=best_return_bits,
        best_row=best_row,
        best_pair=best_pair,
        best_relative_gap=best_relative_gap,
    )


def dedupe_top(scores: list[BeamSeedScore], *, limit: int) -> list[BeamSeedScore]:
    """Return top unique-seed scores."""
    by_seed = {score.seed: score for score in scores}
    return sorted(by_seed.values(), key=lambda score: score.sort_key, reverse=True)[:limit]


def beam_search(
    *,
    target_rows: tuple[tuple[int, int], ...],
    min_bits: int,
    max_bits: int,
    floor_bits: int,
    max_steps: int,
    beam_size: int,
    rounds: int,
    children: int,
    immigrants: int,
    rng: random.Random,
) -> list[BeamSeedScore]:
    """Run a simple mutation beam search over integer seeds."""
    seeds = [random_seed_in_bits(min_bits, max_bits, rng) for _ in range(beam_size)]
    beam: list[BeamSeedScore] = []
    for round_index in range(rounds + 1):
        scores = [
            score_seed(
                seed,
                target_rows=target_rows,
                max_steps=max_steps,
                floor_bits=floor_bits,
            )
            for seed in seeds
        ]
        beam = dedupe_top([*beam, *scores], limit=beam_size)
        print_round(round_index, beam)
        if round_index == rounds:
            break
        seeds = []
        for score in beam:
            seeds.extend(
                mutate_seed(score.seed, min_bits=min_bits, max_bits=max_bits, rng=rng)
                for _ in range(children)
            )
        seeds.extend(random_seed_in_bits(min_bits, max_bits, rng) for _ in range(immigrants))
    return beam


def print_round(round_index: int, beam: list[BeamSeedScore]) -> None:
    """Print compact progress for one beam round."""
    best = beam[0]
    q_text = "-" if best.best_return_bits is None else f"{best.best_return_bits:.3f}"
    print(
        f"round {round_index}: best seed={best.seed} survival={best.survival_steps} "
        f"progress={best.best_progress:.4f} prefix_error={best.best_prefix_error:.5f} "
        f"Q={q_text}"
    )


def print_results(beam: list[BeamSeedScore], *, top: int) -> None:
    """Print a markdown table of final beam leaders."""
    print()
    print("| seed | bits | survival | progress | prefix error | Q bits | row | rel gap | pair |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for score in beam[:top]:
        q_text = "-" if score.best_return_bits is None else f"{score.best_return_bits:.3f}"
        row_text = "-" if score.best_row is None else f"({score.best_row[0]},{score.best_row[1]})"
        gap_text = "-" if score.best_relative_gap is None else f"{score.best_relative_gap:.6g}"
        pair_text = "-" if score.best_pair is None else f"{score.best_pair[0]}:{score.best_pair[1]}"
        print(
            f"| {score.seed} | {log2(score.seed):.1f} | {score.survival_steps} | "
            f"{score.best_progress:.4f} | {score.best_prefix_error:.5f} | {q_text} | "
            f"{row_text} | {gap_text} | {pair_text} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--seed-bits", type=parse_bit_range, default=(60, 90))
    parser.add_argument("--floor-bits", type=int, default=60)
    parser.add_argument("--max-steps", type=int, default=80_000)
    parser.add_argument("--beam-size", type=int, default=32)
    parser.add_argument("--rounds", type=int, default=8)
    parser.add_argument("--children", type=int, default=8)
    parser.add_argument("--immigrants", type=int, default=32)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--random-seed", type=int, default=20260530)
    args = parser.parse_args()

    min_bits, max_bits = args.seed_bits
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")
    if args.beam_size <= 0 or args.rounds < 0 or args.children < 0 or args.immigrants < 0:
        raise SystemExit("beam sizes, rounds, children, and immigrants must be non-negative")
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")

    rng = random.Random(args.random_seed)
    print("# Integer Row-Supply Beam Search")
    print()
    print(f"target_rows: {tuple(args.row)}")
    print(f"seed_bits: {min_bits}:{max_bits}")
    print(f"floor_bits: {args.floor_bits}")
    print(f"max_steps: {args.max_steps}")
    print()
    beam = beam_search(
        target_rows=tuple(args.row),
        min_bits=min_bits,
        max_bits=max_bits,
        floor_bits=args.floor_bits,
        max_steps=args.max_steps,
        beam_size=args.beam_size,
        rounds=args.rounds,
        children=args.children,
        immigrants=args.immigrants,
        rng=rng,
    )
    print_results(beam, top=args.top)


if __name__ == "__main__":
    main()
