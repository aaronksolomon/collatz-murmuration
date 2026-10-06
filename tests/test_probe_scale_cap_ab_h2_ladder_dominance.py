"""Tests for probe_scale_cap_ab_h2_ladder_dominance."""

import io

from tools.probe_scale_cap_ab_h2_ladder_dominance import (
    print_report,
    run_ladder_dominance,
)


def test_ladder_dominance_finds_split_comparator() -> None:
    result = run_ladder_dominance(
        (16, 10),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
    )

    assert result.best_covered is not None
    assert result.best_uncovered is not None
    assert result.best_covered.record.candidate_min_bits > (
        result.best_uncovered.record.candidate_min_bits
    )
    assert result.split_comparator is not None
    assert result.split_comparator.covered
    assert result.split_comparator.gain_bits > 0
    assert result.split_comparator.target_window == "10110"
    assert result.split_comparator.uncovered_window == "11100"
    assert result.split_comparator.comparator_window == "11010"


def test_ladder_dominance_prints_report() -> None:
    result = run_ladder_dominance(
        (16, 10),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB Hamming-2 Ladder Dominance" in text
    assert "11100 -> 11010" in text
