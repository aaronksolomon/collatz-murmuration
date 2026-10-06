from tools.probe_abc_layer2_two_arc_relationships import build_rows, summary_markdown


def test_build_rows_smoke() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
    )
    assert len(rows) == 1
    row = rows[0]
    assert int(row["Pi_star_match_flag"]) in {0, 1}
    assert int(row["flip_count_total"]) > 0
    assert int(row["arc_2_to_r0_flip_count"]) > int(row["arc_r0_to_2_flip_count"])


def test_summary_mentions_dipoles() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
    )
    summary = summary_markdown(rows)
    assert "dipole coverage" in summary
    assert "Two-Arc Relationship Summary" in summary
