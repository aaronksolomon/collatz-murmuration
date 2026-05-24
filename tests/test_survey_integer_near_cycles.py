from collatz.bridge_analysis import PairwiseNearReturn
from tools.survey_integer_near_cycles import (
    BitScan,
    NearReturnSummary,
    ranking_key,
    seeds_for_scan,
    target_pair_key,
)


def test_return_rank_prefers_relative_quality_over_absolute_gap() -> None:
    coarse = PairwiseNearReturn(left_index=0, right_index=10, left_value=100, right_value=101)
    fine = PairwiseNearReturn(
        left_index=0,
        right_index=10,
        left_value=1_000_000,
        right_value=1_000_500,
    )

    assert fine.distance > coarse.distance
    assert target_pair_key(fine, (1,) * 10, "return") < target_pair_key(
        coarse,
        (1,) * 10,
        "return",
    )


def test_summary_return_rank_prefers_return_bits() -> None:
    coarse = NearReturnSummary(
        seed=1,
        excursion_steps=10,
        returned_below_floor=False,
        near_return=PairwiseNearReturn(
            left_index=0,
            right_index=10,
            left_value=100,
            right_value=101,
        ),
        word=(1,) * 10,
        ab_floor_ratio=None,
        ab_hamming_distance=None,
    )
    fine = NearReturnSummary(
        seed=2,
        excursion_steps=10,
        returned_below_floor=False,
        near_return=PairwiseNearReturn(
            left_index=0,
            right_index=10,
            left_value=1_000_000,
            right_value=1_000_500,
        ),
        word=(1,) * 10,
        ab_floor_ratio=None,
        ab_hamming_distance=None,
    )

    assert ranking_key(fine, "return") < ranking_key(coarse, "return")


def test_large_sampled_scan_avoids_huge_range_length() -> None:
    rng = __import__("random").Random(1)

    seeds = seeds_for_scan(BitScan(60, 90, samples=200), odd_only=True, rng=rng)

    assert len(seeds) == 200
    assert all(seed & 1 for seed in seeds)
    assert all(1 << 59 <= seed < 1 << 90 for seed in seeds)
    assert max(seed.bit_length() for seed in seeds) > 80
