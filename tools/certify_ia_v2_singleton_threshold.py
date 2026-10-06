#!/usr/bin/env python3
"""Exact rational certificate for the IA manuscript's singleton threshold."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal, localcontext
from fractions import Fraction

TERMS = 24


@dataclass(frozen=True)
class Interval:
    """Closed rational interval."""

    low: Fraction
    high: Fraction

    def __post_init__(self) -> None:
        if self.low > self.high:
            raise ValueError("interval endpoints are reversed")

    @classmethod
    def point(cls, value: int | Fraction) -> Interval:
        rational = Fraction(value)
        return cls(rational, rational)

    def __add__(self, other: Interval) -> Interval:
        return Interval(self.low + other.low, self.high + other.high)

    def __sub__(self, other: Interval) -> Interval:
        return Interval(self.low - other.high, self.high - other.low)

    def __mul__(self, other: Interval) -> Interval:
        products = (
            self.low * other.low,
            self.low * other.high,
            self.high * other.low,
            self.high * other.high,
        )
        return Interval(min(products), max(products))

    def reciprocal(self) -> Interval:
        if self.low <= 0 <= self.high:
            raise ZeroDivisionError("interval contains zero")
        return Interval(1 / self.high, 1 / self.low)

    def scale(self, value: int | Fraction) -> Interval:
        return self * Interval.point(value)


def _atanh_log_interval(value: Fraction, terms: int = TERMS) -> Interval:
    """Bound log(value) for 1 <= value <= 2 by the positive atanh series."""
    if not 1 <= value <= 2:
        raise ValueError("atanh log input must lie in [1, 2]")
    tau = (value - 1) / (value + 1)
    partial = 2 * sum((tau ** (2 * index + 1)) / (2 * index + 1) for index in range(terms + 1))
    remainder = 2 * tau ** (2 * terms + 3) / ((2 * terms + 3) * (1 - tau**2))
    return Interval(partial, partial + remainder)


LOG2 = _atanh_log_interval(Fraction(2))


def log_rational_interval(value: Fraction, terms: int = TERMS) -> Interval:
    """Bound the natural logarithm of a positive rational exactly."""
    if value <= 0:
        raise ValueError("log input must be positive")
    reduced = value
    power = 0
    while reduced >= 2:
        reduced /= 2
        power += 1
    while reduced < 1:
        reduced *= 2
        power -= 1
    local = _atanh_log_interval(reduced, terms)
    return local + LOG2.scale(power)


def log_interval(value: Interval) -> Interval:
    """Apply the increasing logarithm to a positive rational interval."""
    if value.low <= 0:
        raise ValueError("log interval must be positive")
    return Interval(
        log_rational_interval(value.low).low,
        log_rational_interval(value.high).high,
    )


LOG3 = log_rational_interval(Fraction(3))
LOG8 = LOG2.scale(3)
C = Interval.point(1) + Interval.point(2) * LOG3.reciprocal()


def h_interval(odd_count: int) -> Interval:
    """Bound log(c*u) + 19/50 on the logarithmic branch."""
    if odd_count <= 0:
        raise ValueError("odd count must be positive")
    return log_interval(C.scale(odd_count)) + Interval.point(Fraction(19, 50))


def g_interval(odd_count: int) -> Interval:
    """Bound the Laurent comparison function on its logarithmic branch."""
    h_value = h_interval(odd_count)
    linear = LOG3.scale(Fraction(odd_count - 3, 3))
    quadratic = (LOG3 * h_value * h_value).scale(Fraction(126, 5))
    return linear - quadratic - LOG8


def outward_decimal(value: Fraction, places: int, *, lower: bool) -> str:
    """Format a rational endpoint outward at a fixed decimal precision."""
    rounding = ROUND_FLOOR if lower else ROUND_CEILING
    with localcontext() as context:
        context.prec = places + 30
        decimal = Decimal(value.numerator) / Decimal(value.denominator)
        quantum = Decimal(1).scaleb(-places)
        return format(decimal.quantize(quantum, rounding=rounding), "f")


def certify() -> dict[str, Interval]:
    """Return and assert the exact threshold certificate."""
    h_5340 = h_interval(5340)
    h_5341 = h_interval(5341)
    h_8238 = h_interval(8238)
    h_8239 = h_interval(8239)
    g_8238 = g_interval(8238)
    g_8239 = g_interval(8239)

    ten = Fraction(10)
    zero = Fraction(0)
    assert h_5340.high < ten < h_5341.low
    assert g_8238.high < zero < g_8239.low

    return {
        "h(5340)": h_5340,
        "h(5341)": h_5341,
        "h(8238)": h_8238,
        "G(8238)": g_8238,
        "h(8239)": h_8239,
        "G(8239)": g_8239,
    }


def main() -> None:
    certificate = certify()
    print(f"terms={TERMS}")
    for name, interval in certificate.items():
        print(
            f"{outward_decimal(interval.low, 20, lower=True)}"
            f" < {name} < "
            f"{outward_decimal(interval.high, 20, lower=False)}",
            flush=True,
        )
    print("certified: h(5340) < 10 < h(5341)", flush=True)
    print("certified: G(8238) < 0 < G(8239)", flush=True)


if __name__ == "__main__":
    main()
