from math import log2

from tools.probe_floor_cokernel import exact_necklaces, floor_cokernel_records
from tools.search_cycle_frontier import (
    floor_cap_summaries,
    frontier_pool,
    mutate_word,
    pressure_key,
    retain_top_records,
    study_summary,
)


def test_mutate_word_preserves_fixed_weight() -> None:
    word = (1, 1, 0, 1, 0, 0)

    mutated = mutate_word(
        word,
        swaps=3,
        rng=__import__("random").Random(1),
        canonical=False,
    )

    assert len(mutated) == len(word)
    assert sum(mutated) == sum(word)


def test_retain_top_records_orders_by_pressure_key() -> None:
    records = floor_cokernel_records(
        exact_necklaces(8, 5, primitive_only=True),
        denominator=13,
        ab_weight=1,
    )

    top = retain_top_records(records, limit=3, denominator_bits=log2(13))

    assert len(top) == 3
    assert tuple(pressure_key(record, denominator_bits=log2(13)) for record in top) == tuple(
        sorted(
            (pressure_key(record, denominator_bits=log2(13)) for record in top),
            reverse=True,
        )
    )


def test_frontier_pool_keeps_high_floor_and_absorption_candidates() -> None:
    records = floor_cokernel_records(
        exact_necklaces(10, 6, primitive_only=True),
        denominator=31,
        ab_weight=1,
    )

    pool = frontier_pool(records, denominator_bits=log2(31), limit=2)

    assert len(pool) >= 2
    assert max(record.floor_ratio for record in pool) == max(
        record.floor_ratio for record in records
    )
    assert max(record.absorbed_bits for record in pool) == max(
        record.absorbed_bits for record in records
    )


def test_frontier_pool_keeps_cap_specific_absorbers() -> None:
    records = floor_cokernel_records(
        exact_necklaces(20, 12, primitive_only=True),
        denominator=517135,
        ab_weight=1,
    )

    pool = frontier_pool(records, denominator_bits=log2(517135), limit=1, floor_caps=(1.0,))
    retained = tuple(record for record in records if record.floor_ratio >= 0.5)
    best_cap = max(retained, key=lambda record: (record.absorbed_bits, record.floor_ratio))

    assert best_cap in pool


def test_floor_cap_summaries_report_best_absorption_under_cap() -> None:
    records = floor_cokernel_records(
        exact_necklaces(8, 5, primitive_only=True),
        denominator=13,
        ab_weight=1,
    )

    summaries = floor_cap_summaries(records, caps=(0.0, 10.0))

    assert summaries[0].loss_cap_bits == 0.0
    assert summaries[0].count <= summaries[1].count
    assert summaries[1].best_absorption is not None


def test_study_summary_exposes_sequence_shape() -> None:
    record = floor_cokernel_records(
        ((1, 1, 0, 1, 0),),
        denominator=5,
        ab_weight=1,
    )[0]

    summary = study_summary(record)

    assert "blocks=2" in summary
    assert "alphabet=1:1,2:1" in summary
