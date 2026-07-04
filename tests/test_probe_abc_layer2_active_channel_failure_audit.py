from tools.probe_abc_layer2_active_channel_failure_audit import (
    build_rows,
    choose_failure_class,
)


def test_choose_failure_class_priority() -> None:
    assert (
        choose_failure_class(flags=["phi_z_below_threshold", "nearby_anchor_appears"])
        == "nearby_anchor_appears"
    )
    assert choose_failure_class(flags=["parent_anchor_survives"]) == "parent_anchor_survives"


def test_build_rows_baseline_and_defect_smoke() -> None:
    detail_rows, summary_rows = build_rows(
        cases_spec="485:306:84:53,1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
        eta_radius=1,
        theta_radius=1,
        progress=False,
    )

    assert len(detail_rows) == 2
    assert len(summary_rows) == 2

    baseline = next(row for row in detail_rows if int(row["n"]) == 485)
    defect = next(row for row in detail_rows if int(row["n"]) == 1997)

    assert baseline["interval_valid"] == 1
    assert baseline["failure_class"] == "parent_anchor_survives"
    assert baseline["immediate_gate_cause"] == "parent_anchor_survives"
    assert baseline["lower_winner_type"] == "center"
    assert baseline["upper_winner_type"] == "cap"
    assert baseline["support_translation"] == 0

    assert defect["interval_valid"] == 0
    assert defect["baseline_active_same_h"] == 1
    assert defect["immediate_gate_cause"] == "alpha_gt_beta"
    assert defect["alpha_minus_beta"] > 0
    assert defect["lower_source_origin"]
    assert defect["upper_source_origin"]
    assert "active_h_range_missed" in defect["failure_flags"]

    defect_summary = next(row for row in summary_rows if int(row["n"]) == 1997)
    assert defect_summary["active_h_count"] == 0
    assert "alpha_gt_beta" in defect_summary["immediate_gate_counts"]
    assert defect_summary["alpha_minus_beta_min"] != ""
