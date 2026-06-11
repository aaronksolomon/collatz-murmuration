"""Tests for probe_rho_cascade_moments."""

from math import comb, isclose

from tools.probe_rho_cascade_moments import (
    MomentResult,
    _default_rows,
    _moment_dp,
    probe_row_moments,
)


def _brute_force_raw_moments(n: int, u: int, max_r: int = 4) -> list[int]:
    """Brute-force raw moments by enumerating all C(n,u) words."""
    import itertools

    raw = [0] * (max_r + 1)
    for combo in itertools.combinations(range(n), u):
        # rho = sum_{k=0}^{u-1} 3^{u-1-k} * 2^{pos_k}
        rho = sum(3 ** (u - 1 - k) * (1 << combo[k]) for k in range(u))
        for r in range(max_r + 1):
            raw[r] += rho**r
    return raw


def test_moment_dp_matches_brute_force_small_row() -> None:
    n, u = 8, 5
    dp = _moment_dp(n, u)
    bf = _brute_force_raw_moments(n, u)
    for r in range(5):
        assert isclose(dp[r], bf[r], rel_tol=1e-9), f"r={r}: dp={dp[r]} bf={bf[r]}"


def test_moment_dp_count_equals_comb() -> None:
    for n, u in [(6, 3), (8, 4), (10, 6)]:
        dp = _moment_dp(n, u)
        assert isclose(dp[0], comb(n, u), rel_tol=1e-9)


def test_moment_dp_mean_rho_positive() -> None:
    for n, u in [(8, 5), (11, 6)]:
        dp = _moment_dp(n, u)
        mean = dp[1] / dp[0]
        assert mean > 0


def test_probe_row_moments_returns_correct_row() -> None:
    res = probe_row_moments(8, 5)
    assert isinstance(res, MomentResult)
    assert res.n == 8
    assert res.u == 5
    assert res.d == 2**8 - 3**5
    assert res.count == comb(8, 5)


def test_probe_row_moments_variance_positive() -> None:
    res = probe_row_moments(8, 5)
    assert res.var_rho > 0.0
    assert res.var_f > 0.0
    assert res.var_g > 0.0


def test_probe_row_moments_f_mean_from_rho() -> None:
    res = probe_row_moments(8, 5)
    three_u = float(3**res.u)
    A = float(1 << (res.n + 3)) / three_u
    B = 1.0 / three_u
    expected_mean_f = A - B * res.mean_rho
    assert isclose(res.mean_f, expected_mean_f, rel_tol=1e-9)


def test_probe_row_moments_g_scales_f() -> None:
    res = probe_row_moments(8, 5)
    four_thirds_n = (4.0 / 3.0) ** res.n
    assert isclose(res.mean_g, res.mean_f / four_thirds_n, rel_tol=1e-9)


def test_default_rows_all_valid() -> None:
    rows = _default_rows()
    assert len(rows) > 0
    for n, u in rows:
        assert 2**n - 3**u > 0
        assert u > 0


def test_moment_dp_second_moment_geq_first_squared() -> None:
    n, u = 8, 4
    dp = _moment_dp(n, u)
    count = dp[0]
    assert dp[2] / count >= (dp[1] / count) ** 2 - 1e-10
