from tools.probe_abc_layer2_green_kernel_gap_response import (
    build_rows,
    summary_markdown,
)


def test_build_rows_smoke_outputs_summary_and_topk() -> None:
    summary_rows, detail_rows = build_rows(
        cases_spec="149:94:84:53,1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
        top_k=2,
    )

    assert len(summary_rows) == 4
    assert len(detail_rows) == 8

    baseline = next(row for row in summary_rows if int(row["n"]) == 149 and int(row["h"]) == 0)
    defect = next(row for row in summary_rows if int(row["n"]) == 1997 and int(row["h"]) == 0)

    assert baseline["y2"]
    assert baseline["argmax_phases"]
    assert baseline["top_gap_phases"]
    assert int(baseline["M"]) == 8 * 94 - 5 * 149
    assert defect["delta_y2_vs_baseline"] != ""


def test_summary_markdown_contains_response_section() -> None:
    summary_rows, _detail_rows = build_rows(
        cases_spec="149:94:84:53,1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
        top_k=2,
    )
    summary = summary_markdown(summary_rows)

    assert "## Positive-Defect Response" in summary
    assert "Green-kernel" in summary
