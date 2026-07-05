from fractions import Fraction

from tools.probe_abc_layer2_forward_interval_gap import build_case_rows, forward_interval_stats


def test_forward_interval_stats_detects_positive_contraction_gap() -> None:
    records = (
        {"Gamma": Fraction(1, 2), "H": Fraction(3), "b_run": 0, "a_run": 1},
        {"Gamma": Fraction(2), "H": Fraction(1), "b_run": 1, "a_run": 0},
    )

    stats = forward_interval_stats(records=records, phi_h=Fraction(4), i_h=0)

    assert stats["negative_interval_count"] == 1
    assert stats["automatic_interval_count"] == 0
    assert stats["min_gap"] == Fraction(1)
    assert stats["min_t"] == 1
    assert stats["complement_length"] == 1
    assert stats["complement_gamma"] == Fraction(2)
    assert stats["complement_source"] == Fraction(1)
    assert stats["total_gamma"] == Fraction(1)
    assert stats["total_source"] == Fraction(7)
    assert stats["min_gap_sign"] == "+"


def test_build_case_rows_records_forward_gap_smoke() -> None:
    rows, aggregate = build_case_rows(
        case=(1997, 1259, 84, 53),
        h_values=(0,),
    )

    assert len(rows) == 1
    assert rows[0]["local_bits_at_q_h"] == "10110"
    assert rows[0]["min_gap_sign"] == "+"
    assert int(rows[0]["complement_length"]) > 0
    assert rows[0]["min_Gamma_Jc"]
    assert rows[0]["P"]
    assert rows[0]["automatic_all_positive"] == 1
    assert aggregate["positive_min_gap_hits"] == 1
    assert aggregate["c_values"]
