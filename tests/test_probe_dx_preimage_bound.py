import itertools
from collections import Counter
from fractions import Fraction

from tools.probe_dx_preimage_bound import crossings, tail_bound


def test_first_crossing_counts_against_exhaustive_words():
    expected = {b: Counter() for b in range(1, 13)}
    for b in expected:
        for word in itertools.product((0, 1), repeat=b):
            q = 0
            for j, bit in enumerate(word, 1):
                q += bit
                if 3**q > 2**j:
                    if j == b:
                        expected[b][q] += 1
                        forward = tuple(reversed(word))
                        assert all(3 ** sum(forward[:k]) > 2**k for k in range(1, b + 1))
                    break
    for b, hits, live in crossings(12):
        assert hits == expected[b]
        assert all(3**q <= 2**b for q in live)


def test_tail_majorant_and_mass_are_positive():
    assert tail_bound(1024) < Fraction(1, 10**12)
    assert sum(Fraction(v, 3**q) for _, hits, _ in crossings(3) for q, v in hits.items()) == Fraction(4, 9)
