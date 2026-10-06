import csv
import time

import pytest

from tools.probe_dx_family_lab import Row, word_from_bridge
from tools.probe_dx_prefix_cover import interval_count
from tools.probe_dx_small_atlas import cylinder
from tools.probe_dx_window_automaton import (
    AutomatonOutput,
    Budget,
    direct_nonwrapping_pass,
    mechanical_numerators,
    run_pair,
    seam_rejection,
    selected_pairs,
    state_ceiling,
)
from tools.probe_eis_collision_circuits import iter_legal_bridges


def brute_predicate(row, bridge, length):
    word = word_from_bridge(row, bridge)
    for odd, position in enumerate(index for index, bit in enumerate(word) if bit):
        if position + length > row.n:
            continue
        pattern = 0
        for bit in word[position : position + length]:
            pattern = (pattern << 1) | bit
        cap = int(row.root) if odd == 0 else (2 ** (bridge[odd] + 1) * row.rho_mech - 1) // row.d
        if interval_count(cylinder(length, pattern)[0], 2**length, 1, cap) == 0:
            return False
    return True


@pytest.mark.parametrize("row", [Row(8, 5), Row(13, 8)])
@pytest.mark.parametrize("length", [2, 3, 4, 5])
def test_automaton_counts_match_complete_word_enumeration(tmp_path, row, length):
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        result = run_pair(row, length, output, Budget(time.monotonic() + 30, 100000))
    finally:
        output.close("test_complete")
    bridges = list(iter_legal_bridges(row.u, row.z))
    expected = sum(brute_predicate(row, bridge, length) for bridge in bridges)
    assert result["exact_survivors"] == expected
    assert (result["status"] == "closed") == (expected == 0)
    for bridge in bridges:
        word = word_from_bridge(row, bridge)
        assert direct_nonwrapping_pass(row, word, length) == brute_predicate(row, bridge, length)
    with (tmp_path / "states.csv").open() as handle:
        final = [
            record
            for record in csv.DictReader(handle)
            if record["kind"] == "layer_state" and int(record["depth"]) == row.n
        ]
    assert sum(int(record["count"]) for record in final) == expected
    for record in final:
        word = tuple(int(bit) for bit in f"{int(record['prefix_bits']):0{row.n}b}")
        assert sum(word) == row.u
        assert direct_nonwrapping_pass(row, word, length)


def test_unfiltered_baseline_counts_n27_without_word_enumeration(tmp_path):
    row = Row(27, 17)
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        # ell=1 tests only a one-bit odd cylinder, never empty for these caps.
        result = run_pair(row, 1, output, Budget(time.monotonic() + 30, 100000))
    finally:
        output.close("test_complete")
    assert result["exact_survivors"] == 312455


def test_partial_layer_has_checkpointed_accepted_deltas_and_remaining_parents(tmp_path):
    row = Row(13, 8)
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        result = run_pair(row, 5, output, Budget(time.monotonic() + 30, 10), chunk_states=1)
    finally:
        output.close("test_complete")
    assert result["status"] == "transition_cap"
    assert result["exact_survivors"] is None
    assert result["remaining_parent_count"] > 0
    with (tmp_path / "states.csv").open() as handle:
        records = list(csv.DictReader(handle))
    current = [
        record for record in records if record["kind"] == "layer_state" and int(record["depth"]) == result["depth"] - 1
    ]
    remaining = current[result["processed_parent_offset"] :]
    assert sum(int(record["count"]) for record in remaining) == result["remaining_parent_paths"]
    deltas = [
        record for record in records if record["kind"] == "accepted_delta" and int(record["depth"]) == result["depth"]
    ]
    assert sum(int(record["count"]) for record in deltas) == result["accepted_partial_paths"]


def test_pair_selection_keeps_independent_lengths_and_declared_order():
    assert selected_pairs("13:8:4,13:8:6", "8:5", "2,3") == [
        (Row(13, 8), 4),
        (Row(13, 8), 6),
        (Row(8, 5), 2),
        (Row(8, 5), 3),
    ]
    with pytest.raises(ValueError):
        selected_pairs("13:8:13", "", "")


def test_state_cap_does_not_commit_the_overflowing_parent(tmp_path):
    row = Row(13, 8)
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        result = run_pair(row, 5, output, Budget(time.monotonic() + 30, 100000), max_states=1)
    finally:
        output.close("test_complete")
    assert result["status"] == "state_cap"
    assert result["exact_survivors"] is None
    assert result["accepted_partial_states"] <= 1
    assert result["remaining_parent_count"] > 0
    assert '"kind": "uncommitted_parent"' in (tmp_path / "events.jsonl").read_text()


def brute_cyclic_pass(row, bridge, length):
    word = word_from_bridge(row, bridge)
    for odd, position in enumerate(index for index, bit in enumerate(word) if bit):
        pattern = 0
        for offset in range(length):
            pattern = (pattern << 1) | word[(position + offset) % row.n]
        cap = int(row.root) if odd == 0 else (2 ** (bridge[odd] + 1) * row.rho_mech - 1) // row.d
        if not interval_count(cylinder(length, pattern)[0], 2**length, 1, cap):
            return False
    return True


@pytest.mark.parametrize("row", [Row(8, 5), Row(13, 8)])
@pytest.mark.parametrize("length", [1, 3, 5, 7])
def test_cyclic_quotient_matches_exhaustive_words(tmp_path, row, length):
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        result = run_pair(row, length, output, Budget(time.monotonic() + 30, 100000), cyclic=True)
    finally:
        output.close("test_complete")
    bridges = list(iter_legal_bridges(row.u, row.z))
    assert result["exact_survivors"] == sum(brute_cyclic_pass(row, bridge, length) for bridge in bridges)
    for bridge in bridges:
        word = word_from_bridge(row, bridge)
        head = int("".join(map(str, word[: length - 1])), 2) if length > 1 else 0
        tail = int("".join(map(str, word[-(length - 1) :])), 2) if length > 1 else 0
        direct = direct_nonwrapping_pass(row, word, length)
        seam = seam_rejection(row, length, (row.u, tail, head))
        assert (direct and seam is None) == brute_cyclic_pass(row, bridge, length)


def test_known_n27_single_word_seam_witness():
    word = "111110101101110111101001000"
    certificate = seam_rejection(Row(27, 17), 11, (17, int(word[-10:], 2), int(word[:10], 2)))
    assert certificate["root_residue"] == 1805
    assert certificate["state_cap"] == 1728
    assert certificate["odd_index"] == 15


@pytest.mark.parametrize("row", [Row(8, 5), Row(13, 8)])
def test_phase_ceiling_bounds_every_rational_legal_profile(row):
    from fractions import Fraction

    mechanical = mechanical_numerators(row)
    for bridge in iter_legal_bridges(row.u, row.z):
        rho = sum(2 ** (row.positions[t] - bridge[t]) * 3 ** (row.u - 1 - t) for t in range(row.u))
        state = Fraction(rho, row.d)
        for t in range(row.u):
            assert state <= Fraction(2 ** bridge[t] * mechanical[t], row.d)
            gap = row.increments[t] + bridge[t] - bridge[t + 1]
            state = (3 * state + 1) / 2 ** (gap + 1)
        assert state == Fraction(rho, row.d)


@pytest.mark.parametrize("length", [3, 5, 7])
def test_phase_capped_cyclic_counts_against_direct_enumeration(tmp_path, length):
    row = Row(13, 8)
    expected = 0
    for bridge in iter_legal_bridges(row.u, row.z):
        word = word_from_bridge(row, bridge)
        passes = True
        for t in range(row.u):
            start = row.positions[t] - bridge[t]
            pattern = int("".join(str(word[(start + j) % row.n]) for j in range(length)), 2)
            cap = state_ceiling(row, t, bridge[t], True)
            if not interval_count(cylinder(length, pattern)[0], 2**length, 1, cap):
                passes = False
        expected += passes
    output = AutomatonOutput(tmp_path, {"test": True})
    try:
        result = run_pair(row, length, output, Budget(time.monotonic() + 30, 100000), cyclic=True, phase_caps=True)
    finally:
        output.close("test_complete")
    assert result["exact_survivors"] == expected
