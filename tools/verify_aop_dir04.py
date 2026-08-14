"""Verify the numerical and finite symbolic claims promoted in AOP Direction 04."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

import gmpy2


@dataclass(frozen=True)
class Interval:
    """Closed MPFR interval with outward-rounded endpoints."""

    lower: gmpy2.mpfr
    upper: gmpy2.mpfr


def log2_three_interval(precision: int = 320) -> Interval:
    """Return an outward-rounded interval containing log_2(3)."""
    base = gmpy2.get_context().copy()
    base.precision = precision

    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp

    with gmpy2.context(lower_context):
        log_three_lower = gmpy2.log(gmpy2.mpfr(3))
        log_two_lower = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(upper_context):
        log_three_upper = gmpy2.log(gmpy2.mpfr(3))
        log_two_upper = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(lower_context):
        lower = log_three_lower / log_two_upper
    with gmpy2.context(upper_context):
        upper = log_three_upper / log_two_lower
    return Interval(lower, upper)


def basin_error_threshold_interval(precision: int = 320) -> Interval:
    """Enclose 319 / (1215 log(2) (2^71 + 1)) with directed rounding."""
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp

    with gmpy2.context(lower_context):
        log_two_lower = gmpy2.log(gmpy2.mpfr(2))
    with gmpy2.context(upper_context):
        log_two_upper = gmpy2.log(gmpy2.mpfr(2))
    denominator_integer = 1215 * (2**71 + 1)
    with gmpy2.context(lower_context):
        lower = gmpy2.mpfr(319) / (denominator_integer * log_two_upper)
    with gmpy2.context(upper_context):
        upper = gmpy2.mpfr(319) / (denominator_integer * log_two_lower)
    return Interval(lower, upper)


def upper_approximation_error_interval(
    numerator: int,
    denominator: int,
    precision: int = 320,
) -> Interval:
    """Enclose numerator / denominator - log_2(3)."""
    lambda_interval = log2_three_interval(precision)
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower_context = base.copy()
    lower_context.round = gmpy2.RoundDown
    upper_context = base.copy()
    upper_context.round = gmpy2.RoundUp
    with gmpy2.context(lower_context):
        lower = gmpy2.mpfr(numerator) / denominator - lambda_interval.upper
    with gmpy2.context(upper_context):
        upper = gmpy2.mpfr(numerator) / denominator - lambda_interval.lower
    return Interval(lower, upper)


def certify_basin_first_hit_floor() -> dict[str, Interval | int]:
    """Certify the two rational comparisons and the intervening denominator floor."""
    prior_numerator, prior_denominator = 10_439_860_591, 6_586_818_670
    lower_numerator, lower_denominator = 103_768_467_013, 65_470_613_321
    frontier_numerator = prior_numerator + lower_numerator
    frontier_denominator = prior_denominator + lower_denominator

    assert prior_numerator * lower_denominator - lower_numerator * prior_denominator == 1
    lower_error = upper_approximation_error_interval(lower_numerator, lower_denominator)
    prior_error = upper_approximation_error_interval(prior_numerator, prior_denominator)
    frontier_error = upper_approximation_error_interval(frontier_numerator, frontier_denominator)
    threshold = basin_error_threshold_interval()

    assert lower_error.upper < 0 < prior_error.lower
    assert threshold.upper < prior_error.lower
    assert 0 < frontier_error.lower < frontier_error.upper < threshold.lower

    # The two signed convergents are Farey neighbors. Every rational strictly
    # between them has denominator at least their denominator sum. Any better
    # upper approximation lies in that interval.
    return {
        "threshold": threshold,
        "prior_error": prior_error,
        "frontier_error": frontier_error,
        "frontier_denominator": frontier_denominator,
    }


def first_hit_lattice(rho: int, odd_steps: int) -> tuple[int, int, int]:
    """Return (D_K, least positive lift, maximal starting state)."""
    lambda_interval = log2_three_interval()
    lower_context = gmpy2.get_context().copy()
    lower_context.precision = 320
    lower_context.round = gmpy2.RoundDown
    upper_context = lower_context.copy()
    upper_context.round = gmpy2.RoundUp
    # At 320-bit precision no integer K used by this verifier can straddle an
    # integer boundary. The two directed products certify the common ceiling.
    with gmpy2.context(lower_context):
        lower_product = gmpy2.mpfr(odd_steps) * lambda_interval.lower
    with gmpy2.context(upper_context):
        upper_product = gmpy2.mpfr(odd_steps) * lambda_interval.upper
    lower_ceiling = int(gmpy2.ceil(lower_product))
    upper_ceiling = int(gmpy2.ceil(upper_product))
    if lower_ceiling != upper_ceiling:
        raise ArithmeticError("uncertified first-hit length")
    length = lower_ceiling
    determinant = 2**length - 3**odd_steps
    lift = (pow(3, -odd_steps, determinant) * rho) % determinant
    if lift == 0:
        lift = determinant
    maximum_start = (rho - 2**length * lift) // determinant
    assert rho == determinant * maximum_start + 2**length * lift
    return determinant, lift, maximum_start


def verify_reported_champion() -> tuple[int, int, int]:
    """Verify that the finite-shell ratio champion has no positive start."""
    rho = 3**4 + 2 * 3**3 + 8 * 3**2 + 16 * 3 + 32
    assert rho == 287
    values = first_hit_lattice(rho, 5)
    assert values == (13, 3, -37)
    return values


def verify_radius_two_residues() -> tuple[tuple[int, int], tuple[int, int]]:
    """Verify the ABA and ABB congruences above an AB transition."""
    aba = [(x, (9 * x + 5) // 8) for x in range(43, 2_000, 48) if ((9 * x + 5) // 8) % 72 == 49]
    abb = [(x, (9 * x + 5) // 8) for x in range(43, 2_000, 48) if ((9 * x + 5) // 8) % 144 == 139]
    assert all(x % 192 == 43 for x, _ in aba)
    assert all(x % 384 == 379 for x, _ in abb)
    assert aba[0][0] == 43
    assert abb[0][0] == 379
    return (43, 192), (379, 384)


def dyadic_optimizer_window(word: tuple[int, ...]) -> tuple[int, int]:
    """Return the exact root class for an optimizer excursion window.

    Each entry is an odd-run length in ``{1, 2}``; all even runs have length
    one.  The returned class is exactly the set of odd roots for which the
    declared excursions occur and the endpoint is again odd.
    """
    if not word or any(run_length not in {1, 2} for run_length in word):
        raise ValueError("require a nonempty optimizer word over {1, 2}")

    residue, modulus = 1, 2
    for run_length in reversed(word):
        next_modulus = modulus * 2 ** (run_length + 1)
        numerator = 2 ** (run_length + 1) * residue - 3**run_length + 2**run_length
        residue = (pow(3**run_length, -1, next_modulus) * numerator) % next_modulus
        modulus = next_modulus
    return residue, modulus


def optimizer_window_cylinder(previous: int, word: tuple[int, ...]) -> tuple[int, int]:
    """Add the exact incoming odd-run condition to a dyadic window class."""
    if previous not in {1, 2}:
        raise ValueError("require an optimizer predecessor in {1, 2}")
    dyadic_residue, dyadic_modulus = dyadic_optimizer_window(word)
    ternary_modulus = 3**previous
    ternary_residue = (-pow(2, -1, ternary_modulus)) % ternary_modulus
    multiplier = ((ternary_residue - dyadic_residue) * pow(dyadic_modulus, -1, ternary_modulus)) % ternary_modulus
    modulus = dyadic_modulus * ternary_modulus
    return (dyadic_residue + dyadic_modulus * multiplier) % modulus, modulus


def optimizer_excursion(start: int, run_length: int) -> int:
    """Apply one exact unit-even-run optimizer excursion."""
    numerator = 3**run_length * start + 3**run_length - 2**run_length
    denominator = 2 ** (run_length + 1)
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ValueError("start is outside the declared excursion cylinder")
    return quotient


def verify_optimizer_window_cylinders(max_radius: int = 6) -> int:
    """Exhaustively verify exact cylinders through the declared radius."""
    if max_radius < 1:
        raise ValueError("require positive radius")
    checked = 0
    for radius in range(1, max_radius + 1):
        for word_code in range(2**radius):
            word = tuple(1 + ((word_code >> index) & 1) for index in range(radius))
            dyadic_residue, dyadic_modulus = dyadic_optimizer_window(word)
            expected_modulus = 2 ** (1 + sum(run_length + 1 for run_length in word))
            assert dyadic_modulus == expected_modulus <= 2 * 8**radius
            for previous in (1, 2):
                residue, modulus = optimizer_window_cylinder(previous, word)
                assert modulus == 3**previous * expected_modulus <= 18 * 8**radius
                for lift in range(3):
                    start = residue + lift * modulus
                    if start == 0:
                        start += modulus
                    assert (2 * start + 1) % 3**previous == 0
                    state = start
                    for run_length in word:
                        state = optimizer_excursion(state, run_length)
                    assert state % 2 == 1
                checked += 1
    return checked


def minimum_ballot_b_count(radius: int) -> int:
    """Return the least B count with nonpositive coefficient discrepancy."""
    if radius < 1:
        raise ValueError("require positive radius")
    for count_b in range(radius + 1):
        odd_steps = radius + count_b
        physical_steps = 2 * radius + count_b
        if 2**physical_steps < 3**odd_steps:
            return count_b
    raise ArithmeticError("no ballot count found")


def balanced_ballot_word(radius: int) -> tuple[int, ...]:
    """Return the upper-mechanical optimizer prefix of the given radius."""
    word = []
    prior_count = 0
    for prefix_radius in range(1, radius + 1):
        count = minimum_ballot_b_count(prefix_radius)
        if count - prior_count not in {0, 1}:
            raise ArithmeticError("mechanical count did not define a binary word")
        word.append(1 + count - prior_count)
        prior_count = count
    return tuple(word)


def balanced_root_modulus(radius: int) -> int:
    """Return the exact incoming-A cylinder modulus of the balanced prefix."""
    count_b = minimum_ballot_b_count(radius)
    return 6 * 4**radius * 2**count_b


def first_possible_miss_radius(interval_size: int, *, ballot: bool) -> int:
    """Return the first radius whose declared modulus exceeds an interval."""
    if interval_size < 1:
        raise ValueError("require a nonempty interval")
    radius = 1
    while True:
        modulus = balanced_root_modulus(radius) if ballot else 12 * 4**radius
        if interval_size < modulus:
            return radius
        radius += 1


def run_tail_profile(run_lengths: tuple[int, ...]) -> tuple[int, ...]:
    """Return tail counts B_j for a positive run-length partition."""
    if not run_lengths or any(run_length < 1 for run_length in run_lengths):
        raise ValueError("require positive run lengths")
    return tuple(sum(run_length >= level for run_length in run_lengths) for level in range(1, max(run_lengths) + 1))


def deep_tail_mass(run_lengths: tuple[int, ...]) -> int:
    """Return S(B)=sum_{j>=3} B_j."""
    return sum(max(run_length - 2, 0) for run_length in run_lengths)


def raw_profile_product(run_lengths: tuple[int, ...], threshold: int) -> Fraction:
    """Return the exact exponential raw envelope for a run partition."""
    product = Fraction(1, 1)
    for run_length in run_lengths:
        product *= raw_factor(threshold, run_length)
    return product


def verify_profile_depth_bound(total: int, max_parts: int, threshold: int) -> int:
    """Exhaustively verify the deep-tail gap and its equality profiles."""
    excess = total - max_parts
    if excess < 2 or total >= 2 * max_parts or threshold <= 0:
        raise ValueError("require 2 <= total - max_parts < max_parts")
    optimizer = (1,) * (max_parts - excess) + (2,) * excess
    optimizer_product = raw_profile_product(optimizer, threshold)
    delta_ratio = raw_factor(threshold, 2) ** 2 / (raw_factor(threshold, 1) * raw_factor(threshold, 3))
    checked = 0
    for parts in range(1, max_parts + 1):
        for profile in integer_partitions(total, parts):
            depth = deep_tail_mass(profile)
            assert optimizer_product / raw_profile_product(profile, threshold) >= delta_ratio**depth
            checked += 1
    for depth in range(excess // 2 + 1):
        extremizer = (1,) * (max_parts - excess + depth) + (2,) * (excess - 2 * depth) + (3,) * depth
        assert deep_tail_mass(extremizer) == depth
        assert optimizer_product / raw_profile_product(extremizer, threshold) == delta_ratio**depth
    return checked


def raw_factor(threshold: int, run_length: int) -> Fraction:
    """Return exp(f_X(k)) exactly for integral X and k."""
    return 1 + (1 - Fraction(2, 3) ** run_length) / threshold


def integer_partitions(total: int, parts: int, minimum: int = 1) -> tuple[tuple[int, ...], ...]:
    """Return nondecreasing positive partitions of total into the given number of parts."""
    if parts == 1:
        return ((total,),) if total >= minimum else ()
    values: list[tuple[int, ...]] = []
    maximum_first = total // parts
    for first in range(minimum, maximum_first + 1):
        for suffix in integer_partitions(total - first, parts - 1, first):
            values.append((first, *suffix))
    return tuple(values)


def verify_maximal_run_runner_up(total: int, parts: int, threshold: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Verify the balanced optimizer and one-move runner-up by exact products."""
    excess = total - parts
    if excess < 2 or total >= 2 * parts or threshold <= 0:
        raise ValueError("require 2 <= total - parts < parts and positive threshold")
    profiles = integer_partitions(total, parts)
    products = {profile: Fraction(1, 1) for profile in profiles}
    for profile in profiles:
        for run_length in profile:
            products[profile] *= raw_factor(threshold, run_length)
    ordered = sorted(profiles, key=products.__getitem__, reverse=True)
    balanced = (1,) * (parts - excess) + (2,) * excess
    runner_up = (1,) * (parts - excess + 1) + (2,) * (excess - 2) + (3,)
    assert ordered[0] == balanced
    assert ordered[1] == runner_up

    runner_gap_ratio = raw_factor(threshold, 2) ** 2 / (raw_factor(threshold, 1) * raw_factor(threshold, 3))
    assert products[balanced] / products[runner_up] == runner_gap_ratio > 1
    return balanced, runner_up


def multiply_polynomials(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    """Multiply coefficient tuples in ascending degree order."""
    product = [0] * (len(left) + len(right) - 1)
    for left_degree, left_coefficient in enumerate(left):
        for right_degree, right_coefficient in enumerate(right):
            product[left_degree + right_degree] += left_coefficient * right_coefficient
    return tuple(product)


def add_polynomials(*terms: tuple[int, tuple[int, ...]]) -> tuple[int, ...]:
    """Add integer-scaled coefficient tuples."""
    degree = max(len(polynomial) for _scale, polynomial in terms)
    result = [0] * degree
    for scale, polynomial in terms:
        for index, coefficient in enumerate(polynomial):
            result[index] += scale * coefficient
    return tuple(result)


def verify_global_gap_polynomials() -> dict[str, tuple[int, ...]]:
    """Verify the exact positive polynomials behind the global gap proof."""
    one, first, second, third = (1,), (1, 9), (1, 15), (1, 19)
    delta = add_polynomials(
        (1, multiply_polynomials(second, second)),
        (-1, multiply_polynomials(first, third)),
    )
    gamma = add_polynomials(
        (1, multiply_polynomials(first, first)),
        (-1, second),
        (0, one),
    )
    derivative_numerator = add_polynomials(
        (63, multiply_polynomials(second, third)),
        (-120, multiply_polynomials(first, third)),
        (57, multiply_polynomials(first, second)),
    )
    assert delta == (0, 2, 54)
    assert gamma == (0, 3, 81)
    assert derivative_numerator == (0, 150, 5_130)
    return {"delta": delta, "gamma": gamma, "two_gamma_minus_three_delta_derivative": derivative_numerator}


def verify_global_profile_runner_up(
    total: int, max_parts: int, threshold: int
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    """Exhaust the global finite partition domain for one exact parameter triple."""
    excess = total - max_parts
    if excess < 2 or total >= 2 * max_parts or threshold <= 0:
        raise ValueError("require 2 <= total - max_parts < max_parts and positive threshold")
    profiles = tuple(profile for parts in range(1, max_parts + 1) for profile in integer_partitions(total, parts))
    products = {profile: Fraction(1, 1) for profile in profiles}
    for profile in profiles:
        for run_length in profile:
            products[profile] *= raw_factor(threshold, run_length)
    ordered = sorted(profiles, key=products.__getitem__, reverse=True)
    balanced = (1,) * (2 * max_parts - total) + (2,) * excess
    runner_up = (1,) * (2 * max_parts - total + 1) + (2,) * (excess - 2) + (3,)
    cross_face = max((profile for profile in profiles if len(profile) < max_parts), key=products.__getitem__)
    assert ordered[0] == balanced
    assert ordered[1] == runner_up
    assert len(cross_face) == max_parts - 1
    return balanced, runner_up, cross_face


def main() -> None:
    """Print the finite verification record."""
    certificate = certify_basin_first_hit_floor()
    print(f"first-hit denominator floor: {certificate['frontier_denominator']}")
    for name in ("threshold", "prior_error", "frontier_error"):
        interval = certificate[name]
        assert isinstance(interval, Interval)
        print(f"{name}: [{interval.lower}, {interval.upper}]")
    print(f"reported champion (D_K, lift, x_max): {verify_reported_champion()}")
    print(f"radius-two residues: {verify_radius_two_residues()}")
    print(f"maximal-run optimizer and runner-up: {verify_maximal_run_runner_up(7, 4, 174)}")
    print(f"global gap polynomials: {verify_global_gap_polynomials()}")
    print(f"global optimizer, runner-up, and cross-face maximum: {verify_global_profile_runner_up(8, 5, 174)}")


if __name__ == "__main__":
    main()
