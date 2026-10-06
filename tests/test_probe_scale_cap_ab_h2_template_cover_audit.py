"""Tests for AB H2 template cover audit."""

from fractions import Fraction

from tools.probe_scale_cap_ab_h2_template_cover_audit import run_template_cover_audit


def test_template_cover_has_no_near_edge_uncovered_records() -> None:
    rows = (
        (12, 7),
        (16, 10),
        (20, 12),
        (23, 14),
        (27, 17),
        (32, 20),
        (40, 25),
    )

    for row in rows:
        audit = run_template_cover_audit(row)

        assert audit.near_edge_uncovered == ()


def test_template_cover_separates_finite_small_b_branches() -> None:
    row_12 = run_template_cover_audit((12, 7))
    row_23 = run_template_cover_audit((23, 14))
    row_27 = run_template_cover_audit((27, 17))

    assert row_12.template_counts["finite-small-b-positive"] == 48
    assert row_23.template_counts["finite-small-b-positive"] == 23
    assert row_27.template_counts["finite-small-b-positive"] == 27


def test_template_cover_identifies_large_row_edge_competitors() -> None:
    audit = run_template_cover_audit((32, 20))

    assert audit.near_edge_uncovered == ()
    assert audit.min_nonedge is not None
    assert audit.min_nonedge.template == "zero-primitive-1100"
    assert audit.min_nonedge.margin_edge_ratio == Fraction(4, 3)
