import io

from tools.probe_scale_cap_ab_h2_green_margin_audit import (
    audit_rows,
    print_report,
    run_green_margin_audit,
)


def test_green_margin_certifies_27_17_residual_edge() -> None:
    row = run_green_margin_audit((27, 17))
    edge = row.words[0]
    certificate = edge.certificate

    assert certificate is not None
    assert certificate.exact_margin
    assert certificate.bridge_text == "100"
    assert certificate.bridge_gap_coefficient.numerator == 9
    assert certificate.bridge_gap_coefficient.denominator == 16
    assert certificate.ab_well_slack_times_n == 0
    assert abs(certificate.certified_lead_times_n - edge.lead_times_n) < 1e-9


def test_green_margin_certifies_27_17_first_unpinned_long_bridge() -> None:
    row = run_green_margin_audit((27, 17))
    first_unpinned = next(
        word
        for word in row.words
        if word.lead_times_n > row.edge_lead_times_n + 0.5
        and word.certificate is not None
        and word.certificate.bridge_text == "1100"
    )
    certificate = first_unpinned.certificate

    assert certificate is not None
    assert certificate.exact_margin
    assert certificate.bridge_gap_coefficient.numerator == 27
    assert certificate.bridge_gap_coefficient.denominator == 32
    assert certificate.ab_well_slack_times_n == 0
    assert certificate.certified_lead_times_n > row.edge_lead_times_n


def test_green_margin_report_mentions_active_set_formula() -> None:
    output = io.StringIO()

    print_report(audit_rows(((12, 7),)), output, top=3)

    text = output.getvalue()
    assert "bridge impulse margin minus AB-well slack" in text
    assert "cert/edge" in text
    assert "impulse*n" in text
    assert r"}{D}" in text
