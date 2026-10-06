"""Engineering regressions on explicit known fixtures, not a research census."""

from copy import deepcopy

import pytest
from target_check import check_packet, check_target

from collatz.mcc import Ideal
from collatz.mcc_theory import eroded_ideal, neutral_pair_control


def packet() -> dict:
    parent, _ = neutral_pair_control()
    return {
        "n": 27,
        "u": 17,
        "parent_L": list(parent.L),
        "targets": [{"label": "known_carry_five", "mass": 5 * parent.row.D}],
    }


def test_known_neutral_pair_decodes_exactly() -> None:
    result = check_packet(packet())
    parent, child = neutral_pair_control()
    target = result["targets"][0]
    assert result["joint_proper_filter_realization"]
    assert target["decoded_word"] == "110110111010111011101101000"
    assert target["child_L"] == list(child.L)
    assert target["cell_mass_sum"] == 25387825
    assert target["removed_cells"] == 10
    assert target["neutral"] and result["parent_phase"] == 1750488
    assert not result["parent_is_zero"]
    assert result["union_mass"] == parent.mass - child.mass


def test_shared_parent_union_counts_overlap_once() -> None:
    parent, child = neutral_pair_control()
    eroded = eroded_ideal(parent, 1)
    data = packet()
    data["targets"].append({"label": "erosion", "mass": parent.mass - eroded.mass})
    result = check_packet(data)
    common_removed = parent.gaps - (child.gaps & eroded.gaps)
    expected = sum(c.mass for c in parent.cells if c.gap in common_removed)
    assert result["joint_proper_filter_realization"]
    assert result["union_mass"] == expected
    assert expected < sum(r["cell_mass_sum"] for r in result["targets"])


def test_core_containment_is_separate_from_filter_existence() -> None:
    parent, child = neutral_pair_control()
    data = packet()
    data["core_child_L"] = list(child.L)
    assert check_packet(data)["joint_proper_filter_realization"]
    data["core_child_L"] = [0] * (parent.row.u + 1)
    rejected = check_packet(data)
    target = rejected["targets"][0]
    assert target["exists"] and target["proper"]
    assert target["status"] == "missing_required_core"
    assert not rejected["joint_proper_filter_realization"]


def test_empty_and_full_removals_never_count_as_proper() -> None:
    parent, _ = neutral_pair_control()
    for mass, status in ((0, "empty_filter"), (parent.mass, "full_filter")):
        result = check_target(parent, mass)
        assert result["exists"] and not result["proper"]
        assert result["status"] == status


def test_outside_mass_range_is_not_a_search_failure() -> None:
    parent, _ = neutral_pair_control()
    for mass in (-1, parent.mass + 1):
        assert check_target(parent, mass)["status"] == "outside_mass_range"


def test_exact_legal_word_outside_parent_is_rejected() -> None:
    parent, _ = neutral_pair_control()
    outside = Ideal(parent.row, (0, 0, 1, 1) + (0,) * 14)
    result = check_target(parent, parent.mass - outside.mass)
    assert result["decoded_word"] == outside.word
    assert result["decoded_rho"] == outside.rho
    assert result["status"] == "outside_parent"
    assert not result["exists"]


def test_matching_dyadic_residue_does_not_replace_exact_mass() -> None:
    parent, _ = neutral_pair_control()
    full = Ideal(parent.row, parent.row.U[:-1] + (0,))
    target = 2 ** (parent.row.n - 2)
    # This explicit shifted numerator decodes the same word. The exact
    # numerator check must reject it despite its matching dyadic residue.
    result = check_target(full, target)
    assert not result["exists"]
    assert result["status"] == "dyadic_alias"
    assert result["decoded_word"] == full.word


def test_resource_and_schema_validation() -> None:
    data = packet()
    data["n"] = 257
    with pytest.raises(ValueError, match="256"):
        check_packet(data)
    data = packet()
    data["targets"][0]["mass"] = True
    with pytest.raises(ValueError, match="integer"):
        check_packet(data)
    data = packet()
    data["targets"].append(deepcopy(data["targets"][0]))
    with pytest.raises(ValueError, match="distinct"):
        check_packet(data)
    data = packet()
    data["parent_L"][0] = 1
    with pytest.raises(ValueError):
        check_packet(data)
