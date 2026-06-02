from math import isinf

from tools.probe_rho_integer_tree import (
    integer_tree_records,
    positive_residue_witness,
    relative_return_bits,
)


def test_positive_residue_witness_uses_modulus_for_zero_residue() -> None:
    assert positive_residue_witness(0, 8) == 8
    assert positive_residue_witness(3, 8) == 3


def test_integer_tree_records_identifies_trivial_integer_cycle() -> None:
    records = integer_tree_records(2, 1, primitive_only=False, radius=1)

    assert len(records) == 1
    assert records[0].nearest_start == 1
    assert records[0].nearest_end == 1
    assert records[0].endpoint_gap == 0
    assert isinf(records[0].return_bits)


def test_integer_tree_records_attaches_integer_witnesses_to_rho_tree() -> None:
    records = integer_tree_records(5, 3, primitive_only=True, radius=1)

    assert len(records) == 2
    assert records[0].tree.rank == 1
    assert records[0].least_start > 0
    assert records[0].nearest_start > 0
    assert records[0].endpoint_gap > 0
    assert records[0].return_bits == relative_return_bits(records[0].relative_gap)
