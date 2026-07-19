import math

from collatz.wall_unification import knight_unit
from tools.probe_two_knight_prime_local import (
    PrimeContext,
    build_row_plans,
    capped_valuation,
    depth_category,
    factor_prime_powers,
    prime_local_cap_records,
)
from tools.probe_two_knight_resultants import RowSpec


def test_factorization_and_capped_valuation() -> None:
    assert factor_prime_powers(1909) == ((23, 1), (83, 1))
    assert capped_valuation(0, 5, 3) == 3
    assert capped_valuation(5**4 * 7, 5, 3) == 3
    assert capped_valuation(5 * 7, 5, 3) == 1
    assert capped_valuation(7, 5, 3) == 0


def test_depth_categories_cover_the_prime_local_cases() -> None:
    assert depth_category(direct=2, shared=2, exponent=2) == "exact_hit"
    assert depth_category(direct=0, shared=0, exponent=2) == "clean_killer"
    assert depth_category(direct=0, shared=1, exponent=2) == "partial_switch_killer"
    assert depth_category(direct=1, shared=2, exponent=2) == "switch_filled"


def test_row_plans_preserve_declared_cap_and_prime_counts() -> None:
    plans = build_row_plans(2, 12)
    assert [(plan.row.n, plan.row.u, plan.cap_count) for plan in plans] == [
        (9, 5, math.comb(4, 4)),
        (11, 6, math.comb(5, 4)),
        (12, 7, math.comb(5, 4)),
    ]
    row_12 = plans[-1]
    assert [(context.prime, context.exponent) for context in row_12.primes] == [
        (23, 1),
        (83, 1),
    ]


def test_known_modulus_switch_is_classified_at_prime_11() -> None:
    row = RowSpec(n=32, u=19, z=13, denominator=(1 << 32) - 3**19)
    unit = knight_unit(row.n, row.u, row.denominator)
    primes = tuple(
        PrimeContext(
            prime=prime,
            exponent=exponent,
            order_two=1,
            order_three=1,
        )
        for prime, exponent in factor_prime_powers(row.denominator)
    )
    cap_record, prime_records, witnesses = prime_local_cap_records(
        row,
        ((1, 1), (10, 11)),
        0,
        primes,
        unit,
    )
    record_11 = next(record for record in prime_records if record["prime"] == 11)
    assert record_11["direct_depth"] == 0
    assert record_11["shared_depth"] == 1
    assert record_11["norm_overcount_depth"] == 1
    assert record_11["category"] == "switch_filled"
    assert cap_record["shared_resultant_divisible_by_D"] == 0
    assert any(witness["prime"] == 11 for witness in witnesses)
