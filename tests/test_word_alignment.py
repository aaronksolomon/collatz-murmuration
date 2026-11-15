from fractions import Fraction
from itertools import combinations

import pytest

from collatz.word_alignment import edit_diagnostic, placement, replay


def test_all_small_words_against_direct_native_parity_and_lifts():
    for positions in combinations(range(8), 5):
        word = "".join(str(int(i in positions)) for i in range(8))
        p = placement(word)
        values, _ = replay(p)
        native = []
        for x in range(3, 3 * 256):
            y = x
            bits = ""
            for _ in range(8):
                bits += str(y % 2)
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            if bits == word:
                native.append((Fraction(abs(y - x), x), x))
        assert p.start == min(native)[1]
        assert values[-1] == p.end
        assert p.metrics()["p_end"] is not None


def test_first_disagreement_and_exact_near_return():
    a, b = placement("11111000"), placement("11110100")
    assert edit_diagnostic(a, b)["first_changed"] == 4
    assert a.numerator != b.numerator
    # The 5 -> 8 -> 4 -> 2 segment has root 1, not a close cycle.
    p = placement("100")
    assert p.start == 5 and p.end == 2
    assert p.relative_error == Fraction(3, 5)


def test_underflow_does_not_destroy_exact_comparison():
    a = placement("10" * 1200 + "1" * 100)
    assert a.metrics()["bonus_underflow"]
    assert a.relative_error > 0
    with pytest.raises(ValueError):
        placement("111")
