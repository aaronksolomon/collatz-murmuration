import io

from tools.probe_scale_cap_ab_h2_residual_pinning_audit import (
    PINNED_RESIDUAL_SIGNATURE,
    audit_rows,
    print_report,
    run_residual_pinning_audit,
)


def test_residual_pinning_audit_pins_all_27_17_edge_ties() -> None:
    row = run_residual_pinning_audit((27, 17))

    assert row.edge_pinning_holds
    assert row.best_word_count == 27
    assert row.best_pinned_count == row.best_word_count
    assert row.first_unpinned_lead_times_n is not None
    assert row.pinning_gap_times_n is not None
    assert row.pinning_gap_times_n > 0.9


def test_residual_pinning_certificate_has_expected_bridge() -> None:
    row = run_residual_pinning_audit((27, 17))
    word = row.words[0]
    certificate = word.certificate

    assert word.pinned
    assert certificate is not None
    assert certificate.signature == PINNED_RESIDUAL_SIGNATURE
    assert certificate.ab_well_slack_times_n == 0
    assert certificate.bridge_length == 3
    assert certificate.bridge_ones == 1
    assert certificate.rho_over_bridge > 1


def test_residual_pinning_holds_on_small_rows() -> None:
    rows = audit_rows(((12, 7), (16, 10)))

    assert all(row.edge_pinning_holds for row in rows)
    assert all(row.pinning_gap_times_n is not None for row in rows)
    assert all(row.pinning_gap_times_n > 0 for row in rows if row.pinning_gap_times_n)


def test_residual_pinning_report_mentions_word_level_edge_condition() -> None:
    output = io.StringIO()

    print_report(audit_rows(((12, 7),)), output, top=3)

    text = output.getvalue()
    assert "word, not by alignment event" in text
    assert "edge pinned" in text
    assert "first unpinned" in text
