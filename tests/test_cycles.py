from fractions import Fraction

import pytest

from collatz.cycles import (
    a_run_lengths_between_b_blocks,
    ab_block_pattern,
    ab_counts,
    ab_pattern_to_parity,
    affine_for_parity_vector,
    all_block_patterns,
    all_words_with_u,
    block_pattern_from_gap_lengths,
    boundary_run_pairs,
    canonical_block_pattern,
    canonical_parity_vector,
    cycle_coordinate_vector,
    cycle_denominator,
    cycle_linear_system_cofactor_abs,
    cycle_linear_system_cofactor_factor_exponents,
    cycle_linear_system_matrix,
    cycle_matrix_smith_invariant_factors,
    cycle_value,
    cyclic_block_rotations,
    cyclic_denominator,
    cyclic_denominator_from_counts,
    cyclic_numerator,
    cyclic_numerator_terms,
    cyclic_rotations,
    denominator_binomial_terms,
    denominator_via_binomial_expansion,
    expected_cycle_matrix_smith_invariant_factors,
    has_consecutive_zeros,
    has_expected_cycle_matrix_smith_form,
    has_expected_cycle_matrix_smith_form_fast,
    int_to_parity_vector,
    is_integral_cycle_candidate,
    local_context,
    max_boundary_indices,
    max_odd_steps_below_denominator_zero,
    max_one_count_positive_denom,
    max_one_run_length,
    min_boundary_indices,
    min_rho,
    one_count,
    one_run_lengths_between_zeros,
    parity_vector_to_int,
    predecessor_gap_transfer,
    reverse_residue_sum,
    reverse_residue_terms,
    rho_vector,
    rotate_parity_vector,
    swap_bits,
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

    assert one_count(parity_vector) == 3
    assert cycle_denominator(parity_vector) == 2**5 - 3**3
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


def test_cyclic_rotations_and_canonical_parity_vector_use_necklace_convention() -> None:
    parity_vector = (1, 0, 1, 1, 0)

    assert cyclic_rotations(parity_vector) == (
        (1, 0, 1, 1, 0),
        (0, 1, 1, 0, 1),
        (1, 1, 0, 1, 0),
        (1, 0, 1, 0, 1),
        (0, 1, 0, 1, 1),
    )
    assert canonical_parity_vector(parity_vector) == (1, 1, 0, 1, 0)
    assert rotate_parity_vector(parity_vector, 2) == (1, 1, 0, 1, 0)
    assert rotate_parity_vector(parity_vector, 7) == (1, 1, 0, 1, 0)


def test_parity_vector_integer_label_round_trips_with_length() -> None:
    assert parity_vector_to_int((1, 0, 1)) == 5
    assert parity_vector_to_int((0, 0, 1, 0, 1)) == 5
    assert int_to_parity_vector(5, 3) == (1, 0, 1)
    assert int_to_parity_vector(5, 5) == (0, 0, 1, 0, 1)


def test_rho_vector_matches_cyclic_numerators_and_min_is_rotation_invariant() -> None:
    parity_vector = (1, 1, 0, 1, 0)

    assert rho_vector(parity_vector) == (23, 37, 58, 29, 46)
    assert min_rho(parity_vector) == 23
    assert min_rho((0, 1, 0, 1, 1)) == 23


def test_cycle_coordinate_vector_uses_rho_over_shared_denominator() -> None:
    parity_vector = (1, 0, 1, 0)

    assert rho_vector(parity_vector) == (7, 14, 7, 14)
    assert cyclic_denominator(parity_vector) == 7
    assert cycle_coordinate_vector(parity_vector) == (
        Fraction(1),
        Fraction(2),
        Fraction(1),
        Fraction(2),
    )


def test_cycle_linear_system_matrix_matches_known_small_cases() -> None:
    assert cycle_linear_system_matrix((1, 0)).tolist() == [[-3, 2], [2, -1]]
    assert cycle_linear_system_matrix((1,)).tolist() == [[-1]]
    assert cycle_linear_system_matrix((0,)).tolist() == [[1]]


def test_cycle_matrix_smith_form_matches_cyclic_denominator_examples() -> None:
    examples = (
        (1, 0),
        (1, 0, 0),
        (1, 1, 0),
        (1, 1, 0, 1, 0),
        (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0),
    )

    for parity_vector in examples:
        assert cycle_matrix_smith_invariant_factors(
            parity_vector
        ) == expected_cycle_matrix_smith_invariant_factors(parity_vector)
        assert has_expected_cycle_matrix_smith_form(parity_vector)
        assert has_expected_cycle_matrix_smith_form_fast(parity_vector)


def test_cycle_linear_system_cofactor_formula_matches_direct_minors() -> None:
    from itertools import product

    for length in range(1, 7):
        for parity_vector in product((0, 1), repeat=length):
            matrix = cycle_linear_system_matrix(parity_vector)
            for deleted_row in range(length):
                rows = [row for row in range(length) if row != deleted_row]
                for deleted_column in range(length):
                    columns = [column for column in range(length) if column != deleted_column]
                    direct_minor = abs(int(matrix.extract(rows, columns).det()))
                    two_exp, three_exp = cycle_linear_system_cofactor_factor_exponents(
                        parity_vector,
                        deleted_row,
                        deleted_column,
                    )
                    assert direct_minor == 2**two_exp * 3**three_exp
                    assert direct_minor == cycle_linear_system_cofactor_abs(
                        parity_vector,
                        deleted_row,
                        deleted_column,
                    )


def test_cycle_matrix_smith_form_exhaustive_small_words() -> None:
    from itertools import product

    for length in range(1, 8):
        for parity_vector in product((0, 1), repeat=length):
            assert has_expected_cycle_matrix_smith_form(parity_vector)
            assert has_expected_cycle_matrix_smith_form_fast(parity_vector)


def test_negative_denominator_reverses_coordinate_ordering() -> None:
    parity_vector = (1, 0, 1)

    assert cyclic_denominator(parity_vector) == -1
    assert rho_vector(parity_vector) == (7, 10, 5)
    assert cycle_coordinate_vector(parity_vector) == (
        Fraction(-7),
        Fraction(-10),
        Fraction(-5),
    )
    assert min(cycle_coordinate_vector(parity_vector)) == -max(rho_vector(parity_vector))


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


def test_one_run_lengths_between_zeros_capture_cyclic_gap_structure() -> None:
    assert one_run_lengths_between_zeros((1, 1, 0, 1, 0, 1, 0)) == (1, 1, 2)
    assert one_run_lengths_between_zeros((1, 1, 1)) == ()
    assert max_one_run_length((1, 1, 0, 1, 0, 1, 0)) == 2
    assert max_one_run_length((1, 1, 1)) == 3


def test_boundary_indices_identify_possible_extrema_locations() -> None:
    word = (1, 1, 0, 1, 0)

    assert min_boundary_indices(word) == (0, 3)
    assert max_boundary_indices(word) == (2, 4)
    assert boundary_run_pairs(word) == ((2, 1), (1, 1))


def test_ab_block_pattern_uses_canonical_cyclic_representation() -> None:
    assert ab_block_pattern((1, 1, 0, 1, 0, 1, 0)) == "BAA"
    assert ab_block_pattern((1, 0, 1, 0, 1, 1, 0)) == "BAA"

    with pytest.raises(ValueError, match="one-runs of length 1 or 2"):
        ab_block_pattern((1, 1, 1, 0, 1, 0))


def test_a_run_lengths_between_b_blocks_measure_block_spacing() -> None:
    assert a_run_lengths_between_b_blocks("BABAA") == (1, 2)
    assert a_run_lengths_between_b_blocks("AAAA") == ()


def test_gap_length_helpers_preserve_rooted_gap_order() -> None:
    gaps = (2, 5, 4)

    assert block_pattern_from_gap_lengths(gaps) == "BAABAAAAABAAAA"
    assert predecessor_gap_transfer(gaps, 1) == (3, 4, 4)


def test_block_pattern_helpers_use_necklace_convention() -> None:
    assert cyclic_block_rotations("BAA") == ("BAA", "AAB", "ABA")
    assert canonical_block_pattern("AAB") == "BAA"
    assert sorted(all_block_patterns(2, 1)) == ["AAB", "ABA", "BAA"]


def test_invalid_parity_vectors_raise_clear_errors() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        cycle_value([])

    with pytest.raises(ValueError, match="only 0 and 1"):
        cycle_value([1, 2, 0])


def test_max_one_count_positive_denom_matches_denominator_boundary() -> None:
    assert max_one_count_positive_denom(10) == 6
    assert 2**10 - 3**6 > 0
    assert 2**10 - 3**7 < 0


def test_max_odd_steps_below_denominator_zero_remains_compatible() -> None:
    assert max_odd_steps_below_denominator_zero(10) == 6


def test_reverse_residue_sum_matches_reverse_notebook_convention() -> None:
    assert reverse_residue_terms(0b1011, 4) == ((3, 0, 8), (2, 1, 12), (0, 2, 9))
    assert reverse_residue_sum(0b1011, 4) == 29


# ── New helper tests ──────────────────────────────────────────────────────────


def test_local_context_returns_correct_window() -> None:
    pv = (1, 0, 1, 1, 0)
    # Center at index 2, radius=2 → indices 0,1,2,3,4 → bits 1,0,1,1,0
    result = local_context(pv, 2, radius=2)
    assert len(result) == 5
    assert result == "10110"

    # Center at index 0, radius=2 → indices -2,-1,0,1,2 → cyclic: 3,4,0,1,2 → 1,0,1,0,1
    result2 = local_context(pv, 0, radius=2)
    assert result2 == "10101"

    # Default radius=3 returns 7 characters
    result3 = local_context(pv, 2)
    assert len(result3) == 7


def test_has_consecutive_zeros_false_for_ab_words() -> None:
    # AB words for n=8 and n=12 have no consecutive zeros
    ab8 = uniform_ab_parity_vector(8, 5)
    assert not has_consecutive_zeros(ab8)

    ab12 = uniform_ab_parity_vector(12, 7)
    assert not has_consecutive_zeros(ab12)


def test_has_consecutive_zeros_true_when_00_present() -> None:
    # (1, 0, 0, 1) has consecutive zeros at positions 1 and 2
    assert has_consecutive_zeros((1, 0, 0, 1))
    # (0, 0, 1, 1) has consecutive zeros at positions 0 and 1
    assert has_consecutive_zeros((0, 0, 1, 1))
    # (1, 0, 1, 0) has no consecutive zeros
    assert not has_consecutive_zeros((1, 0, 1, 0))
    # Cyclic wrap: (0, 1, 1, 0) — positions 3 and 0 are both 0
    assert has_consecutive_zeros((0, 1, 1, 0))


def test_swap_bits_exchanges_correctly() -> None:
    pv = (1, 0, 1, 1, 0)
    result = swap_bits(pv, 0, 1)
    assert result == (0, 1, 1, 1, 0)

    # u is preserved
    assert sum(result) == sum(pv)

    # Swapping back gives original
    assert swap_bits(result, 1, 0) == pv


def test_swap_bits_raises_on_wrong_bit_values() -> None:
    pv = (1, 0, 1, 1, 0)
    with pytest.raises(ValueError, match="Expected 1 at position"):
        swap_bits(pv, 1, 0)  # position 1 is 0, not 1

    with pytest.raises(ValueError, match="Expected 0 at position"):
        swap_bits(pv, 0, 2)  # position 2 is 1, not 0


def test_all_words_with_u_yields_correct_count() -> None:
    # C(5, 2) = 10
    words = list(all_words_with_u(5, 2))
    assert len(words) == 10

    # C(4, 0) = 1
    words_zero = list(all_words_with_u(4, 0))
    assert len(words_zero) == 1
    assert words_zero[0] == (0, 0, 0, 0)

    # C(4, 4) = 1
    words_full = list(all_words_with_u(4, 4))
    assert len(words_full) == 1
    assert words_full[0] == (1, 1, 1, 1)

    # C(6, 3) = 20
    words_6_3 = list(all_words_with_u(6, 3))
    assert len(words_6_3) == 20

    # All words have the correct length and sum
    for w in words:
        assert len(w) == 5
        assert sum(w) == 2


def test_all_words_with_u_empty_for_invalid_u() -> None:
    assert list(all_words_with_u(4, 5)) == []
    assert list(all_words_with_u(4, -1)) == []
