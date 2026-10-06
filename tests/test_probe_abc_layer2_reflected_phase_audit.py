from tools.probe_abc_layer2_reflected_phase_audit import build_case_rows, modal_kappa


def test_modal_kappa_picks_most_common_value() -> None:
    rows = [
        {"kappa_from_rDelta": 5},
        {"kappa_from_rDelta": 7},
        {"kappa_from_rDelta": 5},
    ]

    assert modal_kappa(rows) == 5


def test_build_rows_preserves_switch_profile_identity_and_lambda_sign() -> None:
    sample_rows, competitor_rows = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
        competitor_phases=tuple(range(12)),
    )

    assert len(sample_rows) == 1
    assert len(competitor_rows) == 12
    assert all(int(row["s_gap_matches_gap"]) == 1 for row in competitor_rows)
    assert all(int(row["lambda_matches_gap"]) == 1 for row in competitor_rows)

    sample = sample_rows[0]
    assert int(sample["kappa"]) >= 0
    assert sample["argmax_tie_set"]
    assert sample["reflected_witness_margin"]
