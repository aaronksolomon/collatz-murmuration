import math

import pytest

from tools.probe_dx_envelope import prefix_layers
from tools.probe_dx_prefix_cover import legal_prefix


@pytest.mark.parametrize("n,u,horizon", [(8, 5, 8), (13, 8, 10), (27, 17, 10)])
def test_envelope_counts_against_actual_integer_histories(n, u, horizon):
    trajectories = {x: (x, 0) for x in range(3, 1 << horizon, 4)}
    for depth, counts in prefix_layers(n, u, horizon):
        if depth == 0:
            continue
        following = {}
        for root, (x, weight) in trajectories.items():
            bit = x % 2
            weight += bit
            if legal_prefix(n, u, depth, weight):
                following[root] = ((3 * x + 1) // 2 if bit else x // 2, weight)
        trajectories = following
        if depth >= 2:
            assert len(trajectories) == sum(counts.values()) * 2 ** (horizon - depth)


def test_full_prefix_count_matches_catalan_count():
    for n, u in ((8, 5), (13, 8), (27, 17)):
        _, counts = list(prefix_layers(n, u, n))[-1]
        assert sum(counts.values()) == math.comb(n, u) // n


def test_rotation_lower_bound_at_all_prefix_depths():
    for n, u in ((8, 5), (13, 8), (27, 17), (100, 63)):
        for depth, counts in prefix_layers(n, u, n):
            if depth:
                assert depth * sum(counts.values()) >= math.comb(depth, (depth * u + n - 1) // n)
