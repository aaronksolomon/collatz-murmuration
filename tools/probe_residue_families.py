"""Compare cyclic numerator residues across fixed-row parity-word families."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import cmath
from collections import Counter
from dataclasses import dataclass
from math import gcd, tau

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import structural_class
from collatz.cycles import (
    all_words_with_u,
    canonical_parity_vector,
    cycle_denominator,
    rho_vector,
)
from tools.probe_cycle_obstructions import factor_string, primitive_period
from tools.sequence_structure_panel import ab_reference


@dataclass(frozen=True)
class ResidueFamilySummary:
    """Residue statistics for one fixed-row word family."""

    label: str
    count: int
    zero_hits: int
    absorbed_count: int
    distinct_residues: int
    largest_fourier_frequency: int | None
    largest_fourier_magnitude: float | None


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


def fixed_row_words(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
) -> tuple[tuple[int, ...], ...]:
    """Return canonical fixed-row words with optional primitive filtering."""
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


def residues_at_root(words: tuple[tuple[int, ...], ...], *, modulus: int) -> tuple[int, ...]:
    """Return canonical-root cyclic numerators modulo one modulus."""
    return tuple(rho_vector(word)[0] % modulus for word in words)


def largest_fourier_coefficient(
    residues: tuple[int, ...],
    *,
    modulus: int,
) -> tuple[int | None, float | None]:
    """Return largest nontrivial normalized Fourier coefficient."""
    if not residues or modulus <= 1:
        return None, None

    counts = Counter(residues)
    best_frequency = 1
    best_magnitude = 0.0
    for frequency in range(1, modulus):
        coefficient = sum(
            count * cmath.exp(tau * 1j * frequency * residue / modulus)
            for residue, count in counts.items()
        ) / len(residues)
        magnitude = abs(coefficient)
        if magnitude > best_magnitude:
            best_frequency = frequency
            best_magnitude = magnitude
    return best_frequency, best_magnitude


def summarize_family(
    label: str,
    words: tuple[tuple[int, ...], ...],
    *,
    denominator: int,
    modulus: int,
) -> ResidueFamilySummary:
    """Return finite residue statistics for one family."""
    residues = residues_at_root(words, modulus=modulus)
    frequency, magnitude = largest_fourier_coefficient(residues, modulus=modulus)
    return ResidueFamilySummary(
        label=label,
        count=len(words),
        zero_hits=sum(residue == 0 for residue in residues),
        absorbed_count=sum(
            gcd(denominator, abs(rho_vector(word)[0])) % modulus == 0
            for word in words
        ),
        distinct_residues=len(set(residues)),
        largest_fourier_frequency=frequency,
        largest_fourier_magnitude=magnitude,
    )


def high_floor_words(
    words: tuple[tuple[int, ...], ...],
    *,
    minimum_ab_ratio: float,
) -> tuple[tuple[int, ...], ...]:
    """Return words whose same-row AB floor ratio clears one cutoff."""
    retained = []
    for word in words:
        ratio, _ = ab_reference(word)
        if ratio is not None and ratio >= minimum_ab_ratio:
            retained.append(word)
    return tuple(retained)


def structural_words(
    words: tuple[tuple[int, ...], ...],
    *,
    label: str,
) -> tuple[tuple[int, ...], ...]:
    """Return words in one coarse structural class."""
    return tuple(word for word in words if structural_class(word) == label)


def format_fourier(summary: ResidueFamilySummary) -> str:
    """Format the largest Fourier coefficient."""
    if summary.largest_fourier_frequency is None or summary.largest_fourier_magnitude is None:
        return "-"
    return f"t={summary.largest_fourier_frequency}; {summary.largest_fourier_magnitude:.3f}"


def print_summaries(
    summaries: tuple[ResidueFamilySummary, ...],
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    modulus: int,
) -> None:
    """Print one residue pilot table."""
    print("# Fixed-Row Residue Family Pilot")
    print()
    print(
        f"row ({length},{odd_steps}) D={denominator} factors={factor_string(denominator)} "
        f"modulus={modulus}"
    )
    print("| family | words | zero hits | zero rate | absorbed q | residues | max Fourier |")
    print("|---|---:|---:|---:|---:|---:|---|")
    for summary in summaries:
        zero_rate = summary.zero_hits / summary.count if summary.count else 0
        print(
            f"| {summary.label} | {summary.count} | {summary.zero_hits} | "
            f"{zero_rate:.3%} | {summary.absorbed_count} | {summary.distinct_residues} | "
            f"{format_fourier(summary)} |"
        )
    print()
    print("Notes:")
    print("- Residues use the canonical parity-necklace root.")
    print("- `absorbed q` counts words whose canonical-root gcd with D contains the modulus.")
    print("- Fourier magnitudes are normalized nontrivial coefficients on Z/qZ.")


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid pilot arguments."""
    if args.modulus <= 1:
        raise SystemExit("--modulus must be greater than 1")
    if args.minimum_ab_ratio < 0:
        raise SystemExit("--minimum-ab-ratio must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, default=(15, 9))
    parser.add_argument("--modulus", type=int, default=2617)
    parser.add_argument("--minimum-ab-ratio", type=float, default=0.9)
    parser.add_argument("--primitive-only", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    length, odd_steps = args.row
    words = fixed_row_words(length, odd_steps, primitive_only=args.primitive_only)
    denominator = abs(cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps)))
    if denominator % args.modulus != 0:
        raise SystemExit("--modulus must divide the fixed-row denominator")

    families = (
        ("all", words),
        (f"AB floor >= {args.minimum_ab_ratio:g}", high_floor_words(
            words,
            minimum_ab_ratio=args.minimum_ab_ratio,
        )),
        ("ab_admissible", structural_words(words, label="ab_admissible")),
        ("has_00", structural_words(words, label="has_00")),
        ("long_one_run", structural_words(words, label="long_one_run")),
    )
    summaries = tuple(
        summarize_family(label, family_words, denominator=denominator, modulus=args.modulus)
        for label, family_words in families
    )
    print_summaries(
        summaries,
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        modulus=args.modulus,
    )


if __name__ == "__main__":
    main()
