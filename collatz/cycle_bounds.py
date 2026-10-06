"""Exact helpers for finite-range cycle-bound certificates."""

from __future__ import annotations

from fractions import Fraction


def atanh_log_bounds(value: int, terms: int) -> tuple[Fraction, Fraction]:
    """Return rational lower and upper bounds for ``log(value)``.

    The bounds use the positive atanh-series expansion

    ``log(a) = 2 * sum(y**(2k+1)/(2k+1))`` with
    ``y = (a - 1) / (a + 1)`` and the standard geometric tail bound.
    """
    if value <= 0:
        raise ValueError("value must be positive")
    if value == 1:
        return Fraction(0), Fraction(0)
    if terms <= 0:
        raise ValueError("terms must be positive")

    y = Fraction(value - 1, value + 1)
    partial = 2 * sum(
        (y ** (2 * index + 1)) / (2 * index + 1)
        for index in range(terms)
    )
    remainder = (
        2
        * y ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - y * y))
    )
    return partial, partial + remainder


def log2_three_bounds(terms: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rational bounds for ``log(2)``, ``log(3)``, and ``log2(3)``."""
    log2_lower, log2_upper = atanh_log_bounds(2, terms)
    log3_lower, log3_upper = atanh_log_bounds(3, terms)
    lambda_lower = log3_lower / log2_upper
    lambda_upper = log3_upper / log2_lower
    return log2_lower, log2_upper, lambda_lower, lambda_upper


def continued_fraction_prefix_for_interval(
    lower: Fraction,
    upper: Fraction,
    *,
    max_terms: int,
) -> tuple[int, ...]:
    """Return the common continued-fraction prefix certified by an interval."""
    if lower <= 0 or upper <= 0:
        raise ValueError("continued-fraction interval must be positive")
    if lower > upper:
        raise ValueError("lower bound must not exceed upper bound")
    if max_terms <= 0:
        raise ValueError("max_terms must be positive")

    prefix: list[int] = []
    lo = lower
    hi = upper
    for _ in range(max_terms):
        floor_lo = lo.numerator // lo.denominator
        floor_hi = hi.numerator // hi.denominator
        if floor_lo != floor_hi:
            break
        prefix.append(floor_lo)
        lo, hi = Fraction(1, hi - floor_lo), Fraction(1, lo - floor_lo)
    return tuple(prefix)


def convergents_and_semiconvergents(
    partial_quotients: tuple[int, ...],
) -> tuple[tuple[int, int, bool], ...]:
    """Return ``(numerator, denominator, is_convergent)`` candidates."""
    if not partial_quotients:
        raise ValueError("partial_quotients must not be empty")

    p_prev2, p_prev1 = 0, 1
    q_prev2, q_prev1 = 1, 0
    candidates: list[tuple[int, int, bool]] = []

    for quotient in partial_quotients:
        if quotient <= 0:
            raise ValueError("continued-fraction quotients must be positive")
        for multiplier in range(1, quotient + 1):
            numerator = multiplier * p_prev1 + p_prev2
            denominator = multiplier * q_prev1 + q_prev2
            candidates.append((numerator, denominator, multiplier == quotient))
        p_prev2, p_prev1 = p_prev1, quotient * p_prev1 + p_prev2
        q_prev2, q_prev1 = q_prev1, quotient * q_prev1 + q_prev2

    return tuple(candidates)
