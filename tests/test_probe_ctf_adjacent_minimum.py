from tools.probe_ctf_adjacent_minimum import Arc, adjacent_minimum_state


def test_adjacent_minimum_reproduces_first_relaxed_survivor() -> None:
    incoming = Arc(32, 27, 19, 3, 5)
    outgoing = Arc(8, 9, 5, 2, 3)
    assert adjacent_minimum_state(incoming, outgoing, state_bound=2**29) == 155


def test_adjacent_minimum_rejects_nonpositive_incoming_determinant() -> None:
    incoming = Arc(8, 9, 5, 2, 3)
    outgoing = Arc(32, 27, 19, 3, 5)
    assert adjacent_minimum_state(incoming, outgoing, state_bound=2**29) is None
