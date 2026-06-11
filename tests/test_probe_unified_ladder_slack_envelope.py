"""Tests for probe_unified_ladder_slack_envelope."""

import io

from tools.probe_unified_ladder_slack_envelope import (
    print_report,
    run_shell_envelope,
)


def test_shell_envelope_tracks_hamming_shells() -> None:
    result = run_shell_envelope(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(),
        gap_bits=(8.0,),
        cost_bin=0.05,
        progress_every=0,
    )

    all_cohort = next(cohort for cohort in result.cohorts if cohort.label == "all")
    shells = {shell.hamming: shell for shell in all_cohort.shells}

    assert 0 in shells
    assert 2 in shells
    assert shells[0].best_candidate.item.distance.hamming == 0
    assert shells[2].best_candidate.item.distance.hamming == 2
    assert shells[2].best_candidate.item.record.candidate_min_bits < (
        result.ab_candidate_bits
    )
    assert shells[2].best_candidate.rho_spread_bits >= 0


def test_shell_envelope_prints_report() -> None:
    result = run_shell_envelope(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(),
        gap_bits=(8.0,),
        cost_bin=0.05,
        progress_every=0,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# Unified Ladder/Slack Shell Envelope Probe" in text
    assert "best profile slack" in text
    assert "max rho spread" in text
