from tools.probe_residue_families import (
    fixed_row_words,
    largest_fourier_coefficient,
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
    assert summary.distinct_residues == 2
