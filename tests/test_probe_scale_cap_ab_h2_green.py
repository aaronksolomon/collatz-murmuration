"""Tests for probe_scale_cap_ab_h2_green."""

from tools.probe_scale_cap_ab_h2_green import (
    run_green_diagnostics,
)


def test_green_diagnostic_matches_direct_delta() -> None:
    diagnostics = run_green_diagnostics(
        (8, 5),
        floor_thresholds=(0.8,),
        gap_bits=(8.0,),
        max_weighted_cost=0.5,
        progress_every=0,
    )

    assert diagnostics
    diagnostic = diagnostics[0]
    assert diagnostic.recurrence_valid
    assert abs(diagnostic.net_delta - diagnostic.direct_net_delta) < 1e-12


def test_green_diagnostic_reports_scaled_quantities() -> None:
    diagnostics = run_green_diagnostics(
        (16, 10),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        progress_every=0,
    )

    assert diagnostics
    diagnostic = diagnostics[0]
    assert diagnostic.lead_times_n > 0
    assert diagnostic.relative_deficit_times_n > 0
    assert diagnostic.remove_arc.length >= 0
    assert diagnostic.insert_arc.length >= 0
