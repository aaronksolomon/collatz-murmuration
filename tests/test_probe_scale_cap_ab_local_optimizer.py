"""Tests for probe_scale_cap_ab_local_optimizer."""

import io

import pytest

from tools.probe_scale_cap_ab_local_optimizer import (
    bounded_position_subsets,
    generate_local_candidates,
    print_report,
    run_local_optimizer,
    top_floor_specs_from_floors,
)
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord


def record(
    *,
    floor: float,
    loss: float = 1.0,
    candidate_min: float = 0.0,
    profile_slack: float = 0.0,
) -> ScaleCapRecord:
    """Return a minimal scale/cap record for local optimizer tests."""
    return ScaleCapRecord(
        word_int=int(1000 * floor),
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


def test_bounded_position_subsets_groups_by_size_and_cost() -> None:
    groups = bounded_position_subsets(
        ((0, 0.1), (1, 0.2), (2, 0.5)),
        max_size=2,
        max_cost=0.31,
    )

    assert [subset.positions for subset in groups[0]] == [()]
    assert {subset.positions for subset in groups[1]} == {(0,), (1,)}
    assert {subset.positions for subset in groups[2]} == {(0, 1)}


def test_generate_local_candidates_zero_budget_is_ab_necklace() -> None:
    candidates = generate_local_candidates((8, 5), max_swaps=0, max_weighted_cost=0.0)

    assert candidates
    assert all(candidate.distance.weighted_cost == pytest.approx(0.0) for candidate in candidates)
    assert all(candidate.distance.hamming == 0 for candidate in candidates)


def test_top_floor_specs_from_floors_use_nearest_rank_cutoffs() -> None:
    specs = top_floor_specs_from_floors((0.9, 0.7, 0.7, 0.2), (0.25, 0.75))

    selected_top = [
        item.floor_ratio
        for item in (record(floor=0.9), record(floor=0.7), record(floor=0.2))
        if specs[0].predicate(item)
    ]
    selected_wider = [
        item.floor_ratio
        for item in (record(floor=0.9), record(floor=0.7), record(floor=0.2))
        if specs[1].predicate(item)
    ]

    assert [spec.label for spec in specs] == ["top floor 0.25", "top floor 0.75"]
    assert selected_top == [0.9]
    assert selected_wider == [0.9, 0.7]


def test_local_optimizer_full_small_row_recovers_exact_frontier() -> None:
    result = run_local_optimizer(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(0.25,),
        gap_bits=(0.0, 8.0),
        max_swaps=3,
        max_weighted_cost=100.0,
        compare_exact=True,
        progress_every=0,
    )

    all_cohort = next(cohort for cohort in result.cohorts if cohort.label == "all")
    assert result.unique_local_words == result.word_count
    assert all_cohort.exact_count == result.word_count
    assert all_cohort.local_count == result.word_count
    assert all_cohort.exact_best_candidate is not None
    assert all_cohort.local_best_candidate is not None
    assert (
        all_cohort.local_best_candidate.record.candidate_min_bits
        == pytest.approx(all_cohort.exact_best_candidate.candidate_min_bits)
    )
    assert all_cohort.exact_best_slack is not None
    assert all_cohort.local_best_slack is not None
    assert all_cohort.local_best_slack.record.profile_slack_bits == pytest.approx(
        all_cohort.exact_best_slack.profile_slack_bits
    )


def test_local_optimizer_no_exact_builds_local_top_floor_cohorts() -> None:
    result = run_local_optimizer(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(0.25,),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        compare_exact=False,
        progress_every=0,
    )

    top_cohort = next(cohort for cohort in result.cohorts if cohort.label == "top floor 0.25")
    assert result.exact_compared is False
    assert result.unique_local_words > 0
    assert top_cohort.exact_count is None
    assert top_cohort.local_count > 0
    assert top_cohort.local_best_candidate is not None


def test_print_report_contains_comparison_table() -> None:
    result = run_local_optimizer(
        (8, 5),
        floor_thresholds=(0.8,),
        max_losses=(0.5,),
        top_floor_fractions=(),
        gap_bits=(8.0,),
        max_swaps=1,
        max_weighted_cost=0.5,
        compare_exact=True,
        progress_every=0,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# Weighted AB-Local Scale/Cap Optimizer" in text
    assert "local cand H/w" in text
