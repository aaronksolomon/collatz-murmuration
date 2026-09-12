"""Small fixed-word fixtures for exact numerator-lift enumeration."""

from itertools import combinations

import pytest

from tools.probe_tra_dense import decode_lift, dense_pair, lift_candidates, numerator_bounds, order_interval
from tools.probe_tra_order import excursions, incoming_less
from tools.probe_tra_sync import numerator


def fixed_words(length: int, weight: int):
    for positions in combinations(range(length), weight):
        chosen = set(positions)
        yield "".join(str(int(i in chosen)) for i in range(length))


def test_lift_enumeration_equals_complete_small_fixed_word_fibers() -> None:
    for length in range(8):
        for weight in range(length + 1):
            words = list(fixed_words(length, weight))
            for surplus in (0, 1):
                modulus = 3 ** (weight + surplus)
                expected = {}
                for word in words:
                    rho = numerator(word)
                    expected.setdefault(rho % modulus, {})[word] = rho
                for residue in range(modulus):
                    actual = {}
                    for value in lift_candidates(length, weight, surplus, residue):
                        decoded = decode_lift(value, length, weight)
                        if decoded.retained:
                            assert decoded.word not in actual
                            actual[decoded.word] = value
                    assert actual == expected.get(residue, {})


def test_formal_zero_empty_word_and_constant_compositions() -> None:
    for length in range(8):
        decoded = decode_lift(0, length, 0)
        assert decoded.retained and decoded.dyadic_residue == 0 and decoded.word == "0" * length
        assert list(lift_candidates(length, 0, 0, 0)) == [0]
        assert list(lift_candidates(length, 0, 1, 1)) == []
        ones = "1" * length
        rho = 3**length - 2**length
        assert numerator_bounds(length, length) == (rho, rho)
        assert decode_lift(rho, length, length).word == ones
        assert decode_lift(rho, length, length).retained


def test_exact_integer_numerator_check_is_not_just_a_weight_check() -> None:
    witnessed = False
    for length in range(1, 8):
        for weight in range(length + 1):
            lower, upper = numerator_bounds(length, weight)
            for value in range(lower, upper + 1):
                decoded = decode_lift(value, length, weight)
                if decoded.weight == weight and decoded.numerator != value:
                    witnessed = True
                    assert not decoded.retained
    assert witnessed


def test_dense_base_pair_is_a_complete_two_excursion_cover() -> None:
    lower, upper = dense_pair(0)
    assert (lower, upper) == ("1001100", "0100101")
    assert (numerator(lower), numerator(upper)) == (49, 130)
    assert incoming_less(lower, upper) and excursions(lower, upper) == 2
    for surplus in (0, 1):
        fiber = []
        for value in lift_candidates(7, 3, surplus, numerator(lower)):
            decoded = decode_lift(value, 7, 3)
            if decoded.retained:
                fiber.append(decoded.word)
        assert {word for word in fiber if order_interval(word, lower, upper)} == {lower, upper}
        assert all(len(word) == 7 and word.count("1") == 3 for word in fiber)


def test_order_and_arity_are_distinct_from_target_interval_membership() -> None:
    assert incoming_less("101010", "100110")
    assert excursions("101010", "100110") == 1
    assert incoming_less("101010", "010101")
    assert excursions("101010", "010101") == 3
    assert incoming_less("101010", "001110")
    assert excursions("101010", "001110") == 1
    assert not order_interval("001110", "101010", "010101")


def test_invalid_domains() -> None:
    with pytest.raises(ValueError):
        numerator_bounds(2, 3)
    with pytest.raises(ValueError):
        lift_candidates(2, 1, -1, 0)
    with pytest.raises(ValueError):
        decode_lift(-1, 2, 1)
    with pytest.raises(ValueError):
        dense_pair(-1)
