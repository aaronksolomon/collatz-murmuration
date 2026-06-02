from fractions import Fraction
from itertools import product

from collatz.rho_cascade import (
    binomial_upper_tail,
    branch_f,
    branch_multiplier,
    branch_offset,
    centered_moment,
    empirical_quantile,
    f_affine_decomposition,
    f_from_address,
    fixed_row_f_extrema,
    fixed_row_f_moments,
    fixed_row_f_values,
    fixed_row_rooted_rho_extrema,
    g_children,
    layer_f,
    layer_g,
    layer_g_tail_probability,
    max_normalized_offset_term,
    max_prefix_excess,
    normalized_offset,
    normalized_offset_terms,
    prefix_excesses,
    product_tail_probability,
    product_zero_threshold,
    row_f_power_sums,
    tail_probability,
)


def test_branch_f_matches_known_first_layer() -> None:
    assert branch_f(Fraction(5), 0) == Fraction(31, 3)
    assert branch_f(Fraction(5), 1) == 3
    assert layer_f(1) == (Fraction(31, 3), Fraction(3))


def test_affine_decomposition_matches_recursive_f() -> None:
    address = (1, 0, 0, 1, 0)
    product_part, offset_part = f_affine_decomposition(address)
    base = product_part / 5

    assert branch_multiplier(0) == 2
    assert branch_multiplier(1) == Fraction(2, 3)
    assert branch_offset(0) == Fraction(1, 3)
    assert branch_offset(1) == Fraction(-1, 3)
    assert product_part + offset_part == f_from_address(address)
    assert offset_part == base * normalized_offset(address)
    assert normalized_offset(address) == sum(normalized_offset_terms(address), start=Fraction(0))
    assert max_normalized_offset_term(address) == max(
        abs(term) for term in normalized_offset_terms(address)
    )
    assert max_prefix_excess(address) == max(prefix_excesses(address))


def test_normalized_children_average_to_parent() -> None:
    left, right = g_children(Fraction(5), 0)

    assert (left + right) / 2 == 5
    assert layer_g(1) == (left, right)


def test_centered_moment_reports_exact_variance() -> None:
    assert centered_moment(layer_g(1), 2) == Fraction(121, 16)


def test_row_power_sums_match_enumeration() -> None:
    depth = 4
    ones = 2
    values = tuple(
        f_from_address(address)
        for address in product((0, 1), repeat=depth)
        if sum(address) == ones
    )
    sums = row_f_power_sums(depth, ones, max_power=3)

    assert sums[0] == len(values)
    assert sums[1] == sum(values, start=Fraction(0))
    assert sums[2] == sum((value**2 for value in values), start=Fraction(0))
    assert sums[3] == sum((value**3 for value in values), start=Fraction(0))


def test_fixed_row_moments_are_row_power_sums_divided_by_count() -> None:
    moments = fixed_row_f_moments(5, 3, max_power=2)

    assert moments[0] == 1
    assert moments[1:] == tuple(value / 6 for value in row_f_power_sums(4, 2, max_power=2)[1:])


def test_fixed_row_extrema_match_enumerated_values() -> None:
    values = fixed_row_f_values(5, 3, sort=True)

    assert fixed_row_rooted_rho_extrema(5, 3) == (19, 49)
    assert fixed_row_f_extrema(5, 3) == (values[0], values[-1])


def test_empirical_quantile_uses_sorted_small_row_values() -> None:
    values = fixed_row_f_values(5, 3, sort=True)

    assert empirical_quantile(values, Fraction(0)) == values[0]
    assert empirical_quantile(values, Fraction(1, 2)) == values[2]
    assert empirical_quantile(values, Fraction(1)) == values[-1]


def test_tail_probability_counts_exact_layer_values() -> None:
    values = (Fraction(1), Fraction(3), Fraction(5))

    assert tail_probability(values, Fraction(3)) == Fraction(2, 3)
    assert layer_g_tail_probability(1, Fraction(5)) == Fraction(1, 2)


def test_product_tail_probability_uses_zero_density_threshold() -> None:
    assert binomial_upper_tail(4, 3) == Fraction(5, 16)
    assert product_zero_threshold(4, Fraction(8)) == 3
    assert product_tail_probability(4, Fraction(8)) == Fraction(5, 16)
