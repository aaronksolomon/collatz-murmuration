from fractions import Fraction

from tools.probe_abc_layer2_p2_slack_difference import (
    build_rows,
    defect_delta_parameter,
)


def test_defect_delta_parameter_matches_parent_ray_formula() -> None:
    assert defect_delta_parameter(defect=1, parent_p=84) == 0
    assert defect_delta_parameter(defect=85, parent_p=84) == 1
    assert defect_delta_parameter(defect=169, parent_p=84) == 2
    assert defect_delta_parameter(defect=86, parent_p=84) is None


def test_build_rows_baseline_smoke() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(rows) == 2

    baseline_h0 = next(row for row in rows if int(row["n"]) == 149 and int(row["h"]) == 0)
    baseline_h1 = next(row for row in rows if int(row["n"]) == 149 and int(row["h"]) == 1)

    assert baseline_h0["Delta"] == 0
    assert baseline_h0["delta"] == 1
    assert baseline_h0["endpoint_winners"] == "lower:center;upper:cap;t:2"
    assert baseline_h0["support_adjacent_flag"] == 1
    assert baseline_h0["PhiZ"]
    assert baseline_h0["residue_state"].startswith("q:")
    assert baseline_h0["cocycle_state"].startswith("p(")

    expected_delta_h = (
        Fraction(int(baseline_h1["PhiZ_num"]), int(baseline_h1["PhiZ_den"]))
        - Fraction(int(baseline_h0["PhiZ_num"]), int(baseline_h0["PhiZ_den"]))
    )
    assert baseline_h1["Delta_h_PhiZ"] == str(expected_delta_h)
