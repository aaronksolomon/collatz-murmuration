"""Probe exact H2 cocycle responses around the AB word."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import (
    H2Move,
    cocycle_defect,
    cyclic_cocycle_profile,
    h2_moves_from_ab,
)
from collatz.cycles import uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H2Score:
    """Exact score for one H2 move."""

    move: H2Move
    floor_loss_bits: float
    active_loss: Fraction
    global_loss: Fraction
    new_wells: tuple[int, ...]
    max_kernel_residual: Fraction | None


def abs_fraction(value: Fraction) -> Fraction:
    """Return absolute value of a fraction."""
    return -value if value < 0 else value


def fraction_text(value: Fraction) -> str:
    """Return stable exact fraction text."""
    return f"{value.numerator}/{value.denominator}"


def fraction_log2_or_zero(value: Fraction) -> float:
    """Return approximate log2 of a positive exact value, with zero mapped to zero."""
    if value == 0:
        return 0.0
    return log2(value.numerator) - log2(value.denominator)


def residual_log_text(value: Fraction | None) -> str:
    """Return table text for an optional residual."""
    if value is None:
        return "n/a"
    return f"{fraction_log2_or_zero(value):.6f}"


def moved_word(ab_word: tuple[int, ...], *, removed: int, inserted: int) -> tuple[int, ...]:
    """Return AB word after one legal one-zero swap."""
    bits = list(ab_word)
    bits[removed] = 0
    bits[inserted] = 1
    return tuple(bits)


def response_for_move(
    ab_word: tuple[int, ...],
    *,
    removed: int,
    inserted: int,
) -> tuple[Fraction, ...]:
    """Return exact cocycle defect response for one H2 move."""
    return cocycle_defect(moved_word(ab_word, removed=removed, inserted=inserted), ab_word)


def kernel_baselines(
    ab_word: tuple[int, ...],
) -> tuple[
    int,
    int,
    dict[int, tuple[Fraction, ...]],
    dict[int, tuple[Fraction, ...]],
    tuple[Fraction, ...],
]:
    """Return baseline responses for complete-bipartite column-difference test."""
    ones = tuple(index for index, bit in enumerate(ab_word) if bit == 1)
    zeros = tuple(index for index, bit in enumerate(ab_word) if bit == 0)
    p0 = ones[0]
    q0 = zeros[0]
    p0_to_q = {
        q: response_for_move(ab_word, removed=p0, inserted=q)
        for q in zeros
    }
    p_to_q0 = {
        p: response_for_move(ab_word, removed=p, inserted=q0)
        for p in ones
    }
    p0_q0 = p0_to_q[q0]
    return p0, q0, p0_to_q, p_to_q0, p0_q0


def predicted_response(
    *,
    removed: int,
    inserted: int,
    p0_to_q: dict[int, tuple[Fraction, ...]],
    p_to_q0: dict[int, tuple[Fraction, ...]],
    p0_q0: tuple[Fraction, ...],
) -> tuple[Fraction, ...]:
    """Predict H2 response under an exact position-kernel difference model."""
    return tuple(
        q_value + p_value - base_value
        for q_value, p_value, base_value in zip(
            p0_to_q[inserted],
            p_to_q0[removed],
            p0_q0,
            strict=True,
        )
    )


def score_move(
    move: H2Move,
    *,
    ab_word: tuple[int, ...],
    ab_profile: tuple[Fraction, ...],
    ab_active_wells: tuple[int, ...],
    p0_to_q: dict[int, tuple[Fraction, ...]],
    p_to_q0: dict[int, tuple[Fraction, ...]],
    p0_q0: tuple[Fraction, ...],
    with_kernel_residual: bool,
) -> H2Score:
    """Return exact H2 score and kernel residual for one move."""
    profile = cyclic_cocycle_profile(move.word)
    response = tuple(
        value - reference
        for value, reference in zip(profile.fixed_points, ab_profile, strict=True)
    )
    ab_floor = min(ab_profile)
    word_floor = min(profile.fixed_points)
    global_loss = max(Fraction(0), ab_floor - word_floor)
    floor_loss_bits = log2(ab_floor.numerator) - log2(ab_floor.denominator)
    if word_floor < ab_floor:
        floor_loss_bits -= log2(word_floor.numerator) - log2(word_floor.denominator)
    else:
        floor_loss_bits = 0.0
    residual = None
    if with_kernel_residual:
        predicted = predicted_response(
            removed=move.removed_one,
            inserted=move.inserted_one,
            p0_to_q=p0_to_q,
            p_to_q0=p_to_q0,
            p0_q0=p0_q0,
        )
        residual = max(
            abs_fraction(actual - expected)
            for actual, expected in zip(response, predicted, strict=True)
        )
    return H2Score(
        move=move,
        floor_loss_bits=floor_loss_bits,
        active_loss=max(Fraction(0), *(-response[index] for index in ab_active_wells)),
        global_loss=global_loss,
        new_wells=profile.active_wells,
        max_kernel_residual=residual,
    )


def h2_scores(row: tuple[int, int], *, with_kernel_residual: bool) -> tuple[H2Score, ...]:
    """Score every H2 move for one AB row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_cocycle = cyclic_cocycle_profile(ab_word)
    ab_profile = ab_cocycle.fixed_points
    if with_kernel_residual:
        _p0, _q0, p0_to_q, p_to_q0, p0_q0 = kernel_baselines(ab_word)
    else:
        p0_to_q = {}
        p_to_q0 = {}
        p0_q0 = ()
    return tuple(
        score_move(
            move,
            ab_word=ab_word,
            ab_profile=ab_profile,
            ab_active_wells=ab_cocycle.active_wells,
            p0_to_q=p0_to_q,
            p_to_q0=p_to_q0,
            p0_q0=p0_q0,
            with_kernel_residual=with_kernel_residual,
        )
        for move in h2_moves_from_ab(*row)
    )


def write_csv(path: Path, scores: tuple[H2Score, ...]) -> None:
    """Write top H2 move records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "removed_one",
                "inserted_one",
                "word_int",
                "floor_loss_bits",
                "active_loss_log2",
                "global_loss_log2",
                "new_wells",
                "kernel_residual_computed",
                "max_kernel_residual_log2",
                "active_loss",
                "global_loss",
                "max_kernel_residual",
            )
        )
        for score in scores:
            writer.writerow(
                (
                    score.move.removed_one,
                    score.move.inserted_one,
                    score.move.word_int,
                    f"{score.floor_loss_bits:.17g}",
                    f"{fraction_log2_or_zero(score.active_loss):.17g}",
                    f"{fraction_log2_or_zero(score.global_loss):.17g}",
                    " ".join(str(index) for index in score.new_wells),
                    score.max_kernel_residual is not None,
                    ""
                    if score.max_kernel_residual is None
                    else f"{fraction_log2_or_zero(score.max_kernel_residual):.17g}",
                    fraction_text(score.active_loss),
                    fraction_text(score.global_loss),
                    ""
                    if score.max_kernel_residual is None
                    else fraction_text(score.max_kernel_residual),
                )
            )


def print_report(scores: tuple[H2Score, ...], *, row: tuple[int, int], top: int) -> None:
    """Print compact H2 report."""
    computed_residuals = [
        score.max_kernel_residual
        for score in scores
        if score.max_kernel_residual is not None
    ]
    nonzero_residuals = [residual for residual in computed_residuals if residual]
    active_nonzero = sum(1 for score in scores if score.active_loss > 0)
    global_nonzero = sum(1 for score in scores if score.global_loss > 0)
    print("# AB/Green H2 Probe")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(f"H2 moves: {len(scores)}")
    print(f"active-well loss nonzero: {active_nonzero}")
    print(f"global floor loss nonzero: {global_nonzero}")
    if not computed_residuals:
        print("kernel residual exact all: not computed")
    else:
        print(
            "kernel residual exact all: "
            f"{'yes' if not nonzero_residuals else 'no'}"
        )
    if computed_residuals and nonzero_residuals:
        print(
            "max kernel residual log2: "
            f"{fraction_log2_or_zero(max(nonzero_residuals)):.6f}"
        )
    print()
    print("## Largest Floor Loss")
    print()
    print(
        "| rank | removed | inserted | floor bits | active log2 | "
        "global log2 | residual log2 | wells |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|")
    for rank, score in enumerate(
        sorted(scores, key=lambda item: item.floor_loss_bits, reverse=True)[:top],
        start=1,
    ):
        print(
            f"| {rank} | {score.move.removed_one} | {score.move.inserted_one} | "
            f"{score.floor_loss_bits:.6f} | "
            f"{fraction_log2_or_zero(score.active_loss):.6f} | "
            f"{fraction_log2_or_zero(score.global_loss):.6f} | "
            f"{residual_log_text(score.max_kernel_residual)} | "
            f"{','.join(str(index) for index in score.new_wells)} |"
        )
    print()
    print("## Smallest Nonzero Floor Loss")
    print()
    print(
        "| rank | removed | inserted | floor bits | active log2 | "
        "global log2 | residual log2 | wells |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---|")
    positive = [score for score in scores if score.floor_loss_bits > 0]
    for rank, score in enumerate(
        sorted(positive, key=lambda item: item.floor_loss_bits)[:top],
        start=1,
    ):
        print(
            f"| {rank} | {score.move.removed_one} | {score.move.inserted_one} | "
            f"{score.floor_loss_bits:.6f} | "
            f"{fraction_log2_or_zero(score.active_loss):.6f} | "
            f"{fraction_log2_or_zero(score.global_loss):.6f} | "
            f"{residual_log_text(score.max_kernel_residual)} | "
            f"{','.join(str(index) for index in score.new_wells)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument(
        "--with-kernel-residual",
        action="store_true",
        help="Compute exact complete-bipartite position-kernel residuals.",
    )
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    scores = h2_scores(args.row, with_kernel_residual=args.with_kernel_residual)
    print_report(scores, row=args.row, top=args.top)
    if args.csv is not None:
        ranked = tuple(sorted(scores, key=lambda item: item.floor_loss_bits, reverse=True))
        write_csv(args.csv, ranked)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
