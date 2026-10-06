import itertools

import pytest

from tools.probe_dx_prefix_cover import legal_prefix
from tools.probe_dx_survivor_tails import prefix_completions, survival, trace_root, unrank_prefix


@pytest.mark.parametrize("n,u,horizon", [(8, 5, 8), (13, 8, 10), (27, 17, 8)])
def test_unranking_is_bijection_and_replays_actual_roots(n, u, horizon):
    counts = prefix_completions(n, u, horizon)
    expected = {
        "".join(map(str, word))
        for word in itertools.product((0, 1), repeat=horizon)
        if all(legal_prefix(n, u, b, sum(word[:b])) for b in range(horizon + 1))
    }
    words, roots = set(), set()
    for rank in range(counts[0][0]):
        root, endpoint, weight, word = unrank_prefix(counts, rank)
        trace = trace_root(n, u, root, horizon, initial_depth=horizon)
        assert trace["first_failure"] == 0
        assert trace["last_state"] == endpoint
        assert trace["last_weight"] == weight
        assert trace["parity"] == word
        words.add(word)
        roots.add(root)
    assert words == expected
    assert len(roots) == len(expected)


def test_known_pinned_root_failure():
    record = trace_root(100, 63, 27, 100)
    assert record["first_failure"] == 59
    assert survival(record, 58)
    assert not survival(record, 59)


def test_screen_does_not_replace_deadline_replay():
    record = trace_root(100, 63, 27, 100, basin=1000)
    assert record["first_basin"] == 0
    assert record["first_failure"] == 59
    assert not survival(record, 10, True)


def test_invalid_rank_rejected():
    counts = prefix_completions(13, 8, 8)
    with pytest.raises(ValueError):
        unrank_prefix(counts, counts[0][0])
