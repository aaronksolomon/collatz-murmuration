from fractions import Fraction

from collatz.christoffel import mechanical_ab_numerator
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ia_width_band import (
    VERIFIED_BASIN,
    parse_rows,
    positive_ab_rows,
    row_record,
    support_cap,
)


def test_row_record_matches_explicit_mechanical_quantities() -> None:
    record = row_record(13, 8)
    weights = mechanical_weights(8, 5)
    expected_numerator = sum(weights)
    expected_denominator = 2**13 - 3**8

    assert record.mechanical_numerator == expected_numerator
    assert mechanical_ab_numerator(8, 5) == expected_numerator
    assert record.denominator == expected_denominator
    assert Fraction(record.singleton_loss, expected_denominator) > 0
    assert record.residue == (expected_numerator - expected_denominator) % (2 * expected_denominator)
    assert record.basin_row_closed_exact is (expected_numerator < VERIFIED_BASIN * expected_denominator)


def test_band_and_support_counters_are_exact() -> None:
    record = row_record(29, 18)
    modulus = 2 * record.denominator
    first_loss = record.residue + record.first_band_at_or_above_singleton * modulus

    assert first_loss >= record.singleton_loss
    if record.first_band_at_or_above_singleton:
        assert first_loss - modulus < record.singleton_loss
    baseline = 3 ** (record.u - 1)
    assert record.support_cap_first_eligible_band == support_cap(first_loss, baseline)
    assert 4 * first_loss > record.support_cap_first_eligible_band * baseline
    assert 4 * first_loss <= (record.support_cap_first_eligible_band + 1) * baseline


def test_row_domain_helpers() -> None:
    assert parse_rows("13:8, 29:18") == ((13, 8), (29, 18))
    rows = tuple(positive_ab_rows(8))
    assert rows
    assert all(n <= 8 and n - u <= u and 2**n > 3**u for n, u in rows)
