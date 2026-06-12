import io
from fractions import Fraction

from tools.probe_scale_cap_ab_h2_active_envelope_audit import (
    audit_rows,
    print_report,
    run_active_envelope_audit,
)


def test_active_envelope_certifies_uniform_order_on_27_17() -> None:
    row = run_active_envelope_audit((27, 17))
    edge = row.records[0]

    assert row.word_count == 2268
    assert row.exact_count == row.word_count
    assert row.active_order_counts == {"insert+1->remove+1->min": 2268}
    assert edge.bridge_text == "100"
    assert edge.bridge_gap_coefficient == Fraction(9, 16)
    assert edge.ab_slack_numerator == 0
    assert edge.combined_numerator_margin == edge.impulse_numerator_margin


def test_active_envelope_secondary_1100_is_separated_on_27_17() -> None:
    row = run_active_envelope_audit((27, 17))
    edge = row.records[0]
    secondary = next(
        record
        for record in row.records
        if record.edge_gap_times_n > 0.5 and record.bridge_text == "1100"
    )

    assert secondary.bridge_gap_coefficient == Fraction(27, 32)
    assert secondary.ab_slack_numerator == 0
    assert secondary.combined_relative_deficit_times_n > edge.combined_relative_deficit_times_n


def test_zero_slack_1100_primitive_is_uniformly_separated() -> None:
    for row in ((16, 10), (27, 17), (32, 20)):
        audit = run_active_envelope_audit(row)
        edge = audit.records[0]
        records = [
            record
            for record in audit.records
            if record.ab_slack_numerator == 0 and record.bridge_text == "1100"
        ]

        assert records
        assert min(
            record.combined_numerator_margin / edge.combined_numerator_margin for record in records
        ) >= Fraction(81, 64)


def test_active_envelope_report_mentions_combined_margin() -> None:
    output = io.StringIO()

    print_report(audit_rows(((12, 7),)), output, top=3)

    text = output.getvalue()
    assert "exact combined numerator margin" in text
    assert "Slack Split" in text
    assert "positive-slack" in text
    assert "Bridge Envelope" in text
    assert "min margin/edge" in text
    assert "insert+1->remove+1->min" in text
