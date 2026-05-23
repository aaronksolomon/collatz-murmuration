from math import log2

from tools.probe_cycle_candidate_frontier import (
    pareto_frontier,
    pressure_score,
    same_size_baseline,
    selected_sets,
)
from tools.probe_floor_cokernel import exact_necklaces, floor_cokernel_records


def test_pressure_score_rewards_absorption_and_floor() -> None:
    records = floor_cokernel_records(
        exact_necklaces(6, 3, primitive_only=False), denominator=7, ab_weight=1
    )

    scored = [pressure_score(record, denominator_bits=log2(7)) for record in records]

    assert len(scored) == len(records)
    assert max(scored) <= max(record.absorbed_bits for record in records)


def test_selected_sets_include_frontier_views() -> None:
    records = floor_cokernel_records(
        exact_necklaces(8, 5, primitive_only=True), denominator=13, ab_weight=1
    )

    sets = selected_sets(
        records,
        top_count=2,
        denominator_bits=log2(13),
        large_factor_share=0.25,
    )

    assert set(sets) == {
        "top floor",
        "top absorption",
        "top pressure",
        "large factor",
        "pareto",
    }
    assert len(sets["top floor"]) == 2
    assert len(sets["top absorption"]) == 2
    assert sets["pareto"] == pareto_frontier(records, denominator_bits=log2(13))


def test_same_size_baseline_is_empty_for_oversized_sample() -> None:
    records = floor_cokernel_records(
        exact_necklaces(5, 3, primitive_only=False), denominator=5, ab_weight=1
    )

    assert (
        same_size_baseline(
            records,
            sample_size=len(records) + 1,
            samples=5,
            rng=__import__("random").Random(1),
            denominator_bits=log2(5),
        )
        == ()
    )
