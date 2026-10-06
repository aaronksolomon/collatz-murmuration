from fractions import Fraction

from tools.probe_prefix_ab_extremality_falsifier import compare_row, parse_row


def test_parse_row_accepts_valid_row() -> None:
    assert parse_row("8,5") == (8, 5)


def test_compare_row_finds_ab_extremal_small_case() -> None:
    record = compare_row(8, 5, max_combinations=100)

    assert record.status == "ok"
    assert record.best_is_ab_rotation
    assert record.best_ceiling == "319/13"
    assert Fraction(record.best_over_ab) == 1


def test_compare_row_skips_large_combination_count() -> None:
    record = compare_row(21, 13, max_combinations=10)

    assert record.status == "skipped_combinations"
