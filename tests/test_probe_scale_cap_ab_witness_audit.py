"""Tests for probe_scale_cap_ab_witness_audit."""

import io

import pytest

from collatz.cycles import cyclic_rotations, uniform_ab_parity_vector
from tools.probe_scale_cap_ab_witness_audit import (
    ab_distance,
    print_report,
    run_stats,
    run_witness_audit,
    weighted_mismatch_cost,
)


def test_ab_distance_is_zero_for_ab_rotation() -> None:
    ab_word = uniform_ab_parity_vector(8, 5)
    rotated = cyclic_rotations(ab_word)[3]

    distance = ab_distance(rotated, ab_word)

    assert distance.hamming == 0
    assert distance.weighted_cost == pytest.approx(0.0)
    assert distance.hamming_at_weighted == 0


def test_weighted_mismatch_cost_charges_zero_to_one_moves() -> None:
    target = (1, 0, 1, 0)
    word = (0, 1, 1, 0)

    assert weighted_mismatch_cost(word, target) > 0.0


def test_run_stats_reports_cyclic_run_deltas() -> None:
    assert run_stats((1, 1, 0, 1, 0)) == (2, 2, 1)


def test_run_witness_audit_small_row() -> None:
    audit = run_witness_audit(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(0.25,),
        gap_bits=(0.0, 4.0, 8.0),
        top_witnesses=3,
        progress_every=0,
    )

    assert audit.row == (8, 5)
    assert audit.word_count == 56
    labels = {cohort.label for cohort in audit.cohorts}
    assert {"all", "floor>=0.8", "loss<=0.5", "top floor 0.25"} <= labels
    assert any(cohort.witnesses for cohort in audit.cohorts)
    assert all(
        witness.distance.weighted_cost >= 0.0
        for cohort in audit.cohorts
        for witness in cohort.witnesses
    )


def test_print_report_contains_witness_table() -> None:
    audit = run_witness_audit(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(0.25,),
        gap_bits=(8.0,),
        top_witnesses=2,
        progress_every=0,
    )
    output = io.StringIO()

    print_report((audit,), output)

    text = output.getvalue()
    assert "# Scale/Cap AB Witness Audit" in text
    assert "H_AB" in text
    assert "wAB" in text
