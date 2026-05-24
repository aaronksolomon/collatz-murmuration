from pathlib import Path

import pytest

from tools.decompose_integer_row_supply import (
    log2_fraction,
    parse_report_supply,
    range_summary,
    window_metric,
)
from tools.rescore_integer_near_cycle_frontiers import SavedNearReturn, rescore_record


def test_parse_report_supply_reads_counts(tmp_path: Path) -> None:
    report = tmp_path / "report.md"
    report.write_text("seeds 100 min_separation 32\nmatched seed excursions 7\n")

    supply = parse_report_supply(report)

    assert supply.seeds == 100
    assert supply.matched == 7
    assert supply.supply_rate == 0.07


def test_log2_fraction_handles_zero_and_ratios() -> None:
    assert log2_fraction(__import__("fractions").Fraction(0)) == float("-inf")
    assert log2_fraction(__import__("fractions").Fraction(8, 1)) == 3
    assert log2_fraction(__import__("fractions").Fraction(1, 8)) == -3


def test_window_metric_tracks_start_and_fixed_point_bits() -> None:
    saved = SavedNearReturn(
        source=Path("unit.md"),
        seed=19,
        left_index=0,
        right_index=5,
        left_value=19,
        right_value=17,
        stop_below=1,
    )
    window = rescore_record(saved)
    assert window is not None

    metric = window_metric(window)

    assert metric.start_bits == 5
    assert metric.fixed_point_bits > 0
    assert metric.cylinder_gap_bits > 0


def test_range_summary_rejects_empty_values() -> None:
    with pytest.raises(ValueError):
        range_summary(())
