"""Canonical thresholds checked by full integer prefix walks."""

from fractions import Fraction

from tools.probe_tra_c55 import envelope, explicit_pair
from tools.probe_tra_c55_ceil import pair, physical_sample, threshold, threshold_cells, value


def test_control_and_late_composition():
    assert pair(2, 5)[:2] == explicit_pair(2)
    lower, upper, minimum = pair(2, 146)
    assert minimum == 80
    assert len(lower) == len(upper) == 239
    assert lower.count("1") == upper.count("1") == 153


def test_threshold_against_complete_prefix_inequalities():
    for m in (5, 14, 15, 146):
        lower, upper, minimum = pair(2, m)
        base = len(lower) - minimum
        for word in (lower, upper):
            for x in (Fraction(3, 2), Fraction(8, 5), Fraction(5, 3), Fraction(2)):
                required = threshold(word, x, base, minimum)
                for slack in (required - 1, required, required + 1):
                    if slack < minimum:
                        continue
                    padded = word + "0" * (slack - minimum)
                    headroom = x.denominator * len(padded) - x.numerator * padded.count("1")
                    ones, walk_max = 0, 0
                    for length, bit in enumerate(padded, 1):
                        ones += int(bit)
                        walk_max = max(walk_max, x.denominator * length - x.numerator * ones)
                    assert (walk_max <= headroom) == (slack >= required)


def test_integer_rounding_endpoints_and_open_cells():
    pieces = [(Fraction(3, 2), Fraction(2), 0, 0)]
    cells = threshold_cells(pieces, pieces, 3, 0)
    assert ("point", Fraction(5, 3), Fraction(5, 3)) in cells
    for word in pair(2, 14)[:2]:
        pieces = envelope(word)
        for kind, lo, hi in threshold_cells(pieces, pieces, word.count("1"), 27):
            if kind == "open":
                a, b = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
                from math import ceil

                assert ceil(a * word.count("1") - 27 + value(pieces, a)) == ceil(
                    b * word.count("1") - 27 + value(pieces, b)
                )
    assert physical_sample("point", Fraction(3, 2), Fraction(3, 2)) is None
    assert physical_sample("open", Fraction(3, 2), Fraction(8, 5)) is not None
