"""Exact contained-catalog and physical-height controls for the barrier probe."""

from fractions import Fraction
from random import Random

import pytest

from collatz.mcc import Ideal, Row, contained, enumerate_ideals
from collatz.mcc_barrier import effective_physical_heights, iter_subideals, legal_growth_parent
from collatz.mcc_theory import neutral_pair_control


@pytest.mark.parametrize("n,u", [(8, 5), (13, 8)])
def test_contained_iterator_matches_complete_row(n: int, u: int) -> None:
    catalog = enumerate_ideals(Row(n, u))
    for parent in catalog:
        actual = tuple(iter_subideals(parent))
        expected = {child.L for child in catalog if contained(child, parent)}
        assert {child.L for child in actual} == expected
        assert len(actual) == len(expected)
        assert actual[0].L == (0,) * (u + 1)
        assert actual[-1] == parent


def test_physical_height_envelope_on_fixed_nonzero_phase_control() -> None:
    parent, _ = neutral_pair_control()
    heights = effective_physical_heights(parent)
    reference = Ideal(parent.row, (0,) * (parent.row.u + 1))
    assert len(heights) == parent.row.n
    assert min(heights) >= 0
    assert max(heights) == max(parent.L)
    state = parent.root
    for bit, height in zip(parent.word, heights, strict=True):
        assert state < 3 * 2**height * reference.root + Fraction(1, 2)
        state = (3 * state + 1) / 2 if bit == "1" else state / 2
    assert state == parent.root
    assert parent.phase != 0  # The state-envelope control assumes no integer cycle.


def test_growth_reproducible_and_includes_boundary_sizes() -> None:
    row = Row(13, 8)
    first = Random(0)
    second = Random(0)
    for size in (0, 3, 7, len(row.cells)):
        parent = legal_growth_parent(row, size, first)
        assert parent == legal_growth_parent(row, size, second)
        assert len(parent.cells) == size
        assert set(parent.gaps) <= {cell.gap for cell in row.cells}


@pytest.mark.parametrize("cells", [-1, True, 1.5, 1000])
def test_growth_rejects_bad_size(cells: object) -> None:
    with pytest.raises(ValueError):
        legal_growth_parent(Row(8, 5), cells, Random(0))  # type: ignore[arg-type]
