"""Tests for probe_singleton_algebraic."""

import io

import pytest

from tools.probe_rho_cf_subclass import _rho_of_word
from tools.probe_singleton_algebraic import (
    SingletonAlgebraicResult,
    _is_ap_singleton,
    _rho_ap_formula,
    run_singleton_algebraic,
)

# --- AP helpers ---

def test_is_ap_singleton_step2() -> None:
    assert _is_ap_singleton([0, 2, 4])
    assert _is_ap_singleton([1, 3, 5])
    assert _is_ap_singleton([0, 2])


def test_is_ap_singleton_not_step2() -> None:
    assert not _is_ap_singleton([0, 2, 5])   # gap 3 at end
    assert not _is_ap_singleton([0, 3, 6])   # step 3


def test_is_ap_singleton_single() -> None:
    assert _is_ap_singleton([4])


def test_rho_ap_formula_basic() -> None:
    # ρ_AP(a=0, u) = 4^u - 3^u
    for u in range(1, 6):
        assert _rho_ap_formula(0, u) == 4**u - 3**u


def test_rho_ap_formula_shift() -> None:
    # ρ_AP(a, u) = 2^a * (4^u - 3^u)
    for a in range(4):
        for u in range(1, 5):
            assert _rho_ap_formula(a, u) == (1 << a) * (4**u - 3**u)


def test_rho_ap_formula_matches_direct_compute() -> None:
    # Directly compute ρ for {0,2,4} (u=3) and compare to formula
    rho_direct = _rho_of_word([0, 2, 4])
    rho_formula = _rho_ap_formula(0, 3)
    assert rho_direct == rho_formula


def test_rho_ap_formula_shift_equals_direct_1_3_5() -> None:
    # {1,3,5}: a=1, u=3 -> ρ = 2*(4^3-3^3) = 2*(64-27) = 74
    rho_direct = _rho_of_word([1, 3, 5])
    rho_formula = _rho_ap_formula(1, 3)
    assert rho_direct == rho_formula == 74


# --- n=2u theorem ---

def test_ap_singleton_is_cycle_word_n_eq_2u() -> None:
    """For (6,3): n=2u, AP singletons {0,2,4} and {1,3,5} have D|ρ."""
    # D = 2^6 - 3^3 = 64 - 27 = 37
    d = 37
    assert _rho_ap_formula(0, 3) % d == 0  # 37 mod 37 = 0
    assert _rho_ap_formula(1, 3) % d == 0  # 74 mod 37 = 0


def test_ap_formula_eq_d_for_n_eq_2u() -> None:
    """ρ_AP(0, u) = 4^u - 3^u = D for row (2u, u)."""
    for u in range(2, 7):
        n = 2 * u
        d = 2**n - 3**u
        assert _rho_ap_formula(0, u) == d


def test_ap_not_cycle_for_n_gt_2u() -> None:
    """For n > 2u, 4^u - 3^u < D so ρ_AP(0,u) < D, hence ρ_AP ≢ 0 mod D."""
    # (10, 4): n=10 > 2u=8, D = 2^10 - 3^4 = 1024 - 81 = 943
    d = 2**10 - 3**4
    assert d > 0
    ap_rho = _rho_ap_formula(0, 4)  # 4^4 - 3^4 = 256-81 = 175
    assert ap_rho % d != 0
    assert 0 < ap_rho < d


# --- Main probe ---

def test_run_singleton_algebraic_fields_6_3() -> None:
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert isinstance(res, SingletonAlgebraicResult)
    assert res.n == 6 and res.u == 3 and res.d == 37
    assert res.n_is_2u is True


def test_singleton_count_6_3() -> None:
    """C(6-3+1, 3) = C(4,3) = 4 singletons for (6,3)."""
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert res.singleton_count == 4


def test_ap_count_6_3() -> None:
    """Exactly 2 AP singletons for (6,3): {0,2,4} and {1,3,5}."""
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert res.ap_count == 2


def test_ap_are_cycle_words_6_3() -> None:
    """Both AP singletons for (6,3) are cycle words (D|ρ)."""
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert res.ap_cycle_count == 2
    assert res.ap_all_cycle_when_n_eq_2u is True


def test_formula_correct_6_3() -> None:
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert res.ap_formula_correct is True


def test_singleton_cycle_words_6_3() -> None:
    """(6,3) has exactly 2 cycle words and they are both AP singletons."""
    res = run_singleton_algebraic(6, 3, output=io.StringIO())
    assert res.cycle_words == 2
    assert res.singleton_cycle_words == 2


def test_run_singleton_algebraic_10_5() -> None:
    """(10,5) n=10=2u: 6 singletons, 2 AP, 2 cycle words (all AP)."""
    res = run_singleton_algebraic(10, 5, output=io.StringIO())
    assert res.n_is_2u is True
    assert res.singleton_count == 6
    assert res.ap_count == 2
    assert res.ap_cycle_count == 2
    assert res.ap_all_cycle_when_n_eq_2u is True


def test_run_singleton_algebraic_8_5_no_singletons() -> None:
    """(8,5): n=8 < 2u=10, impossible to place 5 ones without adjacency."""
    res = run_singleton_algebraic(8, 5, output=io.StringIO())
    assert res.singleton_count == 0
    assert res.ap_count == 0
    assert res.n_is_2u is False


def test_invalid_row_raises() -> None:
    with pytest.raises(ValueError):
        run_singleton_algebraic(3, 3, output=io.StringIO())
