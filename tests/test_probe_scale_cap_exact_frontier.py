"""Tests for probe_scale_cap_exact_frontier."""

import io
from math import comb

from tools.probe_scale_cap_exact_frontier import (
    CohortSpec,
    cohort_frontier,
    pareto_frontier,
    print_report,
    run_exact_frontier,
    top_floor_cohort_specs,
)
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord


def record(
    *,
    candidate_min: float,
    profile_slack: float,
    floor: float = 0.2,
    loss: float = 2.0,
) -> ScaleCapRecord:
    """Return a minimal scale/cap record for frontier tests."""
    return ScaleCapRecord(
        word_int=int(1000 * candidate_min + 100 * profile_slack),
        floor_ratio=floor,
        weighted_loss_bits=loss,
        candidate_min_bits=candidate_min,
        row_slack_bits=4.0 - candidate_min,
        profile_cap_bits=candidate_min + profile_slack,
        profile_slack_bits=profile_slack,
        candidate_top1_share=0.1,
        candidate_top5_share=0.4,
        candidate_top13_share=0.8,
        low_count_1_1=1,
        low_count_1_5=2,
        low_count_2=3,
        profile_bound_by_gap=(0.8, 0.1),
        local_minima=4,
        max_one_run=2,
        max_zero_run=3,
    )


def test_pareto_frontier_removes_dominated_records() -> None:
    records = (
        record(candidate_min=1.0, profile_slack=1.0),
        record(candidate_min=2.0, profile_slack=0.5),
        record(candidate_min=1.5, profile_slack=0.4),  # dominated by candidate_min=2
        record(candidate_min=0.5, profile_slack=2.0),
    )

    frontier = pareto_frontier(records)

    assert [(r.candidate_min_bits, r.profile_slack_bits) for r in frontier] == [
        (2.0, 0.5),
        (1.0, 1.0),
        (0.5, 2.0),
    ]


def test_cohort_frontier_empty_keeps_gap_columns() -> None:
    frontier = cohort_frontier(
        CohortSpec("none", lambda _record: False),
        (record(candidate_min=1.0, profile_slack=1.0),),
        gap_count=2,
        top_pareto=3,
    )

    assert frontier.count == 0
    assert frontier.best_candidate_min is None
    assert len(frontier.best_gap_bounds) == 2
    assert frontier.best_gap_bounds == (None, None)


def test_top_floor_cohort_specs_use_row_relative_cutoffs() -> None:
    records = (
        record(candidate_min=1.0, profile_slack=1.0, floor=0.9),
        record(candidate_min=1.0, profile_slack=1.0, floor=0.7),
        record(candidate_min=1.0, profile_slack=1.0, floor=0.7),
        record(candidate_min=1.0, profile_slack=1.0, floor=0.2),
    )

    (spec,) = top_floor_cohort_specs(records, (0.5,))
    frontier = cohort_frontier(spec, records, gap_count=2, top_pareto=3)

    assert spec.label == "top floor 0.5"
    assert frontier.count == 3


def test_run_exact_frontier_small_row() -> None:
    result = run_exact_frontier(
        (8, 5),
        floor_thresholds=(0.2,),
        max_losses=(2.5,),
        gap_bits=(0.0, 4.0),
        top_floor_fractions=(0.25,),
        top_pareto=3,
        progress_every=0,
    )

    assert result.row == (8, 5)
    assert result.word_count == comb(8, 5)
    assert result.row_cap_bits > 0
    assert {cohort.label for cohort in result.cohorts} >= {
        "all",
        "floor>=0.2",
        "loss<=2.5",
        "floor>=0.2 & loss<=2.5",
        "top floor 0.25",
    }
    assert all(len(cohort.best_gap_bounds) == 2 for cohort in result.cohorts)


def test_print_report_contains_exact_frontier_table() -> None:
    result = run_exact_frontier(
        (8, 5),
        floor_thresholds=(0.2,),
        max_losses=(2.5,),
        gap_bits=(0.0,),
        top_pareto=2,
        progress_every=0,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# Exact Scale/Cap Frontier" in text
    assert "Row (8,5)" in text
    assert "Pareto Records" in text
