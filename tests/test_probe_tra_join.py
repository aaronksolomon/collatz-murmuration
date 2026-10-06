"""Small exact positive, negative and non-firing policy controls."""

from tools.probe_tra_join import PinnedGame, merge_states


def response(*values: int) -> dict:
    return {"retained": 1, "prefix": {"states": [{"j": j, "state": v} for j, v in enumerate(values)]}}


def test_overlap_and_distinctness_are_separate() -> None:
    assert merge_states((2, 4, 0), response(4, 8), 1) == ((2, 4, 8), "survivor")
    assert merge_states((2, 4, 0), response(5), 1) == (None, "transport_reject")
    assert merge_states((2, 0, 0), response(2), 1) == (None, "distinctness_reject")


def test_proper_rejection_policy() -> None:
    keys = [[(0,), (1,)], [(0,), (1,)]]
    rows = [[response(2), {"retained": 0, "branch": "crt_reject"}]] * 2
    game = PinnedGame(keys, rows, [[1, 0, 1], [2, 0, 2]])
    result = game.solve(game.full, (2, 0))
    assert result["win"] and result["depth"] == 1
    game.replay(result)


def test_reconstructing_rejection_is_not_proper_success() -> None:
    keys = [[(0,), (1,)], [(0,), (2,)]]
    rows = [[response(2), {"retained": 0, "branch": "crt_reject"}]] * 2
    game = PinnedGame(keys, rows, [[1, 0, 1], [2, 0, 2]])
    result = game.solve(game.full, (2, 0))
    assert not result["win"]
    game.replay(result)


def test_genuine_joint_constraint_and_no_hidden_edge_test() -> None:
    keys = [[(0,), (1,), (2,)]] * 2
    rows = [[response(2), response(4, 8), response(9)]] * 2
    game = PinnedGame(keys, rows, [[1, 0, 1], [2, 0, 2]])
    result = game.solve(game.full, (2, 0, 0))
    assert result["win"] and result["depth"] == 2
    game.replay(result)
    # All assigned values are consistent; do not invent unobserved edges.
    game = PinnedGame(keys, [[response(2), response(4), response(9)]] * 2, [[1, 0, 1], [2, 0, 2]])
    result = game.solve(game.full, (2, 0, 0))
    assert not result["win"]
    game.replay(result)
