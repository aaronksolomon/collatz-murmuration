from tools.probe_ctf_first_return_graph import CapEdge, cap_edges, edge_target, find_directed_cycle


def test_cap_edges_match_three_pin_families_at_depth_one() -> None:
    assert cap_edges(1) == (
        CapEdge("internal", 1, 8, 9, 1, 3, 2),
        CapEdge("exit_a0", 1, 8, 9, 5, 3, 2),
        CapEdge("exit_a1", 1, 16, 9, 5, 4, 2),
    )


def test_edge_target_requires_positive_integrality() -> None:
    internal = cap_edges(1)[0]
    assert edge_target(7, internal) == 8
    assert edge_target(1, internal) is None


def test_cycle_finder_distinguishes_cycle_from_tail() -> None:
    edge = cap_edges(1)[0]
    acyclic = {1: ((2, edge),), 2: ((3, edge),)}
    cyclic = {1: ((2, edge),), 2: ((1, edge),)}
    assert find_directed_cycle(acyclic, state_bound=3) is None
    witness = find_directed_cycle(cyclic, state_bound=3)
    assert witness is not None
    assert tuple(node for node, _ in witness) == (1, 2)
