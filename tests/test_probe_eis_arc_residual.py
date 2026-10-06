from __future__ import annotations

import itertools

from tools.probe_eis_arc_residual import (
    _extreme,
    arc_census,
    arc_overlap,
    count_mod_less,
    floor_sum,
    wrapped_witness,
)


def test_floor_sum_matches_direct_sum() -> None:
    for count, modulus, multiplier, offset in itertools.product(range(8), range(1, 8), range(8), range(8)):
        expected = sum((multiplier * index + offset) // modulus for index in range(count))
        assert floor_sum(count, modulus, multiplier, offset) == expected


def test_modular_less_matches_direct_count() -> None:
    for count, modulus, multiplier, offset in itertools.product(range(8), range(1, 8), range(8), range(8)):
        for bound in range(modulus + 1):
            expected = sum((multiplier * index + offset) % modulus < bound for index in range(count))
            assert count_mod_less(count, modulus, multiplier, offset, bound) == expected


def test_arc_overlap_matches_exhaustive_box() -> None:
    for determinant in (5, 7, 11, 13):
        for ell in range(1, 4):
            for ones in range(ell + 1):
                for radius in range((determinant - 1) // 2 + 1):
                    expected = sum(
                        (3**ones * x - 2**ell * y) % determinant == 0
                        for x in range(-radius, radius + 1)
                        for y in range(-radius, radius + 1)
                    )
                    actual, _ = arc_overlap(ell, ones, determinant, radius)
                    assert actual == expected


def test_wrapped_witness_is_exact_when_returned() -> None:
    witness = wrapped_witness(2, 2, 13, 4)
    assert witness is not None
    m, x, y = witness
    assert m != 0
    assert abs(x) <= 4 and abs(y) <= 4
    assert 9 * x - 4 * y == m * 13


def test_arc_census_and_extremes() -> None:
    census = arc_census((1, 0, 1, 0))
    assert sum(census.values()) == 6
    assert _extreme((1, 2, 1)) == "unique_low"
    assert _extreme((-1, -2, -1)) == "unique_high"
    assert _extreme((0, 1, -1)) == "absorbed"
