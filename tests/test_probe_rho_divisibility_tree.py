from tools.probe_rho_divisibility_tree import (
    adjacent_swap_neighbors,
    cyclic_interval_discrepancy,
    records_for_row,
)


def test_adjacent_swap_neighbors_canonicalizes_fixed_row() -> None:
    neighbors = adjacent_swap_neighbors((1, 1, 0, 1, 0))

    assert (1, 1, 1, 0, 0) in neighbors
    assert all(sum(neighbor) == 3 for neighbor in neighbors)


def test_cyclic_interval_discrepancy_separates_balanced_words() -> None:
    assert cyclic_interval_discrepancy((1, 1, 0, 1, 0)) == 1
    assert cyclic_interval_discrepancy((1, 1, 1, 0, 0)) == 2


def test_records_for_row_places_trivial_exact_cycle_at_top() -> None:
    records = records_for_row(2, 1, primitive_only=False)

    assert len(records) == 1
    assert records[0].exact
    assert records[0].rank == 1
    assert records[0].monotone_depth_to_top == 0
