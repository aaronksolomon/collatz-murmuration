"""Exact controls for the projected-root primitive."""

from tools.probe_tra_cover import root_inventory
from tools.probe_tra_root import root_key, root_states


def test_projection_preserves_replay_pair() -> None:
    prefix = "11010110111"
    pair = [prefix + h for h in ("00010010111", "10100000111")]
    roots = [root_inventory(w, 2**22 - 3**13)[0] for w in pair]
    assert root_key(roots[0]) == root_key(roots[1])
    assert roots[0].prefix == prefix[:9]
    outcome = root_states(roots[0], 312)
    assert outcome["initial"]["first"] == 107
    assert outcome["retained"] == 1
    assert outcome["prefix"]["states"][-1]["state"] == 155


def test_projected_state_gate_matches_direct_prefix() -> None:
    word = "11010110111" + "00010010111"
    root = root_inventory(word, 2**22 - 3**13)[0]
    outcome = root_states(root, 100)
    assert outcome["branch"] == "crt_reject"
    assert outcome["retained"] == 0
    outcome = root_states(root, 150)
    assert outcome["branch"] == "prefix_reject"
    assert outcome["prefix"]["first_failure"]["state"] == 161


def test_integer_state_is_not_the_hidden_word() -> None:
    word = "11010110111" + "00010010111"
    root = root_inventory(word, 2**22 - 3**13)[0]
    outcome = root_states(root, 312)
    assert outcome["retained"] == 1
    assert root.word != root.prefix


def test_extreme_word_prefix_forces_its_suffix() -> None:
    for n, u in ((8, 5), (21, 13), (22, 13)):
        z = n - u
        word = "0" * z + "1" * u
        root = root_inventory(word, 2**n - 3**u)[0]
        assert root.k > z
        assert root.prefix.count("0") == z
        assert u - root.a == n - root.k
