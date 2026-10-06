from tools.profile_generalized_factor_absorption import (
    prime_power_factors,
    row_records,
    summarize_missing_offsets,
)


def test_prime_power_factors_keeps_prime_power_blocks() -> None:
    assert prime_power_factors(3 * 11 * 23) == (3, 11, 23)
    assert prime_power_factors(9 * 13) == (9, 13)


def test_known_5x_row_7_3_splits_exact_and_offset_three_hits() -> None:
    denominator, records = row_records(
        multiplier=5,
        length=7,
        odd_steps=3,
        max_offset=101,
        sign="positive",
    )

    assert denominator == 3
    assert len(records) == 5
    assert sorted(record.missing_offset for record in records) == [1, 1, 3, 3, 3]
    assert sum(record.hit is not None for record in records) == 5


def test_5x_row_14_6_absorption_buckets_match_calibration() -> None:
    denominator, records = row_records(
        multiplier=5,
        length=14,
        odd_steps=6,
        max_offset=101,
        sign="positive",
    )

    assert denominator == 759
    assert len(records) == 212
    buckets = {
        summary.missing_offset: summary.count for summary in summarize_missing_offsets(records)
    }
    assert buckets == {11: 1, 23: 5, 33: 7, 69: 11, 253: 64, 759: 124}
    assert sum(record.hit is not None for record in records) == 24
