from math import isclose

from tools.profile_run_block_bridge import block_bridge_record, select_words


def test_block_bridge_record_matches_known_small_word() -> None:
    record = block_bridge_record(
        (1, 1, 0, 1, 0),
        denominator=5,
        ab_weight=1,
        ab_min_rho=23,
    )

    assert record.word == (1, 1, 0, 1, 0)
    assert record.run_pairs == ((2, 1), (1, 1))
    assert record.local_minima == 2
    assert record.rho == 23
    assert record.min_rho == 23
    assert record.min_rho_ratio == 1
    assert isclose(record.reciprocal_load, 0.8049083566324946)
    assert record.denominator == 5
    assert record.absorbed_gcd == 1
    assert record.bridge_ok
    assert sum(record.offset_terms) == record.rho
    assert record.fixed_point_bits == 2
    assert record.cylinder_start_bits == 4
    assert round(record.cylinder_gap_bits, 3) == 2.678
    assert record.residual_density_bits == 0


def test_select_words_can_sample_or_enumerate() -> None:
    exact_source, exact_words = select_words(
        length=5,
        odd_steps=3,
        samples=0,
        seed=1,
        primitive_only=True,
    )
    sample_source, sampled_words = select_words(
        length=5,
        odd_steps=3,
        samples=3,
        seed=1,
        primitive_only=True,
    )

    assert exact_source == "exact necklaces"
    assert len(exact_words) == 2
    assert sample_source == "sampled 3 seed=1"
    assert len(sampled_words) == 3
