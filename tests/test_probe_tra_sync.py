"""Focused exact arithmetic checks for the consecutive-three-root probe."""

from tools.probe_tra_sync import crt, first_critical, numerator, observe, progression, two_edge_states


def test_numerator_and_concatenation() -> None:
    assert numerator("") == 0
    assert numerator("101") == 7
    assert numerator("11") == 5
    p, s = "01101", "1100"
    assert numerator(p + s) == 3 ** s.count("1") * numerator(p) + 2 ** len(p) * numerator(s)


def test_actual_common_critical_observation() -> None:
    word = "01" + "111" + "000" + "01" + "111111000"
    n, u = len(word), word.count("1")
    denominator = 2**n - 3**u
    threshold = n + u - (denominator.bit_length() - 1)
    assert threshold == u + 1
    assert {first_critical(word[i:] + word[:i], threshold) for i in range(3)} == {(8, 4)}
    gate, observation = observe(word, denominator)
    assert gate == "eligible"
    assert observation is not None
    assert observation.known == word[:10]
    assert observation.hidden_length == 9
    assert observation.hidden_ones == 6
    assert observation.hidden_residue == 665
    assert observation.diameter == 4655


def test_consecutive_progression_against_direct_states() -> None:
    outcome = two_edge_states(0, 0, (0, 1), (0, 0, 0), (0, 0, 0), 20)
    direct = []
    for x in range(1, 21):
        if x % 2:
            continue
        y = x // 2
        if (3 * y + 1) % 2:
            continue
        z = (3 * y + 1) // 2
        if 1 <= z <= 20 and len({x, y, z}) == 3:
            direct.append(x)
    assert direct == [6, 10, 14, 18]
    assert outcome["g2_counts"] == [20, 20, 20]
    assert outcome["g3_count"] == len(direct)
    assert outcome["g3"]["residue"] == 2
    assert outcome["g3"]["modulus"] == 4
    assert outcome["removed"] == [2]
    assert outcome["survivor_examples"] == [[6, 3, 5]]


def test_progression_and_modulus_one() -> None:
    assert crt(0, 1, 0, 1) == 0
    assert crt(2, 4, 1, 3) == 10
    assert progression(10, 12, 1, 9)["count"] == 0
    assert progression(10, 12, -3, 22)["count"] == 3


def test_two_edge_pullback_with_both_nontrivial_moduli() -> None:
    dyadic, ternary = (2, 3, 1), (6, 3, 5)
    outcome = two_edge_states(2, 2, (0, 1), dyadic, ternary, 300)
    direct = []
    for x in range(1, 301):
        if x % 2 or (3 * (x // 2) + 1) % 2:
            continue
        values = (x, x // 2, (3 * (x // 2) + 1) // 2)
        if len(set(values)) != 3 or not all(1 <= value <= 300 for value in values):
            continue
        if all(value % 4 == a and value % 9 == b for value, a, b in zip(values, dyadic, ternary)):
            direct.append(x)
    assert direct == [6, 150, 294]
    assert outcome["g3_count"] == len(direct)
    assert outcome["g3"]["residue"] == 6
    assert outcome["g3"]["modulus"] == 144
    assert outcome["survivor_examples"] == [[6, 3, 5]]
