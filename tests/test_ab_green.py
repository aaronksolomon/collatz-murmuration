"""Tests for exact AB/Green affine-cocycle helpers."""

from fractions import Fraction

import pytest

from collatz.ab_green import (
    ab_cocycle_profile,
    active_well_loss,
    cocycle_defect,
    cyclic_cocycle_profile,
    h2_moves_from_ab,
    normalized_affine_for_word,
    recurrence_rho_vector,
)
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
