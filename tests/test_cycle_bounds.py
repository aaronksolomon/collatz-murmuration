from fractions import Fraction

from collatz.cycle_bounds import (
    continued_fraction_prefix_for_interval,
    convergents_and_semiconvergents,
    log2_three_bounds,
)

EXPECTED_LOG2_THREE_PREFIX = (
    1,
    1,
    1,
    2,
    2,
    3,
    1,
    5,
    2,
    23,
    2,
    2,
    1,
    1,
    55,
    1,
    4,
    3,
    1,
    1,
    15,
    1,
    9,
    2,
    5,
)


def test_atanh_bounds_certify_log2_three_prefix_needed_for_cycle_bound() -> None:
    _, _, lambda_lower, lambda_upper = log2_three_bounds(terms=40)

    assert continued_fraction_prefix_for_interval(
        lambda_lower,
        lambda_upper,
        max_terms=len(EXPECTED_LOG2_THREE_PREFIX),
    ) == EXPECTED_LOG2_THREE_PREFIX


def test_direct_envelope_certificate_covers_target_interval() -> None:
    log2_lower, _, lambda_lower, lambda_upper = log2_three_bounds(terms=40)
    target_n = 114_208_327_603

    denominator_lower = Fraction(target_n, 1) / lambda_upper
    denominator_upper = Fraction(target_n, 1) / lambda_lower
    target_u = 72_057_431_990

    assert denominator_lower.numerator // denominator_lower.denominator == target_u
    assert denominator_upper.numerator // denominator_upper.denominator == target_u

    upper_candidates = [
        (numerator, denominator, is_convergent)
        for numerator, denominator, is_convergent in convergents_and_semiconvergents(
            EXPECTED_LOG2_THREE_PREFIX
        )
        if denominator > 0 and Fraction(numerator, denominator) > lambda_upper
    ]
    admissible = [candidate for candidate in upper_candidates if candidate[1] <= target_u]
    next_candidate = next(candidate for candidate in upper_candidates if candidate[1] > target_u)

    assert admissible[-1] == (10_439_860_591, 6_586_818_670, True)
    assert next_candidate == (114_208_327_604, 72_057_431_991, False)

    epsilon_lower = Fraction(admissible[-1][0], admissible[-1][1]) - lambda_upper
    sufficient_margin = Fraction(3 * 2**71, 1) * log2_lower * epsilon_lower

    assert sufficient_margin > 1

    next_epsilon_lower = Fraction(next_candidate[0], next_candidate[1]) - lambda_upper
    next_margin = Fraction(3 * 2**71, 1) * log2_lower * next_epsilon_lower

    assert next_margin < 1
