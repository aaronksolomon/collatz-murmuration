from itertools import product

from tools.probe_cylinder_residue_supply import (
    backward_chain_valid,
    count_admissible_residues,
    expected_positive_common_residue_count,
    make_entry,
)
from tools.profile_parity_cylinders import parity_cylinder_residue


def test_backward_chain_valid_accepts_inverse_compatible_roots() -> None:
    incoming = (1, 0, 1)
    valid_roots = [
        root
        for root in range(1, 3 ** sum(incoming) * 20)
        if backward_chain_valid(root, incoming)
    ]

    assert valid_roots
    assert all(root % 3 == 2 for root in valid_roots)


def test_common_residue_count_depends_on_incoming_odd_steps() -> None:
    for incoming in product((0, 1), repeat=4):
        for outgoing in product((0, 1), repeat=3):
            assert count_admissible_residues(incoming, outgoing) == (
                expected_positive_common_residue_count(incoming, outgoing)
            )


def test_entry_reports_common_and_canonical_moduli() -> None:
    incoming = (1, 0, 0, 0)
    outgoing = (1, 1, 0)
    entry = make_entry("case", (10, 5), incoming, outgoing)

    assert parity_cylinder_residue(outgoing) >= 0
    assert entry.incoming_odd_steps == 1
    assert entry.common_modulus == (1 << len(outgoing)) * (3 ** len(incoming))
    assert entry.canonical_modulus == (1 << len(outgoing)) * 3
    assert entry.residue_supply == 3 ** (len(incoming) - 1)
