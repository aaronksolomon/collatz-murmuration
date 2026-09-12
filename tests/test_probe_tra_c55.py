"""Independent small-word and canonical-prefix checks."""

from fractions import Fraction
from itertools import product

from tools.probe_tra_c55 import envelope, explicit_pair, minimal_tail
from tools.probe_tra_sync import numerator


def test_decoder_exhaustive_small_words():
    for length in range(1, 8):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            decoded, _, _ = minimal_tail(numerator(word), word.count("1"))
            assert decoded == word.rstrip("0")
    for weight in range(1, 4):
        for target in range(1, 40):
            expected = [
                "".join(bits).rstrip("0")
                for bits in product("01", repeat=target.bit_length())
                if bits.count("1") == weight and numerator("".join(bits)) == target
            ]
            actual, _, _ = minimal_tail(target, weight)
            assert actual == (expected[0] if expected else None)


def test_envelopes_against_direct_prefix_walk():
    for rank in (2, 3, 8):
        for word in explicit_pair(rank):
            pieces = envelope(word)
            assert pieces[0][0] == Fraction(3, 2)
            assert pieces[-1][1] == 2
            assert all(a[1] == b[0] for a, b in zip(pieces, pieces[1:]))
            for slope in (Fraction(3, 2), Fraction(8, 5), Fraction(5, 3), Fraction(7, 4), Fraction(2)):
                # The end after the last one is a separate automatic endpoint.
                last_one = word.rfind("1")
                need = max(Fraction(0), *(j - slope * word[:j].count("1") for j in range(last_one + 1)))
                for lo, hi, intercept, gradient in pieces:
                    if lo <= slope <= hi:
                        assert intercept + gradient * slope == need
