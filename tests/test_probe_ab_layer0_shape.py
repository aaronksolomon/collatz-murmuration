"""Tests for the Layer 0 AB floor-collapse probe."""

from fractions import Fraction

import pytest

from tools.probe_ab_layer0_shape import (
    compute_layer0_row,
    is_ab_supported_row,
    render_summary,
    scan_layer0_rows,
)


def test_is_ab_supported_row_matches_ab_block_domain() -> None:
    assert is_ab_supported_row(8, 5)
    assert not is_ab_supported_row(10, 4)


def test_compute_layer0_row_marks_unsupported_positive_d_rows() -> None:
    row = compute_layer0_row(10, 4)

    assert row.status == "outside_ab_strip"
    assert row.ab_supported is False
    assert row.m_a is None
    assert row.q_value is None


def test_compute_layer0_row_returns_exact_m_a_on_supported_row() -> None:
    row = compute_layer0_row(8, 5)

    assert row.status == "ab_supported"
    assert row.m_a == Fraction(319, 13)
    assert row.q_value is not None
    assert row.q_value > 0


def test_scan_layer0_rows_covers_positive_d_range() -> None:
    rows = scan_layer0_rows(min_n=8, max_n=8)

    assert [(row.n, row.u) for row in rows] == [(8, 1), (8, 2), (8, 3), (8, 4), (8, 5)]


def test_render_summary_mentions_domain_note() -> None:
    rows = [compute_layer0_row(8, 5), compute_layer0_row(10, 4)]

    summary = render_summary(rows, min_n=8, max_n=10)

    assert "outside_ab_strip" in summary
    assert "Top `Q` rows" in summary


def test_compute_layer0_row_rejects_non_positive_d_u() -> None:
    with pytest.raises(ValueError, match="positive-D regime"):
        compute_layer0_row(8, 6)
