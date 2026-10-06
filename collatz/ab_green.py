"""Exact AB-centered affine cocycle helpers."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from collatz.christoffel import gap_numerator_profile, singleton_dipole_response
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


@dataclass(frozen=True)
class BridgeGreenResponse:
    """Exact gauge-conjugated response of one canonical gap bridge."""

    mechanical_gaps: tuple[int, ...]
    bridge_gaps: tuple[int, ...]
    bridge: tuple[int, ...]
    mechanical_coordinates: tuple[Fraction, ...]
    bridge_coordinates: tuple[Fraction, ...]
    gauged_coordinates: tuple[Fraction, ...]
    forcing: tuple[Fraction, ...]
    response: tuple[Fraction, ...]


@dataclass(frozen=True)
class KnightSingletonResidual:
    """Exact one-defect residual in Knight's reverse-root combination."""

    row: tuple[int, int]
    phase: int
    reverse_rotation: int
    bezout_coefficient: int
    root_correction: int
    reverse_correction: int
    root_discrepancy: int
    reverse_discrepancy: int
    monomial_generator: int
    normalized_residue: int
    residual: int


def _mechanical_gaps(odd_steps: int, zero_steps: int) -> tuple[int, ...]:
    if odd_steps <= 0:
        raise ValueError("odd_steps must be positive")
    if not 0 < zero_steps <= odd_steps:
        raise ValueError("zero_steps must satisfy 0 < zero_steps <= odd_steps")
    if 2 ** (odd_steps + zero_steps) <= 3**odd_steps:
        raise ValueError("Green response requires a positive cycle denominator")
    return tuple(
        ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps for phase in range(odd_steps)
    )


def cyclic_green_response(
    mechanical_gaps: tuple[int, ...],
    forcing: tuple[Fraction, ...],
) -> tuple[Fraction, ...]:
    """Solve ``2**(a_t+1) Z_(t+1) = 3 Z_t + forcing_t`` cyclically."""
    if not mechanical_gaps:
        raise ValueError("mechanical gap word must be nonempty")
    if len(forcing) != len(mechanical_gaps):
        raise ValueError("forcing and mechanical gap dimensions must match")
    if any(gap not in {0, 1} for gap in mechanical_gaps):
        raise ValueError("mechanical gaps must be binary increments")

    multiplier = Fraction(1)
    offset = Fraction(0)
    for gap, source in zip(mechanical_gaps, forcing, strict=True):
        scale = 2 ** (gap + 1)
        multiplier *= Fraction(3, scale)
        offset = Fraction(3, scale) * offset + source / scale
    if multiplier >= 1:
        raise ValueError("cyclic Green response requires contractive monodromy")

    current = offset / (1 - multiplier)
    response = []
    for gap, source in zip(mechanical_gaps, forcing, strict=True):
        response.append(current)
        current = (3 * current + source) / 2 ** (gap + 1)
    if current != response[0]:
        raise ArithmeticError("cyclic Green response failed to close")
    return tuple(response)


def mechanical_green_column(
    odd_steps: int,
    zero_steps: int,
    phase: int,
) -> tuple[Fraction, ...]:
    """Return the half-strength Green column associated with source ``phase``."""
    mechanical = _mechanical_gaps(odd_steps, zero_steps)
    if not 0 <= phase < odd_steps:
        raise ValueError("source phase is outside the mechanical cycle")
    forcing = tuple(Fraction(1, 2) if index == phase else Fraction(0) for index in range(odd_steps))
    return cyclic_green_response(mechanical, forcing)


def bridge_green_response(
    bridge: tuple[int, ...],
    zero_steps: int,
) -> BridgeGreenResponse:
    """Return the exact diagonal-gauge response of a canonical bridge."""
    if len(bridge) < 2:
        raise ValueError("bridge must include both cyclic endpoints")
    if bridge[0] != bridge[-1]:
        raise ValueError("bridge endpoints must agree")
    if any(height < 0 for height in bridge):
        raise ValueError("bridge heights must be nonnegative")

    odd_steps = len(bridge) - 1
    mechanical = _mechanical_gaps(odd_steps, zero_steps)
    bridge_gaps = tuple(mechanical[phase] + bridge[phase] - bridge[phase + 1] for phase in range(odd_steps))
    if any(gap < 0 for gap in bridge_gaps):
        raise ValueError("bridge is not locally legal")

    denominator = 2 ** (odd_steps + zero_steps) - 3**odd_steps
    mechanical_coordinates = tuple(Fraction(value, denominator) for value in gap_numerator_profile(mechanical))
    bridge_coordinates = tuple(Fraction(value, denominator) for value in gap_numerator_profile(bridge_gaps))
    cyclic_heights = bridge[:-1]
    gauged = tuple(
        coordinate / 2**height for coordinate, height in zip(bridge_coordinates, cyclic_heights, strict=True)
    )
    forcing = tuple(Fraction(1) - Fraction(1, 2**height) for height in cyclic_heights)
    response = cyclic_green_response(mechanical, forcing)
    expected_response = tuple(
        mechanical_coordinate - gauged_coordinate
        for mechanical_coordinate, gauged_coordinate in zip(
            mechanical_coordinates,
            gauged,
            strict=True,
        )
    )
    if response != expected_response:
        raise ArithmeticError("bridge gauge and Green response disagree")
    return BridgeGreenResponse(
        mechanical_gaps=mechanical,
        bridge_gaps=bridge_gaps,
        bridge=bridge,
        mechanical_coordinates=mechanical_coordinates,
        bridge_coordinates=bridge_coordinates,
        gauged_coordinates=gauged,
        forcing=forcing,
        response=response,
    )


def _parity_word_from_gaps(gaps: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(bit for gap in gaps for bit in (1, *(0 for _ in range(gap))))


def _normalize_knight_residual(
    *,
    length: int,
    odd_steps: int,
    zero_steps: int,
    phase: int,
    moved_position: int,
    reverse_rotation: int,
    reverse_position: int,
    reverse_rank: int,
    residual: int,
) -> tuple[int, int, int, int, int]:
    denominator = 2**length - 3**odd_steps
    bezout_coefficient = (reverse_rotation * odd_steps - 1) // length
    generator = (pow(2, reverse_rotation, denominator) * pow(3, -bezout_coefficient, denominator)) % denominator
    if pow(generator, odd_steps, denominator) != 2 % denominator:
        raise ArithmeticError("Bézout generator did not recover two")
    if pow(generator, length, denominator) != 3 % denominator:
        raise ArithmeticError("Bézout generator did not recover three")

    root_discrepancy = length * phase - odd_steps * moved_position
    reverse_discrepancy = length * reverse_rank - odd_steps * reverse_position
    if reverse_discrepancy != root_discrepancy + 1 - length:
        raise ArithmeticError("Knight reversal discrepancy did not collapse")
    if not 1 <= root_discrepancy < zero_steps:
        raise ArithmeticError("legal singleton discrepancy is outside its return set")

    reverse_tau = odd_steps * (reverse_position - 1) + length * (odd_steps - 1 - reverse_rank)
    normalized_residue = (residual * pow(generator, -reverse_tau, denominator)) % denominator
    polynomial_residue = (pow(generator, root_discrepancy + 1, denominator) - generator + 1) % denominator
    if normalized_residue != polynomial_residue:
        raise ArithmeticError("normalized Knight polynomial did not match residual")
    return (
        bezout_coefficient,
        generator,
        root_discrepancy,
        reverse_discrepancy,
        normalized_residue,
    )


def knight_singleton_residual(
    odd_steps: int,
    zero_steps: int,
    phase: int,
) -> KnightSingletonResidual:
    """Return Knight's exact reverse-root residual for a legal singleton.

    This is the aperiodic, coprime high-cycle setting. If the singleton were
    integer admissible, its row denominator would divide ``residual``.
    """
    length = odd_steps + zero_steps
    if gcd(length, odd_steps) != 1:
        raise ValueError("Knight reverse-root residual requires a coprime row")
    singleton = singleton_dipole_response(odd_steps, zero_steps, phase)
    high_word = _parity_word_from_gaps(singleton.mechanical_gaps)
    singleton_word = _parity_word_from_gaps(singleton.singleton_gaps)
    reverse_rotation = pow(odd_steps, -1, length)
    high_reverse = high_word[reverse_rotation:] + high_word[:reverse_rotation]
    if high_reverse != tuple(reversed(high_word)):
        raise ArithmeticError("Christoffel reverse rotation did not align")
    singleton_reverse_root = singleton_word[reverse_rotation:] + singleton_word[:reverse_rotation]

    moved_position = (phase * length) // odd_steps
    if high_word[moved_position - 1 : moved_position + 1] != (0, 1):
        raise ArithmeticError("legal singleton is not an adjacent 01-to-10 move")
    root_correction = -(2 ** (moved_position - 1) * 3 ** (odd_steps - 1 - phase))

    reverse_position = (moved_position - reverse_rotation) % length
    if reverse_position == 0:
        raise ArithmeticError("reverse-root singleton move crossed the cyclic seam")
    reverse_rank = sum(high_reverse[:reverse_position])
    reverse_correction = -(2 ** (reverse_position - 1) * 3 ** (odd_steps - 1 - reverse_rank))

    denominator = 2**length - 3**odd_steps
    high_identity = 3 * cyclic_numerator(high_word) - cyclic_numerator(high_reverse) + denominator
    if high_identity != 2 ** (length - 1):
        raise ArithmeticError("Knight high-cycle cancellation failed")
    residual = 2 ** (length - 1) + 3 * root_correction - reverse_correction
    singleton_identity = 3 * cyclic_numerator(singleton_word) - cyclic_numerator(singleton_reverse_root) + denominator
    if singleton_identity != residual:
        raise ArithmeticError("Knight singleton residual identity failed")

    (
        bezout_coefficient,
        generator,
        root_discrepancy,
        reverse_discrepancy,
        normalized_residue,
    ) = _normalize_knight_residual(
        length=length,
        odd_steps=odd_steps,
        zero_steps=zero_steps,
        phase=phase,
        moved_position=moved_position,
        reverse_rotation=reverse_rotation,
        reverse_position=reverse_position,
        reverse_rank=reverse_rank,
        residual=residual,
    )
    return KnightSingletonResidual(
        row=(length, odd_steps),
        phase=phase,
        reverse_rotation=reverse_rotation,
        bezout_coefficient=bezout_coefficient,
        root_correction=root_correction,
        reverse_correction=reverse_correction,
        root_discrepancy=root_discrepancy,
        reverse_discrepancy=reverse_discrepancy,
        monomial_generator=generator,
        normalized_residue=normalized_residue,
        residual=residual,
    )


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
