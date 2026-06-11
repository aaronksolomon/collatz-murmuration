"""Tests for fixed-row residue spectrum probe."""

import random
from math import comb, isclose, log2

from collatz.cycles import cyclic_numerator
from tools.probe_residue_spectrum import (
    binomial_z_score,
    build_summaries,
    default_modulus,
    fixed_row_words,
    near_zero_residue_count,
    residue_distance,
    residue_entropy_bits,
    residues_for_words,
    summarize_residue_spectrum,
)


def test_residue_distance_wraps_around_zero() -> None:
    assert residue_distance(0, 13) == 0
    assert residue_distance(1, 13) == 1
    assert residue_distance(12, 13) == 1
    assert residue_distance(7, 13) == 6


def test_fixed_row_words_rooted_matches_binomial_count() -> None:
    words = fixed_row_words(8, 5, rooted=True)
    assert len(words) == comb(8, 5)
    assert all(len(word) == 8 and sum(word) == 5 for word in words)


def test_fixed_row_words_necklaces_are_canonical_unique() -> None:
    words = fixed_row_words(8, 5)
    assert len(words) < comb(8, 5)
    assert len(set(words)) == len(words)


def test_residues_for_words_uses_cyclic_numerator() -> None:
    words = ((1, 1, 0, 1, 0, 1, 0, 0), (1, 0, 1, 1, 0, 1, 0, 0))
    residues = residues_for_words(words, modulus=13)
    assert residues == tuple(cyclic_numerator(word) % 13 for word in words)


def test_residue_entropy_bounds() -> None:
    assert residue_entropy_bits(()) == 0.0
    entropy = residue_entropy_bits((0, 0, 1, 1))
    assert isclose(entropy, 1.0)
    assert entropy <= log2(2)


def test_near_zero_residue_count_caps_at_modulus() -> None:
    assert near_zero_residue_count(modulus=13, near_zero_distance=0) == 1
    assert near_zero_residue_count(modulus=13, near_zero_distance=1) == 3
    assert near_zero_residue_count(modulus=5, near_zero_distance=10) == 5


def test_binomial_z_score_matches_expected_case() -> None:
    assert binomial_z_score(observed=10, trials=100, probability=0.1) == 0.0
    assert binomial_z_score(observed=13, trials=100, probability=0.1) > 0.0


def test_summarize_residue_spectrum_counts_zero_and_near_zero() -> None:
    residues = (0, 1, 12, 6)
    summary = summarize_residue_spectrum(
        "test",
        residues,
        modulus=13,
        near_zero_distance=1,
    )
    assert summary.count == 4
    assert summary.zero_hits == 1
    assert summary.near_zero_hits == 3
    assert summary.min_distance == 0
    assert summary.distinct_residues == 4
    assert summary.expected_zero_hits == 4 / 13
    assert summary.expected_near_zero_hits == 12 / 13
    assert summary.zero_z_score > 0.0
    assert summary.support_entropy_ratio == 1.0


def test_build_summaries_includes_requested_families() -> None:
    words = fixed_row_words(8, 5)
    summaries = build_summaries(
        words,
        families=("all", "has_00"),
        modulus=13,
        minimum_ab_ratio=0.9,
        near_zero_distance=0,
        baseline_samples=5,
        rng=random.Random(1),
    )
    assert [summary.family for summary in summaries] == ["all", "has_00"]
    assert summaries[0].count == len(words)


def test_default_modulus_divides_denominator() -> None:
    denominator = 2**18 - 3**11
    modulus = default_modulus(denominator)
    assert denominator % modulus == 0
