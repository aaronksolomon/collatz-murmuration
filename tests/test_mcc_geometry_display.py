"""Check word/closure semantics without enumerating row populations."""

import pytest

from collatz.mcc import Ideal
from collatz.mcc_geometry_display import geometry_examples, selection_ideal


def test_crossing_prerequisites_and_filter_direction():
    parent = geometry_examples()[0][1]
    by_coord = {(c.a, c.b): c.gap for c in parent.cells}
    first = selection_ideal(parent, [by_coord[3, 1]], remove=False)
    assert first.word == "110101100"
    assert first.mass == 16
    second = selection_ideal(parent, [by_coord[2, 1]], remove=False)
    assert second.word == "110111000"
    assert {(c.a, c.b) for c in second.cells} == {(3, 1), (2, 2), (2, 1)}
    child = selection_ideal(parent, [by_coord[2, 1], by_coord[1, 2]], remove=True)
    assert parent.mass - child.mass == 18
    assert child.word == "111010100"


def test_each_supplied_cell_has_legal_closures_and_exact_mass_effect():
    for _, parent in geometry_examples():
        reference = Ideal(parent.row, (0,) * (parent.row.u + 1))
        for cell in parent.cells:
            for remove in (True, False):
                child = selection_ideal(parent, [cell.gap], remove=remove)
                assert child.gaps <= parent.gaps
                assert child.rho == reference.rho - 4 * child.mass
                assert child.word.count("1") == parent.row.u
        assert not selection_ideal(parent, [], remove=False).cells
        assert selection_ideal(parent, [], remove=True) == parent


def test_known_control_and_scope():
    _, control = geometry_examples()[1]
    assert control.mass == 1897
    assert control.row.D == 1631
    assert control.phase != 0
    assert len(control.cells) == 11
    assert len(geometry_examples()[2][1].cells) == 72
    with pytest.raises(ValueError, match="inside"):
        selection_ideal(control, [-1], remove=True)
