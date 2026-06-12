import io

from tools.probe_scale_cap_ab_h2_unpinned_residual_audit import (
    audit_rows,
    print_report,
    run_unpinned_residual_audit,
)


def test_27_17_first_unpinned_is_zero_slack_long_bridge() -> None:
    audit = run_unpinned_residual_audit((27, 17))
    first = audit.first_unpinned

    assert first is not None
    assert first.gap_from_edge_times_n > 0.9
    mechanism = first.best_mechanism
    assert mechanism.mechanism == "long-zero-slack-bridge"
    assert mechanism.ab_well_slack_times_n == 0
    assert mechanism.bridge_text == "1100"
    assert mechanism.bridge_gap_coefficient == "43/64"
    assert mechanism.rho_over_bridge > 1


def test_12_7_first_unpinned_is_positive_slack_tail_zero() -> None:
    audit = run_unpinned_residual_audit((12, 7))
    first = audit.first_unpinned

    assert first is not None
    mechanism = first.best_mechanism
    assert mechanism.mechanism == "positive-slack-tail-zero"
    assert mechanism.ab_well_slack_times_n > 0
    assert mechanism.tail_text == ""
    assert mechanism.tail_transfer == 1


def test_unpinned_residual_report_mentions_secondary_mechanisms() -> None:
    output = io.StringIO()

    print_report(audit_rows(((12, 7), (27, 17))), output, top=2)

    text = output.getvalue()
    assert "first residual words below the pinned residual edge" in text
    assert "positive-slack-tail-zero" in text
    assert "long-zero-slack-bridge" in text
    assert "gap coeff" in text
