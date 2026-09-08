"""Focused independent checks for the generalized root-spacing audit."""

import pytest

from tools.probe_tra_cover import all_state_gates, arc_states, eligible_types, observe_arcs, root_inventory
from tools.probe_tra_sync import numerator, observe, two_edge_states


def test_consecutive_observation_compatibility() -> None:
    word = "01" + "111" + "000" + "01" + "111111000"
    denominator = 2 ** len(word) - 3 ** word.count("1")
    roots = root_inventory(word, denominator)
    gate, new = observe_arcs(roots, 0, 1, 1)
    old_gate, old = observe(word, denominator)
    assert gate == "undecoded" and old_gate == "eligible"
    assert new is not None and old is not None
    assert (new.k, new.a, new.known, new.hidden_residue) == (old.k, old.a, old.known, old.hidden_residue)
    assert new.arc_rho == old.arc_bits
    assert new.dyadic == old.dyadic and new.ternary == old.ternary
    assert any(group["eligible"] for group in eligible_types(roots))


def test_arbitrary_arc_integer_progression_against_direct_states() -> None:
    result = arc_states(2, 2, (2, 1), (1, 1), (2, 1), (2, 1, 0), (6, 5, 8), 600)
    direct = []
    for x in range(1, 601):
        y_num = 3 * x + 2
        if y_num % 4:
            continue
        y = y_num // 4
        if (3 * y + 1) % 2:
            continue
        z = (3 * y + 1) // 2
        values = x, y, z
        if (
            len(set(values)) == 3
            and all(1 <= v <= 600 for v in values)
            and all(v % 4 == a and v % 9 == b for v, a, b in zip(values, (2, 1, 0), (6, 5, 8)))
        ):
            direct.append(x)
    assert direct == [6, 294]
    assert result["g3_count"] == len(direct)
    assert result["survivor_examples"] == [[6, 5, 8]]


def test_generalized_consecutive_state_function() -> None:
    old = two_edge_states(2, 2, (0, 1), (2, 3, 1), (6, 3, 5), 300)
    new = arc_states(2, 2, (1, 1), (0, 1), (0, 1), (2, 3, 1), (6, 3, 5), 300)
    assert new == old


def test_known_late_window_rejection_and_relaxed_control() -> None:
    word = "11010110111" + "00010010111"
    denominator = 2**22 - 3**13
    roots = root_inventory(word, denominator)
    gate, obs = observe_arcs(roots, 0, 1, 1)
    assert gate == "undecoded" and obs is not None
    result = all_state_gates(obs, 312)
    assert result["g3_count"] == 1
    assert result["branch"] == "prefix_reject" and result["retained"] == 0
    assert result["prefix"]["first_failure"]["state"] == 350
    relaxed = all_state_gates(obs, 400)
    assert relaxed["branch"] == "survivor" and relaxed["retained"] == 1


def test_replay_pair_shares_observation_not_full_word() -> None:
    prefix = "11010110111"
    pair = [prefix + h for h in ("00010010111", "10100000111")]
    observations = [observe_arcs(root_inventory(w, 2**22 - 3**13), 0, 1, 1)[1] for w in pair]
    assert observations[0].full_key() == observations[1].full_key()
    assert observations[0].reduced_key() == observations[1].reduced_key()
    assert numerator(pair[0]) != numerator(pair[1])


def test_invalid_arc_parameters() -> None:
    with pytest.raises(ValueError):
        arc_states(2, 2, (0, 1), (0, 1), (0, 1), (2, 3, 1), (6, 3, 5), 300)
