from tools.probe_scale_cap_ab_h2_orientation_audit import (
    _green_for_event,
    audit_rows,
    iter_alignment_events,
    render_markdown,
    residual_green_factor,
)


def test_orientation_audit_enumerates_cap_independent_h2_events() -> None:
    audit, events = iter_alignment_events((27, 17))

    assert audit.event_count == len(events)
    assert audit.unique_word_count > 0
    assert audit.event_count > audit.unique_word_count
    assert any(event.route == "ab-rotation" for event in events)
    assert any(event.route == "residual-defect" for event in events)


def test_orientation_audit_finds_true_residual_below_edge() -> None:
    audit, _events = iter_alignment_events((27, 17))
    residual = [stat for stat in audit.signature_stats if stat.signature[0] == "residual-defect"]
    adjacent = [
        stat
        for stat in audit.signature_stats
        if stat.signature[0] == "adjacent-covered" and stat.signature[1] != "right-adjacent"
    ]

    assert residual
    assert adjacent
    assert min(stat.lead_times_n for stat in residual) > 3
    assert min(stat.lead_times_n for stat in adjacent) < 1.3


def test_orientation_report_mentions_delta_convention() -> None:
    report = render_markdown(audit_rows(((12, 7),)), top=4)

    assert "left-adjacent" in report
    assert "right-adjacent" in report
    assert "exact-H2 alignment events" in report


def test_orientation_residual_green_factorization_beats_short_bridge() -> None:
    audit, _events = iter_alignment_events((27, 17))
    best_residual = next(
        stat for stat in audit.signature_stats if stat.signature[0] == "residual-defect"
    )
    diagnostic = _green_for_event(audit, best_residual.best_event)
    factor = residual_green_factor(audit, best_residual.best_event, diagnostic)

    assert factor.bridge_length == 3
    assert factor.bridge_ones == 1
    assert factor.bridge_transfer == 3 / 8
    assert factor.rho_over_bridge > 1
    assert factor.dominance_ratio > 1
    assert factor.tail_transfer > 0
    assert abs(factor.row_scaled_deficit - diagnostic.relative_deficit_times_n) < 1e-9
