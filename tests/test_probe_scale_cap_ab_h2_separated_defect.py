from tools.probe_scale_cap_ab_h2_separated_defect import audit_row, render_markdown


def test_ab_h2_residual_defect_audit_has_three_classes() -> None:
    audit = audit_row(27, 17)

    assert set(audit.by_kind) == {
        "adjacent-covered",
        "ab-endpoint",
        "local-corridor",
        "residual-defect",
    }
    assert audit.by_kind["adjacent-covered"].count > 0
    assert audit.by_kind["ab-endpoint"].count > 0
    assert audit.by_kind["local-corridor"].count > 0
    assert audit.by_kind["residual-defect"].count > 0


def test_ab_h2_residual_defect_cases_have_score_gap_not_floor_gap() -> None:
    audit = audit_row(27, 17)
    residual = audit.by_kind["residual-defect"]

    assert residual.max_floor_ratio is not None
    assert residual.max_floor_ratio > 0.9
    assert residual.best_lead_times_n is not None
    assert residual.best_lead_times_n > 3


def test_ab_h2_residual_defect_report_mentions_remaining_class() -> None:
    audit = audit_row(12, 7)
    report = render_markdown([audit])

    assert "residual-defect" in report
    assert "profile-score exclusion lemma" in report
