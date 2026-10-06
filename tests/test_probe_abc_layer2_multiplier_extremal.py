from fractions import Fraction

from tools.probe_abc_layer2_multiplier_extremal import build_case_rows, multiplier_extremal_stats


def test_multiplier_extremal_stats_records_min_ratio_and_zero_gap() -> None:
    records = (
        {"Gamma": Fraction(2), "H": Fraction(0)},
        {"Gamma": Fraction(1, 4), "H": Fraction(1)},
    )
    phi_values = (Fraction(2), Fraction(4))

    stats = multiplier_extremal_stats(records=records, phi_values=phi_values, i_h=0)

    assert stats["P"] == Fraction(1, 2)
    assert stats["a_gt_p_hits"] == 1
    assert stats["b_lt_one_hits"] == 1
    assert stats["min_A_over_P"] == Fraction(4)
    assert stats["min_A_over_P_t"] == 1
    assert stats["zero_G_count"] == 0


def test_build_case_rows_records_multiplier_extremal_smoke() -> None:
    rows, aggregate = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert rows[0]["local_bits_at_q_h"] == "10110"
    assert rows[0]["A_t_gt_P_all"] == 1
    assert rows[0]["B_t_lt_1_all"] == 1
    assert rows[0]["zero_repeated_potential_all"] == 1
    assert aggregate["A_t_gt_P_all_hits"] == 1
