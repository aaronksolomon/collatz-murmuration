"""Small helpers for fixed-row near-neutral bridge experiments."""

from __future__ import annotations

from dataclasses import dataclass
from math import expm1, floor, log, log2

from collatz.cycles import one_count
from collatz.maps import accelerated_collatz_step

LOG2_THREE = log2(3)
LOG_TWO = log(2)


def cyclic_zero_gaps(parity_vector) -> tuple[int, ...]:
    """Return zero counts after successive ones in cyclic order."""
    bits = tuple(int(bit) for bit in parity_vector)
    positions = [index for index, bit in enumerate(bits) if bit]
    if not positions:
        raise ValueError("parity_vector must contain at least one one bit")
    length = len(bits)
    return tuple(
        (positions[(index + 1) % len(positions)] - position - 1) % length for index, position in enumerate(positions)
    )


@dataclass(frozen=True)
class PairwiseNearReturn:
    """The closest pair of values found inside one integer trajectory window."""

    left_index: int
    right_index: int
    left_value: int
    right_value: int

    @property
    def distance(self) -> int:
        """Return the absolute endpoint gap."""
        return abs(self.right_value - self.left_value)

    @property
    def relative_distance(self) -> float:
        """Return the endpoint gap relative to the smaller endpoint."""
        return self.distance / min(self.left_value, self.right_value)

    @property
    def return_bits(self) -> float:
        """Return scale-normalized closeness in bits."""
        if self.distance == 0:
            return float("inf")
        return -log2(self.relative_distance)

    @property
    def separation(self) -> int:
        """Return the number of accelerated steps between the endpoints."""
        return self.right_index - self.left_index

    @property
    def length_weighted_return_bits(self) -> float:
        """Return closeness bits plus a logarithmic return-length bonus."""
        return self.return_bits + log2(self.separation)


def accelerated_integer_excursion(
    seed: int,
    max_steps: int,
    *,
    stop_below: int | None = None,
) -> tuple[tuple[int, ...], bool]:
    """Return an accelerated integer excursion until it drops below a floor.

    By default the floor is ``seed``.  The first value below the floor is
    retained. That lets a near-return scan see an almost-closing crossing while
    avoiding the low trivial tail that follows after a descent below the floor.
    """
    if seed <= 0:
        raise ValueError("seed must be positive")
    if max_steps <= 0:
        raise ValueError("max_steps must be positive")
    floor_value = seed if stop_below is None else stop_below
    if floor_value <= 0:
        raise ValueError("stop_below must be positive")

    values = [seed]
    value = seed
    for _ in range(max_steps):
        value = accelerated_collatz_step(value)
        values.append(value)
        if value < floor_value:
            return tuple(values), True
    return tuple(values), False


def parity_window(values: tuple[int, ...], left_index: int, right_index: int) -> tuple[int, ...]:
    """Return parity bits for steps from ``left_index`` through ``right_index``."""
    if not 0 <= left_index < right_index < len(values):
        raise IndexError("near-return endpoints must index a nonempty value window")
    return tuple(value & 1 for value in values[left_index:right_index])


def closest_pairwise_near_return(
    values: tuple[int, ...],
    *,
    min_separation: int = 1,
) -> PairwiseNearReturn:
    """Return the closest value pair with a minimum temporal separation.

    The metric is deliberately absolute endpoint distance.  Callers can use the
    returned ``relative_distance`` to compare candidates at different scales.
    """
    if len(values) < 2:
        raise ValueError("values must contain at least two entries")
    if min_separation <= 0:
        raise ValueError("min_separation must be positive")
    if min_separation >= len(values):
        raise ValueError("min_separation leaves no eligible value pairs")

    ranked = sorted((value, index) for index, value in enumerate(values))
    best: PairwiseNearReturn | None = None
    for position, (left_value, left_index) in enumerate(ranked):
        for right_value, right_index in ranked[position + 1 :]:
            if best is not None and right_value - left_value > best.distance:
                break
            earlier_index, later_index = sorted((left_index, right_index))
            if later_index - earlier_index < min_separation:
                continue
            candidate = PairwiseNearReturn(
                left_index=earlier_index,
                right_index=later_index,
                left_value=values[earlier_index],
                right_value=values[later_index],
            )
            if best is None or (
                candidate.distance,
                candidate.relative_distance,
                candidate.separation,
                candidate.left_index,
            ) < (
                best.distance,
                best.relative_distance,
                best.separation,
                best.left_index,
            ):
                best = candidate

    if best is None:
        raise ValueError("no value pair satisfies min_separation")
    return best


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
                next_counts[zero_discrepancy] = next_counts.get(zero_discrepancy, 0) + count

            one_discrepancy = discrepancy + (length - odd_steps)
            if 0 <= one_discrepancy <= max_discrepancy:
                next_counts[one_discrepancy] = next_counts.get(one_discrepancy, 0) + count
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


def rooted_reciprocal_prefix_contributions(parity_vector) -> tuple[float, ...]:
    """Return reciprocal-prefix one-step contributions at the supplied root.

    Zeros contribute ``0``.  A one at step ``j`` contributes the reciprocal of
    the multiplicative prefix product through that step, matching
    ``rooted_reciprocal_prefix_weight`` term by term.
    """
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    log_product = 0.0
    contributions = []
    for bit in bits:
        log_product += (LOG2_THREE if bit else 0.0) - 1.0
        contributions.append((2.0 ** (-log_product)) if bit else 0.0)
    return tuple(contributions)


def rooted_reciprocal_prefix_cumulative_shares(parity_vector) -> tuple[float, ...]:
    """Return cumulative shares of rooted reciprocal-prefix weight by step."""
    contributions = rooted_reciprocal_prefix_contributions(parity_vector)
    total = sum(contributions)
    if total <= 0:
        raise ValueError("parity_vector must contain at least one one bit")

    cumulative = 0.0
    shares = []
    for contribution in contributions:
        cumulative += contribution
        shares.append(cumulative / total)
    return tuple(shares)


def reciprocal_prefix_weights(parity_vector) -> tuple[float, ...]:
    """Return rooted reciprocal-prefix weights for every cyclic root."""
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    length = len(bits)
    odd_steps = one_count(bits)
    weight = rooted_reciprocal_prefix_weight(bits)
    correction = 2.0 * expm1((length - odd_steps * LOG2_THREE) * LOG_TWO)
    weights = []
    for bit in bits:
        weights.append(weight)
        weight = (3.0 * weight + correction) / 2.0 if bit else weight / 2.0
    return tuple(weights)


def minimum_reciprocal_prefix_weight(parity_vector) -> float:
    """Return the minimum reciprocal-prefix weight over all cyclic roots.

    On a fixed positive-denominator row, this weight is proportional to the
    rooted cycle coordinate.  Therefore ratios of this minimum agree with ratios
    of the minimum cycle coordinates in the same row.
    """
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits:
        raise ValueError("parity_vector must not be empty")

    return min(reciprocal_prefix_weights(bits))
