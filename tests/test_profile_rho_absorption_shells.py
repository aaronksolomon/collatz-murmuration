import pytest

from tools.probe_floor_cokernel import exact_necklaces, floor_cokernel_records
from tools.profile_rho_absorption_shells import (
    filter_floor_cap,
    normalize_factors,
    residue_mod,
    summarize_factor,
    unique_words,
)


def test_normalize_factors_defaults_to_prime_factors() -> None:
    assert normalize_factors(45, ()) == (3, 5)
    assert normalize_factors(45, (5, 3, 5)) == (5, 3)


def test_normalize_factors_rejects_non_divisor() -> None:
    with pytest.raises(SystemExit, match="invalid"):
        normalize_factors(45, (7,))


def test_unique_words_deduplicates_cyclic_rotations() -> None:
    generated, words = unique_words(
        ((1, 1, 0, 1, 0), (1, 0, 1, 1, 0)),
        canonical=True,
    )

    assert generated == 2
    assert len(words) == 1


def test_unique_words_can_retain_positional_samples() -> None:
    generated, words = unique_words(
        ((1, 1, 0, 1, 0), (1, 0, 1, 1, 0)),
        canonical=False,
    )

    assert generated == 2
    assert len(words) == 2


def test_filter_floor_cap_keeps_high_floor_records() -> None:
    records = floor_cokernel_records(
        exact_necklaces(8, 5, primitive_only=True),
        denominator=13,
        ab_weight=1,
    )

    retained = filter_floor_cap(records, cap_bits=10)

    assert len(retained) == len(records)


def test_summarize_factor_reports_hits() -> None:
    records = floor_cokernel_records(
        exact_necklaces(8, 5, primitive_only=True),
        denominator=13,
        ab_weight=1,
    )
    summary = summarize_factor(source="test", generated=len(records), records=records, factor=13)

    assert summary.source == "test"
    assert summary.factor == 13
    assert summary.unique == len(records)
    assert summary.hit_count == sum(1 for record in records if residue_mod(record.word, 13) == 0)
