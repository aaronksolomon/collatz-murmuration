from math import isnan

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.profile_hercher_defect_admissibility import (
    group_by_defect,
    hercher_defect_record,
    summarize_bucket,
)


def test_hercher_defect_record_tracks_run_block_fields() -> None:
    word = (1, 1, 0, 1, 0)
    denominator = cycle_denominator(word)
    ab_weight = minimum_reciprocal_prefix_weight(uniform_ab_parity_vector(len(word), sum(word)))

    record = hercher_defect_record(
        word,
        denominator=denominator,
        ab_weight=ab_weight,
        cylinder_radius=3,
        include_reciprocal_load=False,
    )

    assert record.run_pairs == ((2, 1), (1, 1))
    assert record.local_minima == 2
    assert record.defect == 0
    assert record.max_one_run == 2
    assert record.max_zero_run == 1
    assert record.denominator == 5
    assert record.rho == 23
    assert record.absorbed_gcd == 1
    assert record.floor_ratio == 1
    assert record.bridge_ok
    assert isnan(record.reciprocal_load_bits)


def test_defect_bucket_summary_keeps_best_absorption_and_residual() -> None:
    words = ((1, 1, 0, 1, 0), (1, 1, 1, 0, 0))
    denominator = cycle_denominator(words[0])
    ab_weight = minimum_reciprocal_prefix_weight(
        uniform_ab_parity_vector(len(words[0]), sum(words[0]))
    )
    records = tuple(
        hercher_defect_record(
            word,
            denominator=denominator,
            ab_weight=ab_weight,
            cylinder_radius=3,
            include_reciprocal_load=False,
        )
        for word in words
    )

    grouped = dict(group_by_defect(records))

    assert sorted(grouped) == [0, 1]
    zero_summary = summarize_bucket(grouped[0])
    one_summary = summarize_bucket(grouped[1])

    assert zero_summary.count == 1
    assert zero_summary.local_minima == 2
    assert zero_summary.same_best_word
    assert one_summary.defect == 1
    assert one_summary.local_minima == 1
