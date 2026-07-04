from tools.probe_abc_layer2_active_channel_falsification_search import (
    build_rows,
    scout_h_values,
)


def test_scout_h_values_front_loaded_and_sparse_tail() -> None:
    values = scout_h_values(max_h=32, front_span=4, tail_budget=6)

    assert values[:5] == (0, 1, 2, 3, 4)
    assert values[-1] == 32
    assert len(values) > 5
    assert values == tuple(sorted(set(values)))


def test_build_rows_smoke_baseline_and_defect() -> None:
    detail_rows, summary_rows = build_rows(
        cases_spec="485:306:84:53,1997:1259:84:53",
        include_rows=None,
        max_h=16,
        front_span=4,
        tail_budget=4,
        eta_radius=1,
        theta_radius=1,
        dense_radius=1,
        progress=False,
    )

    assert detail_rows
    assert len(summary_rows) == 2

    baseline = next(row for row in summary_rows if int(row["n"]) == 485)
    defect = next(row for row in summary_rows if int(row["n"]) == 1997)

    assert baseline["probe_outcome"] == "baseline_alive_control"
    assert baseline["counterexample_found"] == 1

    assert defect["probe_outcome"] == "eliminated_alpha_gt_beta"
    assert defect["counterexample_found"] == 0
    assert defect["all_alpha_gt_beta"] == 1
    assert defect["alpha_minus_beta_min"] != ""
