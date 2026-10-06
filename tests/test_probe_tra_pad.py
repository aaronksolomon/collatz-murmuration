"""Independent small fixtures for the padding-transfer sieve and cone audit."""

from itertools import combinations

import pytest

from tools.probe_tra_dense import decode_lift, dense_pair, lift_candidates
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_pad import RANKS, classify_lift, escape_branch, padded_pair
from tools.probe_tra_sync import ceil_div, numerator


def words(length: int, weight: int):
    for positions in combinations(range(length), weight):
        chosen = set(positions)
        yield "".join("1" if index in chosen else "0" for index in range(length))


def test_small_complete_fiber_and_upward_cone_match_fixed_words() -> None:
    # Full fixed-word enumeration is confined to these tiny test fixtures.
    for length, weight, lower, upper in ((6, 3, "101010", "010101"), (7, 3, "1001100", "0100101")):
        for surplus in (0, 1):
            modulus = 3 ** (weight + surplus)
            residue = numerator(lower) % modulus
            expected = {word for word in words(length, weight) if numerator(word) % modulus == residue}
            expected_upward = {word for word in expected if incoming_less(lower, word)}
            actual, upward = set(), set()
            for value in lift_candidates(length, weight, surplus, residue):
                decoded = decode_lift(value, length, weight)
                order = classify_lift(decoded, lower, upper)
                if decoded.retained:
                    actual.add(decoded.word)
                    assert order.arity == excursions(lower, decoded.word)
                else:
                    assert (order.upward, order.arity, order.in_interval) == (False, None, False)
                if order.upward:
                    upward.add(decoded.word)
            assert actual == expected
            assert upward == expected_upward


def test_padded_endpoint_formulas_and_order_controls() -> None:
    for rank in RANKS:
        lower, upper = padded_pair(rank)
        raw_lower, raw_upper = dense_pair(rank)
        assert lower == raw_lower + "0" * (2 * rank - 4)
        assert upper == raw_upper + "0" * (2 * rank - 4)
        assert (len(lower), lower.count("1"), len(upper), upper.count("1")) == (
            5 * rank + 3,
            2 * rank + 3,
            5 * rank + 3,
            2 * rank + 3,
        )
        assert numerator(lower) == numerator(raw_lower) == 189 * 9**rank - 140 * 8**rank
        assert numerator(upper) == numerator(raw_upper) == 270 * 9**rank - 140 * 8**rank
        assert numerator(upper) - numerator(lower) == 3 ** (2 * rank + 4)
        assert incoming_less(lower, upper)
        assert excursions(lower, upper) == rank + 2


def test_production_panel_budget_and_exact_endpoint_decoders() -> None:
    assert RANKS == (3, 4, 5, 6)
    assert sum(ceil_div(2 ** (3 * rank), 3) for rank in RANKS) == 99842
    # Endpoint replay only: this test does not enumerate any production fiber.
    for rank in RANKS:
        lower, upper = padded_pair(rank)
        for word in (lower, upper):
            decoded = decode_lift(numerator(word), len(word), word.count("1"))
            assert decoded.retained and decoded.word == word


def test_outside_interval_escape_is_not_discarded() -> None:
    decoded = decode_lift(numerator("001110"), 6, 3)
    order = classify_lift(decoded, "101010", "010101")
    assert decoded.retained
    assert order.upward and order.arity == 1 and not order.in_interval


def test_branches_keep_all_strict_upward_words_and_reject_missing_endpoint() -> None:
    assert escape_branch(1, 5) == "unique_endpoint"
    assert escape_branch(3, 3) == "blocked_le2"
    assert escape_branch(3, 2) == "escape_le2"
    with pytest.raises(ArithmeticError):
        escape_branch(0, None)
    with pytest.raises(ValueError):
        padded_pair(2)
