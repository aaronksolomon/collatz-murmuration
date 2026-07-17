"""Tests for exact AB/Green affine-cocycle helpers."""

import math
from fractions import Fraction

import pytest

from collatz.ab_green import (
    ab_cocycle_profile,
    active_well_loss,
    bridge_green_response,
    cocycle_defect,
    cyclic_cocycle_profile,
    cyclic_green_response,
    h2_moves_from_ab,
    knight_singleton_residual,
    mechanical_green_column,
    normalized_affine_for_word,
    recurrence_rho_vector,
)
from collatz.christoffel import gap_numerator_profile, singleton_dipole_response
from collatz.cycles import (
    cycle_coordinate_vector,
    cycle_denominator,
    rho_vector,
    uniform_ab_parity_vector,
)


def test_normalized_affine_fixed_point_matches_cycle_coordinate() -> None:
    word = (1, 1, 0, 1, 0)
    affine = normalized_affine_for_word(word)

    assert affine.a == Fraction(3**3, 2**5)
    assert affine.fixed_point() == cycle_coordinate_vector(word)[0]


def test_cyclic_cocycle_profile_matches_rho_coordinate_indexing() -> None:
    word = (1, 1, 0, 1, 0, 1, 0, 1)
    profile = cyclic_cocycle_profile(word)

    assert profile.row == (8, 5)
    assert profile.denominator == cycle_denominator(word)
    assert profile.exact_match
    assert profile.fixed_points == cycle_coordinate_vector(word)


def test_recurrence_rho_vector_matches_existing_rho_vector() -> None:
    word = (1, 1, 0, 1, 0, 1, 1, 0)

    assert recurrence_rho_vector(word) == rho_vector(word)


def test_ab_cocycle_profile_has_active_wells() -> None:
    profile = ab_cocycle_profile(8, 5)

    assert profile.word == uniform_ab_parity_vector(8, 5)
    assert profile.exact_match
    assert profile.active_wells


def test_cocycle_defect_and_active_well_loss_are_exact() -> None:
    ab_word = uniform_ab_parity_vector(8, 5)
    moved = list(ab_word)
    removed = moved.index(1)
    inserted = moved.index(0)
    moved[removed] = 0
    moved[inserted] = 1
    moved_word = tuple(moved)

    defect = cocycle_defect(moved_word, ab_word)

    assert len(defect) == len(ab_word)
    assert active_well_loss(moved_word, ab_word) >= 0


def test_cocycle_defect_rejects_different_rows() -> None:
    with pytest.raises(ValueError, match="same row"):
        cocycle_defect((1, 0, 1, 0), (1, 1, 0))


def test_h2_moves_from_ab_enumerates_one_zero_swaps() -> None:
    moves = h2_moves_from_ab(8, 5)
    ab_word = uniform_ab_parity_vector(8, 5)

    assert len(moves) == sum(ab_word) * (len(ab_word) - sum(ab_word))
    assert all(sum(move.word) == sum(ab_word) for move in moves)
    assert all(len(move.word) == len(ab_word) for move in moves)


def test_bridge_gauge_conjugation_matches_exact_gap_profiles() -> None:
    response = bridge_green_response((0, 0, 1, 0, 0), zero_steps=3)

    assert response.bridge_gaps == (0, 0, 2, 1)
    assert response.bridge_coordinates == tuple(
        Fraction(value, 2**7 - 3**4) for value in gap_numerator_profile(response.bridge_gaps)
    )
    assert response.response == tuple(
        mechanical - gauged
        for mechanical, gauged in zip(
            response.mechanical_coordinates,
            response.gauged_coordinates,
            strict=True,
        )
    )


def test_green_response_superposes_exact_bridge_level_sources() -> None:
    bridge = (0, 1, 2, 1, 0)
    response = bridge_green_response(bridge, zero_steps=4)
    level_forcing = []
    for level in range(1, max(bridge) + 1):
        level_forcing.append(tuple(Fraction(1, 2**level) if height >= level else Fraction(0) for height in bridge[:-1]))
    superposed = tuple(
        sum(values, Fraction(0))
        for values in zip(
            *(cyclic_green_response(response.mechanical_gaps, forcing) for forcing in level_forcing),
            strict=True,
        )
    )

    assert superposed == response.response


def test_singleton_green_columns_match_r34_and_partition_mechanical_profile() -> None:
    checked = 0
    for odd_steps in range(2, 12):
        for zero_steps in range(1, odd_steps + 1):
            denominator = 2 ** (odd_steps + zero_steps) - 3**odd_steps
            if denominator <= 0:
                continue
            mechanical = tuple(
                ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps
                for phase in range(odd_steps)
            )
            mechanical_profile = gap_numerator_profile(mechanical)
            columns = tuple(mechanical_green_column(odd_steps, zero_steps, phase) for phase in range(odd_steps))
            for root in range(odd_steps):
                assert 2 * sum((column[root] for column in columns), Fraction(0)) == Fraction(
                    mechanical_profile[root], denominator
                )

            for phase in range(1, odd_steps):
                if mechanical[phase - 1] != 1:
                    continue
                singleton = singleton_dipole_response(odd_steps, zero_steps, phase)
                column = columns[phase]
                for root in range(odd_steps):
                    if root == phase:
                        assert singleton.singleton_profile[root] == (
                            2 * mechanical_profile[root] - 3 ** (odd_steps - 1)
                        )
                    else:
                        assert singleton.singleton_profile[root] == (
                            mechanical_profile[root] - denominator * column[root]
                        )

                singleton_floor = Fraction(singleton.singleton_minimum, denominator)
                mechanical_floor = Fraction(singleton.mechanical_trough, denominator)
                expansion = 2 ** (odd_steps + zero_steps) / 3**odd_steps
                geometric_sum = sum(math.exp(math.log(expansion) * index / odd_steps) for index in range(odd_steps))
                assert singleton_floor > mechanical_floor / 2
                assert float(singleton_floor / mechanical_floor) > 1 - 2 * expansion / geometric_sum
                checked += 1
    assert checked > 100


def test_knight_singleton_residual_matches_both_actual_cycle_roots() -> None:
    checked = 0
    delta_one_checked = 0
    for odd_steps in range(2, 15):
        for zero_steps in range(1, odd_steps + 1):
            length = odd_steps + zero_steps
            denominator = 2**length - 3**odd_steps
            if denominator <= 0 or math.gcd(length, odd_steps) != 1:
                continue
            increments = tuple(
                ((phase + 1) * zero_steps) // odd_steps - (phase * zero_steps) // odd_steps
                for phase in range(odd_steps)
            )
            for phase in range(1, odd_steps):
                if increments[phase - 1] != 1:
                    continue
                result = knight_singleton_residual(odd_steps, zero_steps, phase)
                assert result.row == (length, odd_steps)
                assert 0 < result.reverse_rotation < length
                assert result.root_correction < 0
                assert result.reverse_correction < 0
                assert result.reverse_rotation * odd_steps - result.bezout_coefficient * length == 1
                assert result.reverse_discrepancy == (result.root_discrepancy + 1 - length)
                assert 1 <= result.root_discrepancy < zero_steps
                assert pow(result.monomial_generator, odd_steps, denominator) == 2 % denominator
                assert pow(result.monomial_generator, length, denominator) == 3 % denominator
                assert (result.residual % denominator == 0) == (result.normalized_residue == 0)
                if result.root_discrepancy == 1:
                    assert result.normalized_residue != 0
                    delta_one_checked += 1
                checked += 1
    assert checked > 100
    assert delta_one_checked > 10


def test_delta_one_cyclotomic_prime_classification() -> None:
    common_prime_bound = math.gcd(2**6 - 1, 3**6 - 1)
    roots_mod_seven = tuple(value for value in range(7) if (value * value - value + 1) % 7 == 0)

    assert common_prime_bound == 7
    assert roots_mod_seven == (3, 5)
    assert pow(3, 2, 7) == 2 and pow(3, 1, 7) == 3
    assert pow(5, 4, 7) == 2 and pow(5, 5, 7) == 3
