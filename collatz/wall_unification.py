"""Exact helpers for integer-admissibility wall-unification coordinates."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from collatz.cycles import ParityVector, cycle_denominator, rho_vector


@dataclass(frozen=True)
class CarryProfile:
    """Exact cyclic residue, carry, and lift data for one parity word."""

    word: tuple[int, ...]
    denominator: int
    rhos: tuple[int, ...]
    residues: tuple[int, ...]
    carries: tuple[int, ...]
    scaled_errors: tuple[int, ...]
    lifts: tuple[Fraction, ...]


@dataclass(frozen=True)
class GapCarryProfile:
    """Odd-gap compression of a carry profile rooted at an odd step."""

    odd_positions: tuple[int, ...]
    zero_gaps: tuple[int, ...]
    compressed_carries: tuple[int, ...]
    bridge_heights: tuple[int, ...]
    bridge_weights: tuple[int, ...]


def carry_profile(parity_vector: ParityVector) -> CarryProfile:
    """Return exact ``R``, ``kappa``, ``e``, and normalized lift profiles."""
    word = tuple(int(bit) for bit in parity_vector)
    if not word:
        raise ValueError("parity word must not be empty")
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("wall-unification coordinates require a positive denominator")

    modulus = 1 << len(word)
    half_modulus = modulus >> 1
    inverse = pow(denominator, -1, modulus)
    rhos = rho_vector(word)
    residues = tuple((rho * inverse) % modulus for rho in rhos)

    carries: list[int] = []
    for index, bit in enumerate(word):
        branch_image = ((1 + 2 * bit) * residues[index] + bit) // 2
        difference = residues[(index + 1) % len(word)] - branch_image
        carry, remainder = divmod(difference, half_modulus)
        if remainder:
            raise ArithmeticError("one-step residue difference is not a carry multiple")
        carries.append(carry)

    scaled_errors = tuple((denominator * residue - rho) // modulus for residue, rho in zip(residues, rhos))
    if any(
        denominator * residue - rho != modulus * error
        for residue, rho, error in zip(residues, rhos, scaled_errors, strict=True)
    ):
        raise ArithmeticError("cylinder error is not divisible by the parity modulus")
    lifts = tuple(Fraction(-error, denominator) for error in scaled_errors)
    return CarryProfile(
        word=word,
        denominator=denominator,
        rhos=rhos,
        residues=residues,
        carries=tuple(carries),
        scaled_errors=scaled_errors,
        lifts=lifts,
    )


def odd_gap_structure(word: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return odd positions and following cyclic zero-gap lengths.

    The supplied word must be rooted at an odd step.
    """
    if not word or word[0] != 1:
        raise ValueError("gap compression requires an odd-step root")
    odd_positions = tuple(index for index, bit in enumerate(word) if bit)
    length = len(word)
    gaps = tuple(
        ((odd_positions[(index + 1) % len(odd_positions)] - position - 1) % length)
        for index, position in enumerate(odd_positions)
    )
    return odd_positions, gaps


def gap_carry_profile(profile: CarryProfile) -> GapCarryProfile:
    """Compress one-step carries across odd steps and following zero gaps."""
    odd_positions, zero_gaps = odd_gap_structure(profile.word)
    compressed: list[int] = []
    for position, gap in zip(odd_positions, zero_gaps, strict=True):
        value = profile.carries[position]
        for offset in range(1, gap + 1):
            value += (1 << offset) * profile.carries[(position + offset) % len(profile.word)]
        compressed.append(value)

    odd_steps = len(odd_positions)
    zero_steps = len(profile.word) - odd_steps
    prefix_zeros = 0
    bridge_heights: list[int] = []
    bridge_weights: list[int] = []
    for phase, (position, gap) in enumerate(zip(odd_positions, zero_gaps, strict=True)):
        height = (phase * zero_steps) // odd_steps - prefix_zeros
        bridge_heights.append(height)
        bridge_weights.append((1 << position) * 3 ** (odd_steps - phase - 1))
        prefix_zeros += gap

    return GapCarryProfile(
        odd_positions=odd_positions,
        zero_gaps=zero_gaps,
        compressed_carries=tuple(compressed),
        bridge_heights=tuple(bridge_heights),
        bridge_weights=tuple(bridge_weights),
    )


def phase_source_sum(profile: CarryProfile) -> int:
    """Return the phase-order source sum equal to ``e_0``."""
    odd_steps = sum(profile.word)
    seen_ones = 0
    total = 0
    for index, (bit, carry) in enumerate(zip(profile.word, profile.carries, strict=True)):
        seen_ones += bit
        total += carry * (1 << index) * 3 ** (odd_steps - seen_ones)
    return total


def gap_source_sum(gap_profile: GapCarryProfile) -> int:
    """Return the odd-gap source sum equal to ``e_0``."""
    return sum(
        carry * weight
        for carry, weight in zip(
            gap_profile.compressed_carries,
            gap_profile.bridge_weights,
            strict=True,
        )
    )


def lift_gap(profile: CarryProfile) -> Fraction:
    """Return the orbit-wide distance to the nonnegative integral-lift lattice."""

    def distance(value: Fraction) -> Fraction:
        if value < 0:
            return -value
        floor_value = value.numerator // value.denominator
        return min(value - floor_value, floor_value + 1 - value)

    return max(distance(value) for value in profile.lifts)


def locking_grid_minimum(length: int, odd_steps: int) -> tuple[Fraction, int]:
    """Return ``min_t (floor(t*n/u)+1-t*n/u)/t`` and its first phase."""
    if length <= 0 or not 1 < odd_steps <= length:
        raise ValueError("locking grid requires n > 0 and 1 < u <= n")
    best: Fraction | None = None
    best_phase = 0
    for phase in range(1, odd_steps):
        remainder = (phase * length) % odd_steps
        numerator = odd_steps if remainder == 0 else odd_steps - remainder
        value = Fraction(numerator, odd_steps * phase)
        if best is None or value < best:
            best = value
            best_phase = phase
    if best is None:
        raise ArithmeticError("locking grid has no phase")
    return best, best_phase


def knight_unit(length: int, odd_steps: int, denominator: int) -> int:
    """Return the coprime-row Knight unit satisfying its two power identities."""
    if gcd(length, odd_steps) != 1:
        raise ValueError("Knight unit requires gcd(n,u)=1")
    inverse_u = pow(odd_steps, -1, length)
    bezout_b = (inverse_u * odd_steps - 1) // length
    unit = (pow(2, inverse_u, denominator) * pow(3, -bezout_b, denominator)) % denominator
    if pow(unit, odd_steps, denominator) != 2 % denominator:
        raise ArithmeticError("Knight unit failed gamma^u = 2")
    if pow(unit, length, denominator) != 3 % denominator:
        raise ArithmeticError("Knight unit failed gamma^n = 3")
    return unit
