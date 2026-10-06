"""Tests for probe_row_certificate."""

import io

from tools.probe_row_certificate import (
    RowResult,
    _ab_weight,
    _combo_to_word,
    _valid_rows,
    probe_rows,
)


def test_valid_rows_all_have_positive_d() -> None:
    rows = _valid_rows(min_n=6, max_n=15, max_combinations=10_000)
    assert all(2**n - 3**u > 0 for n, u in rows)
    assert all(n >= 6 and n <= 15 for n, u in rows)


def test_valid_rows_respects_max_combinations() -> None:
    from math import comb

    rows = _valid_rows(min_n=6, max_n=20, max_combinations=1000)
    assert all(comb(n, u) <= 1000 for n, u in rows)


def test_combo_to_word_correct_bits() -> None:
    word = _combo_to_word((1, 3), 5)
    assert word == (0, 1, 0, 1, 0)
    assert sum(word) == 2
    assert len(word) == 5


def test_ab_weight_positive() -> None:
    w = _ab_weight(8, 4)
    assert w > 0.0


def test_probe_rows_runs_and_returns_results() -> None:
    rows = [(6, 3), (7, 4), (8, 5)]
    buf = io.StringIO()
    results, outliers = probe_rows(
        rows,
        top_outliers=50,
        min_floor=0.10,
        progress_interval=1000,
        output=buf,
    )
    assert len(results) == 3
    for r in results:
        assert isinstance(r, RowResult)
        assert r.words_checked > 0
        assert r.cycle_candidates >= 0
        assert r.positive_integer_cycles >= 0


def test_probe_rows_progress_emitted() -> None:
    rows = [(8, 5)]
    buf = io.StringIO()
    probe_rows(
        rows,
        top_outliers=10,
        min_floor=0.10,
        progress_interval=10,
        output=buf,
    )
    output = buf.getvalue()
    assert "PROGRESS" in output


def test_probe_rows_outliers_sorted_by_floor() -> None:
    rows = [(8, 4), (8, 5)]
    buf = io.StringIO()
    _, outliers = probe_rows(
        rows,
        top_outliers=50,
        min_floor=0.05,
        progress_interval=10000,
        output=buf,
    )
    floors = [r.floor_ratio for r in outliers]
    assert floors == sorted(floors, reverse=True)


def test_probe_rows_outlier_records_have_correct_row() -> None:
    rows = [(8, 5)]
    buf = io.StringIO()
    _, outliers = probe_rows(
        rows,
        top_outliers=50,
        min_floor=0.05,
        progress_interval=10000,
        output=buf,
    )
    for rec in outliers:
        assert rec.n == 8
        assert rec.u == 5
        assert rec.d == 2**8 - 3**5


def test_row_result_fields() -> None:
    # Use a row with a valid AB word (u=3 satisfies AB block constraint for n=6)
    rows = [(7, 4)]
    buf = io.StringIO()
    results, _ = probe_rows(
        rows,
        top_outliers=10,
        min_floor=0.10,
        progress_interval=1000,
        output=buf,
    )
    r = results[0]
    assert isinstance(r, RowResult)
    assert r.n == 7
    assert r.u == 4
    assert r.d == 2**7 - 3**4
    assert r.words_checked == 35  # C(7,4) = 35
