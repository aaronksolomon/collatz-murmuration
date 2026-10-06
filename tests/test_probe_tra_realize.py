"""Canonical maximum-walk gauge and partial-prefix controls."""

from math import gcd

from tools.probe_tra_hidden import fixed_words, prehistories
from tools.probe_tra_realize import canonical_prefix


def test_canonical_gauge_matches_gap_inequalities() -> None:
    for n in range(3, 10):
        for u in range(n // 2 + 1, n):
            if gcd(n, u) != 1:
                continue
            for word in fixed_words(n, u):
                positions = [j for j, bit in enumerate(word) if bit == "1"]
                expected = all(j <= t * n // u for t, j in enumerate(positions))
                assert canonical_prefix(word, n, u) == expected
                rotations = [word[j:] + word[:j] for j in range(n)]
                assert sum(canonical_prefix(w, n, u) for w in rotations) == 1


def test_prefix_filter_is_not_minimum_state_rooting() -> None:
    assert not canonical_prefix("0", 21, 13)
    assert canonical_prefix("111101011", 21, 13)


def test_early_suffix_pruning_equals_terminal_prior() -> None:
    for n, u, prefix in [(8, 5, "111"), (8, 5, "1101"), (5, 3, "11")]:
        for x in range(1, 30):
            n_hidden, u_hidden = n - len(prefix), u - prefix.count("1")
            full = prehistories(x, n_hidden, u_hidden)
            expected = {h: v for h, v in full.items() if canonical_prefix(prefix + h, n, u)}
            assert prehistories(x, n_hidden, u_hidden, admit_suffix=lambda d, b: u * d >= n * b) == expected
