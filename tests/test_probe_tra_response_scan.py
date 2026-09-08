from tools.probe_tra_response_box import Profile, response_numerators
from tools.probe_tra_response_scan import adverse_prefixes, cell_weight_witness, dominance_flags, select_parents


def test_primary_rejection_is_distinct_from_count_narrowing() -> None:
    assert dominance_flags([4, 4, 8]) == (False, [])
    assert dominance_flags([4, 2, 8]) == (False, [1])
    assert dominance_flags([4, 0, 8]) == (True, [1])
    assert dominance_flags([0, 0, 8]) == (False, [])


def test_full_parent_has_no_adverse_prefix_gain() -> None:
    assert adverse_prefixes((0, 0, 1, 0), 3, 2) == []
    assert adverse_prefixes((0, 0, 0, 0), 3, 2) == []
    # This legal mechanical prefix at t=3 has j_t=5 and 3^t=27.
    assert adverse_prefixes((0, 0, 0, 0, 0), 4, 3) == [3]


def test_small_panel_keeps_zero_parent_in_source_order() -> None:
    later = Profile(2, (0, 0, 1, 0), 19, 3)
    first = Profile(1, (0, 0, 0, 0), 23, 1)
    assert select_parents([later, first], 13, 3, 2) == [first, later]


def test_independent_positive_cell_expansion_replays_response_numerators() -> None:
    parent, child = (0, 0, 1, 0), (0, 0, 0, 0)
    witness = cell_weight_witness(parent, child, child, 3, 2)
    assert witness["cells"] == [{"temporal": 2, "height": 1, "label": 1, "weights": [4, 6, 9]}]
    assert witness["lower_mass_numerators"] == list(response_numerators(parent, child, 3, 2))
    assert witness["upper_mass_numerators"] == witness["lower_mass_numerators"]
