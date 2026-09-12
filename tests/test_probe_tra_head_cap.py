"""Canonical cap and rank-extension theorem controls."""

from fractions import Fraction
from itertools import combinations

import pytest

from tools.probe_tra_c55_ceil import direct_need, pair
from tools.probe_tra_head import head_code, positions
from tools.probe_tra_head_cap import CONNECTOR, affordable_lifts, canonical_position_maxima, extend_head, floor_budget
from tools.probe_tra_head_full import admitted_head, decode_head, head_target
from tools.probe_tra_sync import numerator


def test_canonical_numerator_maximum_against_small_words():
    k, x = 2, Fraction(8, 5)
    lower = positions("1011011001100")
    for budget in (Fraction(0), Fraction(4), Fraction(6), Fraction(8)):
        values = []
        for chosen in combinations(range(16), 7):
            if all(a <= p <= budget + x * i for i, (a, p) in enumerate(zip(lower, chosen))):
                values.append(head_code(chosen))
        maximum = canonical_position_maxima(k, x, budget)
        assert (maximum is None) == (not values)
        if values:
            assert head_code(maximum) == max(values)


def test_affordable_decoder_matches_full_small_class():
    k, x = 2, Fraction(65, 41)
    _, budget = floor_budget(k, x, 1)
    found = set()
    for value in affordable_lifts(k, x, budget):
        word = decode_head(value, k)
        if word is not None and admitted_head(k, value, word) is not None and direct_need(word, x) <= budget:
            found.add(word)
    expected = set()
    lower = positions("1011011001100")
    for chosen in combinations(range(16), 7):
        if any(p < a for p, a in zip(chosen, lower)):
            continue
        chosen_set = set(chosen)
        word = "".join("1" if i in chosen_set else "0" for i in range(16))
        if (numerator(word) - head_target(k)) % 3**7 == 0 and direct_need(word, x) <= budget:
            expected.add(word)
    assert found == expected


def test_rank_extension_gap_and_exact_plateau():
    for k in (2, 4, 8):
        old = pair(k, 5)[1][: 3 * k + 10]
        initial = old[: -len(CONNECTOR)]
        for steps in (1, 6, 7, 20):
            word = extend_head(old, steps)
            assert numerator(word) - head_target(k + steps) == 441 * 3 ** (2 * (k + steps) + 3)
            for x in (Fraction(65, 41), Fraction(485, 306), Fraction(19, 10)):
                before = direct_need(initial, x)
                inserted = 3 * k + 2 - (2 * k - 3) * x
                last = 3 * (k + steps) + 3 - (2 * (k + steps) - 3) * x
                assert direct_need(word, x) == max(before, inserted, last)
                if steps >= 6:
                    assert direct_need(word, x) == max(before, inserted)


def test_invalid_domains():
    with pytest.raises(ValueError):
        canonical_position_maxima(2, Fraction(1), Fraction(1))
    with pytest.raises(ValueError):
        canonical_position_maxima(2, Fraction(8, 5), Fraction(-1))
    with pytest.raises(ValueError):
        extend_head("101", 2)


def test_fixed_template_cost_periodicity():
    from tools.probe_tra_head_full import cost_data

    old = pair(4, 5)[1][:22]
    corrected = "000101001100" + CONNECTOR
    for x, period, rise in ((Fraction(65, 41), 41, 7), (Fraction(485, 306), 153, 26)):
        for seed in (old, corrected):
            left = cost_data(128, 5, x, extend_head(seed, 124))
            right = cost_data(128 + period, 5, x, extend_head(seed, 124 + period))
            assert right["best_slack"] - left["best_slack"] == rise
            assert right["floor"] - left["floor"] == rise
            assert right["excess"] == left["excess"]
