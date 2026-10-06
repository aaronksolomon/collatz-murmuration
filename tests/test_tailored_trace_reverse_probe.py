from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.backward_tree_row_supply import ReverseState, score_state
from tools.tailored_trace_reverse_probe import (
    candidate_from_reverse_score,
    read_forward_csv,
    trajectory_values_for_word,
    write_forward_csv,
)


def test_trajectory_values_for_word_matches_known_reverse_hit() -> None:
    word = (1, 1, 0, 0, 1)

    assert trajectory_values_for_word(19, word) == (19, 29, 44, 22, 11, 17)


def test_candidate_from_reverse_score_rescores_row_hit() -> None:
    row = (5, 3)
    word = (1, 1, 0, 0, 1)
    state = ReverseState(
        current=19,
        terminal=17,
        depth=5,
        odd_steps=3,
        min_value=17,
        reverse_bits=tuple(reversed(word)),
    )
    score = score_state(state, (row,))

    candidate = candidate_from_reverse_score(
        score,
        row=row,
        ab_word=uniform_ab_parity_vector(*row),
        ab_weight=minimum_reciprocal_prefix_weight(uniform_ab_parity_vector(*row)),
    )

    assert candidate is not None
    assert candidate.row == row
    assert candidate.return_bits > 3


def test_forward_csv_round_trip_reconstructs_candidate(tmp_path) -> None:
    row = (5, 3)
    word = (1, 1, 0, 0, 1)
    state = ReverseState(
        current=19,
        terminal=17,
        depth=5,
        odd_steps=3,
        min_value=17,
        reverse_bits=tuple(reversed(word)),
    )
    candidate = candidate_from_reverse_score(
        score_state(state, (row,)),
        row=row,
        ab_word=uniform_ab_parity_vector(*row),
        ab_weight=minimum_reciprocal_prefix_weight(uniform_ab_parity_vector(*row)),
    )
    assert candidate is not None
    path = tmp_path / "forward.csv"

    write_forward_csv(path, (candidate,))
    loaded = read_forward_csv(path)

    assert len(loaded) == 1
    assert loaded[0].row == candidate.row
    assert loaded[0].near_return.left_value == candidate.near_return.left_value
    assert loaded[0].near_return.right_value == candidate.near_return.right_value
    assert loaded[0].word == candidate.word
