from tools.probe_abc_layer2_p1_endpoint_spectrum import (
    CaseSpec,
    build_case_rows,
    parse_cases_spec,
    parse_h_values,
)
from tools.probe_abc_layer15_p5_normalized_interface import branch_label


def test_parse_cases_spec() -> None:
    cases = parse_cases_spec("149:94:84:53,485:306:84:53")
    assert len(cases) == 2
    assert cases[0].n == 149
    assert cases[1].parent_j == 53


def test_parse_h_values() -> None:
    assert parse_h_values("0,1,2,4") == (0, 1, 2, 4)


def test_build_case_rows_known_winner() -> None:
    detail_rows, summary_rows = build_case_rows(
        case=CaseSpec(n=149, u=94, parent_p=84, parent_j=53),
        h_values=(0,),
        gap_threshold=2,
    )

    assert len(summary_rows) == 1
    summary = summary_rows[0]
    assert summary["winning_lower_type"] == "center"
    assert summary["winning_upper_type"] == "cap"
    assert summary["support_adjacent_flag"] == 1
    assert summary["wall_class"] == "active-main"
    assert summary["local_word"] == "2-2-1-2-1-2-1"

    winning_rows = [row for row in detail_rows if row["is_lower_winner_t"] == 1]
    assert winning_rows
    assert {row["comparison_t"] for row in winning_rows} == {2}
    assert all("is_near_lower_t" in row for row in detail_rows)
    assert all("near_t_source_class" in row for row in detail_rows)


def test_build_case_rows_positive_defect_branch_label() -> None:
    assert branch_label(defect=85, margin=87, parent_j=53, u=1259) == "wide-window"
