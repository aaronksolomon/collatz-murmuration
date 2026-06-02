"""Search for high-rho words with unusually concentrated Hercher blocks."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    min_rho,
    uniform_ab_parity_vector,
)
from tools.probe_floor_cokernel import parse_row
from tools.probe_rho_bridge_frontier import (
    ab_swap_shell_necklaces,
    adjacent_swap_neighbors,
    as_word,
    effective_block_terms,
    sampled_necklaces,
    top_share,
)


@dataclass(frozen=True)
class Candidate:
    """One high-frontier counterexample candidate."""

    word: tuple[int, ...]
    r_ratio: float
    m: int
    eff_ratio: float
    top1_scaled: float
    top2_scaled: float


def candidate_for_word(word: tuple[int, ...], *, ab_min_rho: int) -> Candidate:
    """Return cheap high-frontier and block concentration metrics."""
    m = len(boundary_run_pairs(word))
    return Candidate(
        word=word,
        r_ratio=min_rho(word) / ab_min_rho,
        m=m,
        eff_ratio=effective_block_terms(word) / m,
        top1_scaled=m * top_share(word, 1),
        top2_scaled=m * top_share(word, 2),
    )


def swap_random_one_zero(word: tuple[int, ...], *, rng: random.Random) -> tuple[int, ...]:
    """Return canonical word after one arbitrary balanced swap."""
    ones = [index for index, bit in enumerate(word) if bit == 1]
    zeros = [index for index, bit in enumerate(word) if bit == 0]
    moved = list(word)
    moved[rng.choice(ones)] = 0
    moved[rng.choice(zeros)] = 1
    return canonical_parity_vector(tuple(moved))


def mutate_word(
    word: tuple[int, ...],
    *,
    swaps: int,
    rng: random.Random,
) -> tuple[int, ...]:
    """Return word after repeated balanced random swaps."""
    candidate = word
    for _ in range(swaps):
        candidate = swap_random_one_zero(candidate, rng=rng)
    return candidate


def objective_value(candidate: Candidate, *, objective: str) -> float:
    """Return adversarial objective value."""
    if objective == "top2":
        return candidate.top2_scaled
    if objective == "top1":
        return candidate.top1_scaled
    if objective == "min-eff":
        return -candidate.eff_ratio
    raise ValueError(f"unknown objective: {objective}")


def score_candidate(candidate: Candidate, *, threshold: float, objective: str) -> float:
    """Rank candidates by bad block concentration near the high-rho frontier."""
    value = objective_value(candidate, objective=objective)
    if candidate.r_ratio >= threshold:
        return 10_000.0 + value
    if candidate.r_ratio >= threshold - 0.03:
        return 1_000.0 + value + 100.0 * (candidate.r_ratio - threshold)
    return value + 100.0 * (candidate.r_ratio - threshold)


def dedupe_top(
    candidates: list[Candidate],
    *,
    threshold: float,
    objective: str,
    limit: int,
) -> list[Candidate]:
    """Dedupe candidates by word and retain top adversarial scores."""
    by_word: dict[tuple[int, ...], Candidate] = {}
    for candidate in candidates:
        previous = by_word.get(candidate.word)
        if previous is None or score_candidate(
            candidate,
            threshold=threshold,
            objective=objective,
        ) > score_candidate(
            previous,
            threshold=threshold,
            objective=objective,
        ):
            by_word[candidate.word] = candidate
    return sorted(
        by_word.values(),
        key=lambda candidate: (
            score_candidate(candidate, threshold=threshold, objective=objective),
            candidate.r_ratio,
            candidate.top2_scaled,
        ),
        reverse=True,
    )[:limit]


def greedy_terminal(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_min_rho: int,
    max_steps: int,
) -> tuple[int, bool, float]:
    """Follow steepest adjacent ascent and return depth, AB terminal flag, terminal R."""
    current = word
    current_rho = min_rho(current)
    for step in range(max_steps + 1):
        best_word = current
        best_rho = current_rho
        for neighbor in adjacent_swap_neighbors(current):
            neighbor_rho = min_rho(neighbor)
            if neighbor_rho > best_rho or (neighbor_rho == best_rho and neighbor < best_word):
                best_word = neighbor
                best_rho = neighbor_rho
        if best_word == current or step == max_steps:
            return step, current == ab_word, current_rho / ab_min_rho
        current = best_word
        current_rho = best_rho
    raise RuntimeError("unreachable")


def range_text(values: list[float], *, digits: int = 3) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    return f"{min(values):.{digits}f}/{median(values):.{digits}f}/{max(values):.{digits}f}"


def build_initial_candidates(
    row: tuple[int, int],
    *,
    ab_min_rho: int,
    ab_shell_radius: int,
    random_samples: int,
    rng: random.Random,
) -> list[Candidate]:
    """Build initial adversarial search population."""
    length, odd_steps = row
    words = set()
    if ab_shell_radius >= 0:
        words.update(
            ab_swap_shell_necklaces(
                length,
                odd_steps,
                radius=ab_shell_radius,
                samples=random_samples,
                rng=rng,
            )
        )
    elif random_samples:
        words.update(sampled_necklaces(length, odd_steps, samples=random_samples, rng=rng))
    words.add(canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps)))
    return [candidate_for_word(word, ab_min_rho=ab_min_rho) for word in words]


def beam_search(
    seeds: list[Candidate],
    *,
    ab_min_rho: int,
    threshold: float,
    objective: str,
    rounds: int,
    width: int,
    children: int,
    swaps: int,
    rng: random.Random,
) -> list[Candidate]:
    """Run adversarial mutation beam search."""
    beam = dedupe_top(seeds, threshold=threshold, objective=objective, limit=width)
    for _ in range(rounds):
        candidates = list(beam)
        for parent in beam:
            for _ in range(children):
                word = mutate_word(parent.word, swaps=swaps, rng=rng)
                candidates.append(candidate_for_word(word, ab_min_rho=ab_min_rho))
        beam = dedupe_top(
            candidates,
            threshold=threshold,
            objective=objective,
            limit=width,
        )
    return beam


def print_report(
    row: tuple[int, int],
    *,
    threshold: float,
    ab_word: tuple[int, ...],
    ab_min_rho: int,
    candidates: list[Candidate],
    objective: str,
    top: int,
    greedy_steps: int,
    skip_greedy: bool,
) -> None:
    """Print adversarial search report."""
    high = [candidate for candidate in candidates if candidate.r_ratio >= threshold]
    near = [
        candidate
        for candidate in candidates
        if threshold - 0.03 <= candidate.r_ratio < threshold
    ]
    print(f"# Rho Filter Counterexample Search: row={row}")
    print()
    print(f"candidates retained: {len(candidates)}")
    print(f"objective: {objective}")
    print(f"high-R candidates: {len(high)}")
    print(f"near misses: {len(near)}")
    if high:
        print(
            "high-R ranges: "
            f"R={range_text([candidate.r_ratio for candidate in high])}, "
            f"eff/m={range_text([candidate.eff_ratio for candidate in high])}, "
            f"top1={range_text([candidate.top1_scaled for candidate in high])}, "
            f"top2={range_text([candidate.top2_scaled for candidate in high])}"
        )
    print()
    print("## Worst Retained Candidates")
    print()
    print(
        "| rank | R | m | eff/m | top1 scaled | top2 scaled | "
        "greedy depth | terminal AB | terminal R | word |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    ranked = sorted(
        candidates,
        key=lambda candidate: (
            candidate.r_ratio >= threshold,
            objective_value(candidate, objective=objective),
            candidate.r_ratio,
        ),
        reverse=True,
    )
    for index, candidate in enumerate(ranked[:top], start=1):
        if skip_greedy:
            depth_text = "-"
            terminal_ab_text = "-"
            terminal_r_text = "-"
        else:
            depth, terminal_ab, terminal_r = greedy_terminal(
                candidate.word,
                ab_word=ab_word,
                ab_min_rho=ab_min_rho,
                max_steps=greedy_steps,
            )
            depth_text = str(depth)
            terminal_ab_text = str(terminal_ab)
            terminal_r_text = f"{terminal_r:.6f}"
        print(
            f"| {index} | {candidate.r_ratio:.6f} | {candidate.m} | "
            f"{candidate.eff_ratio:.3f} | {candidate.top1_scaled:.3f} | "
            f"{candidate.top2_scaled:.3f} | {depth_text} | {terminal_ab_text} | "
            f"{terminal_r_text} | `{as_word(candidate.word)}` |"
        )


def main() -> None:
    """Run counterexample search."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(100, 63))
    parser.add_argument("--threshold", type=float, default=0.9)
    parser.add_argument("--ab-shell-radius", type=int, default=5)
    parser.add_argument("--random-samples", type=int, default=2000)
    parser.add_argument("--rounds", type=int, default=5)
    parser.add_argument("--width", type=int, default=80)
    parser.add_argument("--children", type=int, default=12)
    parser.add_argument("--swaps", type=int, default=2)
    parser.add_argument("--objective", choices=("top2", "top1", "min-eff"), default="top2")
    parser.add_argument("--greedy-steps", type=int, default=20)
    parser.add_argument("--skip-greedy", action="store_true")
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20260601)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    length, odd_steps = args.row
    ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
    ab_min_rho = min_rho(ab_word)
    seeds = build_initial_candidates(
        args.row,
        ab_min_rho=ab_min_rho,
        ab_shell_radius=args.ab_shell_radius,
        random_samples=args.random_samples,
        rng=rng,
    )
    candidates = beam_search(
        seeds,
        ab_min_rho=ab_min_rho,
        threshold=args.threshold,
        objective=args.objective,
        rounds=args.rounds,
        width=args.width,
        children=args.children,
        swaps=args.swaps,
        rng=rng,
    )
    print_report(
        args.row,
        threshold=args.threshold,
        ab_word=ab_word,
        ab_min_rho=ab_min_rho,
        candidates=candidates,
        objective=args.objective,
        top=args.top,
        greedy_steps=args.greedy_steps,
        skip_greedy=args.skip_greedy,
    )


if __name__ == "__main__":
    main()
