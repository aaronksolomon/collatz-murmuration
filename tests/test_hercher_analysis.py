from fractions import Fraction

from collatz.hercher_analysis import (
    best_under_reciprocal_load,
    best_with_block_count,
    best_with_minimum_extra_zeros,
    best_with_minimum_zero_run,
    extra_zero_count,
    local_minimum_count,
    normalized_odd_reciprocal_load,
    odd_reciprocal_sum,
    parity_from_run_pairs,
    positive_compositions,
    row_extra_zero_frontier,
    row_minimum_zero_run_frontier,
    row_reciprocal_load_frame,
    run_pair_profile,
    run_pair_words_with_block_count,
    zero_run_lengths,
    zero_run_profile,
)


def test_odd_reciprocal_sum_matches_repeated_trivial_cycle() -> None:
    repeated_trivial_cycle = (1, 0, 1, 0)

    assert odd_reciprocal_sum(repeated_trivial_cycle) == 2
    assert normalized_odd_reciprocal_load(repeated_trivial_cycle) == 1


def test_run_pair_generators_cover_fixed_block_words() -> None:
    assert list(positive_compositions(4, 2)) == [(1, 3), (2, 2), (3, 1)]
    assert parity_from_run_pairs(((2, 1), (1, 2))) == (1, 1, 0, 1, 0, 0)
    words = tuple(run_pair_words_with_block_count(8, 5, 2))

    assert (1, 1, 1, 0, 0, 1, 1, 0) in words


def test_ab_word_has_highest_load_in_small_top_row() -> None:
    frame = row_reciprocal_load_frame(8, 5)
    ab_row = frame[frame["is_ab_candidate"]].iloc[0]

    assert ab_row["canonical"] == "11011010"
    assert frame.iloc[0]["canonical"] == "11011010"
    assert ab_row["normalized_odd_reciprocal_load"] == frame[
        "normalized_odd_reciprocal_load"
    ].max()


def test_reciprocal_budget_displaces_ab_in_small_top_row() -> None:
    winner = best_under_reciprocal_load(8, 5, max_load=Fraction(3, 4))

    assert winner["canonical"] == "11100110"
    assert not winner["is_ab_candidate"]
    assert winner["normalized_odd_reciprocal_load"] <= Fraction(3, 4)


def test_extra_zero_count_measures_distance_from_ab_boundary() -> None:
    assert local_minimum_count((1, 1, 0, 1, 0)) == 2
    assert extra_zero_count((1, 1, 0, 1, 0)) == 0
    assert extra_zero_count((1, 1, 1, 0, 0)) == 1
    assert zero_run_lengths((1, 1, 1, 0, 0)) == (2,)
    assert zero_run_profile((1, 1, 1, 0, 0, 1, 0)) == (2, 1)
    assert run_pair_profile((1, 1, 1, 0, 0, 1, 0)) == ((3, 2), (1, 1))


def test_one_forced_extra_zero_displaces_ab_boundary_word() -> None:
    winner = best_with_minimum_extra_zeros(8, 5, minimum_extra_zeros=1)

    assert winner["canonical"] == "11100110"
    assert winner["extra_zero_count"] == 1


def test_extra_zero_frontier_tracks_best_words_and_floor_ratios() -> None:
    frontier = row_extra_zero_frontier(10, 6)

    assert list(frontier["minimum_extra_zeros"]) == [0, 1, 2, 3]
    assert list(frontier["canonical"]) == [
        "1101011010",
        "1110011010",
        "1110011100",
        "1111110000",
    ]
    assert list(frontier["local_minimum_count"]) == [4, 3, 2, 1]
    assert list(frontier["zero_run_profile"]) == [
        (1, 1, 1, 1),
        (2, 1, 1),
        (2, 2),
        (4,),
    ]
    assert list(frontier["run_pair_profile"]) == [
        ((2, 1), (2, 1), (1, 1), (1, 1)),
        ((3, 2), (2, 1), (1, 1)),
        ((3, 2), (3, 2)),
        ((6, 4),),
    ]
    assert frontier.iloc[0]["floor_ratio_to_unrestricted"] == 1


def test_minimum_zero_run_frontier_rebuilds_larger_blocks() -> None:
    winner = best_with_minimum_zero_run(15, 9, minimum_zero_run=2)
    frontier = row_minimum_zero_run_frontier(15, 9)

    assert winner["canonical"] == "111001110011100"
    assert winner["run_pair_profile"] == ((3, 2), (3, 2), (3, 2))
    assert list(frontier["minimum_zero_run"]) == [1, 2, 3, 4, 5, 6]


def test_fixed_block_count_search_finds_best_two_block_word() -> None:
    winner = best_with_block_count(12, 7, block_count=2)

    assert winner["canonical"] == "111100011100"
    assert winner["run_pair_profile"] == ((4, 3), (3, 2))
