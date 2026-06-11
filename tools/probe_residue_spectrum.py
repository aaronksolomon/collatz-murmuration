"""Probe fixed-row cyclic numerator residue spectra.

This is the first artifact for the formal-cycle residue-spectrum exploration.
It measures how selected fixed-row word families distribute under
``rho(word) mod q`` for a chosen factor ``q`` of ``D(n,u)=2^n-3^u``.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import cmath
import random
from collections import Counter
from dataclasses import dataclass
from math import comb, log2, sqrt, tau

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import structural_class
from collatz.cycles import all_words_with_u, canonical_parity_vector, cycle_denominator
from collatz.cycles import cyclic_numerator as rho
from tools.probe_cycle_obstructions import factor_string, prime_factorization, primitive_period
from tools.sequence_structure_panel import ab_reference

FamilyName = str


@dataclass(frozen=True)
class SpectrumSummary:
    """Residue-spectrum statistics for one family."""

    family: str
    count: int
    modulus: int
    zero_hits: int
    near_zero_hits: int
    min_distance: int
    median_distance: int
    distinct_residues: int
    entropy_bits: float
    entropy_ratio: float
    support_entropy_ratio: float
    max_residue_share: float
    expected_zero_hits: float
    zero_z_score: float
    expected_near_zero_hits: float
    near_zero_z_score: float
    largest_fourier_frequency: int | None
    largest_fourier_magnitude: float | None
    baseline_zero_quantiles: tuple[int, int, int] | None = None
    baseline_near_zero_quantiles: tuple[int, int, int] | None = None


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


def prime_power_factors(value: int) -> tuple[int, ...]:
    """Return prime-power factors of ``value``."""
    if value <= 0:
        raise ValueError("value must be positive")
    return tuple(prime**exponent for prime, exponent in prime_factorization(value))


def default_modulus(denominator: int) -> int:
    """Return the largest prime-power factor of ``denominator``."""
    factors = prime_power_factors(abs(denominator))
    if not factors:
        return abs(denominator)
    return max(factors)


def fixed_row_words(
    length: int,
    odd_steps: int,
    *,
    rooted: bool = False,
    primitive_only: bool = False,
) -> tuple[tuple[int, ...], ...]:
    """Return fixed-row words, either rooted words or canonical necklaces."""
    if rooted:
        words = tuple(all_words_with_u(length, odd_steps))
        if primitive_only:
            words = tuple(word for word in words if primitive_period(word) == length)
        return words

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


def residue_distance(residue: int, modulus: int) -> int:
    """Return circular distance from ``residue`` to zero modulo ``modulus``."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    reduced = residue % modulus
    return min(reduced, (-reduced) % modulus)


def residues_for_words(words: tuple[tuple[int, ...], ...], *, modulus: int) -> tuple[int, ...]:
    """Return canonical-root residues for words."""
    return tuple(rho(word) % modulus for word in words)


def residue_entropy_bits(residues: tuple[int, ...]) -> float:
    """Return Shannon entropy of a residue multiset in bits."""
    if not residues:
        return 0.0
    counts = Counter(residues)
    total = len(residues)
    entropy = -sum((count / total) * log2(count / total) for count in counts.values())
    return max(0.0, entropy)


def near_zero_residue_count(*, modulus: int, near_zero_distance: int) -> int:
    """Return number of residues whose circular distance to zero is in range."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if near_zero_distance < 0:
        raise ValueError("near_zero_distance must be non-negative")
    return min(modulus, 2 * near_zero_distance + 1)


def binomial_z_score(*, observed: int, trials: int, probability: float) -> float:
    """Return normal z-score for a binomial count."""
    if trials <= 0:
        return 0.0
    if probability < 0.0 or probability > 1.0:
        raise ValueError("probability must be in [0, 1]")
    expected = trials * probability
    variance = trials * probability * (1.0 - probability)
    if variance <= 0.0:
        return 0.0
    return (observed - expected) / sqrt(variance)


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
    """Return nearest-rank integer quantiles."""
    if not values:
        return None
    ordered = sorted(values)
    last = len(ordered) - 1
    return ordered[int(0.10 * last)], ordered[int(0.50 * last)], ordered[int(0.90 * last)]


def summarize_residue_spectrum(
    family: str,
    residues: tuple[int, ...],
    *,
    modulus: int,
    near_zero_distance: int = 0,
    baseline_summaries: tuple[tuple[int, int], ...] = (),
) -> SpectrumSummary:
    """Return residue-spectrum statistics for one residue multiset."""
    if modulus <= 1:
        raise ValueError("modulus must be greater than 1")
    if near_zero_distance < 0:
        raise ValueError("near_zero_distance must be non-negative")

    distances = tuple(residue_distance(residue, modulus) for residue in residues)
    counts = Counter(residues)
    entropy = residue_entropy_bits(residues)
    frequency, magnitude = largest_fourier_coefficient(residues, modulus=modulus)
    max_entropy = log2(modulus)
    support_capacity = min(modulus, len(residues))
    support_max_entropy = log2(support_capacity) if support_capacity > 1 else 0.0
    zero_quantiles = quantiles_10_50_90(tuple(zero for zero, _near in baseline_summaries))
    near_quantiles = quantiles_10_50_90(tuple(near for _zero, near in baseline_summaries))
    zero_hits = sum(residue == 0 for residue in residues)
    near_zero_hits = sum(distance <= near_zero_distance for distance in distances)
    near_zero_probability = near_zero_residue_count(
        modulus=modulus,
        near_zero_distance=near_zero_distance,
    ) / modulus

    return SpectrumSummary(
        family=family,
        count=len(residues),
        modulus=modulus,
        zero_hits=zero_hits,
        near_zero_hits=near_zero_hits,
        min_distance=min(distances) if distances else 0,
        median_distance=quantiles_10_50_90(distances)[1] if distances else 0,
        distinct_residues=len(counts),
        entropy_bits=entropy,
        entropy_ratio=entropy / max_entropy if max_entropy else 0.0,
        support_entropy_ratio=entropy / support_max_entropy if support_max_entropy else 0.0,
        max_residue_share=(counts.most_common(1)[0][1] / len(residues)) if residues else 0.0,
        expected_zero_hits=len(residues) / modulus,
        zero_z_score=binomial_z_score(
            observed=zero_hits,
            trials=len(residues),
            probability=1.0 / modulus,
        ),
        expected_near_zero_hits=len(residues) * near_zero_probability,
        near_zero_z_score=binomial_z_score(
            observed=near_zero_hits,
            trials=len(residues),
            probability=near_zero_probability,
        ),
        largest_fourier_frequency=frequency,
        largest_fourier_magnitude=magnitude,
        baseline_zero_quantiles=zero_quantiles,
        baseline_near_zero_quantiles=near_quantiles,
    )


def high_floor_words(
    words: tuple[tuple[int, ...], ...],
    *,
    minimum_ab_ratio: float,
) -> tuple[tuple[int, ...], ...]:
    """Return words whose AB floor ratio clears ``minimum_ab_ratio``."""
    retained = []
    for word in words:
        ratio, _loss = ab_reference(word)
        if ratio is not None and ratio >= minimum_ab_ratio:
            retained.append(word)
    return tuple(retained)


def family_words(
    name: FamilyName,
    words: tuple[tuple[int, ...], ...],
    *,
    minimum_ab_ratio: float,
) -> tuple[tuple[int, ...], ...]:
    """Return one named word family from a fixed-row universe."""
    if name == "all":
        return words
    if name == "high_floor":
        return high_floor_words(words, minimum_ab_ratio=minimum_ab_ratio)
    if name in {"ab_admissible", "has_00", "long_one_run"}:
        return tuple(word for word in words if structural_class(word) == name)
    raise ValueError(f"unknown family: {name}")


def baseline_summaries_from_pool(
    pool_residues: tuple[int, ...],
    *,
    modulus: int,
    sample_size: int,
    samples: int,
    near_zero_distance: int,
    rng: random.Random,
) -> tuple[tuple[int, int], ...]:
    """Return same-size baseline summaries from a residue pool."""
    if sample_size <= 0 or samples <= 0 or sample_size > len(pool_residues):
        return ()
    indices = range(len(pool_residues))
    summaries = []
    for _ in range(samples):
        sampled = tuple(pool_residues[index] for index in rng.sample(indices, sample_size))
        summaries.append(
            (
                sum(residue == 0 for residue in sampled),
                sum(
                    residue_distance(residue, modulus) <= near_zero_distance
                    for residue in sampled
                ),
            )
        )
    return tuple(summaries)


def build_summaries(
    words: tuple[tuple[int, ...], ...],
    *,
    families: tuple[str, ...],
    modulus: int,
    minimum_ab_ratio: float,
    near_zero_distance: int,
    baseline_samples: int,
    rng: random.Random,
) -> tuple[SpectrumSummary, ...]:
    """Build residue-spectrum summaries for selected families."""
    all_residues = residues_for_words(words, modulus=modulus)
    summaries = []
    for family in families:
        selected = family_words(family, words, minimum_ab_ratio=minimum_ab_ratio)
        residues = residues_for_words(selected, modulus=modulus)
        baseline = ()
        if family != "all":
            selected_set = set(selected)
            pool_words = tuple(word for word in words if word not in selected_set)
            pool_residues = residues_for_words(pool_words, modulus=modulus)
            baseline = baseline_summaries_from_pool(
                pool_residues or all_residues,
                modulus=modulus,
                sample_size=len(selected),
                samples=baseline_samples,
                near_zero_distance=near_zero_distance,
                rng=rng,
            )
        summaries.append(
            summarize_residue_spectrum(
                family,
                residues,
                modulus=modulus,
                near_zero_distance=near_zero_distance,
                baseline_summaries=baseline,
            )
        )
    return tuple(summaries)


def format_optional_float(value: float | None, *, digits: int = 3) -> str:
    """Return display text for an optional float."""
    return "-" if value is None else f"{value:.{digits}f}"


def format_optional_int(value: int | None) -> str:
    """Return display text for an optional integer."""
    return "-" if value is None else str(value)


def format_quantiles(value: tuple[int, int, int] | None) -> str:
    """Return display text for optional quantiles."""
    return "-" if value is None else f"{value[0]}/{value[1]}/{value[2]}"


def print_report(
    summaries: tuple[SpectrumSummary, ...],
    *,
    row: tuple[int, int],
    denominator: int,
    rooted: bool,
    primitive_only: bool,
    near_zero_distance: int,
    baseline_samples: int,
) -> None:
    """Print a markdown residue-spectrum report."""
    length, odd_steps = row
    universe = "rooted words" if rooted else "necklaces"
    if primitive_only:
        universe = f"primitive {universe}"
    print("# Fixed-Row Residue Spectrum")
    print()
    print(
        f"row=({length},{odd_steps}) D={denominator} factors={factor_string(abs(denominator))} "
        f"universe={universe} total_rooted={comb(length, odd_steps):,}"
    )
    print(
        f"near-zero distance <= {near_zero_distance}; "
        f"baseline samples={baseline_samples}"
    )
    print()
    print(
        "| family | words | zero | baseline zero q10/50/90 | near-zero | "
        "baseline near q10/50/90 | expected zero | z zero | expected near | z near | "
        "min dist | median dist | residues | entropy mod/cap | max share | max Fourier |"
    )
    print(
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"
    )
    for summary in summaries:
        fourier = (
            "-"
            if summary.largest_fourier_frequency is None
            else (
                f"t={summary.largest_fourier_frequency}; "
                f"{format_optional_float(summary.largest_fourier_magnitude)}"
            )
        )
        print(
            f"| {summary.family} | {summary.count} | {summary.zero_hits} | "
            f"{format_quantiles(summary.baseline_zero_quantiles)} | "
            f"{summary.near_zero_hits} | "
            f"{format_quantiles(summary.baseline_near_zero_quantiles)} | "
            f"{summary.expected_zero_hits:.2f} | {summary.zero_z_score:.2f} | "
            f"{summary.expected_near_zero_hits:.2f} | {summary.near_zero_z_score:.2f} | "
            f"{summary.min_distance} | {summary.median_distance} | "
            f"{summary.distinct_residues} | "
            f"{summary.entropy_ratio:.3f}/{summary.support_entropy_ratio:.3f} | "
            f"{summary.max_residue_share:.3f} | {fourier} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(18, 11))
    parser.add_argument("--modulus", type=int, default=None)
    parser.add_argument("--rooted", action="store_true")
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument(
        "--family",
        action="append",
        choices=("all", "high_floor", "ab_admissible", "has_00", "long_one_run"),
        help="Family to include. May be repeated.",
    )
    parser.add_argument("--minimum-ab-ratio", type=float, default=0.9)
    parser.add_argument("--near-zero-distance", type=int, default=0)
    parser.add_argument("--baseline-samples", type=int, default=200)
    parser.add_argument("--seed", type=int, default=20260608)
    parser.add_argument("--allow-nonfactor", action="store_true")
    args = parser.parse_args()

    length, odd_steps = args.row
    denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
    if denominator <= 0:
        raise SystemExit("row must have positive D=2^n-3^u")
    modulus = args.modulus or default_modulus(denominator)
    if modulus <= 1:
        raise SystemExit("--modulus must be greater than 1")
    if denominator % modulus != 0 and not args.allow_nonfactor:
        raise SystemExit("--modulus must divide D unless --allow-nonfactor is set")

    words = fixed_row_words(
        length,
        odd_steps,
        rooted=args.rooted,
        primitive_only=args.primitive_only,
    )
    summaries = build_summaries(
        words,
        families=tuple(args.family or ("all", "high_floor", "ab_admissible", "has_00")),
        modulus=modulus,
        minimum_ab_ratio=args.minimum_ab_ratio,
        near_zero_distance=args.near_zero_distance,
        baseline_samples=args.baseline_samples,
        rng=random.Random(args.seed),
    )
    print_report(
        summaries,
        row=args.row,
        denominator=denominator,
        rooted=args.rooted,
        primitive_only=args.primitive_only,
        near_zero_distance=args.near_zero_distance,
        baseline_samples=args.baseline_samples,
    )


if __name__ == "__main__":
    main()
