from tools.probe_tra_hall import exact_partition, hall_by_label, hasse, intervals, matching_witness


def test_hall_witness_and_augmenting_reassignment() -> None:
    assert matching_witness({0: [5, 6], 1: [5]})["deficiency"] == 0
    witness = matching_witness({0: [5], 1: [5], 2: [6, 7]})
    assert witness["deficiency"] == 1
    assert witness["X"] == [0, 1]
    assert witness["neighbors"] == [5]


def test_fork_has_hall_and_partition_obstruction() -> None:
    masks = [0, 1, 3, 5, 7]
    upper, lower = hasse(masks)
    labels = [-1, -1, 1, 1, 1]
    witnesses = hall_by_label(labels, upper, lower)
    assert any(w["label"] == 1 and w["deficiency"] == 1 for w in witnesses)
    assert exact_partition(labels, intervals(masks))["status"] == "unsat"


def test_boolean_tree_failure_can_still_have_partition() -> None:
    weights = [10, 4, 5, 7]
    masks = list(range(16))
    labels = [1 if sum(w for i, w in enumerate(weights) if m >> i & 1) > 13 else -1 for m in masks]
    upper, lower = hasse(masks)
    assert not any(w["deficiency"] for w in hall_by_label(labels, upper, lower))
    assert exact_partition(labels, intervals(masks))["status"] == "sat"
