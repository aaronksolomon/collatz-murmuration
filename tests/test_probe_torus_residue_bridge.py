"""Tests for torus plus finite residue bridge probe."""

import pytest

from tools.probe_residue_spectrum import fixed_row_words
from tools.probe_torus_residue_bridge import (
    score_family,
    score_word,
    top_records,
    torus_address_for_word,
)


def test_torus_address_is_fractional() -> None:
    word = (1, 1, 0, 1, 0, 1, 0, 0)
    address = torus_address_for_word(word)
    assert 0.0 <= address < 1.0


def test_score_word_records_finite_residue_metrics() -> None:
    word = (1, 1, 0, 1, 0, 1, 0, 0)
    record = score_word(word, modulus=13)
    assert record.rho > 0
    assert record.residue_mod_q == record.rho % 13
    assert record.distance_mod_q >= 0
    assert record.gcd_with_d >= 1
    assert record.missing_denominator >= 1


def test_score_word_candidate_xi_ratio_is_formal_identity() -> None:
    word = (1, 1, 0, 1, 0, 1, 0, 0)
    record = score_word(word, modulus=13)
    assert record.candidate_xi_ratio == pytest.approx(1.0)
    assert 0.0 <= record.candidate_top1_share <= 1.0
    assert record.candidate_effective_support > 0.0


def test_score_family_uses_named_family() -> None:
    words = fixed_row_words(8, 5)
    records = score_family(
        words,
        family="all",
        minimum_ab_ratio=0.9,
        modulus=13,
    )
    assert len(records) == len(words)


def test_top_records_orders_by_full_denominator_distance() -> None:
    words = fixed_row_words(8, 5)
    records = score_family(
        words,
        family="all",
        minimum_ab_ratio=0.9,
        modulus=13,
    )
    top = top_records(records, top=5)
    distances = [record.distance_mod_d for record in top]
    assert distances == sorted(distances)
