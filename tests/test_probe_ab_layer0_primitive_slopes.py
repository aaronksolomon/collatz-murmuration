"""Tests for primitive-slope Layer 0 summaries."""

from fractions import Fraction

from tools.probe_ab_layer0_primitive_slopes import (
    collapse_primitive_slope_classes,
    is_primitive_ab_row,
    primitive_ab_rows,
    primitive_slope_key,
    render_summary,
)
from tools.probe_ab_layer0_shape import compute_layer0_row


def test_primitive_slope_key_extracts_reduced_row() -> None:
    assert primitive_slope_key(compute_layer0_row(40, 25)) == (8, 5, 5)


def test_collapse_primitive_slope_classes_merges_multiples() -> None:
    rows = [
        compute_layer0_row(8, 5),
        compute_layer0_row(16, 10),
        compute_layer0_row(24, 15),
        compute_layer0_row(10, 6),
    ]

    classes = collapse_primitive_slope_classes(rows)

    top = next(item for item in classes if (item.primitive_n, item.primitive_u) == (8, 5))
    assert top.sample_count == 3
    assert top.max_multiple == 3
    assert top.m_a == Fraction(319, 13)


def test_primitive_ab_rows_filter_out_repeated_multiples() -> None:
    rows = [
        compute_layer0_row(8, 5),
        compute_layer0_row(16, 10),
        compute_layer0_row(12, 7),
    ]

    assert is_primitive_ab_row(rows[0]) is True
    assert is_primitive_ab_row(rows[1]) is False
    assert [(row.n, row.u) for row in primitive_ab_rows(rows)] == [(8, 5), (12, 7)]


def test_render_summary_mentions_top_classes() -> None:
    classes = collapse_primitive_slope_classes(
        [compute_layer0_row(8, 5), compute_layer0_row(16, 10), compute_layer0_row(10, 6)]
    )

    summary = render_summary(classes, min_n=1, max_n=20)

    assert "Top primitive classes by `Q`" in summary
    assert "(8, 5)" in summary
