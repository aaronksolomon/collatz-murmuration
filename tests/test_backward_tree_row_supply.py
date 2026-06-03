import random

from tools.backward_tree_row_supply import (
    ReverseState,
    backward_beam_search,
    forward_endpoint,
    initial_states,
    progress_error,
    remaining_odd_pressure,
    reverse_children,
    score_state,
    target_feasible,
)


def test_reverse_children_match_accelerated_map() -> None:
    state = ReverseState(
        current=5,
        terminal=5,
        depth=0,
        odd_steps=0,
        min_value=5,
        reverse_bits=(),
    )

    children = reverse_children(state)

    assert [child.current for child in children] == [10, 3]
    assert forward_endpoint(10, children[0].word) == 5
    assert forward_endpoint(3, children[1].word) == 5


def test_target_feasibility_tracks_remaining_odd_steps() -> None:
    state = ReverseState(
        current=1,
        terminal=1,
        depth=3,
        odd_steps=2,
        min_value=1,
        reverse_bits=(1, 1, 0),
    )

    assert target_feasible(state, (5, 3))
    assert not target_feasible(state, (5, 1))
    assert not target_feasible(state, (3, 3))


def test_progress_error_uses_partial_ratio() -> None:
    state = ReverseState(
        current=1,
        terminal=1,
        depth=4,
        odd_steps=3,
        min_value=1,
        reverse_bits=(1, 0, 1, 1),
    )

    assert progress_error(state, (8, 5)) == (0.5, abs(3 / 4 - 5 / 8))


def test_remaining_odd_pressure_tracks_late_density_need() -> None:
    state = ReverseState(
        current=1,
        terminal=1,
        depth=4,
        odd_steps=2,
        min_value=1,
        reverse_bits=(1, 0, 1, 0),
    )

    assert remaining_odd_pressure(state, (8, 5)) == 3 / 4


def test_score_state_detects_row_hit() -> None:
    state = ReverseState(
        current=19,
        terminal=17,
        depth=5,
        odd_steps=3,
        min_value=17,
        reverse_bits=(1, 0, 0, 1, 1),
    )

    score = score_state(state, ((5, 3),))

    assert score.hit_row == (5, 3)
    assert score.best_remaining_odd_pressure == 0.0
    assert score.state.return_bits > 3
    assert score.state.scale_drift_bits < 0.2


def test_backward_beam_search_finds_small_row_hit() -> None:
    beam = backward_beam_search(
        target_rows=((5, 3),),
        terminal_count=8,
        min_bits=4,
        max_bits=6,
        floor_bits=0,
        max_depth=5,
        beam_size=16,
        rng=random.Random(1),
    )

    assert any(score.hit_row == (5, 3) for score in beam)


def test_backward_beam_search_respects_scale_drift_bound() -> None:
    beam = backward_beam_search(
        target_rows=((5, 3),),
        terminal_count=8,
        min_bits=4,
        max_bits=6,
        floor_bits=0,
        max_depth=5,
        beam_size=16,
        max_scale_drift_bits=1.0,
        rng=random.Random(1),
    )

    assert all(score.state.scale_drift_bits <= 1.0 for score in beam)


def test_initial_states_include_explicit_terminals() -> None:
    states = initial_states(
        terminal_count=2,
        min_bits=4,
        max_bits=5,
        floor_bits=0,
        terminals=(17,),
        rng=random.Random(1),
    )

    assert states[0].terminal == 17
    assert len(states) == 2
