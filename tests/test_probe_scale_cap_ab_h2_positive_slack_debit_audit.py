import io
from fractions import Fraction

from tools.probe_scale_cap_ab_h2_positive_slack_debit_audit import (
    audit_rows,
    print_report,
    run_positive_slack_debit_audit,
)


def test_positive_slack_tail_empty_cancellation_on_27_17() -> None:
    row = run_positive_slack_debit_audit((27, 17))
    minimum = row.min_positive
    tail_empty = row.min_tail_empty_right_adjacent

    assert minimum is not None
    assert tail_empty is not None
    assert row.positive_count == 1242
    assert row.tail_empty_right_adjacent_count == 135
    assert row.tail_empty_formula_exact_count == row.tail_empty_right_adjacent_count
    assert minimum is tail_empty
    assert minimum.edge_margin_ratio == Fraction(186793, 139968)
    assert minimum.tail_empty_formula_margin == minimum.active.combined_numerator_margin
    assert minimum.active.tail_text == ""
    assert minimum.active.signature[1:] == (
        "right-adjacent",
        "second-of-B",
        "B->B",
        "o1/z0",
    )


def test_positive_slack_non_tail_case_can_be_minimal_on_23_14() -> None:
    row = run_positive_slack_debit_audit((23, 14))
    minimum = row.min_positive
    tail_empty = row.min_tail_empty_right_adjacent

    assert minimum is not None
    assert tail_empty is not None
    assert minimum.edge_margin_ratio == Fraction(13, 8)
    assert minimum.active.bridge_text == "101100"
    assert minimum.active.tail_text == "10101101011010"
    assert not minimum.tail_empty_right_adjacent
    assert tail_empty.edge_margin_ratio > minimum.edge_margin_ratio


def test_positive_slack_debit_report_mentions_cancellation() -> None:
    output = io.StringIO()

    print_report(audit_rows(((16, 10),)), output)

    text = output.getvalue()
    assert "Positive-Slack Debit Audit" in text
    assert "tail-empty right-adjacent" in text
    assert r"3^{u-1}" in text
    assert "slack/impulse" in text
