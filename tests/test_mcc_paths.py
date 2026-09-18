"""Reference certificates and independent nested-path legality checks."""

from fractions import Fraction

import pytest

from collatz.mcc import Ideal, Row, contained, enumerate_ideals, removals
from collatz.mcc_paths import generators, next_steps, walk_records
from collatz.mcc_theory import audit_catalog, bottom_obstruction, cap_certificate, cap_ideal, seam_applicable


def test_published_bottom_obstruction_and_distinct_mechanisms() -> None:
    parent = bottom_obstruction()
    moves = removals(parent, enumerate_ideals(parent.row))
    assert (parent.mass, parent.exposure, parent.row.D) == (1897, 1681, 1631)
    assert parent.phase != 0
    retained = [f for f in moves if f.retained_bottom_only]
    assert len(retained) == 15  # every nonempty subset of the four minima
    assert not any(f.neutral for f in retained)
    assert any(f.retained_bottom_only and not f.bottom_only for f in moves)


def test_cap_certificate_and_full_phase_minimality() -> None:
    row = Row(13, 8)
    cap = cap_ideal(row, 2)
    assert cap_certificate(row, 2)
    ideals = enumerate_ideals(row)
    downset = [i for i in ideals if contained(i, cap)]
    assert len(downset) > 1
    assert len({i.phase for i in downset}) == len(downset)
    assert all(check["passed"] for check in audit_catalog(ideals))
    with pytest.raises(ValueError):
        cap_ideal(row, -1)


@pytest.mark.parametrize("n,u", [(8, 5), (11, 6), (13, 8)])
def test_threshold_moves_against_all_proper_subfilters(n: int, u: int) -> None:
    row = Row(n, u)
    ideals = enumerate_ideals(row)
    origin = ideals[-1]
    for current in ideals[1:]:
        all_moves = removals(current, ideals)
        e = (origin.mass - current.mass) % row.D
        expected = {
            f.child
            for f in all_moves
            if f.mass >= row.D - e and not any(g.gaps < f.gaps and g.mass >= row.D - e for g in all_moves)
        }
        moves = next_steps(origin, current, ideals, mode="Next threshold")
        assert {f.child for f in moves} == expected
        for f in moves:
            r = len(generators(f))
            m, new_e = divmod(e + f.mass, row.D)
            if r >= 2:
                assert m == 1
                assert (r - 1) * new_e < row.D - e
                assert e + (r - 1) * new_e + r * (r + 1) // 2 <= row.D
    if seam_applicable(row):
        assert all((f.mass - row.D) % 8 != 0 for f in removals(origin, ideals))


def test_walk_exact_coordinates_and_bad_path() -> None:
    ideals = enumerate_ideals(Row(8, 5))
    path = [ideals[-1]]
    while moves := next_steps(path[0], path[-1], ideals):
        path.append(moves[0].child)
    records = walk_records(path)
    assert len(path[-1].cells) == 1
    for r, ideal in zip(records, path, strict=True):
        assert r["removed_mass"] == r["carry"] * 13 + r["defect"]
        assert ideal.root - path[0].root == Fraction(4 * r["removed_mass"], 13)
    with pytest.raises(ValueError):
        walk_records([path[-1], path[0]])
    with pytest.raises(ValueError):
        next_steps(path[-1], path[0], ideals)
    with pytest.raises(ValueError):
        next_steps(path[0], path[0], ideals, target=ideals[0])
    assert isinstance(path[0], Ideal)
