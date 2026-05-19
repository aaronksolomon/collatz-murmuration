"""Small helpers for fixed-row near-neutral bridge experiments."""

from __future__ import annotations

from math import expm1, floor, log, log2

from collatz.cycles import one_count

LOG2_THREE = log2(3)
LOG_TWO = log(2)


def centered_log_walk(parity_vector) -> tuple[float, ...]:
    """Return the zero-sum fixed-row log walk for one parity word."""
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    length = len(bits)
    odd_steps = one_count(bits)
    one_increment = LOG2_THREE * (1 - odd_steps / length)
    zero_increment = -LOG2_THREE * odd_steps / length

    values = [0.0]
    for bit in bits:
        values.append(values[-1] + (one_increment if bit else zero_increment))
    return tuple(values)


def centered_log_walk_range(parity_vector) -> float:
    """Return the range of the zero-sum fixed-row log walk."""
    values = centered_log_walk(parity_vector)
    return max(values) - min(values)


def rooted_centered_strip_count(length: int, odd_steps: int, max_range_bits: float) -> int:
    """Count rooted words whose centered log walk stays in ``[0, max_range_bits]``.

    The discrepancy state is

    ``d_j = length * one_count(prefix_j) - odd_steps * j``.

    Since the centered walk equals ``log2(3) * d_j / length``, a fixed range
    bound allows only a narrow strip of integer discrepancy states.
    """
    if length <= 0:
        raise ValueError("length must be positive")
    if not 0 <= odd_steps <= length:
        raise ValueError("odd_steps must be between 0 and length")
    if max_range_bits < 0:
        raise ValueError("max_range_bits must be non-negative")

    max_discrepancy = floor(max_range_bits * length / LOG2_THREE)
    counts = {0: 1}
    for _ in range(length):
        next_counts: dict[int, int] = {}
        for discrepancy, count in counts.items():
            zero_discrepancy = discrepancy - odd_steps
            if 0 <= zero_discrepancy <= max_discrepancy:
                next_counts[zero_discrepancy] = (
                    next_counts.get(zero_discrepancy, 0) + count
                )

            one_discrepancy = discrepancy + (length - odd_steps)
            if 0 <= one_discrepancy <= max_discrepancy:
                next_counts[one_discrepancy] = (
                    next_counts.get(one_discrepancy, 0) + count
                )
        counts = next_counts
        if not counts:
            break
    return counts.get(0, 0)


def rooted_reciprocal_prefix_weight(parity_vector) -> float:
    """Return the reciprocal-prefix weight at the supplied root.

    For prefix products ``P_j = 3**ones(prefix_j) / 2**j``, this returns

    ``sum(1 / P_{j + 1} for j with b_j = 1)``.
    """
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    log_product = 0.0
    total = 0.0
    for bit in bits:
        log_product += (LOG2_THREE if bit else 0.0) - 1.0
        if bit:
            total += 2.0 ** (-log_product)
    return total


def minimum_reciprocal_prefix_weight(parity_vector) -> float:
    """Return the minimum reciprocal-prefix weight over all cyclic roots.

    On a fixed positive-denominator row, this weight is proportional to the
    rooted cycle coordinate.  Therefore ratios of this minimum agree with ratios
    of the minimum cycle coordinates in the same row.
    """
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    length = len(bits)
    odd_steps = one_count(bits)
    weight = rooted_reciprocal_prefix_weight(bits)
    correction = 2.0 * expm1((length - odd_steps * LOG2_THREE) * LOG_TWO)
    minimum = weight
    for bit in bits:
        weight = (3.0 * weight + correction) / 2.0 if bit else weight / 2.0
        if weight < minimum:
            minimum = weight
    return minimum
