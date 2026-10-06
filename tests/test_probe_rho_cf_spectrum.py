"""Tests for probe_rho_cf_spectrum."""

import io
import math

import numpy as np

from tools.probe_rho_cf_spectrum import CfSpectrumResult, cf_dp, run_cf_spectrum


def test_mu_hat_zero_is_one() -> None:
    """mu_hat(0) must equal 1 for any row."""
    mu = cf_dp(6, 3)
    assert abs(mu[0] - 1.0) < 1e-12


def test_conjugate_symmetry() -> None:
    """mu_hat(k/D) = conj(mu_hat((D-k)/D)) since rho is always a real integer."""
    n, u = 8, 5
    mu = cf_dp(n, u)
    d = len(mu)
    for k in range(1, d):
        assert abs(mu[k] - mu[d - k].conj()) < 1e-10, f"k={k}"


def test_magnitude_le_one() -> None:
    """|mu_hat(k/D)| <= 1 for all k (CF of a probability measure)."""
    mu = cf_dp(11, 6)
    assert np.all(np.abs(mu) <= 1.0 + 1e-12)


def test_cf_density_matches_modular_dp_open_row() -> None:
    """(6,3) has 2 candidates: cf_density should equal 2/20 = 0.1."""
    res = run_cf_spectrum(6, 3, output=io.StringIO())
    assert res.modular_dp_count == 2
    assert abs(res.cf_density - 2 / 20) < 1e-10
    assert res.density_match_err < 1e-10


def test_cf_density_matches_modular_dp_zero_row() -> None:
    """(8,5) has 0 candidates: cf_density should be 0."""
    res = run_cf_spectrum(8, 5, output=io.StringIO())
    assert res.modular_dp_count == 0
    assert abs(res.cf_density) < 1e-10
    assert res.density_match_err < 1e-10


def test_nontrivial_sum_zero_row() -> None:
    """For a zero-candidate row sum_{k>0} mu_hat(k/D) = -1 exactly."""
    res = run_cf_spectrum(8, 5, output=io.StringIO())
    # sum_{k=0}^{D-1} mu_hat = D * density = 0, so sum_{k>0} = -mu_hat(0) = -1
    assert abs(res.nontrivial_sum_real - (-1.0)) < 1e-9
    assert abs(res.nontrivial_sum_imag) < 1e-9


def test_cf_imaginary_part_near_zero() -> None:
    """The imaginary part of the density sum should be negligible."""
    res = run_cf_spectrum(11, 6, output=io.StringIO())
    assert abs(res.cf_density_imag) < 1e-10


def test_result_dataclass_fields() -> None:
    res = run_cf_spectrum(6, 3, output=io.StringIO())
    assert isinstance(res, CfSpectrumResult)
    assert res.n == 6 and res.u == 3
    assert res.d == 37
    assert res.total_words == math.comb(6, 3)
    assert res.max_nontrivial_mag >= 0.0
    assert res.rms_nontrivial_mag >= 0.0
    assert len(res.magnitudes) == res.d


def test_open_row_high_max_nontrivial_mag() -> None:
    """Open rows (nonzero candidates) should have at least some non-trivial CF magnitude."""
    # (6,3) is an open row with density 3.7x the uniform heuristic
    res = run_cf_spectrum(6, 3, output=io.StringIO())
    # max non-trivial magnitude should be clearly above 0 (not equidistributed)
    assert res.max_nontrivial_mag > 0.1


def test_zero_row_rms_mag_above_equidistribution() -> None:
    """Zero-candidate rows: rms |mu_hat(k/D)| > 1/(D-1) by Cauchy-Schwarz on the -1 sum."""
    res = run_cf_spectrum(8, 5, output=io.StringIO())
    d = res.d
    # |sum_{k>0} mu_hat| = 1  =>  rms >= 1/(D-1) by Cauchy-Schwarz
    equidist_lower = 1.0 / (d - 1)
    assert res.rms_nontrivial_mag > equidist_lower
