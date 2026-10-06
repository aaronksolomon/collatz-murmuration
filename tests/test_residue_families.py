import random
from math import gcd

from collatz.cycles import rho_vector
from tools.probe_residue_families import (
    fixed_row_words,
    largest_fourier_coefficient,
    quantiles_10_50_90,
    sample_residue_baseline,
    summarize_family,
)


def test_fixed_row_words_can_drop_repeated_necklaces() -> None:
    assert len(fixed_row_words(5, 3, primitive_only=False)) == 2
    assert len(fixed_row_words(6, 3, primitive_only=True)) == 3


def test_largest_fourier_coefficient_detects_uniform_full_residue_set() -> None:
    frequency, magnitude = largest_fourier_coefficient((0, 1, 2, 3, 4), modulus=5)

    assert frequency is not None
    assert magnitude is not None
    assert magnitude < 1e-12


def test_family_summary_counts_canonical_root_zero_hits() -> None:
    words = fixed_row_words(5, 3, primitive_only=False)
    summary = summarize_family("row", words, denominator=5, modulus=5)

    assert summary.count == 2
    assert summary.zero_hits == 0
    assert summary.absorbed_count == 0
    assert summary.any_root_zero_hits == 0
    assert summary.all_root_zero_hits == 0
    assert summary.full_absorbed_count == 0
    assert summary.distinct_residues == 2


def test_family_summary_tracks_full_cyclic_root_absorption() -> None:
    words = fixed_row_words(6, 3, primitive_only=False)
    summary = summarize_family("row", words, denominator=7, modulus=7)

    expected_any = sum(any(root % 7 == 0 for root in rho_vector(word)) for word in words)
    expected_all = sum(all(root % 7 == 0 for root in rho_vector(word)) for word in words)
    expected_full_absorbed = sum(
        gcd(7, *(abs(root) for root in rho_vector(word))) % 7 == 0 for word in words
    )

    assert summary.any_root_zero_hits == expected_any
    assert summary.all_root_zero_hits == expected_all
    assert summary.full_absorbed_count == expected_full_absorbed


def test_baseline_quantiles_are_attached_to_family_summary() -> None:
    words = fixed_row_words(5, 3, primitive_only=False)
    summary = summarize_family(
        "row",
        words,
        denominator=5,
        modulus=5,
        baseline_summaries=((0, 1), (1, 2), (3, 2), (2, 3), (4, 4)),
    )

    assert summary.baseline_zero_quantiles == (0, 2, 3)
    assert summary.baseline_distinct_quantiles == (1, 2, 3)


def test_quantiles_reject_empty_samples() -> None:
    assert quantiles_10_50_90(()) is None


def test_sample_residue_baseline_handles_edge_sizes() -> None:
    rng = random.Random(1)

    assert sample_residue_baseline((0, 1), sample_size=0, samples=3, rng=rng) == ()
    assert sample_residue_baseline((0, 1), sample_size=3, samples=3, rng=rng) == ()
    assert sample_residue_baseline((0, 1, 0), sample_size=3, samples=2, rng=rng) == (
        (2, 2),
        (2, 2),
    )


def test_sample_residue_baseline_is_deterministic_for_seed() -> None:
    left = sample_residue_baseline(
        (0, 1, 2, 0, 3),
        sample_size=2,
        samples=5,
        rng=random.Random(7),
    )
    right = sample_residue_baseline(
        (0, 1, 2, 0, 3),
        sample_size=2,
        samples=5,
        rng=random.Random(7),
    )

    assert left == right
