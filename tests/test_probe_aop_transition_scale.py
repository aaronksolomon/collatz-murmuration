"""Focused tests for the AOP Direction-03 transition/scale probe."""

from __future__ import annotations

from tools.probe_aop_transition_scale import (
    balanced_matrices,
    euler_word,
    integer_critical_scale,
    matrix_signature,
    multiplicity_profiles,
    optimizer_word,
    transition_matrix,
)


def test_optimizer_words_have_requested_transition_counts() -> None:
    for u, z, maximum in ((17, 10, 3), (29, 17, 5)):
        for blocks in range(1, maximum + 1):
            word = optimizer_word(u, z, blocks)
            assert len(word) == z
            assert sum(word) == u
            assert sum(word[index - 1] == 1 and word[index] == 2 for index in range(z)) == blocks


def test_multiplicity_profiles_cover_small_domain_exactly() -> None:
    assert set(multiplicity_profiles(5, 3)) == {(1, 2), (2, 0, 1)}


def test_balanced_matrices_reconstruct_their_cyclic_words() -> None:
    profile = (1, 2)
    matrices = tuple(balanced_matrices(profile))
    assert matrices
    for matrix in matrices:
        word = euler_word(matrix)
        assert transition_matrix(word) == matrix_signature(matrix)
        assert tuple(word.count(length) for length in range(1, len(profile) + 1)) == profile


def test_integer_critical_scale_brackets_demand() -> None:
    word = optimizer_word(17, 10, 1)
    critical_x, margin, next_margin = integer_critical_scale(word, 17, 10)
    assert critical_x >= 1
    assert margin >= 0
    assert next_margin < 0
