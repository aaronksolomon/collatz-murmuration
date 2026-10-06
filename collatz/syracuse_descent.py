"""Exact induced descent blocks for the positive odd Syracuse map."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SyracuseDescentTransition:
    """One exact transition of the positive descent-block map."""

    source: int
    p: int
    quotient: int
    h: int
    target: int


def valuation_two(value: int) -> int:
    """Return the two-adic valuation of a positive integer."""
    if value <= 0:
        raise ValueError("valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def odd_part(value: int) -> int:
    """Return the odd part of a positive integer."""
    return value >> valuation_two(value)


def positive_descent_transition(state: int) -> SyracuseDescentTransition:
    """Apply the induced positive Syracuse map ``Psi_+`` to an odd state.

    Writing ``state + 1 = 2**p * quotient`` with odd ``quotient``, the map is

    ``Psi_+(state) = odd_part(3**p * quotient - 1)``.
    """
    if state <= 0 or state % 2 == 0:
        raise ValueError("positive descent states must be positive and odd")
    shifted = state + 1
    p = valuation_two(shifted)
    quotient = shifted >> p
    numerator = pow(3, p) * quotient - 1
    h = valuation_two(numerator)
    target = numerator >> h
    return SyracuseDescentTransition(
        source=state,
        p=p,
        quotient=quotient,
        h=h,
        target=target,
    )


def bare_skeleton_expands(sum_p: int, sum_h: int) -> bool:
    """Return whether ``3**sum_p / 2**(sum_p + sum_h)`` exceeds one."""
    if sum_p <= 0:
        raise ValueError("sum_p must be positive")
    if sum_h <= 0:
        raise ValueError("sum_h must be positive")
    return pow(3, sum_p) > 1 << (sum_p + sum_h)
