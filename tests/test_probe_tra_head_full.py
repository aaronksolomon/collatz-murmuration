"""Independent small-word controls for the complete fixed-carry head class."""

from fractions import Fraction
from itertools import combinations

import pytest

from tools.probe_tra_c55_ceil import pair
from tools.probe_tra_head import positions
from tools.probe_tra_head_full import admitted_head, cost_data, decode_head, head_lifts, head_target, ternary_precision
from tools.probe_tra_sync import numerator


def test_exact_head_target():
    for k in (2, 4, 12):
        core = "101" * k + "1001100"
        assert head_target(k) == numerator(core) - 55 * 2 ** len(core)
        _, old, _ = pair(k, 5)
        assert numerator(old[: 3 * k + 10]) - head_target(k) == 441 * 3 ** (2 * k + 3)


def test_full_head_enumerator_against_all_rank_two_words():
    k, length, weight = 2, 16, 7
    lower = positions("101" * k + "1001100")
    expected = set()
    for chosen in combinations(range(length), weight):
        if any(p < a for p, a in zip(chosen, lower)):
            continue
        chosen_set = set(chosen)
        word = "".join("1" if i in chosen_set else "0" for i in range(length))
        if (numerator(word) - head_target(k)) % 3**weight == 0:
            expected.add(word)
    actual = set()
    for value in head_lifts(k):
        word = decode_head(value, k)
        if word is not None and admitted_head(k, value, word) is not None:
            actual.add(word)
    assert actual == expected
    for surplus in range(7):
        assert {v for v in head_lifts(k) if (v - head_target(k)) % 3 ** (weight + surplus) == 0} == set(
            head_lifts(k, surplus)
        )


def test_cost_separation_and_independent_full_walk():
    for k in (2, 4, 12):
        for m in (5, 14, 15, 146):
            _, old, _ = pair(k, m)
            for x in (Fraction(65, 41), Fraction(5, 3), Fraction(19, 10)):
                cost = cost_data(k, m, x, old[: 3 * k + 10])
                assert cost["best_slack"] >= cost["floor"] >= cost["tail_slack"]
                assert cost["tail_slack"] >= cost["min_padding"] + 1
    assert (
        cost_data(4, 5, Fraction(19, 10), pair(4, 5)[1][:22])["tail_slack"]
        == cost_data(12, 5, Fraction(19, 10), pair(12, 5)[1][:46])["tail_slack"]
    )


def test_precision_and_invalid_domains():
    assert [ternary_precision(n) for n in (392, 399, 441, 369)] == [0, 1, 2, 2]
    with pytest.raises(ValueError):
        head_target(1)
    with pytest.raises(ValueError):
        head_lifts(2, -1)
    with pytest.raises(ValueError):
        ternary_precision(0)
