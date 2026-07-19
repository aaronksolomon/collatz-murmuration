import math

from tools.probe_two_knight_resultants import (
    RowSpec,
    cap_terms,
    scan_row,
    two_intervals,
    valid_rows,
)


def test_two_interval_count_and_cap_polynomial() -> None:
    intervals = tuple(two_intervals(4))
    assert len(intervals) == math.comb(5, 4)
    assert cap_terms(((1, 1), (3, 3))) == (
        (0, 1),
        (1, -1),
        (2, 1),
        (3, -1),
        (4, 1),
    )


def test_valid_rows_match_declared_predicate() -> None:
    rows = valid_rows(2, 12)
    assert [(row.n, row.u, row.z) for row in rows] == [
        (9, 5, 4),
        (11, 6, 5),
        (12, 7, 5),
    ]


def test_row_12_reproduces_reported_global_early_maximum() -> None:
    row = RowSpec(n=12, u=7, z=5, denominator=(1 << 12) - 3**7)
    result = scan_row(row)
    assert result.cap_count == math.comb(5, 4)
    assert result.max_common_gcd == 11
    assert result.max_common_intervals == ((1, 1), (3, 3))
    assert result.max_common_terms == (
        (0, 1),
        (1, -1),
        (2, 1),
        (3, -1),
        (4, 1),
    )
    assert result.max_common_with_D == 1
    assert result.max_knight_gcd == 1
    assert result.modulus_switch_count == 0
    assert result.size_failure_count == 0
    assert result.criterion_false_positive_count == 0
