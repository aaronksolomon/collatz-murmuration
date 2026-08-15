"""Focused tests for the CCA selected-factor multi-O construction probe."""

from __future__ import annotations

import math

from tools.probe_apery_split_cover import classify_profile, factor_denominator, row_denominator
from tools.probe_cca_multi_off import (
    FactorTarget,
    build_reachability,
    heights_to_bridge,
    iter_synchronized_heights,
    minimum_factor_target,
    nontrivial_irreducible_factors,
    product_shape,
    scalar_lift,
    term_vectors,
)


def test_u27_minimum_pair_product_is_the_targeted_small_state_space() -> None:
    targets = (minimum_factor_target(27, 5), minimum_factor_target(27, 47))

    assert [(target.binary_degree, target.ternary_degree) for target in targets] == [(2, 1), (2, 1)]
    assert product_shape(targets) == (5, 5, 5, 47, 47, 47)
    assert math.prod(product_shape(targets)) == 12_977_875


def test_ramified_distinguished_factor_is_removed() -> None:
    # Since 5 divides 30, U_30 contains X-1 with multiplicity. It is diagonal,
    # not a valid off-root target, and must not appear in this factor list.
    factors = nontrivial_irreducible_factors(30, 5)

    assert (4, 1) not in factors
    assert factors[0] == (1, 1)


def test_threshold_dp_reconstructs_the_known_u10_off_witness() -> None:
    target = FactorTarget(
        prime=17,
        binary_factor=(1, 1),
        ternary_factor=(1, 10, 1),
    )
    shape = product_shape((target,))
    terms = term_vectors(10, (target,))
    history = build_reachability(10, shape, terms)

    heights = next(iter_synchronized_heights(10, shape, terms, history))
    bridge = heights_to_bridge(heights)
    factors = factor_denominator(row_denominator(10, 9))
    _exponents, local = classify_profile(10, 9, bridge, factors)
    at_17 = next(profile for profile in local if profile.prime == 17)

    assert heights == (0, 1, 3, 5, 4, 3, 2, 1, 0, 0)
    assert bridge == (0, 0, 0, 1, 2, 3, 4, 5, 3, 1, 0)
    assert at_17.off_saturated
    assert scalar_lift(10, heights) % 17 != 0


def test_progress_callback_can_stop_at_a_durable_transition() -> None:
    target = FactorTarget(prime=17, binary_factor=(1, 1), ternary_factor=(1, 10, 1))
    shape = product_shape((target,))
    terms = term_vectors(10, (target,))
    calls: list[dict[str, int]] = []

    def stop(payload: dict[str, int]) -> bool:
        calls.append(payload)
        return True

    try:
        build_reachability(10, shape, terms, stop)
    except InterruptedError:
        pass
    else:
        raise AssertionError("progress-requested stop was ignored")

    assert calls == [
        {
            "layer": 0,
            "height": 0,
            "maximum_height": 9,
            "new_states": 1,
            "next_states": 1,
            "product_states": 4913,
        }
    ]


def test_u27_constructed_profile_has_two_distinct_off_primes() -> None:
    bridge = (
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        2,
        2,
        2,
        1,
        2,
        3,
        4,
        5,
        4,
        2,
        3,
        4,
        3,
        4,
        0,
    )
    factors = factor_denominator(row_denominator(27, 26))
    _exponents, local = classify_profile(27, 26, bridge, factors)
    by_prime = {profile.prime: profile for profile in local}

    assert (by_prime[5].binary_gcd_degree, by_prime[5].ternary_gcd_degree) == (2, 1)
    assert (by_prime[47].binary_gcd_degree, by_prime[47].ternary_gcd_degree) == (2, 1)
    assert by_prime[5].off_saturated
    assert by_prime[47].off_saturated
    assert not by_prime[38_296_058_115_983].paired
