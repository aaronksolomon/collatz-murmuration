"""Tests for probe_rho_cf_kdetail."""

import io
import math

import pytest

from tools.probe_rho_cf_kdetail import (
    KDetailResult,
    _orbit,
    run_kdetail,
)

# --- Orbit helper ---

def test_orbit_2_mod_13() -> None:
    # Powers of 2 visit every nonzero residue mod 13 before returning to 1.
    o = _orbit(2, 13)
    assert len(o) == 12
    assert 1 in o
    assert 13 not in o


def test_orbit_3_mod_13() -> None:
    # 3^1=3, 3^2=9, 3^3=27=1 mod 13 => orbit = {3, 9, 1}
    o = _orbit(3, 13)
    assert o == frozenset({1, 3, 9})


def test_orbit_2_mod_37() -> None:
    # ord_37(2) divides phi(37)=36
    o = _orbit(2, 37)
    assert len(o) >= 1
    assert all(1 <= x < 37 for x in o)


def test_orbit_disjoint_from_zero() -> None:
    for d in [13, 37, 41]:
        o = _orbit(2, d)
        assert 0 not in o


# --- KDetailResult fields ---

def test_run_kdetail_fields_8_5() -> None:
    """(8,5) D=13; should return valid KDetailResult."""
    res = run_kdetail(8, 5, output=io.StringIO())
    assert isinstance(res, KDetailResult)
    assert res.n == 8
    assert res.u == 5
    assert res.d == 13


def test_run_kdetail_record_count_matches_d() -> None:
    """Should have exactly D-1 records (k=1..D-1)."""
    res = run_kdetail(8, 5, output=io.StringIO())
    assert len(res.records) == res.d - 1
    ks = [r.k for r in res.records]
    assert ks == list(range(1, res.d))


def test_run_kdetail_magnitudes_in_unit_interval() -> None:
    """All |mu_hat(k/D)| in [0, 1]."""
    res = run_kdetail(8, 5, output=io.StringIO())
    for r in res.records:
        assert 0.0 <= r.magnitude <= 1.0 + 1e-10, f"k={r.k} mag={r.magnitude}"


def test_run_kdetail_phase_in_range() -> None:
    """phase_over_pi in (-1, 1]."""
    res = run_kdetail(8, 5, output=io.StringIO())
    for r in res.records:
        assert -1.0 - 1e-10 < r.phase_over_pi <= 1.0 + 1e-10


def test_run_kdetail_re_im_consistent_with_magnitude() -> None:
    """magnitude should equal sqrt(Re^2 + Im^2)."""
    res = run_kdetail(8, 5, output=io.StringIO())
    for r in res.records:
        expected = math.sqrt(r.real_part**2 + r.imag_part**2)
        assert abs(r.magnitude - expected) < 1e-9, f"k={r.k}"


def test_run_kdetail_peak_is_maximum() -> None:
    """peak_mag should equal the maximum magnitude among all records."""
    res = run_kdetail(8, 5, output=io.StringIO())
    max_mag = max(r.magnitude for r in res.records)
    assert abs(res.peak_mag - max_mag) < 1e-12


def test_run_kdetail_median_in_range() -> None:
    """Median magnitude should be between 0 and 1."""
    res = run_kdetail(8, 5, output=io.StringIO())
    assert 0.0 <= res.median_mag <= 1.0


def test_run_kdetail_orbit2_orbit3_classifications() -> None:
    """For D=13, orbit2 has 12 elements, orbit3 has 3."""
    res = run_kdetail(8, 5, output=io.StringIO())
    assert res.orbit2_size == 12
    assert res.orbit3_size == 3
    # All k in orbit2 should have in_orbit2=True
    in2 = [r.k for r in res.records if r.in_orbit2]
    assert len(in2) == 12
    in3 = [r.k for r in res.records if r.in_orbit3]
    assert len(in3) == 3


def test_run_kdetail_orbit3_elements_are_1_3_9() -> None:
    """For D=13: orbit<3> = {1, 3, 9}."""
    res = run_kdetail(8, 5, output=io.StringIO())
    in3_ks = frozenset(r.k for r in res.records if r.in_orbit3)
    assert in3_ks == frozenset({1, 3, 9})


def test_run_kdetail_orbit2_covers_all_k_for_prime_generator() -> None:
    """For D=13, ord_13(2)=12=D-1, so orbit<2> = {1..12} = all k."""
    res = run_kdetail(8, 5, output=io.StringIO())
    in2_ks = frozenset(r.k for r in res.records if r.in_orbit2)
    assert in2_ks == frozenset(range(1, 13))


def test_run_kdetail_mean_mags_positive() -> None:
    """All mean magnitudes should be non-negative."""
    res = run_kdetail(8, 5, output=io.StringIO())
    assert res.orbit2_mean_mag >= 0.0
    assert res.orbit3_mean_mag >= 0.0
    assert res.both_mean_mag >= 0.0
    # neither: for D=13, orbit2 covers everything, so neither set is empty => 0.0
    assert res.neither_mean_mag >= 0.0


def test_run_kdetail_open_row_6_3() -> None:
    """(6,3) D=37 prime; probe should complete without error."""
    res = run_kdetail(6, 3, output=io.StringIO())
    assert res.d == 37
    assert len(res.records) == 36
    assert res.peak_mag > 0.0


def test_run_kdetail_invalid_row_raises() -> None:
    """D <= 0 should raise ValueError."""
    with pytest.raises(ValueError):
        run_kdetail(3, 3, output=io.StringIO())  # D = 8 - 27 = -19
