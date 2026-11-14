"""Independent native replay and scoped construction checks for SR03 plots."""

from math import log2

import pytest

from collatz.sr03_examples import (
    balanced_fraction,
    critical_return,
    growing_return,
    merger_pair,
    native_residue,
    odd_run_fractions,
    overlapping_runs,
    rational_profile,
    return_precision,
    verify_path,
)


def test_small_native_addresses_against_direct_replay():
    # Independent enumeration only of the eight length-three parity cylinders.
    for value in range(8):
        word = f"{value:03b}"
        matches = []
        for start in range(8):
            x, observed = start, ""
            for _ in range(3):
                observed += str(x % 2)
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            if observed == word:
                matches.append(start)
        residue, modulus = native_residue(word)
        assert matches == [residue] and modulus == 8


def test_critical_profiles_have_same_counts_different_depth_and_positive_root():
    cases = tuple(critical_return(485, 306, s) for s in ("early descent", "balanced", "late descent"))
    for e in cases:
        assert len(e.values) == 486 and e.word.count("1") == 306
        assert e.values[0] % 2 == 1 and e.values[-1] % 2 == 0
        assert 2**486 < e.start < 2**487
        assert 0 < e.error / e.start < 0.01
        assert 0 < e.endpoint_precision[1] < 0.04
        assert rational_profile(e)[0] == rational_profile(e)[-1]
    assert min(cases[0].values) < cases[0].start // 2**100
    assert log2(min(cases[0].values)) / log2(cases[0].start) < 0.7
    assert log2(min(cases[-1].values)) / log2(cases[-1].start) > 0.97


def test_overlap_has_one_dominant_run_and_maximal_runs():
    e = overlapping_runs(1024)
    fractions = odd_run_fractions(e)
    assert len(fractions) == 3 and fractions[1] > 0.9
    assert fractions[0] < 0.04 and fractions[2] < 0.04
    assert e.values[-1] > e.start


def test_merger_uses_least_sources_exact_gap_and_same_actual_suffix():
    a, b, merger = merger_pair(65, 41, spacing=6)
    assert merger == 9 and b.start - a.start == 70
    assert a.start == native_residue(a.word)[0]
    assert b.start == native_residue(b.word)[0]
    assert all(x != y for x, y in zip(a.values[:merger], b.values[:merger]))
    assert a.values[merger:] == b.values[merger:]
    assert a.values[-1] - a.start - (b.values[-1] - b.start) == 70
    assert len(a.seams) == len(b.seams) == 4
    assert a.word.count("1") == b.word.count("1") == 41
    assert 0 < a.error / a.start < 0.02


def test_growing_construction_preserves_counts_and_high_states():
    e = growing_return(2, 485, 306)
    assert len(e.word) == 485 and e.word.count("1") == 306
    assert min(e.values) + 1 > 2**306
    assert 0 < e.endpoint_precision[1] < 0.04
    assert 0 < balanced_fraction(2, returning=True) < balanced_fraction(2, returning=False)


def test_precision_not_clipped_and_invalid_claims_fail():
    assert return_precision(16, 17) == (4, 1)
    assert return_precision(16, 48) == (-1, -0.25)
    assert return_precision(16, 16) == (float("inf"), float("inf"))
    with pytest.raises(ValueError, match="parity mismatch"):
        verify_path("wrong branch", "1", 8, "test")
    with pytest.raises(ValueError):
        growing_return(4, 485, 306)
    with pytest.raises(ValueError):
        native_residue("01x")
