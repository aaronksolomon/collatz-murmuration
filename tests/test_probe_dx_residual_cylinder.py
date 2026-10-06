import pytest

from tools.probe_dx_residual_cylinder import covered_refinement, mixed_witness, precision_allowance


def test_every_small_unit_address_has_a_covered_refinement():
    for k in range(1, 5):
        for address in range(1, 3**k):
            if address % 3 == 0:
                continue
            mapping, precision, residue = covered_refinement(address, k)
            witness = mixed_witness(mapping, precision, residue, 3, 2)
            assert witness["target"] % (3**k) == address
            assert witness["target"] % 4 == 3
            assert precision <= k + precision_allowance(k)
            assert witness["parent"] < witness["target"]


def test_early_crossing_can_cover_the_whole_prescribed_cylinder():
    mapping, precision, residue = covered_refinement(2, 4)
    assert mapping.word == "1"
    assert precision == 4 and residue == 2


def test_mixed_witness_preserves_both_addresses():
    mapping, precision, residue = covered_refinement(7, 2)
    witness = mixed_witness(mapping, precision, residue, 127, 8)
    assert witness["target"] % 256 == 127
    assert witness["target"] % 9 == 7


def test_nonunits_and_invalid_depths_are_rejected():
    for address, k in ((0, 1), (3, 2), (9, 2), (1, 0)):
        with pytest.raises(ValueError):
            covered_refinement(address, k)
