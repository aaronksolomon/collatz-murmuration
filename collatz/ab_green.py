"""Exact AB-centered affine cocycle helpers."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from collatz.cycles import (
    ParityVector,
    _validate_parity_vector,
    affine_for_parity_vector,
    cycle_denominator,
    cyclic_numerator,
    one_count,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)


@dataclass(frozen=True)
class NormalizedAffineMap:
    """Affine map ``y -> a*y + c`` in normalized ``rho / D`` coordinates."""

    a: Fraction
    c: Fraction

    def fixed_point(self) -> Fraction:
        """Return the fixed point of this affine map."""
        return self.c / (1 - self.a)


@dataclass(frozen=True)
class CocycleProfile:
    """Exact cyclic affine-cocycle data for one parity word."""

    word: tuple[int, ...]
    row: tuple[int, int]
    denominator: int
    linear_part: Fraction
    translations: tuple[Fraction, ...]
    fixed_points: tuple[Fraction, ...]
    rho_coordinates: tuple[Fraction, ...]

    @property
    def exact_match(self) -> bool:
        """Return whether affine fixed points match existing ``rho / D`` coordinates."""
        return self.fixed_points == self.rho_coordinates

    @property
    def floor_coordinate(self) -> Fraction:
        """Return the minimum fixed coordinate."""
        return min(self.fixed_points)

    @property
    def active_wells(self) -> tuple[int, ...]:
        """Return cyclic coordinates attaining the minimum fixed coordinate."""
        floor = self.floor_coordinate
        return tuple(index for index, value in enumerate(self.fixed_points) if value == floor)


def normalized_affine_for_word(parity_vector: ParityVector) -> NormalizedAffineMap:
    """Return normalized affine map for one rooted parity word."""
    bits = _validate_parity_vector(parity_vector)
    affine = affine_for_parity_vector(bits)
    return NormalizedAffineMap(
        a=Fraction(affine.coefficient, affine.denominator),
        c=Fraction(affine.offset, affine.denominator),
    )


def recurrence_rho_vector(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return cyclic numerators using the exact one-step recurrence."""
    bits = _validate_parity_vector(parity_vector)
    denominator = cycle_denominator(bits)
    if denominator <= 0:
        raise ValueError("rho recurrence requires positive cycle denominator")
    values = [cyclic_numerator(bits)]
    current = values[0]
    for bit in bits[:-1]:
        current = ((1 + 2 * bit) * current + bit * denominator) // 2
        values.append(current)
    return tuple(values)


def cyclic_cocycle_profile(parity_vector: ParityVector) -> CocycleProfile:
    """Return exact affine-cocycle profile over all cyclic roots.

    The fixed-point vector is indexed by the same left rotations as
    ``collatz.cycles.rho_vector`` and ``cycle_coordinate_vector``.
    """
    bits = _validate_parity_vector(parity_vector)
    denominator = cycle_denominator(bits)
    if denominator <= 0:
        raise ValueError("cyclic cocycle profile requires positive cycle denominator")
    linear_part = Fraction(3 ** one_count(bits), 2 ** len(bits))
    fixed_points = tuple(Fraction(rho, denominator) for rho in recurrence_rho_vector(bits))
    translations = tuple(value * (1 - linear_part) for value in fixed_points)
    return CocycleProfile(
        word=bits,
        row=(len(bits), one_count(bits)),
        denominator=denominator,
        linear_part=linear_part,
        translations=translations,
        fixed_points=fixed_points,
        rho_coordinates=fixed_points,
    )


def ab_cocycle_profile(length: int, odd_steps: int) -> CocycleProfile:
    """Return exact cocycle profile for the AB word in a fixed row."""
    return cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))


def cocycle_defect(
    parity_vector: ParityVector,
    reference: ParityVector,
) -> tuple[Fraction, ...]:
    """Return exact fixed-coordinate defect relative to a same-row reference word."""
    bits = _validate_parity_vector(parity_vector)
    reference_bits = _validate_parity_vector(reference)
    if (len(bits), one_count(bits)) != (len(reference_bits), one_count(reference_bits)):
        raise ValueError("cocycle defect requires words in the same row")
    profile = cyclic_cocycle_profile(parity_vector)
    reference_profile = cyclic_cocycle_profile(reference)
    return tuple(
        value - reference_value
        for value, reference_value in zip(
            profile.fixed_points,
            reference_profile.fixed_points,
            strict=True,
        )
    )


def active_well_loss(
    parity_vector: ParityVector,
    reference: ParityVector,
) -> Fraction:
    """Return exact negative defect at active wells of the reference word."""
    defect = cocycle_defect(parity_vector, reference)
    wells = cyclic_cocycle_profile(reference).active_wells
    return max(Fraction(0), *(-defect[index] for index in wells))


@dataclass(frozen=True)
class H2Move:
    """One legal H2 move away from an AB word."""

    removed_one: int
    inserted_one: int
    word: tuple[int, ...]

    @property
    def word_int(self) -> int:
        """Return fixed-width integer label of the resulting word."""
        return parity_vector_to_int(self.word)


def h2_moves_from_ab(length: int, odd_steps: int) -> tuple[H2Move, ...]:
    """Enumerate all legal one-zero swaps away from the row AB word."""
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ones = tuple(index for index, bit in enumerate(ab_word) if bit == 1)
    zeros = tuple(index for index, bit in enumerate(ab_word) if bit == 0)
    moves = []
    for removed in ones:
        for inserted in zeros:
            bits = list(ab_word)
            bits[removed] = 0
            bits[inserted] = 1
            moves.append(
                H2Move(
                    removed_one=removed,
                    inserted_one=inserted,
                    word=tuple(bits),
                )
            )
    return tuple(moves)
