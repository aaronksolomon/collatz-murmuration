"""Tests for the sampled large-n ordinal RLL probe."""

import math
import random

from tools.probe_rll_ordinal_large_n import (
    LargeWord,
    near_critical_mixed_z,
    near_critical_z,
    ordinal_exchange_passes,
)


def test_near_critical_row_has_positive_denominator() -> None:
    for u in (8, 16, 32):
        z = near_critical_z(u)

        assert 2 ** (u + z) > 3**u
        assert z == 1 or 2 ** (u + z - 1) <= 3**u


def test_near_critical_mixed_row_is_first_noncoprime_choice() -> None:
    for u, expected_z in ((32, 20), (64, 38), (128, 76)):
        z = near_critical_mixed_z(u)

        assert z == expected_z
        assert math.gcd(u, z) > 1
        assert all(math.gcd(u, prior) == 1 for prior in range(near_critical_z(u), z))


def test_known_weak_ordinal_failure_is_detected() -> None:
    x = LargeWord((0, 1, 0, 1, 1), 319, 0, True, "test")
    y = LargeWord((1, 0, 1, 0, 1), 319, 0, True, "test")

    passes, failure = ordinal_exchange_passes(x, y, 1, 0)

    assert not passes
    assert failure.r_x_exchange == 283
    assert failure.r_y_exchange == 319
    assert failure.unavoidable_loss == 36


def test_random_is_reproducible_for_sampling_contract() -> None:
    first = random.Random(17)
    second = random.Random(17)

    assert first.sample(range(20), 4) == second.sample(range(20), 4)
