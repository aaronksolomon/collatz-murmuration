"""Tests for probe_scale_cap_ab_h2_adjacent_k_audit."""

import io

from tools.probe_scale_cap_ab_h2_adjacent_k_audit import (
    adjacent_k_bound,
    print_report,
    run_adjacent_k_audit,
)


def test_adjacent_k_audit_covers_row_27_long_arc_tie() -> None:
    result = run_adjacent_k_audit(
        (27, 17),
        floor_thresholds=(0.95,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        top=4,
    )

    assert result.witnesses
    best = result.witnesses[0]
    assert best.template == "adjacent-zero-slack"
    assert best.k_transfer > adjacent_k_bound(result.lambda_bits)
    assert best.k_ratio > 1.0
    assert best.arc_length > 2


def test_adjacent_k_audit_covers_local_template() -> None:
    result = run_adjacent_k_audit(
        (32, 20),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        top=3,
    )

    assert result.witnesses
    best = result.witnesses[0]
    assert best.template == "adjacent-zero-local"
    assert best.k_transfer == 0.5
    assert best.k_transfer > best.k_bound


def test_adjacent_k_audit_prints_report() -> None:
    result = run_adjacent_k_audit(
        (27, 17),
        floor_thresholds=(0.95,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        top=2,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB Hamming-2 Adjacent K Audit" in text
    assert "K >= 2^-Lambda / 24" in text
    assert "adjacent-zero-slack" in text
