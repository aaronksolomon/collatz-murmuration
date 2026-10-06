"""Tests for probe_scale_cap_ab_h2_ab_overload_audit."""

import io

from tools.probe_scale_cap_ab_h2_ab_overload_audit import (
    family_row_from_b_count,
    lambda_bound_lead_times_n,
    print_report,
    run_ab_overload_audit,
)


def test_ab_overload_audit_row_27_has_short_overload() -> None:
    result = run_ab_overload_audit(
        (27, 17),
        floor_thresholds=(0.95,),
        max_weighted_loss=0.35,
        gap_bits=(8.0,),
        short_ell=4,
    )

    cohort = next(cohort for cohort in result.cohorts if cohort.label == "floor>=0.95")

    assert cohort.best_candidate is not None
    assert cohort.best_candidate.first_strict_ell == 2
    assert cohort.best_candidate.lead_bits * result.row[0] > 1.0
    assert cohort.short_overload_count == cohort.count


def test_ab_overload_audit_detects_long_corridor_counterfamily() -> None:
    result = run_ab_overload_audit(
        family_row_from_b_count(30),
        floor_thresholds=(0.95,),
        max_weighted_loss=0.35,
        gap_bits=(8.0,),
        short_ell=4,
    )

    cohort = next(cohort for cohort in result.cohorts if cohort.label == "floor>=0.95")

    assert cohort.best_candidate is not None
    assert cohort.best_candidate.first_strict_ell == 29
    assert cohort.best_candidate.gaps[-3:] == (2, 0, 2)
    assert cohort.best_candidate.lead_bits * result.row[0] < 0.1
    assert cohort.best_candidate.lead_bits * result.row[0] > (
        lambda_bound_lead_times_n(result.lambda_bits)
    )
    assert cohort.short_overload_count < cohort.count


def test_ab_overload_audit_prints_report() -> None:
    result = run_ab_overload_audit(
        (27, 17),
        floor_thresholds=(0.95,),
        max_weighted_loss=0.35,
        gap_bits=(8.0,),
        short_ell=4,
    )
    output = io.StringIO()

    print_report((result,), output, top=2)

    text = output.getvalue()
    assert "# AB Hamming-2 A/B Overload Audit" in text
    assert "short-overload cutoff: ell <= 4" in text
    assert "floor>=0.95" in text
