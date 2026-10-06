"""Exact unit controls for the finite dense-window reduction."""

import pytest

from tools.probe_tra_dense import dense_pair
from tools.probe_tra_hidden import trajectory
from tools.probe_tra_window import actual_path, canonical_failure, padding_cap, terminal_parameters, union_roots


def test_dense_parameter_and_peak_identities() -> None:
    for rank in (1, 2, 3):
        for padding in (0, 1, 6):
            values = terminal_parameters(rank, padding, 10**10)
            j = values.start
            word = dense_pair(rank)[0] + "0" * padding
            entrance = 2 ** (3 * rank + 2) * j - 7
            states = trajectory(entrance, word)
            assert states[-1] == (3 ** (2 * rank + 3) * j - 35) // 2 ** (padding + 5)
            assert states[3 * rank + 1] == 6 * 9**rank * j - 10
            assert max(states) == 6 * 9**rank * j - 10
            assert actual_path(entrance, len(word)) == (word, states)


def test_parameter_progression_matches_divisibility() -> None:
    rank, padding, upper = 1, 0, 10000
    expected = [j for j in range(1, (upper + 10) // 54 + 1) if (243 * j - 35) % 32 == 0]
    assert list(terminal_parameters(rank, padding, upper)) == expected
    assert not list(terminal_parameters(rank, padding, 1))


def test_padding_cap_includes_both_critical_overshoots() -> None:
    # Pure type arithmetic; not a physical-row search.
    cap, types = padding_cap(24, 15, 1, 1, 18)
    assert types == [9, 10] and cap == 4
    assert padding_cap(10, 5, 1, 0, 8) == (-1, [])


def test_canonical_and_observed_union_controls() -> None:
    assert canonical_failure("10100") is None
    assert canonical_failure("00101") == 1
    assert union_roots("10100", 3, 4) == [0]
    assert union_roots("10100", 4, 4) == [0, 1]


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        actual_path(0, 3)
    with pytest.raises(ValueError):
        terminal_parameters(0, 0, 10)
    with pytest.raises(ValueError):
        union_roots("10100", 5, 4)
