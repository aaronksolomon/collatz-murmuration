"""Arithmetic and independent-checker fixtures for CE-01; no research traces."""

from __future__ import annotations

from tools import check_ce01_head as checker
from tools import probe_ce01_head as probe


def test_exceptional_roots_are_exact_complete_progression() -> None:
    actual = probe.exceptional_roots()
    assert actual == checker.roots()
    assert len(actual) == 32 and len(set(actual)) == 32
    assert 0 < actual[0] < 2**70 and actual[-1] < 2**75 <= actual[-1] + 2**70
    assert all(right - left == 2**70 for left, right in zip(actual, actual[1:]))


def test_independent_transition_replay_on_toy_orbit() -> None:
    state, odd_count = 3, 0
    expected = [
        (1, 3, 1, 5, 1, 24),
        (2, 5, 1, 8, 2, 48),
        (3, 8, 0, 4, 2, 7),
        (4, 4, 0, 2, 2, -34),
    ]
    for length, before, parity, after, odds, density in expected:
        row, state, odd_count = checker.expected_transition(0, 3, length, state, odd_count)
        assert (
            row["N"],
            row["before"],
            row["parity"],
            row["state"],
            row["A"],
            row["density"],
        ) == (length, before, parity, after, odds, density)
