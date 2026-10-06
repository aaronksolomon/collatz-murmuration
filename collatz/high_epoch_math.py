"""Large-row arithmetic helpers for high-epoch Collatz probes."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DenominatorData:
    """Exact denominator metadata for a fixed row."""

    length: int
    odd_steps: int
    multiplier: int
    denominator: object
    bit_length: int
    sign: int


def mpz_denominator(length: int, odd_steps: int, *, multiplier: int = 3):
    """Return exact ``2**length - multiplier**odd_steps`` as ``gmpy2.mpz``."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")
    if multiplier <= 1 or multiplier % 2 == 0:
        raise ValueError("multiplier must be an odd integer greater than 1")

    from gmpy2 import mpz

    return (mpz(1) << length) - mpz(multiplier) ** odd_steps


def denominator_data(length: int, odd_steps: int, *, multiplier: int = 3) -> DenominatorData:
    """Return exact denominator and metadata."""
    denominator = mpz_denominator(length, odd_steps, multiplier=multiplier)
    sign = 1 if denominator > 0 else -1 if denominator < 0 else 0
    return DenominatorData(
        length=length,
        odd_steps=odd_steps,
        multiplier=multiplier,
        denominator=denominator,
        bit_length=abs(denominator).bit_length(),
        sign=sign,
    )


def mpfr_log2_int(value: object, *, precision_bits: int = 256) -> str:
    """Return a high-precision base-2 log string for an integer-like value."""
    if value == 0:
        raise ValueError("log2 undefined for zero")

    from gmpy2 import get_context, log2, mpfr

    context = get_context()
    old_precision = context.precision
    context.precision = precision_bits
    try:
        result = log2(mpfr(abs(value)))
        return format(result, ".18g")
    finally:
        context.precision = old_precision


def near_critical_odd_steps(length: int, *, multiplier: int = 3) -> int:
    """Return the largest odd-step count with positive denominator."""
    if length <= 0:
        raise ValueError("length must be positive")
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than 1")

    from math import log2

    odd_steps = int(length / log2(multiplier))
    while odd_steps > 0 and mpz_denominator(length, odd_steps, multiplier=multiplier) <= 0:
        odd_steps -= 1
    return odd_steps
