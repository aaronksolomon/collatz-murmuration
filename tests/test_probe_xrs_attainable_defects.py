from __future__ import annotations

from tools.probe_xrs_attainable_defects import (
    enumerate_segment,
    integer_box_zero,
    mechanical_increments,
    numerator,
    word_from_gaps,
)


def test_word_numerator_and_mechanical_increments() -> None:
    assert mechanical_increments(3, 2) == (0, 1, 1)
    assert word_from_gaps((0, 1, 1)) == "11010"
    assert numerator("11010") == 23


def test_small_full_legal_channel() -> None:
    channel = enumerate_segment(mechanical_increments(3, 2), start_height=0, end_height=0)
    assert sum(value.count for value in channel.values()) == 2
    assert {value.heights for value in channel.values()} == {
        (0, 0, 0, 0),
        (0, 0, 1, 0),
    }


def test_integer_box_zero_solver() -> None:
    assert integer_box_zero((-4, 5), (-8, 3), 3, 4) == (0, 0)
    assert integer_box_zero((1, 3), (1, 4), 3, 4) is None
