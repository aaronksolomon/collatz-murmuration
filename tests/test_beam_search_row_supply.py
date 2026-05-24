import random

from tools.beam_search_row_supply import (
    BeamSeedScore,
    dedupe_top,
    mutate_seed,
    prefix_error,
    random_seed_in_bits,
    score_seed,
)


def test_random_seed_in_bits_returns_odd_seed_in_range() -> None:
    rng = random.Random(1)
    seeds = [random_seed_in_bits(60, 90, rng) for _ in range(200)]

    assert all(seed & 1 for seed in seeds)
    assert all(1 << 59 <= seed < 1 << 90 for seed in seeds)
    assert max(seed.bit_length() for seed in seeds) > 80


def test_mutate_seed_stays_odd_and_in_range() -> None:
    rng = random.Random(2)
    seed = random_seed_in_bits(10, 12, rng)

    for _ in range(20):
        seed = mutate_seed(seed, min_bits=10, max_bits=12, rng=rng)
        assert seed & 1
        assert 1 << 9 <= seed < 1 << 12


def test_prefix_error_tracks_progress_and_ratio_error() -> None:
    progress, error = prefix_error((1, 0, 1, 1), (8, 5))

    assert progress == 0.5
    assert error == abs(3 / 4 - 5 / 8)


def test_score_seed_reports_small_target_row_hit() -> None:
    score = score_seed(19, target_rows=((5, 3),), max_steps=6, floor_bits=0)

    assert score.best_row == (5, 3)
    assert score.best_return_bits is not None


def test_dedupe_top_keeps_best_score_per_seed() -> None:
    weak = BeamSeedScore(
        seed=1,
        survival_steps=1,
        returned_below_floor=False,
        best_progress=0.1,
        best_prefix_error=0.5,
        best_return_bits=None,
        best_row=None,
        best_pair=None,
        best_relative_gap=None,
    )
    strong = BeamSeedScore(
        seed=1,
        survival_steps=2,
        returned_below_floor=False,
        best_progress=0.2,
        best_prefix_error=0.1,
        best_return_bits=None,
        best_row=None,
        best_pair=None,
        best_relative_gap=None,
    )

    assert dedupe_top([weak, strong], limit=1) == [strong]
