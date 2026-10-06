from fractions import Fraction

from tools.sequence_structure_panel import (
    SequenceCandidate,
    factor_display,
    primitive_necklaces,
    promoted_control_candidates,
    summarize_candidate,
    summarize_cohorts,
)


def test_summary_joins_block_floor_and_residue_metrics() -> None:
    summary = summarize_candidate(
        SequenceCandidate(
            family="control",
            source="test",
            word=(1, 1, 0, 1, 0),
        )
    )

    assert (summary.length, summary.odd_steps, summary.denominator) == (5, 3, 5)
    assert summary.local_minima == 2
    assert summary.extra_zeros == 0
    assert summary.block_alphabet == ((1, 1), (2, 1))
    assert summary.min_coordinate == Fraction(23, 5)
    assert summary.ab_floor_ratio == 1
    assert summary.weighted_loss_bits == 0
    assert (summary.residue_gcd, summary.missing_denominator, summary.integral) == (1, 5, False)


def test_summary_tracks_generalized_offset_integrality() -> None:
    summary = summarize_candidate(
        SequenceCandidate(
            family="generalized",
            source="test",
            word=(0, 0, 0, 1, 1),
            multiplier=5,
            offset=1,
        )
    )

    assert summary.denominator == 7
    assert (summary.residue_gcd, summary.missing_denominator, summary.integral) == (7, 1, True)
    assert summary.min_coordinate == Fraction(1)
    assert summary.ab_floor_ratio is None


def test_primitive_necklaces_deduplicate_exact_small_rows() -> None:
    necklaces = primitive_necklaces(5, 3)

    assert necklaces == ((1, 1, 1, 0, 0), (1, 1, 0, 1, 0))


def test_factor_display_does_not_factor_large_panel_denominators() -> None:
    assert factor_display(2**53 + 1) == "54 bits"


def test_promoted_bridge_controls_keep_offset_specific_metrics() -> None:
    summaries = [summarize_candidate(candidate) for candidate in promoted_control_candidates()]
    bridge = summaries[-1]

    assert bridge.family == "generalized_bridge"
    assert bridge.offset == 5
    assert bridge.integral
    assert bridge.min_coordinate == Fraction(23)
    assert bridge.ab_floor_ratio is None


def test_cohort_summary_groups_by_map_row_and_family() -> None:
    summaries = [
        summarize_candidate(SequenceCandidate(family="sample", source="a", word=(1, 1, 0, 1, 0))),
        summarize_candidate(SequenceCandidate(family="sample", source="b", word=(1, 0, 1, 1, 0))),
        summarize_candidate(
            SequenceCandidate(family="generalized", source="c", word=(0, 0, 0, 1, 1), multiplier=5)
        ),
    ]

    cohorts = summarize_cohorts(summaries)
    sample = next(cohort for cohort in cohorts if cohort.family == "sample")
    generalized = next(cohort for cohort in cohorts if cohort.family == "generalized")

    assert sample.count == 2
    assert sample.multiplier == 3
    assert sample.local_minima == (2, 2, 2)
    assert sample.ab_floor_ratio is not None
    assert tuple(round(value, 12) for value in sample.ab_floor_ratio) == (1, 1, 1)
    assert generalized.multiplier == 5
    assert generalized.ab_floor_ratio is None
