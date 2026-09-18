"""Independent word/poset checks for the small-row MCC laboratory."""

from fractions import Fraction
from itertools import combinations

import pytest

from collatz.mcc import (
    Ideal,
    Removal,
    Row,
    classify_row,
    enumerate_ideals,
    ideal_from_gaps,
    ideal_from_residues,
    mcc_status,
    mechanism_counts,
    removals,
)
from collatz.mcc import (
    test_claim as evaluate_claim,
)
from collatz.v5_boundary import build_v5_boundary_state


def test_example_cells_and_word() -> None:
    row = Row(8, 5)
    ideal = ideal_from_gaps(row, [1, 4])
    assert [(c.gap, c.mass) for c in row.cells] == [(1, 9), (2, 8), (4, 6), (7, 4)]
    assert ideal.L == (0, 0, 1, 1, 0, 0)
    assert ideal.H == (0, 1, 0, 0, 1)
    assert ideal.occupancy == ((0, 1, 0, 0, 1),)
    assert ideal.word == "11110010"
    assert ideal.rho == 259
    assert ideal.root == Fraction(259, 13)
    assert ideal.mass == 15
    assert ideal.exposure == 6
    assert set(row.edges) == {(1, 4), (4, 7), (2, 7)}
    assert ideal_from_residues(row, ideal.H) == ideal


@pytest.mark.parametrize("n,u", [(8, 5), (11, 6), (12, 7), (13, 8)])
def test_catalog_matches_independent_word_necklaces(n: int, u: int) -> None:
    row = Row(n, u)
    ideals = enumerate_ideals(row)
    # Enumerate all binary words independently; canonical rotation classes
    # must match the legal catalog bijectively, not just its predicted size.
    necklaces = set()
    for ones in combinations(range(n), u):
        positions = set(ones)
        word = "".join(str(int(i in positions)) for i in range(n))
        necklaces.add(min(word[k:] + word[:k] for k in range(n)))
    actual = {min(ideal.word[k:] + ideal.word[:k] for k in range(n)) for ideal in ideals}
    assert actual == necklaces
    assert len(ideals) == row.ideal_count == len(necklaces)
    for ideal in ideals:
        external = build_v5_boundary_state(ideal.word)
        assert external.L == ideal.L
        assert external.H == ideal.H
        assert external.N_L == ideal.rho
        assert ideals[0].rho - ideal.rho == 4 * ideal.mass
        assert (ideal.core_residue == 0) == (ideal.phase == 0)
        assert pow(row.q, row.u, row.D) == pow(2, -1, row.D)
        assert pow(row.q, row.z, row.D) == 2 * pow(3, -1, row.D) % row.D


def test_all_subsets_independently_check_legal_removals() -> None:
    row = Row(8, 5)
    ideals = enumerate_ideals(row)
    gaps = [c.gap for c in row.cells]
    valid = []
    for mask in range(1 << len(gaps)):
        chosen = {g for i, g in enumerate(gaps) if mask >> i & 1}
        if all(q not in chosen or p in chosen for p, q in row.edges):
            valid.append(frozenset(chosen))
    assert {ideal.gaps for ideal in ideals} == set(valid)
    for parent in ideals:
        moves = removals(parent, ideals)
        expected = {J for J in valid if J and J < parent.gaps}
        assert {F.child.gaps for F in moves} == expected
        assert parent.exposure == max((F.mass for F in moves), default=0)
        for move in moves:
            assert move.child.root - parent.root == Fraction(4 * move.mass, row.D)
            assert move.neutral == (move.child.phase == parent.phase)


def test_exposure_is_not_completion_and_mcc_is_vacuous() -> None:
    row = Row(8, 5)
    ideals = enumerate_ideals(row)
    parent = ideal_from_gaps(row, [1, 2, 4, 7])
    moves = removals(parent, ideals)
    assert parent.exposure == 19
    assert parent.exposed and parent.phase != 0
    assert {F.mass for F in moves} == {4, 10, 12, 18, 19}
    assert not any(F.neutral for F in moves)
    assert {F.mass for F in moves if F.first_crossing} == {18, 19}
    records = classify_row(ideals)
    assert "Vacuous" in mcc_status(records)
    ambient = evaluate_claim(ideals, premise=lambda ideal: ideal.exposed, allowed=lambda F: True)
    assert any(r["status"] == "counterexample to supplied claim" for r in ambient)
    assert not evaluate_claim(ideals, premise=lambda ideal: ideal.exposed and ideal.phase == 0, allowed=lambda F: True)


def test_mechanisms_and_empty_child_boundary() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    moves = removals(ideals[-1], ideals)
    rows = mechanism_counts(moves)
    assert rows[0]["legal removals"] == 5
    assert rows[1]["legal removals"] == 1
    assert rows[2]["legal removals"] == 0
    with pytest.raises(ValueError, match="nonempty proper child"):
        Removal(ideals[-1], ideals[0])


@pytest.mark.parametrize("n,u", [(8, 4), (7, 5), (10, 5), (8.0, 5), (0, 0)])
def test_invalid_rows(n: int, u: int) -> None:
    with pytest.raises(ValueError):
        Row(n, u)


def test_invalid_shapes_and_resource_guard() -> None:
    row = Row(8, 5)
    with pytest.raises(ValueError):
        ideal_from_gaps(row, [4])
    with pytest.raises(ValueError):
        ideal_from_gaps(row, [7])
    with pytest.raises(ValueError):
        ideal_from_gaps(row, [3])
    with pytest.raises(ValueError):
        Ideal(row, (0, 1, 0, 0, 0, 0))
    with pytest.raises(ValueError):
        ideal_from_residues(row, [0, 1])
    with pytest.raises(ValueError, match="interactive limit"):
        enumerate_ideals(Row(21, 13))


def test_incomplete_catalog_cannot_claim_counterexample() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    with pytest.raises(ValueError, match="complete"):
        evaluate_claim(ideals[:-1], premise=lambda parent: True, allowed=lambda move: True)
    with pytest.raises(ValueError, match="complete"):
        classify_row(ideals[:-1] + ideals[:1])
