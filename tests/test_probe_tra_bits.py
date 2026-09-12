from tools.probe_tra_bits import BitPolicy, trajectory_word


def test_two_step_policy_and_replay():
    game = BitPolicy(["11", "11", "10", "10", "01", "01"], list(range(6)), list(range(6)), "00")
    depth, path = game.solve()
    assert depth == 2
    assert game.replay(path)[-1]["matching"] == 0


def test_rejected_singleton_still_blocks():
    game = BitPolicy(["01", "10"], [1, 2], [1, 2], "00")
    assert game.solve()[0] is None
    assert not any(q["proper"] for q in game.queries(game.full))


def test_phase_properness_is_independent():
    game = BitPolicy(["1", "1"], [1, 2], [9, 9], "0")
    assert not game.proper(game.full)


def test_same_physical_target_survives():
    game = BitPolicy(["00", "01", "11", "10"], [1, 2, 3, 4], [1, 2, 3, 4], "00")
    assert game.solve()[0] is None


def test_constant_wrong_answer_closes_properly():
    game = BitPolicy(["10", "11"], [1, 2], [3, 4], "00")
    assert game.solve() == (1, (0,))
    assert game.replay((0,))[0]["matching"] == 0


def test_candidate_bits():
    assert trajectory_word(1, 5) == "10101"
    assert trajectory_word(3, 5) == "11000"
