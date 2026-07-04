from tools.probe_abc_layer2_min_phase_parent_anchor_panel import (
    build_rows,
    summary_markdown,
)


def test_build_rows_smoke_fields_present() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53,1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(rows) == 4

    baseline = next(row for row in rows if int(row["n"]) == 149 and int(row["h"]) == 0)
    defect = next(row for row in rows if int(row["n"]) == 1997 and int(row["h"]) == 0)

    assert int(baseline["p"]) == 86
    assert baseline["min_phases"]
    assert baseline["m_A"]
    assert baseline["x_2"]
    assert baseline["x_p"]
    assert baseline["local_word_at_p_minus_1"]
    assert int(baseline["M"]) == 8 * 94 - 5 * 149
    assert int(defect["delta"]) > 1


def test_summary_markdown_answers_section() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53,1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
    )
    summary = summary_markdown(rows)

    assert "## Answers" in summary
    assert "Determinant-One Rows" in summary
    assert "Positive-Defect Rows" in summary
