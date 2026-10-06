from __future__ import annotations

from fractions import Fraction

from tools.probe_aperiodic_geo_near_failures import build_record
from tools.probe_even_affine_monodromy import _build_row
from tools.report_monodromy_block_comparison import DEFAULT_WORD, build_report


def test_n4_exceptional_word_monodromy_matches_direct_phi() -> None:
    g = (0, 2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3)
    record = build_record(source="test", mode="unit", ordinal=1, attempts=1, g=g)

    assert record is not None
    row = _build_row(1, "test", "unit", 1, record)

    assert row is not None
    assert row.row["q"] == 11
    assert row.row["r"] == 8
    assert row.row["N"] == 4
    assert row.row["baseline_mode"] == "column-floor"
    assert row.row["delta_B_optimized"] == "0"
    assert row.row["opposite_slopes_all_equal"] is True
    assert float(row.row["S_monodromy"]) > 0.0
    assert abs(float(row.row["Phi_from_S"]) - float(row.row["Phi_direct"])) < 1e-12
    assert abs(float(row.row["Phi_direct"]) - (353725 / 770431)) < 1e-12


def test_n4_block_comparison_reports_predecessor_dominance() -> None:
    _summary, comparison, predecessor, distinguished = build_report(
        word=DEFAULT_WORD,
        baseline_mode="column-floor",
    )

    assert len(predecessor) == comparison.tau == 9
    assert len(distinguished) == comparison.tau == 9
    assert comparison.predecessor_start == 2
    assert comparison.distinguished_start == 11
    assert comparison.cyclic_cut_shift is None
    assert comparison.same_state_multiset is False
    assert comparison.common_prefix_len == 0
    assert comparison.common_suffix_len == 0
    assert comparison.middle_equal_length is True
    assert comparison.middle_equal_slope is True
    assert comparison.theta_less_than_one is True
    assert comparison.predecessor_ratio > 1.0
    assert comparison.predecessor_ratio > comparison.theta_strong
    assert comparison.exact_difference_positive is True
    assert abs(comparison.exact_difference_float - 0.09418928684294978) < 1e-14
    assert comparison.exponent_coordinatewise_predecessor_le is False
    assert comparison.term_delta_sign_word == ("+", "-", "+", "+", "+", "+", "+", "+", "+")
    assert comparison.term_delta_single_crossing is False
    assert comparison.min_prefix_delta_float < 0.0
    assert comparison.first_positive_prefix_index == 0
    assert comparison.min_prefix_index == 1
    assert comparison.recovery_ratio > 70.0
    assert comparison.height_delta_word == (
        Fraction(-1, 2),
        Fraction(3, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
        Fraction(-1, 2),
    )
    assert all(value == 0 for value in comparison.baseline_tail_exponent_delta_word)
