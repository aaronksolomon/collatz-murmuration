from fractions import Fraction

import pytest

from tools.probe_tra_segment import direct_max, envelope, rank_table, score


def test_exact_scores():
    assert score(1, 1) == Fraction(4, 3)
    assert score(2, 2) == Fraction(28, 15)
    assert score(3, 0) == Fraction(1, 8)
    with pytest.raises(ValueError):
        score(2, 3)


@pytest.mark.parametrize("word", ["1", "0", "101", "11010", "1110001", "110110101101101011010"])
def test_envelope(word):
    tables = rank_table(len(word))
    _, length, ones = envelope(word, tables)
    assert score(length, ones) == direct_max(word)
    rotated = word[1:] + word[:1]
    _, length2, ones2 = envelope(rotated, tables)
    assert score(length2, ones2) == score(length, ones)
