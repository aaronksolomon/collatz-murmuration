"""Reusable helpers for parity-vector cycle calculations.

The functions in this module model one full pass through an accelerated
Collatz-like map,

    x -> x / 2       when the parity bit is 0
    x -> (m*x + k)/2 when the parity bit is 1.

For a fixed parity vector, the composed map has the form

    x -> (a*x + b) / 2**n.

Cycle candidates are fixed points of that affine map.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import floor, log2
from typing import Sequence

ParityVector = Sequence[int]


@dataclass(frozen=True)
class CycleAffine:
    """Affine form for a parity-vector iterate."""

    coefficient: int
    offset: int
    denominator: int

    @property
    def fixed_point_denominator(self) -> int:
        """Return the denominator in the fixed-point equation."""
        return self.denominator - self.coefficient

    def fixed_point(self) -> Fraction:
        """Return the fixed point for this affine map."""
        return Fraction(self.offset, self.fixed_point_denominator)


def _validate_parity_vector(parity_vector: ParityVector) -> tuple[int, ...]:
    bits: list[int] = []
    for bit in parity_vector:
        if bit not in {0, 1}:
            raise ValueError("parity_vector must contain only 0 and 1 values")
        bits.append(int(bit))

    if not bits:
        raise ValueError("parity_vector must not be empty")

    return tuple(bits)


def _validate_odd_parameters(multiplier: int, offset: int) -> None:
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")
    if multiplier % 2 == 0:
        raise ValueError("multiplier must be odd")
    if offset % 2 == 0:
        raise ValueError("offset must be odd")


def affine_for_parity_vector(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> CycleAffine:
    """Compose one parity-vector pass into an affine map.

    The returned object represents ``(a*x + b) / 2**n`` after applying every
    bit in ``parity_vector`` from left to right.
    """
    bits = _validate_parity_vector(parity_vector)
    _validate_odd_parameters(multiplier, offset)

    coefficient = 1
    additive = 0
    denominator = 1

    for bit in bits:
        if bit:
            coefficient *= multiplier
            additive = multiplier * additive + offset * denominator
        denominator *= 2

    return CycleAffine(
        coefficient=coefficient,
        offset=additive,
        denominator=denominator,
    )


def cyclic_denominator(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
) -> int:
    """Return ``2**n - m**u`` for a parity vector.

    Here ``n`` is the vector length and ``u`` is the number of odd steps.
    """
    bits = _validate_parity_vector(parity_vector)
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")

    return 2 ** len(bits) - multiplier ** sum(bits)


def cyclic_denominator_from_counts(
    length: int,
    odd_steps: int,
    *,
    multiplier: int = 3,
) -> int:
    """Return ``2**length - multiplier**odd_steps``."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")

    return 2**length - multiplier**odd_steps


def denominator_binomial_terms(odd_steps: int) -> tuple[int, ...]:
    """Return nonconstant terms in ``(1 + 2)**odd_steps`` expansion."""
    if odd_steps < 0:
        raise ValueError("odd_steps must be nonnegative")

    from math import comb

    return tuple(2**term_size * comb(odd_steps, term_size) for term_size in range(1, odd_steps + 1))


def denominator_via_binomial_expansion(length: int, odd_steps: int) -> int:
    """Compute ``2**length - 3**odd_steps`` via the notebook expansion."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")

    return 2**length - 1 - sum(denominator_binomial_terms(odd_steps))


def cyclic_numerator(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> int:
    """Return the fixed-point numerator for a parity vector."""
    return affine_for_parity_vector(
        parity_vector,
        multiplier=multiplier,
        offset=offset,
    ).offset


def cyclic_numerator_terms(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[int, ...]:
    """Return each odd-step contribution to the fixed-point numerator."""
    bits = _validate_parity_vector(parity_vector)
    _validate_odd_parameters(multiplier, offset)

    terms: list[int] = []
    denominator = 1
    remaining_odd_steps = sum(bits)

    for bit in bits:
        if bit:
            remaining_odd_steps -= 1
            terms.append(offset * denominator * multiplier**remaining_odd_steps)
        denominator *= 2

    return tuple(terms)


def cycle_value(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> Fraction:
    """Return the rational fixed point for one parity-vector cycle."""
    return affine_for_parity_vector(
        parity_vector,
        multiplier=multiplier,
        offset=offset,
    ).fixed_point()


def is_integral_cycle_candidate(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
    positive: bool = True,
) -> bool:
    """Return whether the parity vector gives an integral cycle candidate."""
    value = cycle_value(parity_vector, multiplier=multiplier, offset=offset)
    if value.denominator != 1:
        return False
    return not positive or value > 0


def ab_counts(length: int, odd_steps: int) -> tuple[int, int]:
    """Return counts of ``A=10`` and ``B=110`` blocks for AB cycle models."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")

    a_seed_count = length // 2
    if length % 2:
        seed_odd_steps = length // 2 + 1
        b_seed_count = 1
    else:
        seed_odd_steps = length // 2
        b_seed_count = 0

    extra_odd_steps = odd_steps - seed_odd_steps
    b_count = b_seed_count + 2 * extra_odd_steps
    remaining_a_slots = a_seed_count - extra_odd_steps
    a_count = remaining_a_slots - b_count

    if a_count < 0 or b_count < 0:
        raise ValueError("length and odd_steps cannot be represented by AB blocks")

    return a_count, b_count


def ab_pattern_to_parity(pattern: str) -> tuple[int, ...]:
    """Convert an AB pattern string using ``A=10`` and ``B=110``."""
    bits: list[int] = []
    for char in pattern:
        if char == "A":
            bits.extend((1, 0))
        elif char == "B":
            bits.extend((1, 1, 0))
        else:
            raise ValueError("pattern must contain only A and B")
    return tuple(bits)


def uniform_ab_parity_vector(length: int, odd_steps: int) -> tuple[int, ...]:
    """Build the notebook AB-model parity vector with A/B blocks spread out."""
    a_total, b_total = ab_counts(length, odd_steps)
    total_blocks = a_total + b_total

    if total_blocks == 0:
        raise ValueError("length and odd_steps produce no AB blocks")

    a_count = 0
    b_count = 0
    bits: list[int] = []
    target_a_fraction = a_total / total_blocks
    target_b_fraction = b_total / total_blocks

    for _ in range(total_blocks):
        placed = a_count + b_count
        current_a_fraction = a_count / placed if placed else 0
        current_b_fraction = b_count / placed if placed else 0

        if current_b_fraction < target_b_fraction and b_count < b_total:
            bits.extend((1, 1, 0))
            b_count += 1
        elif current_a_fraction < target_a_fraction and a_count < a_total:
            bits.extend((1, 0))
            a_count += 1
        elif b_count < b_total:
            bits.extend((1, 1, 0))
            b_count += 1
        else:
            bits.extend((1, 0))
            a_count += 1

    if len(bits) != length or sum(bits) != odd_steps:
        raise RuntimeError("generated AB parity vector has inconsistent dimensions")

    return tuple(bits)


def max_odd_steps_below_denominator_zero(length: int, *, multiplier: int = 3) -> int:
    """Return ``floor(length / log2(multiplier))`` from cycle notebooks."""
    if length <= 0:
        raise ValueError("length must be positive")
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than 1")

    return floor(length / log2(multiplier))


def reverse_residue_terms(parity_integer: int, length: int) -> tuple[tuple[int, int, int], ...]:
    """Return terms from the reverse noncyclic residual sum.

    Each term is ``(two_power, three_power, value)`` for a set bit in
    ``parity_integer``. Bits are read from the least significant side, matching
    the original reverse notebook convention.
    """
    if parity_integer < 0:
        raise ValueError("parity_integer must be nonnegative")
    if length <= 0:
        raise ValueError("length must be positive")
    if parity_integer >= 2**length:
        raise ValueError("parity_integer does not fit in length bits")

    terms: list[tuple[int, int, int]] = []
    odd_count = 0

    for index in range(length):
        if (parity_integer >> index) & 1:
            two_power = length - index - 1
            value = 2**two_power * 3**odd_count
            terms.append((two_power, odd_count, value))
            odd_count += 1

    return tuple(terms)


def reverse_residue_sum(parity_integer: int, length: int) -> int:
    """Return the summed value of ``reverse_residue_terms``."""
    return sum(term_value for _, _, term_value in reverse_residue_terms(parity_integer, length))
