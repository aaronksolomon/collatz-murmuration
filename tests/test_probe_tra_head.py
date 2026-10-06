"""Independent small-domain checks of the complete head-fiber connector."""

from fractions import Fraction
from itertools import product

import pytest

from tools.probe_tra_c55_ceil import direct_need, pair
from tools.probe_tra_head import (
    controls,
    demand_numerator,
    head_code,
    head_domain,
    positions,
    replace_head,
    target,
)
from tools.probe_tra_sync import numerator


def test_new_return_controls():
    controls()


def test_complete_domain_against_binary_masks():
    for lower, stop in (((0, 2), 9), ((0, 2, 3), 9), ((0, 2, 3, 5), 10)):
        expected = set()
        for bits in product("01", repeat=stop):
            if bits.count("1") == len(lower):
                p = positions("".join(bits))
                if all(x >= a for x, a in zip(p, lower)):
                    expected.add(p)
        assert {p for _, p in head_domain(lower, stop)} == expected


def test_reduced_residue_equals_full_numerator_at_every_surplus():
    lower, old, _ = pair(3, 5)
    for r in (2, 3, 4):
        a, b = positions(lower), positions(old)
        for _, p in head_domain(a[:r], b[r]):
            word = replace_head(old, p)
            assert numerator(word) - numerator(lower) == 3 ** (word.count("1") - r) * (
                head_code(p) - head_code(b[:r]) + 441 * 3**r
            )
            for s in range(4):
                assert (head_code(p) % 3 ** (r + s) == target(b[:r], s)) == (
                    (numerator(word) - numerator(lower)) % 3 ** (word.count("1") + s) == 0
                )


def test_canonical_minimum_decomposition():
    lower, old, _ = pair(3, 5)
    a, b = positions(lower), positions(old)
    for _, p in head_domain(a[:2], b[2]):
        word = replace_head(old, p)
        for x in (Fraction(8, 5), Fraction(7, 4)):
            reduced = max(demand_numerator(p, x), demand_numerator(b[2:], x, 2))
            assert Fraction(reduced, x.denominator) == direct_need(word, x)
            # Direct complete prefix walks include the implicit terminal facet.
            height = x.denominator * len(word) - x.numerator * word.count("1")
            ones = 0
            walk = 0
            for length, bit in enumerate(word, 1):
                ones += int(bit)
                walk = max(walk, x.denominator * length - x.numerator * ones)
            assert (reduced <= height) == (walk <= height)


def test_invalid_inputs():
    with pytest.raises(ValueError):
        head_code((2, 2))
    with pytest.raises(ValueError):
        list(head_domain((0, 2), 2))
    with pytest.raises(ValueError):
        replace_head("10101", (0, 4))
    with pytest.raises(ValueError):
        target((0, 2), -1)


def test_four_position_identity_and_envelope():
    for k in (4, 5, 8):
        for m in (5, 14, 15, 146):
            lower, old, _ = pair(k, m)
            changed = replace_head(old, (3, 5, 8, 9))
            assert changed.startswith("000101001100" + "101" * (k - 4) + "1001101111")
            assert numerator(changed) - numerator(lower) == 369 * 3 ** lower.count("1")
            for x in (Fraction(8, 5), Fraction(5, 3), Fraction(19, 10)):
                fixed = Fraction(demand_numerator(positions(old)[4:], x, 4), x.denominator)
                assert direct_need(changed, x) == max(8 - 2 * x, fixed)
                assert direct_need(old, x) == max(8 - x, fixed)
