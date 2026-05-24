from tools.exact_reverse_tree_scale_panel import (
    exact_reverse_states,
    range_summary,
    summarize_states,
)


def test_exact_reverse_states_enumerates_small_tree() -> None:
    states = exact_reverse_states((5,), max_depth=2, floor=1)

    assert sorted((state.depth, state.current) for state in states) == [
        (0, 5),
        (1, 3),
        (1, 10),
        (2, 6),
        (2, 20),
    ]


def test_summarize_states_groups_by_row() -> None:
    states = exact_reverse_states((5,), max_depth=2, floor=1)
    summaries = summarize_states(states)

    rows = {(summary.depth, summary.odd_steps): summary.count for summary in summaries}

    assert rows[(0, 0)] == 1
    assert rows[(1, 0)] == 1
    assert rows[(1, 1)] == 1
    assert rows[(2, 0)] == 1
    assert rows[(2, 1)] == 1


def test_range_summary_rejects_empty_values() -> None:
    try:
        range_summary(())
    except ValueError as exc:
        assert "empty" in str(exc)
    else:
        raise AssertionError("expected ValueError")
