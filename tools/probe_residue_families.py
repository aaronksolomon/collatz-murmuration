"""Compare cyclic numerator residues across fixed-row parity-word families."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import cmath
import random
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
    any_root_zero_hits: int
    all_root_zero_hits: int
    full_absorbed_count: int
    distinct_residues: int
    largest_fourier_frequency: int | None
    largest_fourier_magnitude: float | None
    baseline_zero_quantiles: tuple[int, int, int] | None = None
    baseline_distinct_quantiles: tuple[int, int, int] | None = None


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


def quantiles_10_50_90(values: tuple[int, ...]) -> tuple[int, int, int] | None:
    """Return nearest-rank 10/50/90 percentiles for integer samples."""
    if not values:
        return None
    ordered = sorted(values)
    last_index = len(ordered) - 1
    return (
        ordered[int(0.10 * last_index)],
        ordered[int(0.50 * last_index)],
        ordered[int(0.90 * last_index)],
    )


def sample_residue_baseline(
    residue_pool: tuple[int, ...],
    *,
    sample_size: int,
    samples: int,
    rng: random.Random,
) -> tuple[tuple[int, int], ...]:
    """Sample same-size residue summaries from a fixed-row baseline pool."""
    if sample_size < 0:
        raise ValueError("sample_size must be non-negative")
    if samples < 0:
        raise ValueError("samples must be non-negative")
    if sample_size == 0 or samples == 0 or sample_size > len(residue_pool):
        return ()

    indices = range(len(residue_pool))
    summaries = []
    for _ in range(samples):
        sampled = [residue_pool[index] for index in rng.sample(indices, sample_size)]
        summaries.append((sum(residue == 0 for residue in sampled), len(set(sampled))))
    return tuple(summaries)


def summarize_family(
    label: str,
    words: tuple[tuple[int, ...], ...],
    *,
    denominator: int,
    modulus: int,
    baseline_summaries: tuple[tuple[int, int], ...] = (),
) -> ResidueFamilySummary:
    """Return finite residue statistics for one family."""
    root_vectors = tuple(rho_vector(word) for word in words)
    residues = tuple(root_vector[0] % modulus for root_vector in root_vectors)
    frequency, magnitude = largest_fourier_coefficient(residues, modulus=modulus)
    zero_quantiles = quantiles_10_50_90(tuple(zero_hits for zero_hits, _ in baseline_summaries))
    distinct_quantiles = quantiles_10_50_90(
        tuple(distinct_residues for _, distinct_residues in baseline_summaries)
    )
    return ResidueFamilySummary(
        label=label,
        count=len(words),
        zero_hits=sum(residue == 0 for residue in residues),
        absorbed_count=sum(
            gcd(denominator, abs(root_vector[0])) % modulus == 0 for root_vector in root_vectors
        ),
        any_root_zero_hits=sum(
            any(root % modulus == 0 for root in root_vector) for root_vector in root_vectors
        ),
        all_root_zero_hits=sum(
            all(root % modulus == 0 for root in root_vector) for root_vector in root_vectors
        ),
        full_absorbed_count=sum(
            gcd(denominator, *(abs(root) for root in root_vector)) % modulus == 0
            for root_vector in root_vectors
        ),
        distinct_residues=len(set(residues)),
        largest_fourier_frequency=frequency,
        largest_fourier_magnitude=magnitude,
        baseline_zero_quantiles=zero_quantiles,
        baseline_distinct_quantiles=distinct_quantiles,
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


def format_quantiles(quantiles: tuple[int, int, int] | None) -> str:
    """Format 10/50/90 baseline quantiles."""
    if quantiles is None:
        return "-"
    low, median, high = quantiles
    return f"{low}/{median}/{high}"


def print_summaries(
    summaries: tuple[ResidueFamilySummary, ...],
    *,
    length: int,
    odd_steps: int,
    denominator: int,
    modulus: int,
    baseline_samples: int,
    baseline_source: str,
) -> None:
    """Print one residue pilot table."""
    print("# Fixed-Row Residue Family Pilot")
    print()
    print(
        f"row ({length},{odd_steps}) D={denominator} factors={factor_string(denominator)} "
        f"modulus={modulus}"
    )
    print(
        "| family | words | zero hits | baseline zero q10/50/90 | zero rate | "
        "root0 absorbed q | any root 0 | all roots 0 | full absorbed q | "
        "residues | baseline residues q10/50/90 | max Fourier |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for summary in summaries:
        zero_rate = summary.zero_hits / summary.count if summary.count else 0
        print(
            f"| {summary.label} | {summary.count} | {summary.zero_hits} | "
            f"{format_quantiles(summary.baseline_zero_quantiles)} | "
            f"{zero_rate:.3%} | {summary.absorbed_count} | "
            f"{summary.any_root_zero_hits} | {summary.all_root_zero_hits} | "
            f"{summary.full_absorbed_count} | {summary.distinct_residues} | "
            f"{format_quantiles(summary.baseline_distinct_quantiles)} | "
            f"{format_fourier(summary)} |"
        )
    print()
    print("Notes:")
    print("- Residues use the canonical parity-necklace root.")
    print(
        f"- Baselines use {baseline_samples} same-size random subsets from the "
        f"`{baseline_source}` fixed-row necklace universe when that pool is large enough."
    )
    print("- `root0 absorbed q` counts words whose canonical-root gcd with D contains the modulus.")
    print("- `full absorbed q` requires the modulus in the gcd of D and every cyclic numerator.")
    print("- Fourier magnitudes are normalized nontrivial coefficients on Z/qZ.")


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid pilot arguments."""
    if args.modulus <= 1:
        raise SystemExit("--modulus must be greater than 1")
    if args.minimum_ab_ratio < 0:
        raise SystemExit("--minimum-ab-ratio must be non-negative")
    if args.baseline_samples < 0:
        raise SystemExit("--baseline-samples must be non-negative")


def baseline_pool(
    *,
    all_words: tuple[tuple[int, ...], ...],
    family_words: tuple[tuple[int, ...], ...],
    modulus: int,
    source: str,
) -> tuple[int, ...]:
    """Return residues for the same-row baseline universe."""
    if source == "all":
        pool_words = all_words
    elif source == "complement":
        family_set = set(family_words)
        pool_words = tuple(word for word in all_words if word not in family_set)
    else:
        raise ValueError(f"unknown baseline source: {source}")
    return residues_at_root(pool_words, modulus=modulus)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", type=parse_row, default=(15, 9))
    parser.add_argument("--modulus", type=int, default=2617)
    parser.add_argument("--minimum-ab-ratio", type=float, default=0.9)
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument("--baseline-samples", type=int, default=200)
    parser.add_argument("--baseline-source", choices=("complement", "all"), default="complement")
    parser.add_argument("--seed", type=int, default=20260523)
    args = parser.parse_args()
    validate_args(args)

    length, odd_steps = args.row
    words = fixed_row_words(length, odd_steps, primitive_only=args.primitive_only)
    denominator = abs(cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps)))
    if denominator % args.modulus != 0:
        raise SystemExit("--modulus must divide the fixed-row denominator")

    families = (
        ("all", words),
        (
            f"AB floor >= {args.minimum_ab_ratio:g}",
            high_floor_words(
                words,
                minimum_ab_ratio=args.minimum_ab_ratio,
            ),
        ),
        ("ab_admissible", structural_words(words, label="ab_admissible")),
        ("has_00", structural_words(words, label="has_00")),
        ("long_one_run", structural_words(words, label="long_one_run")),
    )
    rng = random.Random(args.seed)
    summaries = []
    for label, family_words in families:
        baseline_summaries = ()
        if label != "all":
            pool = baseline_pool(
                all_words=words,
                family_words=family_words,
                modulus=args.modulus,
                source=args.baseline_source,
            )
            baseline_summaries = sample_residue_baseline(
                pool,
                sample_size=len(family_words),
                samples=args.baseline_samples,
                rng=rng,
            )
        summaries.append(
            summarize_family(
                label,
                family_words,
                denominator=denominator,
                modulus=args.modulus,
                baseline_summaries=baseline_summaries,
            )
        )
    print_summaries(
        tuple(summaries),
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        modulus=args.modulus,
        baseline_samples=args.baseline_samples,
        baseline_source=args.baseline_source,
    )


if __name__ == "__main__":
    main()
