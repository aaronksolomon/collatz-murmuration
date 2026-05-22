from math import isclose, log2

from collatz.bridge_analysis import (
    accelerated_integer_excursion,
    centered_log_walk,
    centered_log_walk_range,
    closest_pairwise_near_return,
    minimum_reciprocal_prefix_weight,
    parity_window,
    reciprocal_prefix_weights,
    rooted_centered_strip_count,
    rooted_reciprocal_prefix_contributions,
    rooted_reciprocal_prefix_cumulative_shares,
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


def test_rooted_reciprocal_profile_sums_and_closes() -> None:
    word = (1, 1, 0, 1, 0)
    contributions = rooted_reciprocal_prefix_contributions(word)
    cumulative_shares = rooted_reciprocal_prefix_cumulative_shares(word)

    assert contributions[2] == 0
    assert isclose(sum(contributions), rooted_reciprocal_prefix_weight(word), rel_tol=1e-12)
    assert cumulative_shares == tuple(sorted(cumulative_shares))
    assert isclose(cumulative_shares[-1], 1, rel_tol=1e-12)


def test_reciprocal_prefix_weights_match_rotation_scan() -> None:
    word = (1, 1, 1, 0, 0, 1, 1, 0)
    scanned = tuple(
        rooted_reciprocal_prefix_weight(rotation) for rotation in cyclic_rotations(word)
    )

    assert all(
        isclose(weight, scan_weight, rel_tol=1e-12)
        for weight, scan_weight in zip(reciprocal_prefix_weights(word), scanned, strict=True)
    )


def test_weight_ratios_match_minimum_coordinate_ratios_on_same_row() -> None:
    first = (1, 1, 0, 1, 1, 0, 1, 0)
    second = (1, 1, 1, 0, 0, 1, 1, 0)
    coordinate_ratio = min(cycle_coordinate_vector(first)) / min(cycle_coordinate_vector(second))
    weight_ratio = minimum_reciprocal_prefix_weight(first) / minimum_reciprocal_prefix_weight(
        second
    )

    assert isclose(float(coordinate_ratio), weight_ratio, rel_tol=1e-12)


def test_integer_excursion_keeps_first_descent_below_seed() -> None:
    values, returned_below_seed = accelerated_integer_excursion(7, max_steps=10)

    assert values == (7, 11, 17, 26, 13, 20, 10, 5)
    assert returned_below_seed


def test_integer_excursion_can_continue_to_lower_floor() -> None:
    values, returned_below_floor = accelerated_integer_excursion(7, max_steps=10, stop_below=4)

    assert values == (7, 11, 17, 26, 13, 20, 10, 5, 8, 4, 2)
    assert returned_below_floor


def test_pairwise_near_return_extracts_parity_window() -> None:
    values = (19, 29, 44, 22, 11, 17, 26, 13)
    near_return = closest_pairwise_near_return(values, min_separation=3)

    assert (near_return.left_index, near_return.right_index) == (0, 5)
    assert (near_return.left_value, near_return.right_value) == (19, 17)
    assert near_return.distance == 2
    assert near_return.separation == 5
    assert parity_window(values, near_return.left_index, near_return.right_index) == (1, 1, 0, 0, 1)
