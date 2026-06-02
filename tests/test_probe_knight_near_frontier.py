from math import isinf

from tools.probe_knight_near_frontier import (
    cyclic_hamming_distance,
    panel_record,
)


def test_cyclic_hamming_distance_uses_best_rotation() -> None:
    assert cyclic_hamming_distance((1, 1, 0, 1, 0), (1, 0, 1, 1, 0)) == 0
    assert cyclic_hamming_distance((1, 1, 1, 0, 0), (1, 0, 1, 1, 0)) == 2


def test_panel_record_identifies_trivial_high_cycle_symmetry() -> None:
    record = panel_record((1, 0), floor_ratio=1.0, relative_gap=0.0)

    assert record.christoffel_distance == 0
    assert record.reverse_distance == 0
    assert isinf(record.forward_return_bits)
    assert isinf(record.reverse_return_bits)
    assert record.reverse_return_delta == 0
