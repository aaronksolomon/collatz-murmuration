from fractions import Fraction

import pytest
from collatz.cycles import (
    ab_counts,
    ab_pattern_to_parity,
    affine_for_parity_vector,
    cycle_value,
    cyclic_denominator,
    cyclic_denominator_from_counts,
    cyclic_numerator,
    cyclic_numerator_terms,
    denominator_binomial_terms,
    denominator_via_binomial_expansion,
    is_integral_cycle_candidate,
    max_odd_steps_below_denominator_zero,
    reverse_residue_sum,
    reverse_residue_terms,
    uniform_ab_parity_vector,
)


def test_affine_for_parity_vector_composes_accelerated_map() -> None:
    affine = affine_for_parity_vector([1, 0])

    assert affine.coefficient == 3
    assert affine.offset == 1
    assert affine.denominator == 4
    assert affine.fixed_point() == Fraction(1)


def test_cycle_value_finds_trivial_positive_cycle() -> None:
    assert cycle_value([1, 0]) == Fraction(1)
    assert is_integral_cycle_candidate([1, 0])


def test_cycle_value_keeps_nonintegral_candidates_as_rationals() -> None:
    assert cycle_value([1, 0, 0]) == Fraction(1, 5)
    assert not is_integral_cycle_candidate([1, 0, 0])


def test_cyclic_denominator_matches_notebook_formula() -> None:
    parity_vector = [1, 1, 0, 1, 0]

    assert cyclic_denominator(parity_vector) == 2**5 - 3**3
    assert cyclic_denominator_from_counts(length=5, odd_steps=3) == 2**5 - 3**3


def test_denominator_binomial_expansion_matches_power_formula() -> None:
    assert denominator_binomial_terms(3) == (6, 12, 8)
    assert denominator_via_binomial_expansion(length=8, odd_steps=3) == 2**8 - 3**3


def test_cyclic_numerator_terms_match_notebook_expansion() -> None:
    parity_vector = [1, 0, 1, 0]

    assert cyclic_numerator_terms(parity_vector) == (3, 4)
    assert cyclic_numerator(parity_vector) == 7
    assert cycle_value(parity_vector) == Fraction(7, 7)


def test_generalized_cycle_parameters_are_supported() -> None:
    parity_vector = [1, 0]

    affine = affine_for_parity_vector(parity_vector, multiplier=5, offset=1)

    assert affine.coefficient == 5
    assert affine.offset == 1
    assert affine.denominator == 4
    assert cycle_value(parity_vector, multiplier=5, offset=1) == Fraction(-1)


def test_ab_pattern_to_parity_converts_notebook_blocks() -> None:
    assert ab_pattern_to_parity("AAB") == (1, 0, 1, 0, 1, 1, 0)


def test_ab_counts_and_uniform_ab_parity_vector_match_dimensions() -> None:
    assert ab_counts(length=7, odd_steps=4) == (2, 1)

    vector = uniform_ab_parity_vector(length=7, odd_steps=4)

    assert len(vector) == 7
    assert sum(vector) == 4
    assert vector == (1, 1, 0, 1, 0, 1, 0)


def test_invalid_parity_vectors_raise_clear_errors() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        cycle_value([])

    with pytest.raises(ValueError, match="only 0 and 1"):
        cycle_value([1, 2, 0])


def test_max_odd_steps_below_denominator_zero_matches_cycle_notebooks() -> None:
    assert max_odd_steps_below_denominator_zero(10) == 6


def test_reverse_residue_sum_matches_reverse_notebook_convention() -> None:
    assert reverse_residue_terms(0b1011, 4) == ((3, 0, 8), (2, 1, 12), (0, 2, 9))
    assert reverse_residue_sum(0b1011, 4) == 29
