from fractions import Fraction

from tools.probe_abc_layer2_transport_spike_classifier import classify_rows, parse_fraction_text


def test_classifier_flags_transport_spike_and_offsets() -> None:
    source_rows = [
        {
            "n": "10",
            "u": "6",
            "baseline_u": "7",
            "parent_P": "4",
            "parent_Q": "3",
            "Delta": "1",
            "h": "0",
            "p": "6",
            "r0": "8",
            "rDelta": "3",
            "sigma_argmax_phase": "3",
            "green_profile": "-100",
            "mu_sigma": "12",
            "transport_drift": "30",
            "C_total": "-58",
            "Psi_0": "-50",
            "Psi_delta": "8",
            "Pi_baseline_formula": "9",
            "Pi_defect_formula": "9",
            "C_baseline_formula": "10",
            "C_defect_formula": "15",
            "segment_word_changed": "1",
            "segment_flip_count": "1",
            "segment_flip_positions": "2",
            "segment_flip_signature": "2:0>1",
            "criterion_pass": "0",
            "direct_negative": "0",
            "criterion_match_flag": "1",
        }
    ]

    rows = classify_rows(source_rows, spike_ratio=Fraction(1, 4))

    assert len(rows) == 1
    row = rows[0]
    assert int(row["transport_spike_flag"]) == 1
    assert row["transport_spike_reason"] == "green_ratio;driver"
    assert int(row["Pi_changed"]) == 0
    assert int(row["C_changed"]) == 1
    assert int(row["sigma_argmax_equals_rDelta"]) == 1
    assert int(row["sigma_argmax_minus_r0"]) == 5
    assert parse_fraction_text(str(row["drift_ratio_abs_T_over_abs_G"])) == Fraction(3, 10)


def test_classifier_no_spike_when_drift_is_small() -> None:
    source_rows = [
        {
            "n": "10",
            "u": "6",
            "baseline_u": "7",
            "parent_P": "4",
            "parent_Q": "3",
            "Delta": "1",
            "h": "0",
            "p": "6",
            "r0": "8",
            "rDelta": "3",
            "sigma_argmax_phase": "3",
            "green_profile": "-100",
            "mu_sigma": "40",
            "transport_drift": "2",
            "C_total": "-58",
            "Psi_0": "-50",
            "Psi_delta": "8",
            "Pi_baseline_formula": "9",
            "Pi_defect_formula": "9",
            "C_baseline_formula": "10",
            "C_defect_formula": "10",
            "segment_word_changed": "0",
            "segment_flip_count": "0",
            "segment_flip_positions": "",
            "segment_flip_signature": "",
            "criterion_pass": "0",
            "direct_negative": "0",
            "criterion_match_flag": "1",
        }
    ]

    rows = classify_rows(source_rows, spike_ratio=Fraction(1, 4))

    assert int(rows[0]["transport_spike_flag"]) == 0
    assert int(rows[0]["segment_word_changed"]) == 0
