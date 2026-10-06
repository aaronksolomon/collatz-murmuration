"""Tests for probe_scale_cap_ab_deficit_claim."""

import io

from tools.probe_scale_cap_ab_deficit_claim import (
    print_report,
    run_deficit_claims,
)


def test_deficit_claim_passes_strict_high_floor_small_row() -> None:
    result = run_deficit_claims(
        (8, 5),
        floor_thresholds=(0.9, 0.95),
        top_floor_fractions=(),
        check_labels=("floor>=0.9", "floor>=0.95"),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        min_ab_lead_bits=0.0,
        cost_bin=0.05,
        max_non_ab_candidate_cost_band=0.2,
        max_slack_hamming=4,
        max_slack_cost_band=0.25,
    )

    assert result.checks
    assert all(check.candidate_claim_ok for check in result.checks)
    assert all(check.non_ab_signature_ok for check in result.checks)
    assert all(check.slack_claim_ok for check in result.checks)


def test_deficit_claim_can_falsify_looser_slack_claim() -> None:
    result = run_deficit_claims(
        (8, 5),
        floor_thresholds=(0.8,),
        top_floor_fractions=(),
        check_labels=("floor>=0.8",),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        min_ab_lead_bits=0.0,
        cost_bin=0.05,
        max_non_ab_candidate_cost_band=0.2,
        max_slack_hamming=4,
        max_slack_cost_band=0.25,
    )

    check = result.checks[0]
    assert check.candidate_claim_ok
    assert not check.slack_claim_ok


def test_print_report_shows_pass_fail_columns() -> None:
    result = run_deficit_claims(
        (8, 5),
        floor_thresholds=(0.9,),
        top_floor_fractions=(),
        check_labels=("floor>=0.9",),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        min_ab_lead_bits=0.0,
        cost_bin=0.05,
        max_non_ab_candidate_cost_band=0.2,
        max_slack_hamming=4,
        max_slack_cost_band=0.25,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB-Local Candidate Deficit Claim" in text
    assert "cand claim" in text
    assert "PASS" in text
