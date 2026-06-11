"""Tests for probe_rho_modular_dp."""

import io
import itertools
from math import comb

from collatz.cycles import cyclic_numerator
from tools.probe_rho_modular_dp import (
    ModularDpResult,
    modular_dp,
    run_modular_dp,
)


def test_modular_dp_total_count() -> None:
    n, u = 8, 5
    final = modular_dp(n, u)
    total = sum(count for (m, _), count in final.items() if m == u)
    assert total == comb(n, u)


def test_modular_dp_candidate_count_matches_brute_force() -> None:
    n, u = 8, 5
    d = 2**n - 3**u
    final = modular_dp(n, u)
    dp_count = final.get((u, 0), 0)

    bf_count = 0
    for combo in itertools.combinations(range(n), u):
        bits = [0] * n
        for pos in combo:
            bits[pos] = 1
        word = tuple(bits)
        if cyclic_numerator(word) % d == 0:
            bf_count += 1

    assert dp_count == bf_count


def test_modular_dp_small_row_density() -> None:
    # (8,5): D=13, very near-critical row
    res = run_modular_dp(8, 5, output=io.StringIO())
    assert isinstance(res, ModularDpResult)
    assert res.d == 13
    assert res.candidate_count >= 0
    assert res.total_words == comb(8, 5)
    assert abs(res.density - res.candidate_count / res.total_words) < 1e-12
    assert res.expected_candidate_count == res.total_words / res.d
    assert res.expected_density == 1 / res.d


def test_modular_dp_density_ratio_nonneg() -> None:
    res = run_modular_dp(6, 3, output=io.StringIO())
    assert res.density_ratio >= 0.0


def test_modular_dp_zero_density_means_no_candidates() -> None:
    res = run_modular_dp(11, 6, output=io.StringIO())
    if res.candidate_count == 0:
        assert res.density == 0.0


def test_modular_dp_all_state_keys_valid() -> None:
    n, u = 6, 3
    final = modular_dp(n, u)
    d = 2**n - 3**u
    for (m, r), count in final.items():
        assert 0 <= m <= u
        assert 0 <= r < d
        assert count >= 0
