"""Carry parity-word witnesses back to integer residue cylinders."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import affine_for_parity_vector
from collatz.maps import accelerated_collatz_step
from tools.profile_pareto_neighborhoods import parse_word


@dataclass(frozen=True)
class CylinderProfile:
    """Parity cylinder and nearest fixed-point lift data."""

    word: tuple[int, ...]
    residue: int
    modulus: int
    fixed_point: Fraction
    fixed_gap_to_cylinder: Fraction
    best_start: int
    best_end: int
    best_gap: int
    best_relative_gap: Fraction
    start_bits: int
    fixed_point_bits: float


def parity_cylinder_residue(word: tuple[int, ...]) -> int:
    """Return the unique residue modulo 2^n realizing a parity word."""
    residue = 0
    coefficient = 1
    additive = 0
    for index, bit in enumerate(word):
        current_parity = ((coefficient * residue + additive) >> index) & 1
        lift_bit = (bit - current_parity) & 1
        residue += lift_bit << index
        if bit:
            coefficient *= 3
            additive = 3 * additive + (1 << index)
    return residue


def apply_word(word: tuple[int, ...], start: int) -> int:
    """Apply accelerated Collatz steps along a known parity word."""
    value = start
    for expected in word:
        if value & 1 != expected:
            raise ValueError("start does not realize parity word")
        value = accelerated_collatz_step(value)
    return value


def positive_lift(residue: int, modulus: int, lift_index: int) -> int | None:
    """Return a positive member of residue + lift_index * modulus."""
    value = residue + lift_index * modulus
    if value > 0:
        return value
    return None


def nearest_lifts(
    *,
    residue: int,
    modulus: int,
    target: Fraction,
    radius: int,
) -> tuple[int, ...]:
    """Return positive residue-class lifts near a rational target."""
    center = (target - residue) / modulus
    center_floor = center.numerator // center.denominator
    candidates = []
    for lift_index in range(center_floor - radius, center_floor + radius + 2):
        value = positive_lift(residue, modulus, lift_index)
        if value is not None:
            candidates.append(value)
    if residue == 0:
        candidates.append(modulus)
    elif residue > 0:
        candidates.append(residue)
    return tuple(sorted(set(candidates), key=lambda value: (abs(value - target), value)))


def profile_cylinder(word: tuple[int, ...], *, radius: int = 3) -> CylinderProfile:
    """Return integer-cylinder carry-back profile for a word."""
    affine = affine_for_parity_vector(word)
    if affine.fixed_point_denominator <= 0:
        raise ValueError("word must have positive fixed-point denominator")
    fixed_point = affine.fixed_point()
    residue = parity_cylinder_residue(word)
    modulus = affine.denominator
    starts = nearest_lifts(residue=residue, modulus=modulus, target=fixed_point, radius=radius)
    if not starts:
        raise ValueError("no positive cylinder lifts available")
    best_start = min(starts, key=lambda start: (abs(Fraction(start) - fixed_point), start))
    best_end = apply_word(word, best_start)
    best_gap = abs(best_end - best_start)
    return CylinderProfile(
        word=word,
        residue=residue,
        modulus=modulus,
        fixed_point=fixed_point,
        fixed_gap_to_cylinder=abs(Fraction(best_start) - fixed_point),
        best_start=best_start,
        best_end=best_end,
        best_gap=best_gap,
        best_relative_gap=Fraction(best_gap, min(best_start, best_end)),
        start_bits=best_start.bit_length(),
        fixed_point_bits=float(
            fixed_point.numerator.bit_length() - fixed_point.denominator.bit_length()
        ),
    )


def format_fraction(value: Fraction, *, digits: int = 6) -> str:
    """Return compact decimal text for a positive fraction."""
    return f"{float(value):.{digits}g}"


def print_profile(profile: CylinderProfile) -> None:
    """Print a markdown profile table."""
    word = "".join(str(bit) for bit in profile.word)
    if len(word) > 64:
        word = word[:64] + "..."
    print("# Parity Cylinder Carry-Back")
    print()
    print("| field | value |")
    print("|---|---:|")
    print(f"| length | {len(profile.word)} |")
    print(f"| odd steps | {sum(profile.word)} |")
    print(f"| residue mod 2^n | {profile.residue} |")
    print(f"| modulus bits | {profile.modulus.bit_length() - 1} |")
    print(f"| fixed point bits approx | {profile.fixed_point_bits:.2f} |")
    print(f"| nearest start bits | {profile.start_bits} |")
    print(f"| nearest start | {profile.best_start} |")
    print(f"| endpoint after word | {profile.best_end} |")
    print(f"| endpoint gap | {profile.best_gap} |")
    print(f"| relative gap | {format_fraction(profile.best_relative_gap)} |")
    print(f"| fixed-to-cylinder distance | {format_fraction(profile.fixed_gap_to_cylinder)} |")
    print(f"| word | `{word}` |")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--word", required=True, type=parse_word)
    parser.add_argument("--radius", type=int, default=3)
    args = parser.parse_args()
    if args.radius < 0:
        raise SystemExit("--radius must be non-negative")
    print_profile(profile_cylinder(args.word, radius=args.radius))


if __name__ == "__main__":
    main()
