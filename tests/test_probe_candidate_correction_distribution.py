from tools.probe_candidate_correction_distribution import (
    CandidateCorrectionRecord,
    build_summary,
    top_fraction,
)


def record(gap: float, floor: float, top1: float, xi: float = 0.1) -> CandidateCorrectionRecord:
    return CandidateCorrectionRecord(
        row=(10, 6),
        seed=1,
        left_index=0,
        word_int=0b1010110011,
        floor_ratio=floor,
        weighted_loss_bits=2.0,
        actual_xi_ratio=xi,
        candidate_xi_ratio=1.0,
        candidate_top1_share=top1,
        candidate_top5_share=0.8,
        candidate_min_bits=4.0,
        actual_local_min_bits=4.0 + gap,
        scale_gap_bits=gap,
        haar_root=2,
        dominant_correction_index=5,
        dominant_rel_haar_root=3,
        local_minima=4,
    )


def test_top_fraction_can_select_smallest_scale_gap() -> None:
    selected = top_fraction(
        (record(8.0, 0.1, 0.2), record(2.0, 0.1, 0.3), record(5.0, 0.2, 0.4)),
        0.5,
        key="scale_gap_bits",
        reverse=False,
    )

    assert [item.scale_gap_bits for item in selected] == [2.0, 5.0]


def test_build_summary_adds_floor_gap_intersection() -> None:
    summary = build_summary(
        row=(10, 6),
        seen=10,
        eligible=8,
        records=(
            record(4.0, 0.2, 0.2),
            record(12.0, 0.2, 0.5),
            record(6.0, 0.05, 0.4),
        ),
        floor_thresholds=(0.1,),
        scale_gap_thresholds=(8.0,),
        top_fractions=(0.5,),
    )

    counts = {cohort.label: cohort.count for cohort in summary.cohorts}
    assert counts["all"] == 3
    assert counts["smallest scale gap 0.5"] == 2
    assert counts["top candidate top1 0.5"] == 2
    assert counts["floor>=0.1"] == 2
    assert counts["floor>=0.1 & gap<=8"] == 1
    assert counts["gap<=8"] == 2
