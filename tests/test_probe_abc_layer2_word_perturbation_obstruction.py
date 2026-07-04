from fractions import Fraction

from tools.probe_abc_layer2_word_perturbation_obstruction import build_rows, parse_fraction_text


def test_word_perturbation_probe_matches_sigma_and_identity() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(rows) == 2
    for row in rows:
        assert parse_fraction_text(str(row["sigma_residual"])) == Fraction(0, 1)
        assert parse_fraction_text(str(row["identity_residual"])) == Fraction(0, 1)
        assert int(row["criterion_match_flag"]) == 1


def test_word_perturbation_probe_keeps_negative_green_and_nonzero_drift() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert all(str(row["sign_green_profile"]) == "-" for row in rows)
    assert all(str(row["sign_transport_drift"]) != "0" for row in rows)
