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
    return cycle_denominator(parity_vector, multiplier=multiplier)


def one_count(parity_vector: ParityVector) -> int:
    """Return the number of one bits in a parity vector."""
    return sum(_validate_parity_vector(parity_vector))


def cycle_denominator(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
) -> int:
    """Return ``2**n - m**u`` for a parity vector."""
    bits = _validate_parity_vector(parity_vector)
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")
    return 2 ** len(bits) - multiplier ** one_count(bits)


def cycle_linear_system_matrix(parity_vector: ParityVector):
    """Return the sparse cyclic matrix ``A_b`` for a proposed cycle.

    The matrix encodes ``c_i*x_i + 2*x_{i+1} = b_i`` with cyclic indexing and
    ``c_i = -2*b_i - 1``. For length one, the diagonal and wraparound entries
    occupy the same matrix position and are added.
    """
    bits = _validate_parity_vector(parity_vector)

    from sympy import zeros

    size = len(bits)
    matrix = zeros(size)
    for row, bit in enumerate(bits):
        matrix[row, row] += -2 * bit - 1
        matrix[row, (row + 1) % size] += 2
    return matrix


def cycle_matrix_smith_invariant_factors(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return absolute Smith invariant factors for ``A_b``."""
    from sympy import ZZ
    from sympy.matrices.normalforms import smith_normal_form

    smith_matrix = smith_normal_form(cycle_linear_system_matrix(parity_vector), domain=ZZ)
    return tuple(
        abs(int(smith_matrix[index, index]))
        for index in range(smith_matrix.rows)
        if smith_matrix[index, index] != 0
    )


def cycle_linear_system_cofactor_factor_exponents(
    parity_vector: ParityVector,
    deleted_row: int,
    deleted_column: int,
) -> tuple[int, int]:
    """Return ``(a, b)`` where ``|minor| = 2**a * 3**b``.

    The minor is obtained from ``A_b`` by deleting one row and one column.
    """
    bits = _validate_parity_vector(parity_vector)
    size = len(bits)
    if not 0 <= deleted_row < size:
        raise IndexError("deleted_row is outside the matrix")
    if not 0 <= deleted_column < size:
        raise IndexError("deleted_column is outside the matrix")

    two_exponent = (deleted_row - deleted_column) % size
    three_exponent = sum(bits) - bits[deleted_row]
    for offset_index in range(two_exponent):
        row = (deleted_column + offset_index) % size
        three_exponent -= bits[row]

    return two_exponent, three_exponent


def cycle_linear_system_cofactor_abs(
    parity_vector: ParityVector,
    deleted_row: int,
    deleted_column: int,
) -> int:
    """Return the absolute determinant after deleting one row and column."""
    two_exponent, three_exponent = cycle_linear_system_cofactor_factor_exponents(
        parity_vector,
        deleted_row,
        deleted_column,
    )
    return 2**two_exponent * 3**three_exponent


def expected_cycle_matrix_smith_invariant_factors(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return the conjectured cyclic-cokernel Smith factors for ``A_b``."""
    bits = _validate_parity_vector(parity_vector)
    determinant = abs(cycle_denominator(bits))
    return (1,) * (len(bits) - 1) + (determinant,)


def has_expected_cycle_matrix_smith_form(parity_vector: ParityVector) -> bool:
    """Return whether ``A_b`` has Smith form ``diag(1,...,1, |D|)``."""
    return (
        cycle_matrix_smith_invariant_factors(parity_vector)
        == expected_cycle_matrix_smith_invariant_factors(parity_vector)
    )


def has_expected_cycle_matrix_smith_form_fast(parity_vector: ParityVector) -> bool:
    """Return whether the sparse matrix has the expected Smith form.

    This uses the codimension-one minor formula instead of computing Smith
    normal form. The principal cofactor is odd, and either the all-zero word has
    a unit cofactor or deleting an odd row with the following column gives a
    cofactor not divisible by 3. Since every cofactor has form ``2**a * 3**b``,
    the codimension-one determinantal divisor is 1.
    """
    bits = _validate_parity_vector(parity_vector)
    if cycle_linear_system_cofactor_factor_exponents(bits, 0, 0)[0] != 0:
        return False

    try:
        odd_row = bits.index(1)
    except ValueError:
        return cycle_linear_system_cofactor_abs(bits, 0, 0) == 1

    following_column = (odd_row + 1) % len(bits)
    return cycle_linear_system_cofactor_factor_exponents(bits, odd_row, following_column)[1] == 0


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


rho_numerator = cyclic_numerator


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


def cyclic_rotations(parity_vector: ParityVector) -> tuple[tuple[int, ...], ...]:
    """Return all left cyclic rotations of a parity vector."""
    bits = _validate_parity_vector(parity_vector)
    return tuple(bits[shift:] + bits[:shift] for shift in range(len(bits)))


def rotate_parity_vector(parity_vector: ParityVector, shift: int) -> tuple[int, ...]:
    """Return the left cyclic rotation starting at ``shift``."""
    bits = _validate_parity_vector(parity_vector)
    normalized_shift = shift % len(bits)
    return bits[normalized_shift:] + bits[:normalized_shift]


def parity_vector_to_int(parity_vector: ParityVector) -> int:
    """Return the fixed-width binary integer label for a parity vector."""
    bits = _validate_parity_vector(parity_vector)
    value = 0
    for bit in bits:
        value = (value << 1) | bit
    return value


def int_to_parity_vector(value: int, length: int) -> tuple[int, ...]:
    """Return the fixed-width parity vector encoded by ``value``."""
    if value < 0:
        raise ValueError("value must be nonnegative")
    if length <= 0:
        raise ValueError("length must be positive")
    if value >= 2**length:
        raise ValueError("value does not fit in length bits")
    return tuple((value >> shift) & 1 for shift in range(length - 1, -1, -1))


def canonical_parity_vector(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return the lexicographically largest cyclic rotation of a parity vector."""
    return max(cyclic_rotations(parity_vector))


def rho_vector(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[int, ...]:
    """Return cyclic numerator values for every rotation of a parity vector."""
    return tuple(
        cyclic_numerator(rotation, multiplier=multiplier, offset=offset)
        for rotation in cyclic_rotations(parity_vector)
    )


def min_rho(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> int:
    """Return the minimum cyclic numerator across all rotations."""
    return min(rho_vector(parity_vector, multiplier=multiplier, offset=offset))


def cycle_coordinate_vector(
    parity_vector: ParityVector,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[Fraction, ...]:
    """Return the rational cycle coordinate for each cyclic starting position."""
    denominator = cycle_denominator(parity_vector, multiplier=multiplier)
    return tuple(
        Fraction(rho, denominator)
        for rho in rho_vector(parity_vector, multiplier=multiplier, offset=offset)
    )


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


def one_run_lengths_between_zeros(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return cyclic one-run lengths separating consecutive zero bits.

    The result is rotation-invariant up to cyclic permutation.  It is empty when
    the parity vector contains no zeros.
    """
    bits = _validate_parity_vector(parity_vector)
    zero_indices = [index for index, bit in enumerate(bits) if bit == 0]
    if not zero_indices:
        return ()

    lengths: list[int] = []
    for start, end in zip(zero_indices, zero_indices[1:] + zero_indices[:1], strict=True):
        gap = (end - start - 1) % len(bits)
        lengths.append(gap)
    return tuple(lengths)


def max_one_run_length(parity_vector: ParityVector) -> int:
    """Return the largest cyclic one-run length between zero bits."""
    bits = _validate_parity_vector(parity_vector)
    run_lengths = one_run_lengths_between_zeros(bits)
    if run_lengths:
        return max(run_lengths)
    return len(bits)


def boundary_indices(parity_vector: ParityVector, boundary: tuple[int, int]) -> tuple[int, ...]:
    """Return indices whose incoming/current bits match a cyclic boundary pair."""
    bits = _validate_parity_vector(parity_vector)
    if len(boundary) != 2 or any(bit not in {0, 1} for bit in boundary):
        raise ValueError("boundary must be a pair of 0/1 bits")
    return tuple(
        index
        for index in range(len(bits))
        if (bits[index - 1], bits[index]) == boundary
    )


def min_boundary_indices(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return cyclic indices at `01` boundaries, where minima can occur."""
    return boundary_indices(parity_vector, (0, 1))


def max_boundary_indices(parity_vector: ParityVector) -> tuple[int, ...]:
    """Return cyclic indices at `10` boundaries, where maxima can occur."""
    return boundary_indices(parity_vector, (1, 0))


def boundary_run_pairs(parity_vector: ParityVector) -> tuple[tuple[int, int], ...]:
    """Return `(one_run, zero_run)` pairs from one `01` boundary to the next."""
    bits = _validate_parity_vector(parity_vector)
    starts = min_boundary_indices(bits)
    if not starts:
        return ()

    pairs: list[tuple[int, int]] = []
    for start in starts:
        one_run = 0
        while one_run < len(bits) and bits[(start + one_run) % len(bits)] == 1:
            one_run += 1
        zero_run = 0
        while (
            one_run + zero_run < len(bits)
            and bits[(start + one_run + zero_run) % len(bits)] == 0
        ):
            zero_run += 1
        pairs.append((one_run, zero_run))
    return tuple(pairs)


def ab_block_pattern(parity_vector: ParityVector) -> str:
    """Return the cyclic `A/B` block pattern for words with isolated zeros.

    `A` denotes a gap `10` and `B` denotes a gap `110`.  The returned pattern
    starts from the lexicographically largest cyclic rotation so equivalent
    parity necklaces share one block representation.
    """
    bits = canonical_parity_vector(parity_vector)
    run_lengths = one_run_lengths_between_zeros(bits)
    if not run_lengths:
        raise ValueError("AB block pattern requires at least one zero")
    if any(length not in {1, 2} for length in run_lengths):
        raise ValueError("AB block pattern requires one-runs of length 1 or 2")

    raw = "".join("A" if length == 1 else "B" for length in run_lengths)
    return max(raw[index:] + raw[:index] for index in range(len(raw)))


def a_run_lengths_between_b_blocks(block_pattern: str) -> tuple[int, ...]:
    """Return cyclic counts of consecutive `A` blocks between `B` blocks."""
    if not block_pattern:
        raise ValueError("block_pattern must not be empty")
    if any(char not in {"A", "B"} for char in block_pattern):
        raise ValueError("block_pattern must contain only A and B")

    b_indices = [index for index, char in enumerate(block_pattern) if char == "B"]
    if not b_indices:
        return ()

    lengths: list[int] = []
    for start, end in zip(b_indices, b_indices[1:] + b_indices[:1], strict=True):
        lengths.append((end - start - 1) % len(block_pattern))
    return tuple(lengths)


def block_pattern_from_gap_lengths(gap_lengths: Sequence[int]) -> str:
    """Return the rooted `A/B` word encoded by cyclic `A`-gap lengths."""
    gaps = tuple(gap_lengths)
    if not gaps:
        raise ValueError("gap_lengths must not be empty")
    if any(gap < 0 for gap in gaps):
        raise ValueError("gap_lengths must be non-negative")
    return "".join("B" + "A" * gap for gap in gaps)


def predecessor_gap_transfer(
    gap_lengths: Sequence[int],
    source_index: int,
) -> tuple[int, ...]:
    """Move one `A` from gap `i` to its cyclic predecessor gap `i-1`."""
    gaps = tuple(gap_lengths)
    if not gaps:
        raise ValueError("gap_lengths must not be empty")
    if any(gap < 0 for gap in gaps):
        raise ValueError("gap_lengths must be non-negative")
    if not 0 <= source_index < len(gaps):
        raise IndexError("source_index is outside the gap vector")
    if gaps[source_index] == 0:
        raise ValueError("source gap must contain at least one A")

    updated = list(gaps)
    updated[source_index] -= 1
    updated[(source_index - 1) % len(updated)] += 1
    return tuple(updated)


def cyclic_block_rotations(block_pattern: str) -> tuple[str, ...]:
    """Return every left cyclic rotation of an `A/B` block pattern."""
    if not block_pattern:
        raise ValueError("block_pattern must not be empty")
    if any(char not in {"A", "B"} for char in block_pattern):
        raise ValueError("block_pattern must contain only A and B")
    return tuple(
        block_pattern[index:] + block_pattern[:index]
        for index in range(len(block_pattern))
    )


def canonical_block_pattern(block_pattern: str) -> str:
    """Return the lexicographically largest rotation of an `A/B` block pattern."""
    return max(cyclic_block_rotations(block_pattern))


def all_block_patterns(a_count: int, b_count: int):
    """Yield every `A/B` pattern with fixed counts."""
    from itertools import combinations

    if a_count < 0 or b_count < 0:
        return
    total = a_count + b_count
    for b_positions in combinations(range(total), b_count):
        chars = ["A"] * total
        for position in b_positions:
            chars[position] = "B"
        yield "".join(chars)


def max_odd_steps_below_denominator_zero(length: int, *, multiplier: int = 3) -> int:
    """Return ``floor(length / log2(multiplier))`` from cycle notebooks."""
    if length <= 0:
        raise ValueError("length must be positive")
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than 1")

    return floor(length / log2(multiplier))


def max_one_count_positive_denom(length: int, *, multiplier: int = 3) -> int:
    """Return the largest one-count with positive cycle denominator."""
    return max_odd_steps_below_denominator_zero(length, multiplier=multiplier)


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


def local_context(parity_vector: ParityVector, index: int, radius: int = 3) -> str:
    """Return a 2*radius+1 character string of bits centered at index (cyclic)."""
    bits = _validate_parity_vector(parity_vector)
    n = len(bits)
    return "".join(str(bits[(index + offset) % n]) for offset in range(-radius, radius + 1))


def has_consecutive_zeros(parity_vector: ParityVector) -> bool:
    """Return True if any two consecutive positions (cyclically) are both zero."""
    bits = _validate_parity_vector(parity_vector)
    n = len(bits)
    return any(bits[i] == 0 and bits[(i + 1) % n] == 0 for i in range(n))


def swap_bits(parity_vector: ParityVector, one_index: int, zero_index: int) -> tuple[int, ...]:
    """Return a new parity vector with the bits at one_index and zero_index exchanged.

    Raises ValueError if the specified positions do not hold the expected bit values.
    """
    bits = list(_validate_parity_vector(parity_vector))
    if bits[one_index] != 1:
        raise ValueError(f"Expected 1 at position {one_index}, got {bits[one_index]}")
    if bits[zero_index] != 0:
        raise ValueError(f"Expected 0 at position {zero_index}, got {bits[zero_index]}")
    bits[one_index] = 0
    bits[zero_index] = 1
    return tuple(bits)


def all_words_with_u(n: int, u: int):
    """Yield every binary word of length n with exactly u ones."""
    from itertools import combinations

    if u < 0 or u > n:
        return
    for positions in combinations(range(n), u):
        word = [0] * n
        for pos in positions:
            word[pos] = 1
        yield tuple(word)
