"""Tests for probe_rho_cf_subgroup."""

import io

from tools.probe_rho_cf_subgroup import (
    CosetTest,
    SubgroupResult,
    _all_subgroups_prime,
    _cosets,
    _is_prime,
    _multiplicative_order,
    _subgroup_generated_by,
    run_cf_subgroup,
)

# --- Number theory helpers ---

def test_is_prime() -> None:
    assert _is_prime(13)
    assert _is_prime(37)
    assert not _is_prime(1)
    assert not _is_prime(9)
    assert not _is_prime(1320)  # 1320 = 2^3 * 3 * 5 * 11


def test_multiplicative_order_3_mod_13() -> None:
    # 3^1=3, 3^2=9, 3^3=27=1 mod 13 => order 3
    assert _multiplicative_order(3, 13) == 3


def test_multiplicative_order_2_mod_13() -> None:
    # 2 is a primitive root mod 13 => order 12
    assert _multiplicative_order(2, 13) == 12


def test_subgroup_generated_by_3_mod_13() -> None:
    H = _subgroup_generated_by(3, 13)
    assert H == frozenset({1, 3, 9})


def test_all_subgroups_prime_13_count() -> None:
    # (Z/13Z)* is cyclic of order 12; subgroups for each divisor of 12
    subs = _all_subgroups_prime(13)
    orders = sorted(len(s) for s in subs)
    assert orders == sorted(d for d in range(1, 13) if 12 % d == 0)


def test_cosets_partition_group() -> None:
    H = frozenset({1, 3, 9})
    cosets = _cosets(H, 13)
    # 4 cosets of size 3 partitioning {1..12}
    assert len(cosets) == 4
    union = set()
    for c in cosets:
        assert len(c) == 3
        assert not union.intersection(c), "cosets must be disjoint"
        union |= c
    assert union == set(range(1, 13))


# --- Main probe ---

def test_run_cf_subgroup_8_5_fields() -> None:
    """(8,5) D=13 is prime; ord3=3, ord2=12 should be reported."""
    res = run_cf_subgroup(8, 5, output=io.StringIO())
    assert isinstance(res, SubgroupResult)
    assert res.d == 13
    assert res.d_is_prime is True
    assert res.ord3_mod_d == 3
    assert res.ord2_mod_d == 12


def test_run_cf_subgroup_coset_tests_nonempty() -> None:
    res = run_cf_subgroup(8, 5, output=io.StringIO())
    assert len(res.coset_tests) > 0
    for ct in res.coset_tests:
        assert isinstance(ct, CosetTest)
        assert ct.subgroup_order >= 1
        assert ct.max_within_coset_variation >= 0.0


def test_run_cf_subgroup_order3_variation_reported() -> None:
    """order3_subgroup_variation should be a non-negative float for (8,5)."""
    res = run_cf_subgroup(8, 5, output=io.StringIO())
    assert res.order3_subgroup_variation is not None
    assert res.order3_subgroup_variation >= 0.0


def test_run_cf_subgroup_best_subgroup_exists() -> None:
    # best is drawn from structural subgroups (order > 2); for D=13 that's orders 3,4,6,12
    res = run_cf_subgroup(8, 5, output=io.StringIO())
    assert res.best_subgroup_order > 2
    assert res.best_max_variation >= 0.0


def test_order3_subgroup_not_constant_for_8_5() -> None:
    """The order-3 subgroup {1,3,9} mod 13 does NOT explain the magnitude pattern:
    magnitude variation within its cosets is clearly non-zero.
    This means the CF obstruction lives in phases, not just magnitudes."""
    res = run_cf_subgroup(8, 5, output=io.StringIO())
    assert res.order3_subgroup_variation is not None
    assert res.order3_subgroup_variation > 0.01


def test_run_cf_subgroup_open_row() -> None:
    """(6,3) D=37 is prime; probe should complete without error."""
    res = run_cf_subgroup(6, 3, output=io.StringIO())
    assert res.d == 37
    assert res.d_is_prime is True
    assert len(res.coset_tests) > 0
