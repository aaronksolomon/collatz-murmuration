"""Tests for probe_scale_cap_ab_h2_deficit_scaling."""

import io

from tools.probe_scale_cap_ab_h2_deficit_scaling import (
    print_report,
    run_h2_scaling,
)


def test_h2_scaling_reports_high_floor_cohorts() -> None:
    result = run_h2_scaling(
        (8, 5),
        floor_thresholds=(0.8, 0.9),
        gap_bits=(8.0,),
        max_weighted_cost=0.5,
        progress_every=0,
    )

    labels = {cohort.label for cohort in result.cohorts}
    assert {"floor>=0.8", "floor>=0.9"} <= labels
    assert result.local_words > 0
    assert all(cohort.best_ab_candidate is not None for cohort in result.cohorts)
    assert all(
        cohort.best_ab_candidate.distance.hamming == 0
        for cohort in result.cohorts
        if cohort.best_ab_candidate is not None
    )
    assert all(
        cohort.best_h2_candidate.distance.hamming == 2
        for cohort in result.cohorts
        if cohort.best_h2_candidate is not None
    )


def test_print_report_contains_scaling_columns() -> None:
    result = run_h2_scaling(
        (8, 5),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.5,
        progress_every=0,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB Hamming-2 Candidate Deficit Scaling" in text
    assert "lead*n" in text
    assert "H2 sig" in text
