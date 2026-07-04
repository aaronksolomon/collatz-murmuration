from tools.probe_abc_layer2_p1_endpoint_spectrum import CaseSpec
from tools.probe_abc_layer2_p3_defect_mechanism_audit import (
    build_availability_rows,
    build_detail_rows_from_inputs,
    build_reference_baseline_map,
)


def test_build_reference_baseline_map_chooses_largest_determinant_one_case() -> None:
    cases = (
        CaseSpec(149, 94, 84, 53),
        CaseSpec(485, 306, 84, 53),
        CaseSpec(1997, 1259, 84, 53),
    )
    baseline_map = build_reference_baseline_map(cases)
    assert baseline_map[(84, 53)] == CaseSpec(485, 306, 84, 53)


def test_build_detail_rows_from_inputs_smoke() -> None:
    baseline_map = {(84, 53): CaseSpec(485, 306, 84, 53)}
    slack_rows = [
        {
            "n": 485,
            "u": 306,
            "parent_P": 84,
            "parent_J": 53,
            "Delta": 0,
            "delta": 1,
            "h": 2,
            "PhiZ": "7/2",
            "PhiZ_num": 7,
            "PhiZ_den": 2,
            "G=tau-W": -3,
        },
        {
            "n": 1997,
            "u": 1259,
            "parent_P": 84,
            "parent_J": 53,
            "Delta": 1,
            "delta": 85,
            "h": 2,
            "PhiZ": "5/2",
            "PhiZ_num": 5,
            "PhiZ_den": 2,
            "G=tau-W": -1,
        },
    ]
    summary_map = {
        (485, 306, 2): {
            "winning_lower_type": "center",
            "winning_upper_type": "cap",
            "support_adjacent_flag": 1,
            "wall_class": "active-main",
        },
        (1997, 1259, 2): {
            "winning_lower_type": "center",
            "winning_upper_type": "order",
            "support_adjacent_flag": 0,
            "wall_class": "outside",
        },
    }

    rows = build_detail_rows_from_inputs(
        slack_rows=slack_rows,
        summary_map=summary_map,
        baseline_map=baseline_map,
    )

    assert len(rows) == 1
    row = rows[0]
    assert row["baseline_row"] == "485:306"
    assert row["endpoint_changed"] == 1
    assert row["PhiZ_drop"] == "1"
    assert row["selector_gap_baseline"] == -3
    assert row["selector_gap_defect"] == -1
    assert row["support_relation_baseline"] == "adjacent:active-main"
    assert row["support_relation_defect"] == "nonadjacent"


def test_build_availability_rows_reports_overlap() -> None:
    cases = (
        CaseSpec(485, 306, 84, 53),
        CaseSpec(1997, 1259, 84, 53),
    )
    baseline_map = {(84, 53): CaseSpec(485, 306, 84, 53)}
    slack_rows = [
        {"n": 485, "u": 306, "h": 0},
        {"n": 485, "u": 306, "h": 2},
        {"n": 1997, "u": 1259, "h": 2},
    ]
    rows = build_availability_rows(
        cases=cases,
        slack_rows=slack_rows,
        baseline_map=baseline_map,
    )
    defect_row = next(row for row in rows if row["row"] == "1997:1259")
    assert defect_row["emitted_h_count"] == 1
    assert defect_row["baseline_h_count"] == 2
    assert defect_row["overlap_h_count"] == 1
    assert defect_row["overlap_h_values"] == "[2]"
