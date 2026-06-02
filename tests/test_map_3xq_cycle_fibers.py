from tools.map_3xq_cycle_fibers import signed_q_for_word


def test_signed_q_for_word_generalizes_multiplier() -> None:
    assert signed_q_for_word((0, 1), multiplier=3) == 1
    assert signed_q_for_word((0, 1), multiplier=5) == -1
    assert signed_q_for_word((0, 0, 1), multiplier=7) == 1


def test_signed_q_for_word_skips_zero_fixed_point_only_word() -> None:
    assert signed_q_for_word((0,), multiplier=3) is None
