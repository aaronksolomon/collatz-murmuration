"""Exact mixed-radix cylinder pairs for binary parity words."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from collatz.christoffel import AffineWordSummary, concatenate_summaries


@dataclass(frozen=True)
class CylinderPair:
    """Least entrance and endpoint representatives for a parity word."""

    summary: AffineWordSummary
    residue: int
    endpoint: int


@dataclass(frozen=True)
class CylinderComposition:
    """Exact binary and ternary lifts for one concatenation."""

    left: CylinderPair
    right: CylinderPair
    combined: CylinderPair
    binary_lift: int
    ternary_lift: int


def word_summary(word: Iterable[int]) -> AffineWordSummary:
    """Return the exact affine summary of an explicit binary word."""
    summary = AffineWordSummary(length=0, odd_steps=0, numerator=0)
    for raw_bit in word:
        bit = int(raw_bit)
        if bit not in (0, 1):
            raise ValueError("parity words contain only zero and one")
        atom = AffineWordSummary(length=1, odd_steps=bit, numerator=bit)
        summary = concatenate_summaries(summary, atom)
    return summary


def cylinder_pair(summary: AffineWordSummary) -> CylinderPair:
    """Return ``(R(W), H(W))`` from an affine word summary."""
    if summary.length < 0 or not 0 <= summary.odd_steps <= summary.length:
        raise ValueError("invalid affine word dimensions")
    if summary.numerator < 0:
        raise ValueError("translation numerator must be nonnegative")
    binary_modulus = 1 << summary.length
    residue = (-summary.numerator * pow(3, -summary.odd_steps, binary_modulus)) % binary_modulus
    endpoint, remainder = divmod(
        3**summary.odd_steps * residue + summary.numerator,
        binary_modulus,
    )
    if remainder:
        raise ArithmeticError("affine summary does not define an integer cylinder")
    if not 0 <= endpoint < 3**summary.odd_steps:
        raise ArithmeticError("endpoint lies outside its ternary cylinder")
    return CylinderPair(summary=summary, residue=residue, endpoint=endpoint)


def compose_cylinder_pairs(
    left: CylinderPair,
    right: CylinderPair,
) -> CylinderComposition:
    """Return the exact lift parameters and cylinder pair for ``left + right``."""
    n_left = left.summary.length
    n_right = right.summary.length
    u_left = left.summary.odd_steps
    u_right = right.summary.odd_steps
    right_modulus = 1 << n_right
    binary_lift = ((right.residue - left.endpoint) * pow(3, -u_left, right_modulus)) % right_modulus
    intermediate = left.endpoint + 3**u_left * binary_lift
    ternary_lift, remainder = divmod(intermediate - right.residue, right_modulus)
    if remainder or not 0 <= ternary_lift < 3**u_left:
        raise ArithmeticError("invalid mixed-radix lift quotient")

    combined = cylinder_pair(
        concatenate_summaries(left.summary, right.summary),
    )
    if combined.residue != left.residue + (1 << n_left) * binary_lift:
        raise ArithmeticError("binary cylinder composition identity failed")
    if combined.endpoint != right.endpoint + 3**u_right * ternary_lift:
        raise ArithmeticError("ternary cylinder composition identity failed")
    return CylinderComposition(
        left=left,
        right=right,
        combined=combined,
        binary_lift=binary_lift,
        ternary_lift=ternary_lift,
    )
