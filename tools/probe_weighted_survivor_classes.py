"""Probe structural collapse among fixed-row weighted-floor survivors."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from collections import Counter
from dataclasses import dataclass
from math import ceil
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import cyclic_gap_factor_discrepancy, structural_class
from collatz.cycles import (
    a_run_lengths_between_b_blocks,
    ab_block_pattern,
    ab_counts,
    ab_pattern_to_parity,
    all_words_with_u,
    boundary_run_pairs,
    canonical_parity_vector,
    cyclic_rotations,
    uniform_ab_parity_vector,
)
from tools.probe_weighted_recovery_profiles import (
    RecoveryProfile,
    ab_profile_context,
    parse_row,
    profile_word,
    random_swaps,
)


@dataclass(frozen=True)
class SurvivorShape:
    """Structural summary of one weighted-recovery profile."""

    profile: RecoveryProfile
    structural_class: str
    cyclic_ab_distance: int
    ab_gap_discrepancy: int | None
    zero_defect_mass: int
    long_one_defect_mass: int


@dataclass(frozen=True)
class FilterSpec:
    """One fixed weighted-loss and AB-timed early-mass filter."""

    max_loss: float
    mass_filter: str

    def label(self) -> str:
        """Return compact text for output tables."""
        return f"loss<={self.max_loss:g} {self.mass_filter}"


def exact_necklaces(length: int, odd_steps: int) -> Iterable[tuple[int, ...]]:
    """Yield fixed-weight necklaces once using the package canonical convention."""
    seen: set[tuple[int, ...]] = set()
    for word in all_words_with_u(length, odd_steps):
        canonical = canonical_parity_vector(word)
        if canonical not in seen:
            seen.add(canonical)
            yield canonical


def random_fixed_weight_words(
    length: int,
    odd_steps: int,
    *,
    samples: int,
    rng: random.Random,
) -> Iterable[tuple[int, ...]]:
    """Yield uniformly sampled fixed-weight words, deduped by necklace."""
    seen: set[tuple[int, ...]] = set()
    positions = tuple(range(length))
    while len(seen) < samples:
        ones = set(rng.sample(positions, odd_steps))
        word = canonical_parity_vector(tuple(int(index in ones) for index in positions))
        if word not in seen:
            seen.add(word)
            yield word


def random_ab_words(
    length: int,
    odd_steps: int,
    *,
    samples: int,
    rng: random.Random,
) -> Iterable[tuple[int, ...]]:
    """Yield random AB-admissible words, deduped by parity necklace."""
    a_count, b_count = ab_counts(length, odd_steps)
    positions = tuple(range(a_count + b_count))
    seen: set[tuple[int, ...]] = set()
    while len(seen) < samples:
        b_positions = set(rng.sample(positions, b_count))
        pattern = "".join("B" if position in b_positions else "A" for position in positions)
        word = canonical_parity_vector(ab_pattern_to_parity(pattern))
        if word not in seen:
            seen.add(word)
            yield word


def cyclic_ab_distance(word: tuple[int, ...], ab_word: tuple[int, ...]) -> int:
    """Return minimum Hamming distance to any cyclic AB rotation."""
    return min(
        sum(left != right for left, right in zip(word, rotation, strict=True))
        for rotation in cyclic_rotations(ab_word)
    )


def gap_discrepancy(word: tuple[int, ...]) -> int | None:
    """Return AB gap discrepancy for admissible words and ``None`` otherwise."""
    if structural_class(word) != "ab_admissible":
        return None
    gaps = a_run_lengths_between_b_blocks(ab_block_pattern(word))
    return cyclic_gap_factor_discrepancy(gaps) if gaps else 0


def run_defect_masses(word: tuple[int, ...]) -> tuple[int, int]:
    """Return mass outside isolated-zero, one-run-length-one-or-two shape."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return (0, max(0, len(word) - 2)) if word[0] else (max(0, len(word) - 1), 0)
    return (
        sum(max(0, zero_run - 1) for _, zero_run in pairs),
        sum(max(0, one_run - 2) for one_run, _ in pairs),
    )


def summarize_word(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> SurvivorShape:
    """Profile one word and attach structural descriptors."""
    zero_defect_mass, long_one_defect_mass = run_defect_masses(word)
    return SurvivorShape(
        profile=profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes),
        structural_class=structural_class(word),
        cyclic_ab_distance=cyclic_ab_distance(word, ab_word),
        ab_gap_discrepancy=gap_discrepancy(word),
        zero_defect_mass=zero_defect_mass,
        long_one_defect_mass=long_one_defect_mass,
    )


def nearest_rank(values: list[float | int], fraction: float) -> float | int:
    """Return a nearest-rank quantile."""
    ranked = sorted(values)
    if fraction == 0:
        return ranked[0]
    return ranked[ceil(fraction * len(ranked)) - 1]


def span(values: list[float | int], *, digits: int = 3) -> str:
    """Return minimum, median, and maximum output text."""
    if not values:
        return "-"
    fields = []
    for fraction in (0.0, 0.5, 1.0):
        value = nearest_rank(values, fraction)
        fields.append(f"{value:.{digits}f}" if isinstance(value, float) else str(value))
    return "/".join(fields)


def profile_passes(shape: SurvivorShape, spec: FilterSpec, *, ab_profile: RecoveryProfile) -> bool:
    """Return whether one profile survives a weighted and early-mass filter."""
    if shape.profile.weighted_loss_bits > spec.max_loss:
        return False
    if spec.mass_filter == "any":
        return True
    if spec.mass_filter == "T5":
        return shape.profile.ab_q05_step <= ab_profile.ab_q05_step
    if spec.mass_filter == "T10":
        return shape.profile.ab_q10_step <= ab_profile.ab_q10_step
    if spec.mass_filter == "T5+T10":
        return (
            shape.profile.ab_q05_step <= ab_profile.ab_q05_step
            and shape.profile.ab_q10_step <= ab_profile.ab_q10_step
        )
    raise ValueError(f"unknown mass filter {spec.mass_filter!r}")


def class_counts(shapes: list[SurvivorShape]) -> str:
    """Return compact structural-class counts."""
    counts = Counter(shape.structural_class for shape in shapes)
    return " ".join(f"{name}:{counts[name]}" for name in sorted(counts)) or "-"


def print_filter_table(
    label: str,
    shapes: list[SurvivorShape],
    *,
    specs: tuple[FilterSpec, ...],
    ab_profile: RecoveryProfile,
    top: int,
) -> None:
    """Print structural collapse summaries for one sample family."""
    print()
    print(f"### {label}")
    print("sample", len(shapes), "classes", class_counts(shapes))
    print(
        "| filter | keep | classes | AB dist | gap disc | zero defect | one defect | runs 0:1 |"
    )
    print("|---|---:|---|---|---|---|---|---|")
    for spec in specs:
        survivors = [
            shape
            for shape in shapes
            if profile_passes(shape, spec, ab_profile=ab_profile)
        ]
        gap_discrepancies = [
            value
            for shape in survivors
            if (value := shape.ab_gap_discrepancy) is not None
        ]
        print(
            f"| {spec.label()} | {len(survivors)} | {class_counts(survivors)} | "
            f"{span([shape.cyclic_ab_distance for shape in survivors], digits=0)} | "
            f"{span(gap_discrepancies, digits=0)} | "
            f"{span([shape.zero_defect_mass for shape in survivors], digits=0)} | "
            f"{span([shape.long_one_defect_mass for shape in survivors], digits=0)} | "
            f"{span([shape.profile.max_zero_run for shape in survivors], digits=0)}:"
            f"{span([shape.profile.max_one_run for shape in survivors], digits=0)} |"
        )

    strongest = sorted(shapes, key=lambda shape: shape.profile.weighted_loss_bits)[:top]
    print()
    print("| best loss | class | AB T5 | AB T10 | AB dist | gap disc | runs | word |")
    print("|---:|---|---:|---:|---:|---:|---|---|")
    for shape in strongest:
        profile = shape.profile
        print(
            f"| {profile.weighted_loss_bits:.4f} | {shape.structural_class} | "
            f"{profile.ab_q05_step} | {profile.ab_q10_step} | {shape.cyclic_ab_distance} | "
            f"{shape.ab_gap_discrepancy if shape.ab_gap_discrepancy is not None else '-'} | "
            f"{profile.max_zero_run}:{profile.max_one_run} | "
            f"`{''.join(str(bit) for bit in profile.word)}` |"
        )


def shapes_for_words(
    words: Iterable[tuple[int, ...]],
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> list[SurvivorShape]:
    """Profile one finite word family."""
    return [
        summarize_word(
            word,
            ab_word=ab_word,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        for word in words
    ]


def parse_losses(text: str) -> tuple[float, ...]:
    """Parse comma-separated loss budgets."""
    try:
        losses = tuple(float(field) for field in text.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("--losses expects comma-separated numbers") from exc
    if not losses or any(loss < 0 for loss in losses):
        raise argparse.ArgumentTypeError("--losses expects nonnegative budgets")
    return losses


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.exact_max_length <= 0:
        raise SystemExit("--exact-max-length must be positive")
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.ab_band_samples <= 0:
        raise SystemExit("--ab-band-samples must be positive")
    if args.ab_swap_samples <= 0:
        raise SystemExit("--ab-swap-samples must be positive")
    if args.ab_swap_depth <= 0:
        raise SystemExit("--ab-swap-depth must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--exact-max-length", type=int, default=22)
    parser.add_argument("--samples", type=int, default=4_000)
    parser.add_argument("--ab-band-samples", type=int, default=2_000)
    parser.add_argument("--ab-swap-samples", type=int, default=2_000)
    parser.add_argument("--ab-swap-depth", type=int, default=8)
    parser.add_argument("--losses", type=parse_losses, default=(0.25, 0.5, 1.0, 2.0, 4.0))
    parser.add_argument(
        "--mass-filter",
        action="append",
        choices=("any", "T5", "T10", "T5+T10"),
    )
    parser.add_argument("--random-seed", type=int, default=20260522)
    parser.add_argument("--top", type=int, default=5)
    args = parser.parse_args()
    validate_args(args)

    rows = args.row or [(22, 13), (65, 41), (149, 94), (233, 147)]
    mass_filters = tuple(args.mass_filter or ("any", "T10", "T5+T10"))
    specs = tuple(
        FilterSpec(max_loss=loss, mass_filter=mass_filter)
        for loss in args.losses
        for mass_filter in mass_filters
    )
    rng = random.Random(args.random_seed)

    print("weighted survivor class probe")
    print("filters use AB floor-root timing thresholds for T5 and T10")
    for length, odd_steps in rows:
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        ab_profile = profile_word(ab_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
        print()
        print(f"## row ({length},{odd_steps})")
        print(
            "AB",
            f"weight-root T5={ab_profile.ab_q05_step}",
            f"T10={ab_profile.ab_q10_step}",
            f"word={''.join(str(bit) for bit in ab_word)}",
        )
        if length <= args.exact_max_length:
            print_filter_table(
                "exact necklaces",
                shapes_for_words(
                    exact_necklaces(length, odd_steps),
                    ab_word=ab_word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                ),
                specs=specs,
                ab_profile=ab_profile,
                top=args.top,
            )
            continue
        print_filter_table(
            "random fixed-weight necklaces",
            shapes_for_words(
                random_fixed_weight_words(length, odd_steps, samples=args.samples, rng=rng),
                ab_word=ab_word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            ),
            specs=specs,
            ab_profile=ab_profile,
            top=args.top,
        )
        print_filter_table(
            "random AB-band necklaces",
            shapes_for_words(
                random_ab_words(
                    length,
                    odd_steps,
                    samples=args.ab_band_samples,
                    rng=rng,
                ),
                ab_word=ab_word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            ),
            specs=specs,
            ab_profile=ab_profile,
            top=args.top,
        )
        print_filter_table(
            f"AB swaps depth={args.ab_swap_depth}",
            shapes_for_words(
                random_swaps(
                    ab_word,
                    depth=args.ab_swap_depth,
                    samples=args.ab_swap_samples,
                    rng=rng,
                ),
                ab_word=ab_word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
            ),
            specs=specs,
            ab_profile=ab_profile,
            top=args.top,
        )


if __name__ == "__main__":
    main()
