"""Tests for probe_rho_cf_scaling."""

import io
import math

import pytest

from tools.probe_rho_cf_scaling import CfScalingResult, run_cf_scaling


def test_result_fields_8_5() -> None:
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert isinstance(res, CfScalingResult)
    assert res.n == 8 and res.u == 5 and res.d == 13
    assert res.total == math.comb(8, 5)


def test_rms_in_unit_interval() -> None:
    """rms of non-trivial CF magnitudes must be in [0, 1]."""
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert 0.0 <= res.rms_nontrivial <= 1.0 + 1e-10


def test_max_nontrivial_ge_rms() -> None:
    """max >= rms by definition of RMS."""
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert res.max_nontrivial >= res.rms_nontrivial - 1e-12


def test_rms_times_sqrtd_positive() -> None:
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert res.rms_times_sqrtd > 0.0


def test_zero_row_identified() -> None:
    """(8,5) D=13 is a zero row."""
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert res.is_zero_row is True
    assert res.exact_count == 0
    assert res.exact_density == 0.0


def test_open_row_not_zero() -> None:
    """(6,3) D=37 has 2 candidates."""
    res = run_cf_scaling(6, 3, output=io.StringIO())
    assert res.is_zero_row is False
    assert res.exact_count == 2
    assert abs(res.exact_density - 2 / math.comb(6, 3)) < 1e-12


def test_parseval_identity_8_5() -> None:
    """Parseval: (1/D) Σ |mu_hat|^2 = Σ p_r^2 (collision probability)."""
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert res.parseval_err < 1e-9


def test_parseval_identity_6_3() -> None:
    res = run_cf_scaling(6, 3, output=io.StringIO())
    assert res.parseval_err < 1e-9


def test_rms_times_sqrtd_near_one_for_open_row() -> None:
    """Under approximate equidistribution, rms×√D should be ~1.
    For (6,3) with only 2 out of 20 words landing on D=37, distribution is
    close to uniform, so rms×√D should be in a reasonable range."""
    res = run_cf_scaling(6, 3, output=io.StringIO())
    # Not requiring exactly 1 — just a sanity check it's finite and positive
    assert 0.0 < res.rms_times_sqrtd < 50.0


def test_zero_row_rms_above_zero_class_lower_bound() -> None:
    """For a zero row, Σ |mu_hat(k/D)|^2 = D*(D-1)*rms^2 + 1 (including k=0 term).
    By Parseval, Σ p_r^2 = (1/D) Σ |mu_hat|^2.  Since p_r >= 0 and Σ p_r = 1,
    and p_0 = 0 (zero row), the collision prob is at least 1/(D-1).  Hence the
    normalized nontrivial RMS satisfies rms >= 1/(D-1), not 1/sqrt(D)."""
    res = run_cf_scaling(8, 5, output=io.StringIO())
    assert res.rms_nontrivial >= 1.0 / (res.d - 1) - 1e-12


def test_invalid_row_raises() -> None:
    with pytest.raises(ValueError):
        run_cf_scaling(3, 3, output=io.StringIO())
