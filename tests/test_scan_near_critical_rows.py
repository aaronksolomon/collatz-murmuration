from math import isclose

from tools.scan_near_critical_rows import (
    asymptotic_return_bits,
    best_rows,
    positive_row_gap,
    row_gap_bits,
)


def test_positive_row_gap_rejects_negative_denominator_rows() -> None:
    assert positive_row_gap(1, 1) is None


def test_row_gap_bits_matches_known_near_critical_row() -> None:
    assert isclose(row_gap_bits(317, 200), 7.591436109874013)
    assert isclose(asymptotic_return_bits(317, 200), 7.583936254098428)


def test_best_rows_keeps_record_improvers() -> None:
    rows = best_rows(306, min_bits=7.0)

    assert (rows[-1].length, rows[-1].odd_steps) == (485, 306)
    assert rows[-1].asymptotic_return_bits > 9.9
