"""Tests for positive-slack H2 phase-template audit."""

from fractions import Fraction

from tools.probe_scale_cap_ab_h2_positive_slack_phase_audit import (
    positive_slack_phase_records,
    tail_empty_arc_formula,
)


def test_small_singleton_tail_empty_phase_is_detected() -> None:
    records = positive_slack_phase_records((12, 7), limit=1)

    record = records[0]

    assert record.edge_margin_ratio == Fraction(317, 243)
    assert record.debit.tail_empty_right_adjacent
    assert record.debit.tail_empty_formula_exact
    assert record.debit.active.signature[1:] == (
        "right-adjacent",
        "singleton",
        "A->B",
        "o1/z1",
    )
    assert record.min_to_removed_text == "101"


def test_non_tail_positive_phase_can_be_the_minimum() -> None:
    records = positive_slack_phase_records((23, 14), limit=1)

    record = records[0]

    assert record.edge_margin_ratio == Fraction(13, 8)
    assert record.debit.impulse_edge_ratio == Fraction(17, 8)
    assert record.debit.slack_edge_ratio == Fraction(1, 2)
    assert not record.debit.tail_empty_right_adjacent
    assert record.bridge_text == "101100"
    assert record.tail_text == "10101101011010"
    assert record.debit.active.bridge_gap_coefficient == Fraction(153, 128)
    assert record.debit.active.signature[1:] == (
        "6",
        "first-of-B",
        "B->A",
        "o2/z1",
    )


def test_scaled_singleton_non_tail_phase_is_canonical() -> None:
    records = positive_slack_phase_records((24, 14), limit=1)

    record = records[0]

    assert record.edge_margin_ratio == Fraction(11125, 5832)
    assert not record.debit.tail_empty_right_adjacent
    assert record.bridge_text == "101100"
    assert record.tail_text == "0"
    assert record.debit.active.signature[1:] == (
        "6",
        "singleton",
        "A->A",
        "o1/z2",
    )


def test_stabilized_second_of_b_tail_empty_phase_is_detected() -> None:
    records = positive_slack_phase_records((32, 20), limit=1)

    record = records[0]

    assert record.debit.tail_empty_right_adjacent
    assert record.debit.tail_empty_formula_exact
    assert record.debit.active.signature[1:] == (
        "right-adjacent",
        "second-of-B",
        "B->B",
        "o1/z0",
    )
    assert record.min_to_removed_text == "1"


def test_tail_empty_arc_formula_for_immediate_second_of_b() -> None:
    formula = tail_empty_arc_formula((1,))

    assert formula.transfer == Fraction(3, 2)
    assert formula.forcing == Fraction(1, 4)
    assert formula.ns_coefficient == Fraction(1, 6)
    assert formula.n_power_coefficient == 0
    assert formula.u_power_coefficient == 0


def test_tail_empty_arc_formula_for_singleton_branch() -> None:
    formula = tail_empty_arc_formula((1, 0, 1))

    assert formula.transfer == Fraction(9, 8)
    assert formula.forcing == Fraction(13, 16)
    assert formula.ns_coefficient == Fraction(7, 24)
    assert formula.n_power_coefficient == 0
    assert formula.u_power_coefficient == Fraction(1, 8)


def test_tail_empty_arc_formula_for_shifted_second_of_b_branch() -> None:
    formula = tail_empty_arc_formula((1, 0, 1, 1))

    assert formula.transfer == Fraction(27, 16)
    assert formula.forcing == Fraction(47, 32)
    assert formula.ns_coefficient == Fraction(5, 48)
    assert formula.n_power_coefficient == Fraction(-3, 4)
    assert formula.u_power_coefficient == Fraction(11, 16)
