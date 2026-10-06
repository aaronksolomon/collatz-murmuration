import io
from math import log2

from tools.probe_scale_cap_ab_h2_residual_tail_audit import (
    audit_rows,
    cyclic_arc_contains,
    print_report,
    residual_tail_bound,
    run_residual_tail_audit,
    tail_lambda_bits,
)


def test_tail_lambda_bits_matches_transfer_defect() -> None:
    assert tail_lambda_bits(15, 9) == 15 - 9 * log2(3.0)


def test_cyclic_arc_contains_uses_half_open_cyclic_arcs() -> None:
    assert cyclic_arc_contains(length=10, start=8, end=2, index=9)
    assert cyclic_arc_contains(length=10, start=8, end=2, index=0)
    assert not cyclic_arc_contains(length=10, start=8, end=2, index=2)
    assert not cyclic_arc_contains(length=10, start=8, end=2, index=7)


def test_residual_tail_audit_finds_27_17_candidate_edge_tail_margin() -> None:
    row = run_residual_tail_audit((27, 17))
    witness = row.best_witness

    assert witness is not None
    assert witness.signature == ("residual-defect", "3", "first-of-B", "B->A", "o2/z1")
    assert witness.zero_slack
    assert witness.tail_length == 15
    assert witness.tail_ones == 9
    assert not witness.inserted_in_tail
    assert witness.tail_boost_over_ab == 1
    assert witness.bound_ratio > 10
    assert witness.tail_lambda_excess < log2(24.0)


def test_residual_tail_audit_keeps_bound_above_one_on_small_rows() -> None:
    rows = audit_rows(((23, 14), (27, 17)))

    assert all(row.min_bound_ratio is not None for row in rows)
    assert all(row.min_bound_ratio > 1 for row in rows if row.min_bound_ratio is not None)
    assert all(
        row.max_tail_lambda_excess < log2(24.0)
        for row in rows
        if row.max_tail_lambda_excess is not None
    )


def test_residual_tail_report_mentions_equivalent_tail_lambda_form() -> None:
    output = io.StringIO()

    print_report(audit_rows(((12, 7),)), output, top=3)

    text = output.getvalue()
    assert "K_{\\text{tail}}" in text
    assert "tail_lambda - Lambda" in text
    assert "log2(24)" in text


def test_residual_tail_bound_is_adjacent_product_bound() -> None:
    lambda_bits = 0.05563748774034849

    assert residual_tail_bound(lambda_bits) == 2.0 ** (-lambda_bits) / 24.0
