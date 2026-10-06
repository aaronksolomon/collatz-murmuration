from tools.probe_abc_layer2_observed_success_intervals import analyze_observed_case, success_arcs


def test_success_arcs_handles_wrapping_arc() -> None:
    assert success_arcs([0, 1, 4, 5], 6) == [(4, 1, 4)]


def test_analyze_observed_case_records_reflected_success_interval() -> None:
    rows = analyze_observed_case(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert rows[0]["i_h_in_success"] == 1
    assert rows[0]["success_equals_record_roots"] == 1
    assert rows[0]["success_arc_count"]
    assert rows[0]["i_h_margin_dense_rank"] >= 1
    assert rows[0]["i_h_margin_ordinal_rank"] >= rows[0]["i_h_margin_dense_rank"]
    assert rows[0]["nearest_fail_before"] != -1
    assert rows[0]["nearest_fail_after"] != -1
