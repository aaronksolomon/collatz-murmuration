from tools.probe_tra_c3_small import INF, Game, phase_classes


def test_nonlaminar_boolean_example_from_tft_r17() -> None:
    weights = [10, 4, 5, 7]
    ideals = [frozenset(i for i in range(4) if mask >> i & 1) for mask in range(16)]
    masses = [sum(weights[i] for i in ideal) for ideal in ideals]
    game = Game(ideals, masses, 100, 13)
    assert game.solve(game.full) == (1, 4, INF)
    assert game.replay(game.policy(game.full, 1), 13, 1) == (4, 1)


def test_generic_hole_policy_can_retain_two_ideals() -> None:
    ideals = [frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})]
    game = Game(ideals, [0, 1, 10, 11], 100, 5)
    assert game.solve(game.full) == (2, 1, 1)
    tree = game.policy(game.full, 2)
    for phase in range(2, 10):
        assert game.replay(tree, phase, 2) == (1, 2)


def test_occupied_target_is_never_rejected() -> None:
    game = Game([frozenset(), frozenset({0})], [0, 2], 5, 2)
    assert game.solve(game.full) == (0, INF, INF)


def test_five_ideal_fork_partition_obstruction() -> None:
    ideals = [frozenset(), frozenset({1}), frozenset({1, 6}), frozenset({1, 9}), frozenset({1, 6, 9})]
    game = Game(ideals, [472, 760, 952, 904, 1096], 1631, 771)
    assert game.solve(game.full) == (1, 2, INF)
    assert game.replay(game.policy(game.full, 1), 786, 1) == (2, 1)


def test_complete_phase_partition_in_wrapped_example() -> None:
    assert phase_classes([0, 2, 7, 12], 5) == [
        (0, 0, "occupied"),
        (1, 1, "missing"),
        (2, 2, "occupied"),
        (3, 4, "missing"),
    ]
