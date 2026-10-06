"""Inspect local-minimum affine systems for Hercher-facing cycle probes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import boundary_run_pairs, canonical_parity_vector, cycle_denominator
from collatz.hercher_analysis import parity_from_run_pairs, run_pair_affine, run_pair_cycle_affine
from tools.probe_floor_cokernel import as_word
from tools.probe_knight_near_frontier import discover_windows, rank_windows
from tools.profile_pareto_neighborhoods import parse_word


@dataclass(frozen=True)
class LocalAffineTransition:
    """One local-minimum block transition."""

    index: int
    one_run: int
    zero_run: int
    coefficient: int
    denominator: int
    offset: int
    start_residue: int
    forcing: Fraction
    log_slope: float


@dataclass(frozen=True)
class LocalAffineSystem:
    """Local-minimum affine system for one cyclic word."""

    word: tuple[int, ...]
    run_pairs: tuple[tuple[int, int], ...]
    transitions: tuple[LocalAffineTransition, ...]
    coefficient: int
    denominator: int
    offset: int
    cycle_denominator: int
    fixed_point: Fraction


def block_start_residue(coefficient: int, denominator: int, offset: int) -> int:
    """Return the congruence class making one block transition integral."""
    return (-offset * pow(coefficient, -1, denominator)) % denominator


def transition_for_run_pair(
    index: int,
    one_run: int,
    zero_run: int,
) -> LocalAffineTransition:
    """Return local affine data for one rise/fall block."""
    affine = run_pair_affine(one_run, zero_run)
    return LocalAffineTransition(
        index=index,
        one_run=one_run,
        zero_run=zero_run,
        coefficient=affine.coefficient,
        denominator=affine.denominator,
        offset=affine.offset,
        start_residue=block_start_residue(
            affine.coefficient,
            affine.denominator,
            affine.offset,
        ),
        forcing=Fraction(affine.offset, affine.denominator),
        log_slope=float(Fraction(affine.coefficient, affine.denominator)),
    )


def local_affine_system(word: tuple[int, ...]) -> LocalAffineSystem:
    """Return the local-minimum block system for a cyclic parity word."""
    canonical = canonical_parity_vector(word)
    run_pairs = boundary_run_pairs(canonical)
    if not run_pairs:
        raise ValueError("word must contain at least one 01 local-minimum boundary")
    block_word = parity_from_run_pairs(run_pairs)
    affine = run_pair_cycle_affine(run_pairs)
    denominator = cycle_denominator(block_word)
    return LocalAffineSystem(
        word=block_word,
        run_pairs=run_pairs,
        transitions=tuple(
            transition_for_run_pair(index, one_run, zero_run)
            for index, (one_run, zero_run) in enumerate(run_pairs)
        ),
        coefficient=affine.coefficient,
        denominator=affine.denominator,
        offset=affine.offset,
        cycle_denominator=denominator,
        fixed_point=affine.fixed_point(),
    )


def transition_equation(transition: LocalAffineTransition) -> str:
    """Return compact equation text for one transition."""
    return (
        f"{transition.denominator} x_{transition.index + 1} - "
        f"{transition.coefficient} x_{transition.index} = {transition.offset}"
    )


def range_summary(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return min/median/max for non-empty values."""
    if not values:
        raise ValueError("cannot summarize empty values")
    ordered = sorted(values)
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def print_system(system: LocalAffineSystem, *, word_limit: int) -> None:
    """Print one local affine system report."""
    word_text = as_word(system.word)
    if len(word_text) > word_limit:
        word_text = word_text[:word_limit] + "..."
    print("# Local-Minimum Affine System")
    print()
    print("| field | value |")
    print("|---|---:|")
    print(f"| row | ({len(system.word)},{sum(system.word)}) |")
    print(f"| local minima m | {len(system.run_pairs)} |")
    print(f"| max one-run | {max(one for one, _zero in system.run_pairs)} |")
    print(f"| max zero-run | {max(zero for _one, zero in system.run_pairs)} |")
    expansion_count = sum(transition.log_slope > 1 for transition in system.transitions)
    residue_fractions = tuple(
        transition.start_residue / transition.denominator
        for transition in system.transitions
    )
    slope_values = tuple(transition.log_slope for transition in system.transitions)
    forcing_values = tuple(float(transition.forcing) for transition in system.transitions)
    print(f"| expansion blocks | {expansion_count}/{len(system.transitions)} |")
    print(f"| slope min/median/max | {format_range(range_summary(slope_values), 3)} |")
    print(
        "| residue fraction min/median/max | "
        f"{format_range(range_summary(residue_fractions), 3)} |"
    )
    print(f"| forcing min/median/max | {format_range(range_summary(forcing_values), 3)} |")
    print(f"| global coefficient | {system.coefficient} |")
    print(f"| global denominator | {system.denominator} |")
    print(f"| cycle denominator D | {system.cycle_denominator} |")
    print(f"| rho | {system.offset} |")
    print(f"| fixed point | {system.fixed_point} |")
    print(f"| word | `{word_text}` |")
    print()
    print("## Block Transitions")
    print()
    print(
        "| i | block | equation | start congruence | forcing c/d | "
        "slope 3^k/2^(k+ell) |"
    )
    print("|---:|---|---|---:|---:|---:|")
    for transition in system.transitions:
        print(
            f"| {transition.index} | "
            f"1^{transition.one_run}0^{transition.zero_run} | "
            f"`{transition_equation(transition)}` | "
            f"{transition.start_residue} mod {transition.denominator} | "
            f"{transition.forcing} | {transition.log_slope:.6g} |"
        )


def print_window_systems(
    paths: tuple[Path, ...],
    *,
    samples: int,
    top: int,
) -> None:
    """Print local systems for top Knight-contrast saved windows."""
    ranked = rank_windows(
        discover_windows(paths),
        samples=samples,
        seed=20260529,
        row_filter=None,
    )
    selected = sorted(
        ranked,
        key=lambda item: (
            item.reverse_distance_percentile - item.christoffel_distance_percentile,
            item.record.floor_ratio or 0.0,
        ),
        reverse=True,
    )[:top]
    for item in selected:
        contrast = item.reverse_distance_percentile - item.christoffel_distance_percentile
        print(
            f"<!-- source={item.source} floor={item.record.floor_ratio:.6g} "
            f"contrast={contrast:.6g} -->"
        )
        print_system(local_affine_system(item.record.word), word_limit=96)
        print()


def main() -> None:
    """Run local-minimum affine system reports."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--word", type=parse_word)
    parser.add_argument("--paths", nargs="*", type=Path)
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--word-limit", type=int, default=96)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.word is None and not args.paths:
        raise SystemExit("provide --word or --paths")
    if args.word is not None:
        print_system(local_affine_system(args.word), word_limit=args.word_limit)
    if args.paths:
        print_window_systems(tuple(args.paths), samples=args.samples, top=args.top)


if __name__ == "__main__":
    main()
