"""Tests for probe_rho_moment_density."""

import io
import math

from tools.probe_rho_moment_density import MomentDensityResult, run_moment_density


def test_result_fields_valid() -> None:
    res = run_moment_density(6, 3, output=io.StringIO())
    assert isinstance(res, MomentDensityResult)
    assert res.n == 6 and res.u == 3 and res.d == 37
    assert res.total_words == math.comb(6, 3)
    assert res.mean_rho > 0
    assert res.sigma_rho > 0


def test_exact_density_matches_modular_dp_open() -> None:
    """(6,3) has 2 candidates => exact_density = 2/20 = 0.1."""
    res = run_moment_density(6, 3, output=io.StringIO())
    assert res.exact_count == 2
    assert abs(res.exact_density - 0.1) < 1e-12


def test_exact_density_zero_closed_row() -> None:
    """(8,5) has 0 candidates => exact_density = 0."""
    res = run_moment_density(8, 5, output=io.StringIO())
    assert res.exact_count == 0
    assert res.exact_density == 0.0


def test_sigma_over_d_large_for_closed_row() -> None:
    """For (8,5): sigma_rho ~ 300, D=13 => sigma/D >> 1 (Gaussian regime)."""
    res = run_moment_density(8, 5, output=io.StringIO())
    assert res.sigma_over_d > 10.0


def test_gauss_density_near_uniform_when_sigma_large() -> None:
    """When sigma/D >> 1 Gaussian predicts ~1/D."""
    res = run_moment_density(8, 5, output=io.StringIO())
    uniform = 1.0 / res.d
    # Gaussian envelope kills non-trivial k terms; density converges to 1/D
    assert abs(res.gauss_density - uniform) < 1e-6


def test_gaussian_fails_to_predict_zero_row() -> None:
    """Gaussian predicts ~1/D but exact is 0 for (8,5): equidist_ratio=0 vs Gaussian ~1."""
    res = run_moment_density(8, 5, output=io.StringIO())
    # Gaussian density should be near 1/D (not near 0)
    assert res.gauss_density > 0.01
    # Exact is 0
    assert res.exact_count == 0
    # Ratio tells the story
    assert res.equidist_ratio == 0.0


def test_equidist_ratio_above_one_for_open_row() -> None:
    """(6,3) has ratio 3.7 (above-uniform density)."""
    res = run_moment_density(6, 3, output=io.StringIO())
    assert res.equidist_ratio > 1.0


def test_skewness_positive() -> None:
    """Rho distribution is right-skewed for all tested rows."""
    for row in [(6, 3), (8, 5), (11, 6)]:
        res = run_moment_density(*row, output=io.StringIO())
        assert res.skewness > 0, f"Expected positive skewness for {row}"
