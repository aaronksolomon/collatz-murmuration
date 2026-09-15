from tools.probe_dx_envelope import prefix_layers
from tools.probe_dx_survivor_tails import trace_root, unrank_prefix
from tools.probe_dx_weight_tails import weight_completions


def test_stratum_unranking_is_exact_partition():
    n, u, depth = 13, 8, 10
    populations = dict(prefix_layers(n, u, depth))[depth]
    all_roots = set()
    for q, population in populations.items():
        counts = weight_completions(n, u, depth, q)
        assert counts[0][0] == population
        for rank in range(population):
            root, endpoint, weight, _ = unrank_prefix(counts, rank)
            record = trace_root(n, u, root, depth, initial_depth=depth)
            assert weight == record["last_weight"] == q
            assert record["last_state"] == endpoint
            assert record["first_failure"] == 0
            assert root not in all_roots
            all_roots.add(root)
    assert len(all_roots) == sum(populations.values())
