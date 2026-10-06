import math

from tools.probe_wall_forced_address import (
    address_records,
    cylinder_state,
    forced_record,
    mechanical_rooted_word,
)
from tools.profile_parity_cylinders import apply_word, parity_cylinder_residue


def test_incremental_cylinder_state_matches_generic_helper() -> None:
    word = mechanical_rooted_word(19, 12)[:7]
    state = cylinder_state(word)
    assert state.residue == parity_cylinder_residue(word)
    assert state.endpoint == apply_word(word, state.residue)
    assert state.modulus == 1 << len(word)
    assert state.odd_coefficient == 3 ** sum(word)


def test_address_records_measure_consecutive_unchanged_residues() -> None:
    word = mechanical_rooted_word(19, 12)
    row = {"row_type": "test", "k": "0", "j": "0", "u": "12"}
    [record] = address_records(word=word, row=row, alphas=(0.25,))
    cap = int(record["B"])
    baseline = parity_cylinder_residue(word[:cap])
    tau = cap
    while tau < len(word) and parity_cylinder_residue(word[: tau + 1]) == baseline:
        tau += 1
    assert int(record["tau_B"]) == tau
    assert int(record["zero_run"]) == tau - cap


def test_forced_record_reports_a_complete_classification() -> None:
    word = mechanical_rooted_word(19, 12)
    row = {"row_type": "test", "k": "0", "j": "0", "u": "12"}
    record = forced_record(word=word, row=row)
    assert record["classification"] in {
        "suffix_range_failure",
        "exact_closure",
        "odd_count_mismatch",
        "selected_root_not_maximum_walk",
        "first_defect_before_cap_or_absent",
        "late_branch_survivor",
    }
    assert int(record["B"]) == 5
    assert int(record["required_suffix_ones"]) == 8
    assert 0.0 <= float(record["forced_suffix_odd_density"]) <= 1.0
    assert math.isclose(
        float(record["odd_density_deficit"]),
        (int(record["required_suffix_ones"]) - int(record["forced_suffix_ones"])) / (19 - int(record["B"])),
    )


def test_mechanical_word_is_at_its_zero_bridge_root() -> None:
    word = mechanical_rooted_word(19, 12)
    positions = [index for index, bit in enumerate(word) if bit]
    gaps = tuple(
        positions[(index + 1) % len(positions)] - position - 1
        if index + 1 < len(positions)
        else len(word) - position + positions[0] - 1
        for index, position in enumerate(positions)
    )
    expected = tuple(((phase + 1) * 7) // 12 - (phase * 7) // 12 for phase in range(12))
    assert gaps == expected
