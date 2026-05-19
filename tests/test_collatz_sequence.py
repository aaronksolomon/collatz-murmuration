import importlib

import numpy as np

import collatz.coll_sequence as coll_sequence
from collatz.coll_sequence import (
    array_to_str,
    bin_seq_to_int,
    bin_seq_to_str,
    cyclic_shift,
    find_repeat_array,
    find_repeat_seq,
    find_shift,
    int_seq_parity_ratio,
    int_to_bin_seq,
    int_to_nparray,
    one_ratio,
    parity_seq,
    seq_count_sort,
    str_to_array,
    to_canonical,
)


def test_coll_sequence_import_is_silent(capsys) -> None:
    importlib.reload(coll_sequence)

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""


def test_parity_sequence_and_ratio_helpers() -> None:
    values = [1, 2, 3, 4, 5]

    assert parity_seq(values) == [1, 0, 1, 0, 1]
    assert one_ratio([1, 0, 1, 0]) == 0.5
    assert int_seq_parity_ratio(values) == 0.6
    assert seq_count_sort([0.5, 0.25, 0.5, 0.75]) == [(0.25, 1), (0.5, 2), (0.75, 1)]


def test_binary_sequence_conversions() -> None:
    assert int_to_bin_seq(13) == [1, 1, 0, 1]
    assert bin_seq_to_int([1, 1, 0, 1]) == 13
    assert bin_seq_to_str([1, 0, 1]) == "101"
    np.testing.assert_array_equal(str_to_array("101"), np.array([1, 0, 1]))
    assert array_to_str(np.array([1, 0, 1])) == "101"
    assert array_to_str(np.array([[1, 0], [0, 1]])) == ["10", "01"]
    np.testing.assert_array_equal(int_to_nparray(13, 4), np.array([1, 1, 0, 1]))


def test_cyclic_shift_and_shift_detection() -> None:
    assert cyclic_shift([1, 0, 0], 1) == [0, 1, 0]
    assert cyclic_shift([1, 0, 0], 2) == [0, 0, 1]
    assert find_shift([0, 1, 0], [1, 0, 0]) == 1
    assert find_shift([1, 0], [1, 0, 0]) is None


def test_repeat_detection_helpers() -> None:
    assert find_repeat_seq([1, 0, 1, 0, 1]) == [1, 0]
    assert find_repeat_seq([1, 2, 3, 4]) == []

    repeated, found = find_repeat_array(np.array([1, 0, 1, 0]))
    np.testing.assert_array_equal(repeated, np.array([1, 0]))
    assert found

    repeated, found = find_repeat_array(np.array([1, 0, 0, 1]))
    np.testing.assert_array_equal(repeated, np.array([]))
    assert not found


def test_to_canonical_uses_largest_cyclic_rotation() -> None:
    canonical_int, canonical_array = to_canonical(np.array([0, 1, 1]))

    assert canonical_int == 6
    np.testing.assert_array_equal(canonical_array, np.array([1, 1, 0]))
