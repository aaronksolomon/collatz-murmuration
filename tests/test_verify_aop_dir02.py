"""Focused tests for the independent AOP Direction-02 verifier."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools.verify_aop_dir02 import (
    actual_profile,
    adjacent_cylinder,
    build_states,
    certified_assignment,
    fast_disposition,
    optimizer_profile,
    optimizer_words,
    product,
)


def test_profiles_distinguish_rank_from_optimizer() -> None:
    assert optimizer_profile(29, 17) == (17, 12)
    assert actual_profile((1, 1, 1, 2, 1, 1, 3, 1, 3, 4, 2, 1, 1, 2, 1, 2, 2)) == (17, 8, 3, 1)


def test_true_optimizer_class_sizes_are_exact() -> None:
    assert len(optimizer_words(17, 10)) == 12
    assert len(optimizer_words(29, 17)) == 364
    assert all(actual_profile(word) == optimizer_profile(29, 17) for word in optimizer_words(29, 17))


def test_optimizer_adjacent_cylinder_table_is_exact() -> None:
    assert adjacent_cylinder(1, 1, 1, 1) == (1, 24)
    assert adjacent_cylinder(1, 1, 2, 1) == (43, 48)
    assert adjacent_cylinder(2, 1, 1, 1) == (49, 72)
    assert adjacent_cylinder(2, 1, 2, 1) == (139, 144)


def test_optimizer_matching_data_collapse_by_transition_count() -> None:
    for u, z, expected_counts in ((17, 10, 3), (29, 17, 5)):
        signatures: dict[int, set[tuple[tuple[int, tuple[int, ...]], ...]]] = defaultdict(set)
        for word in optimizer_words(u, z):
            transitions = sum(word[index - 1] == 1 and word[index] == 2 for index in range(z))
            states = build_states(word, (1,) * z, 6 * u)
            signature = tuple(sorted((state.odd_length, state.candidates) for state in states))
            signatures[transitions].add(signature)
        assert len(signatures) == expected_counts
        assert all(len(values) == 1 for values in signatures.values())


def test_independent_fast_classifier_on_trivial_case() -> None:
    states = build_states((1,), (1,), 6)
    classification, greedy, assignment, upper = fast_disposition(states, 1, 1)
    assert classification == "upper_exclusion"
    assert assignment == (25,)
    assert greedy == upper == Fraction(76, 75)


def test_hungarian_certificate_returns_registered_distinct_assignment() -> None:
    states = build_states((2, 2, 1, 2, 1), (1, 1, 1, 1, 1), 60)
    chosen, assignment, certified_upper = certified_assignment(states)
    assert len(set(assignment)) == len(assignment)
    assert all(value in state.candidates for state, value in zip(states, assignment, strict=True))
    assert product(states, assignment) == chosen
    assert certified_upper > 0
