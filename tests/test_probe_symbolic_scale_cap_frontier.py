from math import log2

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_symbolic_scale_cap_frontier import (
    ScaleCapRecord,
    build_summary,
    correction_distribution_metrics,
    score_word,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context


def record(floor: float, loss: float) -> ScaleCapRecord:
    return ScaleCapRecord(
        word_int=1,
        floor_ratio=floor,
        weighted_loss_bits=loss,
        candidate_min_bits=3.0,
        row_slack_bits=4.0,
        profile_cap_bits=6.0,
        profile_slack_bits=3.0,
        candidate_top1_share=0.2,
        candidate_top5_share=0.6,
        candidate_top13_share=0.9,
        low_count_1_1=1,
        low_count_1_5=2,
        low_count_2=3,
        profile_bound_by_gap=(1.0, 0.1),
        local_minima=4,
        max_one_run=2,
        max_zero_run=3,
    )


def test_correction_distribution_metrics_returns_sorted_shares() -> None:
    word = (1, 1, 0, 1, 0, 1, 1, 0)

    min_bits, top1, top5, top13, low_1_1, low_1_5, low_2 = correction_distribution_metrics(
        word
    )

    assert min_bits > 0
    assert 0 < top1 <= top5 <= top13 <= 1
    assert 1 <= low_1_1 <= low_1_5 <= low_2


def test_correction_distribution_metrics_handles_large_rows() -> None:
    word = uniform_ab_parity_vector(1024, 640)

    min_bits, top1, top5, top13, low_1_1, low_1_5, low_2 = correction_distribution_metrics(
        word
    )

    assert min_bits > 0
    assert 0 < top1 <= top5 <= top13 <= 1
    assert 1 <= low_1_1 <= low_1_5 <= low_2


def test_build_summary_adds_floor_loss_intersections() -> None:
    summary = build_summary(
        row=(10, 6),
        samples=3,
        row_cap_bits=5.0,
        records=(record(0.05, 3.0), record(0.2, 2.4), record(0.3, 1.9)),
        floor_thresholds=(0.1,),
        max_losses=(2.5,),
        gap_bits=(0.0, 4.0),
    )

    counts = {cohort.label: cohort.count for cohort in summary.cohorts}
    assert counts["all"] == 3
    assert counts["floor>=0.1"] == 2
    assert counts["loss<=2.5"] == 2
    assert counts["floor>=0.1 & loss<=2.5"] == 2


def test_score_word_profile_bound_decreases_with_imposed_gap() -> None:
    row = (12, 7)
    word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(word)
    scored = score_word(
        word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=log2(row_min_odd_cap(*row)),
        gap_bits=(0.0, 4.0),
        profile_cap_cache={},
    )

    assert scored.floor_ratio == 1.0
    assert scored.profile_bound_by_gap[0] > scored.profile_bound_by_gap[1]
