from math import isclose, log2

from collatz.bridge_analysis import (
    centered_log_walk,
    centered_log_walk_range,
    minimum_reciprocal_prefix_weight,
    rooted_centered_strip_count,
    rooted_reciprocal_prefix_weight,
)
from collatz.cycles import cycle_coordinate_vector, cyclic_rotations


def test_centered_log_walk_is_zero_sum_on_fixed_row() -> None:
    walk = centered_log_walk((1, 0, 1, 0))

    assert walk[0] == 0
    assert isclose(walk[-1], 0, abs_tol=1e-12)
    assert isclose(centered_log_walk_range((1, 0, 1, 0)), log2(3) / 2)


def test_rooted_centered_strip_count_tracks_small_bridge_family() -> None:
    assert rooted_centered_strip_count(4, 2, max_range_bits=0.7) == 0
    assert rooted_centered_strip_count(4, 2, max_range_bits=0.8) == 1
    assert rooted_centered_strip_count(4, 2, max_range_bits=2.0) == 2


def test_minimum_reciprocal_prefix_weight_matches_rotation_scan() -> None:
    word = (1, 1, 1, 0, 0, 1, 1, 0)
    scanned = min(rooted_reciprocal_prefix_weight(rotation) for rotation in cyclic_rotations(word))

    assert isclose(minimum_reciprocal_prefix_weight(word), scanned, rel_tol=1e-12)


def test_weight_ratios_match_minimum_coordinate_ratios_on_same_row() -> None:
    first = (1, 1, 0, 1, 1, 0, 1, 0)
    second = (1, 1, 1, 0, 0, 1, 1, 0)
    coordinate_ratio = min(cycle_coordinate_vector(first)) / min(cycle_coordinate_vector(second))
    weight_ratio = (
        minimum_reciprocal_prefix_weight(first)
        / minimum_reciprocal_prefix_weight(second)
    )

    assert isclose(float(coordinate_ratio), weight_ratio, rel_tol=1e-12)
