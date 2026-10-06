import math

import pytest

from collatz.math_utils import (
    are_relatively_prime,
    base3,
    binp,
    delta,
    div2,
    divn,
    even,
    isPow3,
    log3,
    odd,
    parity,
    primefactors,
)


def test_parity_helpers() -> None:
    assert even(8)
    assert not even(9)
    assert odd(9)
    assert not odd(8)
    assert parity(10) == 0
    assert parity(11) == 1


def test_division_helpers_reduce_and_count_factors() -> None:
    assert divn(81, 3) == 1
    assert divn(72, 3, count=True) == (8, 2)
    assert div2(24, count=True) == (3, 3)
    assert div2(7, count=True) == (7, 0)


def test_base_representations() -> None:
    assert binp(13) == "1101"
    assert base3(0) == "0"
    assert base3(10) == "101"
    assert base3(26) == "222"


def test_sequence_math_helpers() -> None:
    assert delta([1, 4, 9, 16]) == [3, 5, 7]
    assert primefactors(84) == [(2, 2), (3, 1), (7, 1)]
    assert isPow3(27)
    assert not isPow3(28)
    assert are_relatively_prime([3, 5], 8)
    assert not are_relatively_prime([2, 5], 8)


@pytest.mark.parametrize(
    ("value", "offset", "expected"),
    [
        (1, 1, 0),
        (28, 1, 3),
        (-26, 1, -3),
    ],
)
def test_log3_with_offset(value: int, offset: int, expected: int) -> None:
    assert math.isclose(log3(value, offset=offset), expected)
