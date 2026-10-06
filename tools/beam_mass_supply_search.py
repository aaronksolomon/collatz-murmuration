"""Beam-search integer seeds for mass-placed exact row supply."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import TraceFloorCandidate, candidate_for_window, candidate_key
from tools.beam_search_row_supply import (
    mutate_seed,
    parse_bit_range,
    random_seed_in_bits,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import read_forward_csv, write_forward_csv


@dataclass(frozen=True)
class MassSupplyScore:
    """One seed scored by exact-row mass placement and fallback row progress."""

    seed: int
    survival_steps: int
    best_progress: float
    best_prefix_error: float
    best_candidate: TraceFloorCandidate | None
    best_weighted_loss: float | None
    best_deficit_area: float | None
    best_share32: float | None

    @property
    def sort_key(self) -> tuple[float, float, float, float, float, int]:
        """Return descending sort coordinates for beam retention."""
        hit = 1.0 if self.best_candidate is not None else 0.0
        floor = self.best_candidate.ab_floor_ratio if self.best_candidate is not None else 0.0
        deficit = self.best_deficit_area if self.best_deficit_area is not None else 1.0
        return_bits = self.best_candidate.return_bits if self.best_candidate is not None else -99.0
        return (
            hit,
            floor,
            -deficit,
            return_bits,
            self.best_progress - self.best_prefix_error,
            self.survival_steps,
        )


def row_contexts(
    rows: tuple[tuple[int, int], ...],
) -> dict[tuple[int, int], tuple[tuple[int, ...], float, tuple[float, ...]]]:
    """Return AB word, AB weight, and AB prefixes for each target row."""
    contexts = {}
    for row in rows:
        ab_word = uniform_ab_parity_vector(*row)
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        contexts[row] = (ab_word, ab_weight, ab_prefixes)
    return contexts


def best_row_density_progress(bits: tuple[int, ...], row: tuple[int, int]) -> tuple[float, float]:
    """Return progress and best sliding-window odd-density error for a target row."""
    length, odd_steps = row
    if not bits:
        return 0.0, 1.0
    if len(bits) < length:
        prefix_length = len(bits)
        return prefix_length / length, abs(sum(bits) / prefix_length - odd_steps / length)

    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    best_error = 1.0
    for left in range(0, len(bits) - length + 1):
        odd_count = prefix[left + length] - prefix[left]
        best_error = min(best_error, abs(odd_count / length - odd_steps / length))
    return 1.0, best_error


def best_mass_candidate(
    *,
    seed: int,
    values: tuple[int, ...],
    rows: tuple[tuple[int, int], ...],
    contexts: dict[tuple[int, int], tuple[tuple[int, ...], float, tuple[float, ...]]],
) -> tuple[TraceFloorCandidate | None, float | None, float | None, float | None]:
    """Return best exact-row candidate and mass-placement diagnostics."""
    best: TraceFloorCandidate | None = None
    best_loss = None
    best_deficit = None
    best_share32 = None
    for row in rows:
        length, _odd_steps = row
        if len(values) <= length:
            continue
        ab_word, ab_weight, ab_prefixes = contexts[row]
        for left_index in range(len(values) - length):
            candidate = candidate_for_window(
                seed=seed,
                values=values,
                left_index=left_index,
                row=row,
                ab_word=ab_word,
                ab_weight=ab_weight,
            )
            if candidate is None:
                continue
            profile = profile_word(
                candidate.word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            )
            key = (
                candidate.ab_floor_ratio,
                -profile.ab_deficit_area,
                candidate.return_bits,
                candidate.height_bits,
            )
            current_key = (
                -1.0,
                -1.0,
                -99.0,
                -1.0,
            )
            if best is not None:
                current_key = (
                    best.ab_floor_ratio,
                    -(best_deficit if best_deficit is not None else 1.0),
                    best.return_bits,
                    best.height_bits,
                )
            if key > current_key:
                best = candidate
                best_loss = profile.weighted_loss_bits
                best_deficit = profile.ab_deficit_area
                best_share32 = profile.early_share_32
    return best, best_loss, best_deficit, best_share32


def score_seed(
    seed: int,
    *,
    rows: tuple[tuple[int, int], ...],
    contexts: dict[tuple[int, int], tuple[tuple[int, ...], float, tuple[float, ...]]],
    max_steps: int,
    floor_bits: int,
) -> MassSupplyScore:
    """Score one seed for mass-placed exact row supply."""
    values, returned = accelerated_integer_excursion(
        seed,
        max_steps=max_steps,
        stop_below=1 << floor_bits,
    )
    candidate_values = values[:-1] if returned else values
    bits = tuple(value & 1 for value in candidate_values[:-1])
    best_progress = 0.0
    best_prefix_error = 1.0
    for row in rows:
        progress, error = best_row_density_progress(bits, row)
        if (progress, -error) > (best_progress, -best_prefix_error):
            best_progress = progress
            best_prefix_error = error
    candidate, loss, deficit, share32 = best_mass_candidate(
        seed=seed,
        values=candidate_values,
        rows=rows,
        contexts=contexts,
    )
    return MassSupplyScore(
        seed=seed,
        survival_steps=len(bits),
        best_progress=best_progress,
        best_prefix_error=best_prefix_error,
        best_candidate=candidate,
        best_weighted_loss=loss,
        best_deficit_area=deficit,
        best_share32=share32,
    )


def dedupe_top(scores: list[MassSupplyScore], *, limit: int) -> list[MassSupplyScore]:
    """Return top unique-seed scores."""
    by_seed = {score.seed: score for score in scores}
    return sorted(by_seed.values(), key=lambda score: score.sort_key, reverse=True)[:limit]


def beam_search(
    *,
    rows: tuple[tuple[int, int], ...],
    min_bits: int,
    max_bits: int,
    initial_seeds: tuple[int, ...],
    floor_bits: int,
    max_steps: int,
    beam_size: int,
    rounds: int,
    children: int,
    immigrants: int,
    rng: random.Random,
) -> list[MassSupplyScore]:
    """Run mutation beam search for mass-placed row supply."""
    contexts = row_contexts(rows)
    seeds = list(initial_seeds[:beam_size])
    seeds.extend(
        random_seed_in_bits(min_bits, max_bits, rng) for _ in range(max(0, beam_size - len(seeds)))
    )
    beam: list[MassSupplyScore] = []
    for round_index in range(rounds + 1):
        scores = [
            score_seed(
                seed,
                rows=rows,
                contexts=contexts,
                max_steps=max_steps,
                floor_bits=floor_bits,
            )
            for seed in seeds
        ]
        beam = dedupe_top([*beam, *scores], limit=beam_size)
        print_round(round_index, beam)
        print(f"PROGRESS {round_index + 1}/{rounds + 1}", flush=True)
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


def retained_candidates(beam: list[MassSupplyScore]) -> tuple[TraceFloorCandidate, ...]:
    """Return unique best candidates retained in a beam."""
    by_key = {}
    for score in beam:
        candidate = score.best_candidate
        if candidate is None:
            continue
        key = (
            candidate.row,
            candidate.near_return.left_value,
            candidate.near_return.right_value,
            candidate.word,
        )
        by_key[key] = candidate
    return tuple(sorted(by_key.values(), key=candidate_key, reverse=True))


def optional(value: float | None, *, digits: int = 3) -> str:
    """Return display text for optional floats."""
    return "-" if value is None else f"{value:.{digits}f}"


def print_round(round_index: int, beam: list[MassSupplyScore]) -> None:
    """Print compact progress for one beam round."""
    best = beam[0]
    candidate = best.best_candidate
    if candidate is None:
        hit_text = "hit=-"
    else:
        hit_text = (
            f"hit=({candidate.row[0]},{candidate.row[1]}) "
            f"floor={candidate.ab_floor_ratio:.3f} "
            f"Q={candidate.return_bits:.3f} "
            f"loss={optional(best.best_weighted_loss)}"
        )
    print(
        f"round {round_index}: seed={best.seed} survival={best.survival_steps} "
        f"progress={best.best_progress:.4f} error={best.best_prefix_error:.5f} {hit_text}"
    )


def print_results(beam: list[MassSupplyScore], *, top: int) -> None:
    """Print final beam leaders."""
    print()
    print("| seed | bits | row | floor | Q bits | loss | def area | share32 | progress | error |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for score in beam[:top]:
        candidate = score.best_candidate
        row_text = "-" if candidate is None else f"({candidate.row[0]},{candidate.row[1]})"
        floor_text = "-" if candidate is None else f"{candidate.ab_floor_ratio:.3f}"
        q_text = "-" if candidate is None else f"{candidate.return_bits:.3f}"
        print(
            f"| {score.seed} | {log2(score.seed):.1f} | {row_text} | "
            f"{floor_text} | {q_text} | {optional(score.best_weighted_loss)} | "
            f"{optional(score.best_deficit_area)} | {optional(score.best_share32)} | "
            f"{score.best_progress:.4f} | {score.best_prefix_error:.5f} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.beam_size <= 0 or args.rounds < 0 or args.children < 0 or args.immigrants < 0:
        raise SystemExit("beam sizes, rounds, children, and immigrants must be non-negative")
    for seed in args.initial_seed:
        if seed <= 0:
            raise SystemExit("--initial-seed values must be positive")
    if args.initial_forward_csv is not None and not args.initial_forward_csv.exists():
        raise SystemExit("--initial-forward-csv path does not exist")


def initial_seeds_from_args(args: argparse.Namespace) -> tuple[int, ...]:
    """Return explicit and forward-CSV initial seeds."""
    seeds = list(args.initial_seed)
    if args.initial_forward_csv is not None:
        seeds.extend(
            candidate.near_return.left_value
            for candidate in read_forward_csv(args.initial_forward_csv)
        )
    return tuple(dict.fromkeys(seeds))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--seed-bits", type=parse_bit_range, default=(60, 90))
    parser.add_argument("--floor-bits", type=int, default=20)
    parser.add_argument("--max-steps", type=int, default=12_000)
    parser.add_argument("--beam-size", type=int, default=48)
    parser.add_argument("--rounds", type=int, default=6)
    parser.add_argument("--children", type=int, default=8)
    parser.add_argument("--immigrants", type=int, default=48)
    parser.add_argument("--initial-seed", type=int, action="append", default=[])
    parser.add_argument(
        "--initial-forward-csv",
        type=Path,
        help="Seed the beam from starts in a saved forward-terminal CSV.",
    )
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--forward-csv", type=Path)
    parser.add_argument("--seed", type=int, default=20260606)
    args = parser.parse_args()
    validate_args(args)

    min_bits, max_bits = args.seed_bits
    print("# Beam Mass-Supply Search")
    print()
    print(f"rows: {tuple(args.row)}")
    print(f"seed_bits: {min_bits}:{max_bits}")
    print(f"floor_bits: {args.floor_bits}")
    print()
    beam = beam_search(
        rows=tuple(args.row),
        min_bits=min_bits,
        max_bits=max_bits,
        initial_seeds=initial_seeds_from_args(args),
        floor_bits=args.floor_bits,
        max_steps=args.max_steps,
        beam_size=args.beam_size,
        rounds=args.rounds,
        children=args.children,
        immigrants=args.immigrants,
        rng=random.Random(args.seed),
    )
    print_results(beam, top=args.top)
    if args.forward_csv:
        candidates = retained_candidates(beam)
        write_forward_csv(args.forward_csv, candidates)
        print(f"\nwrote forward CSV: {args.forward_csv}")


if __name__ == "__main__":
    main()
