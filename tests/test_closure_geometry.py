"""Independent small exact checks for the explanatory models, not a census."""

from fractions import Fraction

import pytest

from collatz.closure_geometry import (
    address,
    band_cells,
    branch_path,
    cnr4_start,
    cnr5_scale,
    cnr5_start,
    fragment_envelopes,
    mechanical_word,
    native_path,
    nearest_native_lift,
    precision,
    prefix_lifts,
    rational_cycle,
    split_integer_pieces,
)


def test_address_predicts_actual_parities_and_rational_closure():
    word = "11101010"
    r, modulus = address(word)
    for start in [r, r + modulus]:
        x = start
        for bit in word:
            assert x % 2 == int(bit)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        assert branch_path(word, start)[-1] == x
    profile = rational_cycle(word)
    assert profile[0] == profile[-1]
    assert profile[0].denominator > 1


def test_complete_native_family_and_censored_window():
    start = cnr4_start(2)
    full = native_path(start)
    assert start == 113
    assert full.exhausted and full.closest == (3, 15)
    assert native_path(start, 2).closest == (2, 28)
    assert not native_path(start, 2).exhausted
    later = native_path(cnr5_start(5))
    assert later.exhausted and later.closest[0] == 8
    assert later.values[8] == 2 ** (81 + 5 - 8)
    assert precision(113, 0) == (None, None)
    assert precision(113, 1)[1] == 1
    assert precision(113, 226)[1] < 0


def test_band_cells_against_direct_integer_transitions():
    m, depth = 127, 3
    cells = band_cells(m, depth)
    assert len(cells) <= depth + 1
    assert cells[0].lo == m and cells[-1].hi == 2 * m
    assert all(a.hi == b.lo for a, b in zip(cells, cells[1:]))
    predicted = {x for cell in cells for x in cell.eligible()}
    actual = set()
    for start in range(m, 2 * m):
        if start % 2 == 0 or start % 3 == 0:
            continue
        x, inside = start, True
        for _ in range(depth):
            x = 3 * x + 1
            while x % 2 == 0:
                x //= 2
            inside = inside and m <= x < 2 * m
        if inside:
            actual.add(start)
    assert predicted == actual
    images = sorted(cell.image for cell in cells)
    assert all(a[1] <= b[0] for a, b in zip(images, images[1:]))
    assert sum(hi - lo for lo, hi in images) <= m


def test_joint_envelopes_and_unpaid_seams():
    ua, _, err = fragment_envelopes(18, 12)
    assert ua < 5476 - err
    _, ub, err = fragment_envelopes(19, 11)
    assert ub < 4980 - err
    ua, ub, _ = fragment_envelopes(19, 12)
    assert ua > 5476 and ub > 4980
    pieces = split_integer_pieces("11101010", 4)
    assert all(x.denominator == 1 for piece in pieces for x in piece)
    assert pieces[0][-1] != pieces[1][0] or pieces[1][-1] != pieces[0][0]


def test_huge_family_uses_short_scale_arithmetic():
    small = cnr5_scale(8, 5)
    start = cnr5_start(5)
    p, q = precision(start, abs(2**78 - start))
    assert small["P"] == pytest.approx(p, abs=1e-12)
    assert small["Q"] == pytest.approx(q, abs=1e-12)
    huge = cnr5_scale(485, 306)
    assert huge["B"] > 1e140 and huge["Q"] < 1e-140
    assert small["P_lo"] <= small["P_hi"]
    with pytest.raises(ValueError):
        cnr5_scale(9, 5)
    with pytest.raises(ValueError):
        band_cells(127, 1000)
    assert branch_path("10", Fraction(1))[-1] == 1


def test_long_word_native_history_and_prefix_nesting():
    word = mechanical_word()
    assert len(word) == 100 and word.count("1") == 63
    root = rational_cycle(word)[0]
    starts = prefix_lifts(word)
    errors = [abs(x - root) for x in starts]
    assert all(a <= b for a, b in zip(errors, errors[1:]))
    assert 148 < root < 149
    assert starts[-1] == 171791690913508149977472195579
    x = starts[-1]
    for bit in word:
        assert x % 2 == int(bit)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    assert x == branch_path(word, starts[-1])[-1]
    assert Fraction(97, 1000) < Fraction(abs(x - starts[-1]), starts[-1]) < Fraction(98, 1000)


def test_nearest_lift_against_small_complete_neighborhood():
    target = Fraction(149, 3)
    word = "11101010"
    for k in range(1, len(word) + 1):
        native = [x for x in range(1, 1024) if native_path(x, k).word.startswith(word[:k])]
        # Direct branch-parity iteration, independent of the address formula.
        expected = min(native, key=lambda x: (abs(x - target), x))
        assert nearest_native_lift(word[:k], target) == expected
