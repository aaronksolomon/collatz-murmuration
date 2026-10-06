"""Tests for probe_rho_cf_subclass."""

import io
import math

import pytest

from tools.probe_rho_cf_subclass import (
    SubclassResult,
    _all_runs_equal_length,
    _cf_for_words,
    _enumerate_words,
    _is_singleton_run,
    _rho_of_word,
    run_cf_subclass,
)

# --- Word helpers ---

def test_rho_of_single_one() -> None:
    # Word with u=1 one at position p: rho = 3^0 * 2^p = 2^p
    assert _rho_of_word([0]) == 1
    assert _rho_of_word([3]) == 8


def test_rho_of_two_ones() -> None:
    # positions [0, 2]: rho = 3^1 * 2^0 + 3^0 * 2^2 = 3 + 4 = 7
    assert _rho_of_word([0, 2]) == 7


def test_enumerate_words_count() -> None:
    # C(6,3) = 20
    words = _enumerate_words(6, 3)
    assert len(words) == math.comb(6, 3)


def test_enumerate_words_all_distinct_positions() -> None:
    words = _enumerate_words(6, 3)
    for rho, pos in words:
        assert len(pos) == 3
        assert len(set(pos)) == 3


# --- Subclass predicates ---

def test_singleton_no_adjacent() -> None:
    assert _is_singleton_run([0, 2, 4])
    assert _is_singleton_run([0])
    assert not _is_singleton_run([0, 1, 3])
    assert not _is_singleton_run([2, 3])


def test_all_runs_equal_uniform() -> None:
    # All singletons: each run length 1 — trivially equal
    assert _all_runs_equal_length([0, 2, 4])
    # Two runs of length 2: {0,1} and {4,5}
    assert _all_runs_equal_length([0, 1, 4, 5])
    # Run length 1 and run length 2: not equal
    assert not _all_runs_equal_length([0, 2, 3])


def test_all_runs_equal_empty() -> None:
    assert _all_runs_equal_length([])


def test_cf_for_words_trivial_k0() -> None:
    # mu_hat_S(0) should always be 1
    rhos = [3, 7, 11]
    d = 37
    mu = _cf_for_words(rhos, d)
    assert abs(mu[0] - 1.0) < 1e-12


def test_cf_for_words_empty_returns_zeros() -> None:
    mu = _cf_for_words([], 13)
    assert (mu == 0).all()


def test_cf_for_words_single_rho_magnitude_one() -> None:
    # Single word: CF is just e^{2πikρ/D} so |mu_hat|=1 everywhere
    mu = _cf_for_words([7], 13)
    assert all(abs(abs(v) - 1.0) < 1e-12 for v in mu)


# --- Main probe ---

def test_run_cf_subclass_fields_8_5() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    assert isinstance(res, SubclassResult)
    assert res.n == 8 and res.u == 5 and res.d == 13
    assert res.total == math.comb(8, 5)
    assert len(res.subclasses) == 3


def test_subclass_labels() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    labels = [sc.label for sc in res.subclasses]
    assert "HIGH_FLOOR" in labels
    assert "SINGLETON" in labels
    assert "RUN_PROFILE" in labels


def test_subclass_sizes_nonnegative() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        assert 0 <= sc.size <= res.total


def test_subclass_fractions_in_unit_interval() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        assert 0.0 <= sc.fraction <= 1.0


def test_subclass_max_mag_in_unit_interval() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        assert 0.0 <= sc.max_nontrivial_mag <= 1.0 + 1e-10


def test_subclass_rms_le_max_mag() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        assert sc.rms_nontrivial_mag <= sc.max_nontrivial_mag + 1e-12


def test_exact_count_zero_for_zero_row() -> None:
    """(8,5) D=13 is a zero row: no word has D|ρ, so all subclasses have exact_count=0."""
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        assert sc.exact_count == 0, f"{sc.label} should have 0 divisible words"


def test_full_rms_positive() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    assert res.full_rms > 0.0


def test_rms_ratio_is_relative_to_full() -> None:
    res = run_cf_subclass(8, 5, output=io.StringIO())
    for sc in res.subclasses:
        expected = sc.rms_nontrivial_mag / res.full_rms
        assert abs(sc.rms_ratio - expected) < 1e-12


def test_open_row_6_3_high_floor_has_candidates() -> None:
    """(6,3) D=37 open row: some words have D|ρ; HIGH_FLOOR may catch some."""
    res = run_cf_subclass(6, 3, output=io.StringIO())
    # Total exact count across all words should be 2 (known from prior probes)
    # At least one subclass should report a non-trivial cf_density
    assert res.total == math.comb(6, 3)
    cf_densities = [sc.cf_density for sc in res.subclasses]
    # Not all should be exactly zero
    assert any(abs(d) > 1e-9 for d in cf_densities)


def test_run_cf_subclass_invalid_raises() -> None:
    with pytest.raises(ValueError):
        run_cf_subclass(3, 3, output=io.StringIO())
