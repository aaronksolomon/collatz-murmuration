"""Constant-answer certificates against tiny reference games."""

from tests.test_probe_tra_join import response
from tools.audit_tra_join import constant_core, one_split_core
from tools.probe_tra_join import PinnedGame


def test_constant_nonfiring_core_with_reconstructive_escape() -> None:
    game = PinnedGame([[(0,), (1,)], [(0,), (2,)]], [[response(2), response(4)]] * 2, [[1, 0, 1], [2, 0, 2]])
    result = constant_core(game, (2, 0))
    assert result["closed_core"]
    assert result["constant_queries"] == [0]
    assert result["blocked_queries"] == [{"query": 1, "nonproper_answer": 1}]


def test_proper_splitting_and_constant_conflict_are_not_closed() -> None:
    members = [[i, 0, i] for i in range(4)]
    keys = [[(0,), (i // 2,)] for i in range(4)]
    game = PinnedGame(keys, [[response(2), response(4)]] * 4, members)
    assert constant_core(game, (2, 0))["splitting_queries"]
    game = PinnedGame([[(0,), (1,)]] * 2, [[response(2), response(2)]] * 2, [[1, 0, 1], [2, 0, 2]])
    result = constant_core(game, (2, 0))
    assert not result["closed_core"]
    assert result["first_rejection"]["reason"] == "distinctness_reject"


def test_one_split_to_constant_child_cores() -> None:
    members = [[i, 0, i] for i in range(4)]
    keys = [[(0,), (i // 2,)] for i in range(4)]
    game = PinnedGame(keys, [[response(2), response(4)]] * 4, members)
    certificate = one_split_core(game, (2, 0))
    assert certificate["one_split_core"]
    assert certificate["children"][0]["query"] == 1
    assert certificate["children"][0]["child"] == 3
    assert certificate["children"][0]["core"]["closed_core"]
    assert not game.solve(game.full, (2, 0))["win"]
