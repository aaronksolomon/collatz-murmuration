from tools.exact_reverse_tree_scale_panel import exact_reverse_states
from tools.probe_reverse_tree_diffusion_supply import (
    rank_states,
    usable_state_record,
)


def test_usable_state_record_skips_degenerate_prefixes() -> None:
    states = exact_reverse_states((5,), max_depth=1, floor=1)
    by_word = {state.word: state for state in states}

    assert usable_state_record(by_word[()]) is None
    assert usable_state_record(by_word[(0,)]) is None
    assert usable_state_record(by_word[(1,)]) is None


def test_rank_states_scores_reverse_prefixes_against_row_baseline() -> None:
    states = exact_reverse_states((5,), max_depth=5, floor=1)
    ranked = rank_states(
        states,
        samples=20,
        seed=1,
        m_radius=1,
        run_radius=1,
        min_depth=3,
    )

    assert len(ranked) == 8
    assert ranked[0].state.word == (1, 0, 0)
    assert ranked[0].record.local_minima == 1
    assert ranked[0].baseline_count > 0
    assert 0 <= ranked[0].effective_percentile <= 1
