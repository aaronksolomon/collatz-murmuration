"""Algebraic correction-budget bounds from the torus closure identity."""

from __future__ import annotations

from math import isfinite, log2

from collatz.cycles import boundary_run_pairs, cycle_denominator, cyclic_numerator


def torus_target(length: int, odd_steps: int) -> float:
    """Return ``R(n,u)=n-u*log2(3)``."""
    if length <= 0:
        raise ValueError("length must be positive")
    if not 0 <= odd_steps <= length:
        raise ValueError("odd_steps must be between 0 and length")
    return length - odd_steps * log2(3)


def odd_correction(value: float) -> float:
    """Return one odd-step correction term ``log2(1 + 1/(3N))``."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(1.0 + 1.0 / (3.0 * value))


def candidate_cycle_numerators(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return cyclic coordinate numerators for every boundary of ``word``.

    If ``x_j = rho_j / D`` is the candidate cycle coordinate before step ``j``,
    then the Collatz step itself gives a linear recurrence from ``rho_j`` to
    ``rho_{j+1}``.  This avoids recomputing all cyclic rotations independently.
    """
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    current = cyclic_numerator(word)
    numerators = [current]
    for bit in word[:-1]:
        if bit == 1:
            current = (3 * current + denominator) // 2
        elif bit == 0:
            current //= 2
        else:
            raise ValueError("word must contain only 0 and 1 values")
        numerators.append(current)
    return tuple(numerators)


def candidate_cycle_corrections(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return correction terms from the rational cycle coordinates of ``word``.

    For a positive-denominator word, the candidate coordinate at boundary
    ``j`` is ``rho_j / D``.  Odd-step correction terms are therefore
    ``log2(1 + D/(3*rho_j))`` at odd boundaries.
    """
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    rhos = candidate_cycle_numerators(word)
    return tuple(
        log2(1.0 + denominator / (3.0 * rho))
        for bit, rho in zip(word, rhos, strict=True)
        if bit == 1
    )


def candidate_cycle_correction_records(word: tuple[int, ...]) -> tuple[tuple[int, float], ...]:
    """Return ``(boundary_index, correction)`` records for odd candidate coordinates."""
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    rhos = candidate_cycle_numerators(word)
    return tuple(
        (index, log2(1.0 + denominator / (3.0 * rho)))
        for index, (bit, rho) in enumerate(zip(word, rhos, strict=True))
        if bit == 1
    )


def candidate_cycle_xi(word: tuple[int, ...]) -> float:
    """Return word-only ``Xi`` from rational cycle coordinates."""
    return sum(candidate_cycle_corrections(word))


def candidate_cycle_xi_ratio(word: tuple[int, ...]) -> float:
    """Return word-only ``Xi/R`` from rational cycle coordinates."""
    target = torus_target(len(word), sum(word))
    if target <= 0:
        raise ValueError("target correction must be positive")
    return candidate_cycle_xi(word) / target


def candidate_cycle_correction_share(word: tuple[int, ...], top: int) -> float:
    """Return share of candidate correction carried by the largest ``top`` terms."""
    if top <= 0:
        raise ValueError("top must be positive")
    corrections = candidate_cycle_corrections(word)
    total = sum(corrections)
    if total == 0:
        return 0.0
    return sum(sorted(corrections, reverse=True)[:top]) / total


def candidate_cycle_correction_shares(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return sorted normalized candidate correction shares."""
    corrections = candidate_cycle_corrections(word)
    total = sum(corrections)
    if total == 0:
        return ()
    return tuple(correction / total for correction in sorted(corrections, reverse=True))


def candidate_cycle_lorenz_prefixes(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return cumulative sorted correction shares."""
    total = 0.0
    prefixes = []
    for share in candidate_cycle_correction_shares(word):
        total += share
        prefixes.append(total)
    return tuple(prefixes)


def candidate_cycle_effective_support(word: tuple[int, ...]) -> float:
    """Return inverse-Simpson effective count of candidate correction shares."""
    shares = candidate_cycle_correction_shares(word)
    if not shares:
        return 0.0
    return 1.0 / sum(share * share for share in shares)


def dominant_candidate_correction_index(word: tuple[int, ...]) -> int:
    """Return boundary index of the largest candidate correction term."""
    records = candidate_cycle_correction_records(word)
    if not records:
        raise ValueError("word must contain an odd step")
    return max(records, key=lambda record: (record[1], -record[0]))[0]


def candidate_cycle_coordinate_bits(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return ``log2(rho_j/D)`` for every candidate cycle coordinate."""
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    return tuple(log2(rho) - log2(denominator) for rho in candidate_cycle_numerators(word))


def candidate_cycle_min_bits(word: tuple[int, ...]) -> float:
    """Return minimum candidate cycle-coordinate scale in bits."""
    return min(candidate_cycle_coordinate_bits(word))


def low_candidate_coordinate_count(word: tuple[int, ...], factor: float) -> int:
    """Return count of candidate coordinates within ``factor`` of the minimum.

    This is ``#{j: rho_j <= factor * min(rho)}`` for positive-denominator words.
    """
    if factor < 1:
        raise ValueError("factor must be at least 1")
    denominator = cycle_denominator(word)
    if denominator <= 0:
        raise ValueError("word must have positive cycle denominator")
    rhos = candidate_cycle_numerators(word)
    minimum = min(rhos)
    return sum(rho <= factor * minimum for rho in rhos)


def row_min_odd_cap(
    length: int,
    odd_steps: int,
    *,
    fraction: float = 1.0,
) -> float:
    """Return the largest possible odd minimum compatible with ``Xi >= fraction*R``.

    If all odd values are at least ``M``, then

    ``Xi <= u * log2(1 + 1/(3M))``.

    Therefore ``Xi >= fraction*R`` forces at least one odd value to be at most
    this cap.  For a cycle, use ``fraction=1``.
    """
    if odd_steps <= 0:
        raise ValueError("odd_steps must be positive")
    if fraction <= 0:
        raise ValueError("fraction must be positive")
    target = fraction * torus_target(length, odd_steps)
    if target <= 0:
        raise ValueError("target correction must be positive")
    return 1.0 / (3.0 * (2.0 ** (target / odd_steps) - 1.0))


def max_fraction_from_min_odd(length: int, odd_steps: int, minimum_odd: float) -> float:
    """Return the row-only upper bound on ``Xi/R`` from a minimum odd value."""
    target = torus_target(length, odd_steps)
    if target <= 0:
        raise ValueError("target correction must be positive")
    return odd_steps * odd_correction(minimum_odd) / target


def odd_value_after_consecutive_odd_steps(local_minimum: float, offset: int) -> float:
    """Return the value before the ``offset``-th odd step in a one-run.

    The accelerated odd map is ``T(x)=(3x+1)/2``.  Starting a one-run at local
    minimum ``y``, the odd values used by correction terms are ``T^t(y)`` for
    ``t=0..k-1``.
    """
    if local_minimum <= 0:
        raise ValueError("local_minimum must be positive")
    if offset < 0:
        raise ValueError("offset must be non-negative")
    value = local_minimum
    for _ in range(offset):
        value = (3.0 * value + 1.0) / 2.0
    return value


def one_run_budget(local_minimum: float, one_run: int) -> float:
    """Return max correction contributed by a one-run starting at ``local_minimum``."""
    if one_run <= 0:
        raise ValueError("one_run must be positive")
    return sum(
        odd_correction(odd_value_after_consecutive_odd_steps(local_minimum, offset))
        for offset in range(one_run)
    )


def run_profile_budget(local_minimum_floor: float, one_runs: tuple[int, ...]) -> float:
    """Return max correction when every local minimum is at least a floor."""
    if not one_runs:
        raise ValueError("one_runs must not be empty")
    return sum(one_run_budget(local_minimum_floor, one_run) for one_run in one_runs)


def one_runs_from_word(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return cyclic one-run lengths for a parity word."""
    return tuple(one_run for one_run, _zero_run in boundary_run_pairs(word))


def run_profile_minimum_cap(
    length: int,
    odd_steps: int,
    one_runs: tuple[int, ...],
    *,
    fraction: float = 1.0,
) -> float:
    """Return local-minimum cap forced by a run profile and correction target.

    If every local minimum is at least ``M``, then the correction budget is at
    most ``run_profile_budget(M, one_runs)``.  This function returns the largest
    ``M`` for which the budget can still reach ``fraction * R``.
    """
    if sum(one_runs) != odd_steps:
        raise ValueError("one_runs must sum to odd_steps")
    if fraction <= 0:
        raise ValueError("fraction must be positive")
    target = fraction * torus_target(length, odd_steps)
    if target <= 0:
        raise ValueError("target correction must be positive")
    if run_profile_budget(1.0, one_runs) < target:
        return 0.0

    low = 1.0
    high = max(2.0, row_min_odd_cap(length, odd_steps, fraction=fraction) * 2.0)
    while run_profile_budget(high, one_runs) >= target:
        high *= 2.0
        if not isfinite(high):
            raise OverflowError("failed to bracket run-profile cap")

    for _ in range(80):
        middle = (low + high) / 2.0
        if run_profile_budget(middle, one_runs) >= target:
            low = middle
        else:
            high = middle
    return low


def run_profile_max_fraction(
    length: int,
    odd_steps: int,
    one_runs: tuple[int, ...],
    local_minimum_floor: float,
) -> float:
    """Return run-profile upper bound on ``Xi/R`` from a local-minimum floor."""
    target = torus_target(length, odd_steps)
    if target <= 0:
        raise ValueError("target correction must be positive")
    if sum(one_runs) != odd_steps:
        raise ValueError("one_runs must sum to odd_steps")
    return run_profile_budget(local_minimum_floor, one_runs) / target
