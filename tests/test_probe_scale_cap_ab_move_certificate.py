"""Tests for probe_scale_cap_ab_move_certificate."""

import io

import pytest

from tools.probe_scale_cap_ab_move_certificate import (
    move_run_signature,
    print_report,
    run_move_certificate,
    weighted_cost_band,
)


def test_weighted_cost_band_uses_upper_band() -> None:
    assert weighted_cost_band(0.0, 0.05) == pytest.approx(0.0)
    assert weighted_cost_band(0.001, 0.05) == pytest.approx(0.05)
    assert weighted_cost_band(0.05, 0.05) == pytest.approx(0.05)
    assert weighted_cost_band(0.051, 0.05) == pytest.approx(0.10)


def test_move_certificate_tracks_ab_signature_and_top_classes() -> None:
    result = run_move_certificate(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(0.25,),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        cost_bin=0.05,
        top_signatures=2,
    )

    all_cohort = next(cohort for cohort in result.cohorts if cohort.label == "all")
    assert result.local_words > 0
    assert all_cohort.best_ab_candidate is not None
    assert all_cohort.best_candidate is not None
    assert all_cohort.top_candidate_signatures
    assert all_cohort.top_slack_signatures

    signature = move_run_signature(
        all_cohort.best_ab_candidate,
        ab_local_minima=result.ab_local_minima,
        ab_max_one_run=result.ab_max_one_run,
        ab_max_zero_run=result.ab_max_zero_run,
        cost_bin=result.cost_bin,
    )
    assert signature.hamming == 0
    assert signature.weighted_cost_band == pytest.approx(0.0)
    assert signature.local_minima_delta == 0


def test_print_report_contains_dominance_columns() -> None:
    result = run_move_certificate(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        cost_bin=0.05,
        top_signatures=1,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB-Local Move/Run Certificate Probe" in text
    assert "AB lead" in text
    assert "Top Signature Classes" in text
