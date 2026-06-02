"""Exact helpers for the shifted-rho dyadic affine cascade."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import ceil, comb, log


def branch_f(value: Fraction, bit: int) -> Fraction:
    """Apply one unnormalized shifted-rho branch map."""
    if bit == 0:
        return 2 * value + Fraction(1, 3)
    if bit == 1:
        return Fraction(2 * value - 1, 3)
    raise ValueError("bit must be 0 or 1")


def f_from_address(address: tuple[int, ...]) -> Fraction:
    """Return ``F`` for a dyadic construction address."""
    value = Fraction(5)
    for bit in address:
        value = branch_f(value, bit)
    return value


def branch_multiplier(bit: int) -> Fraction:
    """Return the linear multiplier for one branch map."""
    if bit == 0:
        return Fraction(2)
    if bit == 1:
        return Fraction(2, 3)
    raise ValueError("bit must be 0 or 1")


def branch_offset(bit: int) -> Fraction:
    """Return the affine offset for one branch map."""
    if bit == 0:
        return Fraction(1, 3)
    if bit == 1:
        return Fraction(-1, 3)
    raise ValueError("bit must be 0 or 1")


def f_affine_decomposition(address: tuple[int, ...]) -> tuple[Fraction, Fraction]:
    """Return product and offset parts of ``F`` for one address.

    On a fixed row, the product part is constant across all addresses with the
    same zero/one count.  The offset part is the exact multi-scale order
    statistic controlling row variation.
    """
    product_part = Fraction(5)
    for bit in address:
        product_part *= branch_multiplier(bit)

    offset_part = Fraction(0)
    suffix_product = Fraction(1)
    for bit in reversed(address):
        offset_part += branch_offset(bit) * suffix_product
        suffix_product *= branch_multiplier(bit)
    return product_part, offset_part


def normalized_offset_terms(address: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return prefix-walk terms whose sum is the normalized offset.

    If `base = prod_j m(a_j)`, then
    ``F(a) = base * (5 + sum(normalized_offset_terms(a)))``.
    """
    ones = 0
    terms = []
    for index, bit in enumerate(address, start=1):
        if bit == 1:
            ones += 1
        prefix_weight = Fraction(3**ones, 2**index)
        if bit == 0:
            terms.append(prefix_weight / 3)
        elif bit == 1:
            terms.append(-prefix_weight / 3)
        else:
            raise ValueError("address bits must be 0 or 1")
    return tuple(terms)


def normalized_offset(address: tuple[int, ...]) -> Fraction:
    """Return the fixed-row normalized offset statistic."""
    return sum(normalized_offset_terms(address), start=Fraction(0))


def prefix_excesses(address: tuple[int, ...], *, slope: float | None = None) -> tuple[float, ...]:
    """Return prefix one-count excesses above a linear slope."""
    if slope is None:
        slope = log(2) / log(3)
    ones = 0
    excesses = []
    for index, bit in enumerate(address, start=1):
        if bit == 1:
            ones += 1
        elif bit != 0:
            raise ValueError("address bits must be 0 or 1")
        excesses.append(ones - slope * index)
    return tuple(excesses)


def max_prefix_excess(address: tuple[int, ...], *, slope: float | None = None) -> float:
    """Return the largest prefix one-count excess."""
    excesses = prefix_excesses(address, slope=slope)
    if not excesses:
        return 0.0
    return max(excesses)


def max_normalized_offset_term(address: tuple[int, ...]) -> Fraction:
    """Return the maximum absolute term in the normalized offset sum."""
    terms = normalized_offset_terms(address)
    if not terms:
        return Fraction(0)
    return max(abs(term) for term in terms)


def layer_f(depth: int) -> tuple[Fraction, ...]:
    """Return all unnormalized ``F`` values at one dyadic depth."""
    if depth < 0:
        raise ValueError("depth must be non-negative")
    layer = (Fraction(5),)
    for _ in range(depth):
        layer = tuple(
            child
            for value in layer
            for child in (branch_f(value, 0), branch_f(value, 1))
        )
    return layer


def layer_g(depth: int) -> tuple[Fraction, ...]:
    """Return mean-normalized layer values ``G=F/(4/3)^depth``."""
    scale = Fraction(4, 3) ** depth
    return tuple(value / scale for value in layer_f(depth))


def g_children(parent: Fraction, depth: int) -> tuple[Fraction, Fraction]:
    """Return normalized children from a normalized parent at `depth`."""
    if depth < 0:
        raise ValueError("depth must be non-negative")
    correction = Fraction(1, 3) / (Fraction(4, 3) ** (depth + 1))
    return Fraction(3, 2) * parent + correction, Fraction(1, 2) * parent - correction


def centered_moment(values: tuple[Fraction, ...], order: int) -> Fraction:
    """Return the exact centered moment of a finite layer."""
    if order < 0:
        raise ValueError("order must be non-negative")
    if not values:
        raise ValueError("values must not be empty")
    mean = sum(values, start=Fraction(0)) / len(values)
    return sum(((value - mean) ** order for value in values), start=Fraction(0)) / len(values)


def row_f_power_sums(
    address_depth: int,
    address_ones: int,
    *,
    max_power: int,
) -> tuple[Fraction, ...]:
    """Return sums of ``F^p`` over addresses with a fixed one-count.

    The returned tuple has length ``max_power + 1``.  Entry `p` is
    ``sum F(address)^p`` over addresses of length `address_depth` with exactly
    `address_ones` one branches.
    """
    if address_depth < 0:
        raise ValueError("address_depth must be non-negative")
    if not 0 <= address_ones <= address_depth:
        raise ValueError("address_ones must lie between 0 and address_depth")
    if max_power < 0:
        raise ValueError("max_power must be non-negative")

    states: dict[int, tuple[Fraction, ...]] = {
        0: tuple(Fraction(5) ** p for p in range(max_power + 1))
    }
    for _ in range(address_depth):
        next_states: dict[int, list[Fraction]] = {}
        for ones, sums in states.items():
            for bit, multiplier, offset, next_ones in (
                (0, Fraction(2), Fraction(1, 3), ones),
                (1, Fraction(2, 3), Fraction(-1, 3), ones + 1),
            ):
                if bit not in {0, 1}:  # pragma: no cover - defensive tuple guard
                    raise AssertionError("unexpected branch bit")
                bucket = next_states.setdefault(
                    next_ones,
                    [Fraction(0) for _ in range(max_power + 1)],
                )
                for power in range(max_power + 1):
                    total = Fraction(0)
                    for source_power in range(power + 1):
                        total += (
                            Fraction(comb(power, source_power))
                            * multiplier**source_power
                            * offset ** (power - source_power)
                            * sums[source_power]
                        )
                    bucket[power] += total
        states = {ones: tuple(sums) for ones, sums in next_states.items()}
    return states.get(
        address_ones,
        tuple(Fraction(0) for _ in range(max_power + 1)),
    )


def fixed_row_f_moments(length: int, odd_steps: int, *, max_power: int) -> tuple[Fraction, ...]:
    """Return raw moments of ``F`` over leading-one words in one fixed row."""
    if length <= 0:
        raise ValueError("length must be positive")
    if not 1 <= odd_steps <= length:
        raise ValueError("odd_steps must lie between 1 and length")
    address_depth = length - 1
    address_ones = odd_steps - 1
    sums = row_f_power_sums(address_depth, address_ones, max_power=max_power)
    count = Fraction(comb(address_depth, address_ones))
    return tuple(value / count for value in sums)


def fixed_row_rooted_rho_extrema(length: int, odd_steps: int) -> tuple[int, int]:
    """Return rooted ``rho`` extrema over leading-one words in one fixed row."""
    if length <= 0:
        raise ValueError("length must be positive")
    if not 1 <= odd_steps <= length:
        raise ValueError("odd_steps must lie between 1 and length")
    zero_steps = length - odd_steps
    rho_min = 3**odd_steps - 2**odd_steps
    rho_max = 3 ** (odd_steps - 1) + 2 ** (zero_steps + 1) * (
        3 ** (odd_steps - 1) - 2 ** (odd_steps - 1)
    )
    return rho_min, rho_max


def fixed_row_f_extrema(length: int, odd_steps: int) -> tuple[Fraction, Fraction]:
    """Return min/max ``F`` over leading-one words in one fixed row."""
    rho_min, rho_max = fixed_row_rooted_rho_extrema(length, odd_steps)
    offset = 2 ** (length + 3)
    scale = 3**odd_steps
    return Fraction(offset - rho_max, scale), Fraction(offset - rho_min, scale)


def fixed_row_f_values(length: int, odd_steps: int, *, sort: bool = False) -> tuple[Fraction, ...]:
    """Enumerate ``F`` values over a fixed row.

    This is intended for small-row quantiles and diagnostics.  Use
    `fixed_row_f_moments` for moment computations on large rows.
    """
    if length <= 0:
        raise ValueError("length must be positive")
    if not 1 <= odd_steps <= length:
        raise ValueError("odd_steps must lie between 1 and length")
    address_depth = length - 1
    address_ones = odd_steps - 1
    values = []
    for one_positions in combinations(range(address_depth), address_ones):
        address = [0] * address_depth
        for position in one_positions:
            address[position] = 1
        values.append(f_from_address(tuple(address)))
    if sort:
        values.sort()
    return tuple(values)


def empirical_quantile(sorted_values: tuple[Fraction, ...], probability: Fraction) -> Fraction:
    """Return a left-continuous empirical quantile from sorted finite values."""
    if not sorted_values:
        raise ValueError("sorted_values must not be empty")
    if not 0 <= probability <= 1:
        raise ValueError("probability must lie between 0 and 1")
    index = int(probability * (len(sorted_values) - 1))
    return sorted_values[index]


def tail_probability(values: tuple[Fraction, ...], threshold: Fraction) -> Fraction:
    """Return exact empirical probability that a finite layer exceeds a threshold."""
    if not values:
        raise ValueError("values must not be empty")
    return Fraction(sum(value >= threshold for value in values), len(values))


def layer_g_tail_probability(depth: int, threshold: Fraction) -> Fraction:
    """Return exact tail probability ``P(G_depth >= threshold)``."""
    return tail_probability(layer_g(depth), threshold)


def binomial_upper_tail(depth: int, minimum_zeros: int) -> Fraction:
    """Return ``P(Bin(depth, 1/2) >= minimum_zeros)`` exactly."""
    if depth < 0:
        raise ValueError("depth must be non-negative")
    if minimum_zeros <= 0:
        return Fraction(1)
    if minimum_zeros > depth:
        return Fraction(0)
    return Fraction(
        sum(comb(depth, zeros) for zeros in range(minimum_zeros, depth + 1)),
        2**depth,
    )


def product_zero_threshold(
    depth: int,
    threshold: Fraction,
    *,
    initial: Fraction = Fraction(5),
) -> int:
    """Return the zero count making the product-only approximation exceed a threshold.

    The product-only approximation is ``initial * 3**z / 2**depth`` for `z`
    zero branches.
    """
    if depth < 0:
        raise ValueError("depth must be non-negative")
    if threshold <= 0:
        return 0
    if initial <= 0:
        raise ValueError("initial must be positive")
    required = (log(float(threshold / initial)) + depth * log(2)) / log(3)
    return max(0, min(depth + 1, ceil(required)))


def product_tail_probability(
    depth: int,
    threshold: Fraction,
    *,
    initial: Fraction = Fraction(5),
) -> Fraction:
    """Return product-only tail probability for ``initial * prod(A_i)``."""
    return binomial_upper_tail(
        depth,
        product_zero_threshold(depth, threshold, initial=initial),
    )
