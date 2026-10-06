"""Toy-only checks for exact logarithmic enclosure; no research row run."""

from decimal import Decimal, localcontext
from fractions import Fraction

import pytest

from tools.probe_mcc_entropy import ceiling, entropy_bounds, log_bounds


@pytest.mark.parametrize(
    "value", [Fraction(1), Fraction(2), Fraction(3), Fraction(1, 100), Fraction(153), Fraction(7, 3)]
)
def test_log_interval_contains_independent_decimal(value: Fraction) -> None:
    lo, hi = log_bounds(value)
    with localcontext() as ctx:
        ctx.prec = 100
        exact = (Decimal(value.numerator) / Decimal(value.denominator)).ln()
        dlo = Decimal(lo.numerator) / Decimal(lo.denominator)
        dhi = Decimal(hi.numerator) / Decimal(hi.denominator)
        assert dlo <= exact <= dhi
        assert dhi - dlo < Decimal("1e-55")


def test_entropy_caps_and_zero() -> None:
    assert entropy_bounds(Fraction(0)) == (0, 0)
    assert entropy_bounds(Fraction(1, 3)) == log_bounds(Fraction(3))
    assert entropy_bounds(Fraction(2)) == log_bounds(Fraction(3))
    lo, hi = entropy_bounds(Fraction(1, 100))
    assert 0 < lo <= hi < Fraction(1, 5)


def test_validation_and_ceiling() -> None:
    with pytest.raises(ValueError):
        log_bounds(Fraction(0))
    with pytest.raises(ValueError):
        entropy_bounds(Fraction(-1))
    assert ceiling(Fraction(5, 3)) == 2
    assert ceiling(Fraction(-5, 3)) == -1
