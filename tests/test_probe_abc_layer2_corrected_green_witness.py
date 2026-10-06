from fractions import Fraction

from tools.probe_abc_layer2_corrected_green_witness import build_rows, parse_fraction_text


def test_corrected_green_witness_identity_and_match() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(rows) == 2
    for row in rows:
        assert parse_fraction_text(str(row["transport_identity_residual"])) == Fraction(0, 1)
        assert int(row["criterion_match_flag"]) == 1
        assert int(row["transport_criterion_match_flag"]) == 1
        assert parse_fraction_text(str(row["sigma_delta"])) >= 0


def test_drop_term_activates_off_h_zero() -> None:
    rows = build_rows(
        cases_spec="1997:1259:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    row_h0, row_h1 = rows
    assert int(row_h0["h"]) == 0
    assert int(row_h1["h"]) == 1
    assert parse_fraction_text(str(row_h1["new_min_drop_term"])) > 0
    assert parse_fraction_text(str(row_h0["identity_residual"])) != 0
    assert parse_fraction_text(str(row_h1["transport_drift_term"])) != 0
