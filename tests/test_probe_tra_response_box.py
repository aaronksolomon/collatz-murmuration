"""Focused exact tests for the response-box implementation."""

from tools.probe_tra_response_box import (
    Group,
    Profile,
    RowData,
    classify_box,
    progression_box,
    response_numerators,
    truncated,
)


def test_response_numerator_matches_direct_three_cycle_inverse() -> None:
    parent, child = (0, 0, 1, 0), (0, 0, 0, 0)
    # A = [[-3,2,0],[0,-3,2],[8,0,-3]], source=(0,0,1), D=5.
    assert response_numerators(parent, child, 3, 2) == (4, 6, 9)
    assert response_numerators(parent, parent, 3, 2) == (0, 0, 0)


def test_progression_box_exact_rational_endpoints() -> None:
    assert progression_box(4, 9, 5, 0, 1) == (1, 1, 1)
    assert progression_box(4, 4, 5, 0, 1)[0] == 0
    assert progression_box(-5, 15, 5, 1, 2) == (3, -1, 3)
    assert progression_box(20, 20, 5, 0, 4) == (1, 4, 4)


def test_precision_zero_alias_and_height_one_reconstruction() -> None:
    parent, child = (0, 0, 1, 0), (0, 0, 0, 0)
    assert truncated(parent, child, 0) == truncated(parent, parent, 0)
    assert truncated(parent, child, 1) != truncated(parent, parent, 1)
    assert classify_box(parent, child, child, 3, 2, 1)["decision"] == "empty-coordinate"
    assert classify_box(parent, parent, parent, 3, 2, 1)["decision"] == "unique-hit"


def test_height_zero_and_hidden_family_are_distinct_from_candidate_uniqueness() -> None:
    zero = (0, 0, 0, 0)
    assert classify_box(zero, zero, zero, 3, 2, 0)["candidate_child"] == zero
    parent = (0, 0, 1, 0)
    result = classify_box(parent, zero, parent, 3, 2, 0)
    assert result["decision"] == "unresolved"
    assert result["candidate_counts"] == [1, 2, 2]


def test_first_source_pair_selects_containment_parent_not_visit_order() -> None:
    row = RowData((27, 17, 10))
    # Selection logic is tested independently of numerical profile validation.
    older = Profile(1, (0, 1, 0), 10, 8)
    newer = Profile(2, (0, 0, 0), 10 + 5077565, 8)
    assert not row.accept(older)
    assert row.accept(newer)
    assert row.parent == older
    assert row.known_child == newer
    group = Group()
    group.accept(older, older, 5077565)
    group.accept(newer, older, 5077565)
    assert (group.count, group.neutral, group.proper_neutral) == (2, 2, 1)
