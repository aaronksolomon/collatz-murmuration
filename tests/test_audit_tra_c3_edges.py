from tools.audit_tra_c3_edges import edge_audit, fully_covered


def test_local_obstruction_has_no_monochromatic_neighbor() -> None:
    _, labels, uncovered = edge_audit([frozenset(), frozenset({0})], [0, 2], 5, 1)
    assert labels == [-1, 1]
    assert uncovered == [0, 1]


def test_tft_r17_global_example_has_full_incident_coverage() -> None:
    weights = [10, 4, 5, 7]
    ideals = [frozenset(i for i in range(4) if mask >> i & 1) for mask in range(16)]
    masses = [sum(weights[i] for i in ideal) for ideal in ideals]
    neighbors, _, uncovered = edge_audit(ideals, masses, 100, 13)
    assert all(len(row) == 4 for row in neighbors)
    assert uncovered == []


def test_coverage_must_be_internal_to_the_selected_state() -> None:
    assert fully_covered(0b11, [0b10, 0b01])
    assert not fully_covered(0b01, [0b10, 0b01])
