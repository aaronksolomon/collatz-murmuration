from fractions import Fraction

from tools.probe_abc_layer2_run_cocycle_dominance import build_case_rows, transition_skeleton


def test_transition_skeleton_records_run_pair_formula() -> None:
    records = transition_skeleton((1, 0, 1, 1, 0))

    assert len(records) == 1
    assert records[0]["phase"] == 2
    assert records[0]["b_run"] == 1
    assert records[0]["a_run"] == 1
    assert records[0]["Gamma"] == Fraction(27, 32)
    assert records[0]["H"] == Fraction(3, 2)


def test_build_case_rows_records_run_cocycle_dominance_smoke() -> None:
    rows, competitors, aggregate = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert competitors
    assert rows[0]["phi_h_is_min"] == 1
    assert rows[0]["phi_h_is_unique_min"] == 1
    assert rows[0]["lambda_sign_matches"] == rows[0]["competitor_count"]
    assert aggregate["phi_h_unique_min_hits"] == 1
