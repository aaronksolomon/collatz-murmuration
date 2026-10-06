from fractions import Fraction

from tools.probe_abc_layer2_parent_anchor_offset_audit import build_rows, parse_fraction_text


def test_build_rows_smoke_and_segment_matches_direct() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53,1997:1259:84:53",
        h_values=(0,),
        include_rows=None,
    )

    assert len(rows) == 2
    for row in rows:
        assert int(row["Pi_star_match_flag"]) == 1
        assert int(row["C_segment_is_integer"]) == 1
        assert int(row["C_segment_match_flag"]) == 1
        assert parse_fraction_text(str(row["err_segment"])) == Fraction(0, 1)


def test_raw_formula_only_matches_trivial_h_zero_case() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53",
        h_values=(0, 1),
        include_rows=None,
    )

    assert len(rows) == 2
    row_h0, row_h1 = rows
    assert int(row_h0["h"]) == 0
    assert int(row_h1["h"]) == 1
    assert parse_fraction_text(str(row_h0["err_segment"])) == 0
    assert parse_fraction_text(str(row_h1["err_segment"])) == 0
    assert parse_fraction_text(str(row_h0["err_raw"])) == 0
    assert parse_fraction_text(str(row_h1["err_raw"])) != 0
    assert row_h1["Pi_p"] == 3
