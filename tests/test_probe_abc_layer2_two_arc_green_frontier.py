from tools.probe_abc_layer2_two_arc_green_frontier import (
    build_rows,
    summary_markdown,
)


def test_build_rows_smoke() -> None:
    summary_rows, arc_rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(summary_rows) == 2
    assert len(arc_rows) == 4

    row = summary_rows[0]
    assert int(row["baseline_u"]) == 1260
    assert int(row["segment_match_flag"]) in {0, 1}
    assert row["sum_KF_total"]
    assert row["closure_rhs"]
    assert int(row["flip_count_total"]) > 0


def test_summary_markdown_mentions_two_arc_frontier() -> None:
    summary_rows, _arc_rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
    )
    summary = summary_markdown(summary_rows)

    assert "Two-Arc Green Frontier Panel" in summary
    assert "closure inequality" in summary
