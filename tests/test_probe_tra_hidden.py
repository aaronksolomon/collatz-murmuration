"""Independent small-domain inverse, window and envelope controls."""

import pytest

from tools.probe_tra_hidden import envelope_contains, filter_entrances, fixed_words, prehistories, trajectory


def test_empty_zero_and_invalid_weights() -> None:
    assert prehistories(2, 0, 0) == {"": 2}
    assert prehistories(2, 3, 0) == {"000": 16}
    assert prehistories(2, 2, -1) == prehistories(2, 2, 3) == {}
    assert prehistories(1, 1, 1) == {}
    with pytest.raises(ValueError):
        prehistories(0, 1, 0)


def test_both_inverse_branches_and_cycle() -> None:
    assert prehistories(2, 1, 0) == {"0": 4}
    assert prehistories(2, 1, 1) == {"1": 1}
    assert prehistories(1, 2, 1, 2) == {"10": 1}
    assert trajectory(1, "10") == [1, 2, 1]
    with pytest.raises(ArithmeticError):
        trajectory(1, "0")


def test_window_checks_interior_and_entrance() -> None:
    assert "10" in prehistories(4, 2, 1)
    assert trajectory(5, "10") == [5, 8, 4]
    assert "10" not in prehistories(4, 2, 1, 5)
    assert prehistories(2, 1, 0, 3) == {}
    assert prehistories(4, 0, 0, 3) == {}


def test_exhaustive_small_forward_inverse() -> None:
    for terminal in range(1, 9):
        for length in range(5):
            for weight in range(length + 1):
                expected = {}
                for entrance in range(1, 2**length * terminal + 1):
                    value, bits = entrance, ""
                    for _ in range(length):
                        bit = value % 2
                        bits += str(bit)
                        value = (3 * value + 1) // 2 if bit else value // 2
                    if value == terminal and bits.count("1") == weight:
                        expected[bits] = entrance
                assert prehistories(terminal, length, weight) == expected


def test_prior_modulus_and_formula_controls() -> None:
    family = {"a": 2, "b": 5, "c": 8, "d": 4}
    assert filter_entrances(family, 2, 3, lambda w: w != "b") == {"a": 2, "c": 8}
    assert filter_entrances(family, 0, 1, lambda _: True) == family
    assert filter_entrances(family, 0, 1, lambda _: False) == {}
    assert list(fixed_words(3, 1)) == ["100", "010", "001"]
    assert envelope_contains(1, 1, 2, 1, 2)
    assert not envelope_contains(1, 2, 2, 1, 2)
