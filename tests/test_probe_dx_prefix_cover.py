import csv
import time
from collections import Counter
from itertools import product

import pytest

from tools.probe_dx_family_lab import Row, word_from_bridge
from tools.probe_dx_prefix_cover import (
    ApparentCycleError,
    Prefix,
    PrefixOutput,
    canonical_root_count,
    canonical_root_cylinder,
    completion_table,
    cylinder_step,
    interval_count,
    interval_first,
    legal_prefix,
    prefix_population,
    root_interval,
    run_row,
    selected_rows,
)
from tools.probe_eis_collision_circuits import iter_legal_bridges


def trajectory(start, bits):
    value = start
    for bit in bits:
        assert value % 2 == bit
        value = (3 * value + 1) // 2 if bit else value // 2
    return value


def test_cylinders_against_all_small_parity_words():
    for length in range(7):
        for bits in product((0, 1), repeat=length):
            residue = endpoint = weight = 0
            for depth, bit in enumerate(bits):
                residue, endpoint, weight = cylinder_step(depth, residue, endpoint, weight, bit)
            assert 0 <= residue < 2**length
            for quotient in range(5):
                assert trajectory(residue + 2**length * quotient, bits) == endpoint + 3**weight * quotient


def test_explicit_rows_and_exact_panel_are_ordered_and_deduplicated():
    assert selected_rows("13:8", 8, 13) == [Row(13, 8), Row(8, 5), Row(12, 7)]
    assert selected_rows("13:8,13:8", None, None) == [Row(13, 8)]
    for arguments in (("", None, None), ("13:8", 8, None), ("13:8", None, 13)):
        with pytest.raises(ValueError):
            selected_rows(*arguments)


def test_trivial_positive_cycle_is_retained_by_pure_cylinder():
    residue, endpoint, weight = cylinder_step(0, 0, 0, 0, 1)
    residue, endpoint, weight = cylinder_step(1, residue, endpoint, weight, 0)
    assert (residue, endpoint, weight) == (1, 1, 1)
    assert interval_count(residue, 4, 1, 1) == 1
    assert trajectory(1, (1, 0)) == 1


def test_interval_count_is_exact_including_empty_intervals():
    for modulus in range(1, 12):
        for residue in range(modulus):
            for lower in range(-3, 5):
                for upper in range(-4, 10):
                    actual = [value for value in range(lower, upper + 1) if value % modulus == residue]
                    assert interval_count(residue, modulus, lower, upper) == len(actual)
                    if actual:
                        assert interval_first(residue, modulus, lower) == actual[0]
    with pytest.raises(ValueError):
        interval_count(0, 0, 1, 2)


def test_canonical_root_cylinder_intersection_against_direct_integers():
    for depth in range(7):
        for residue in range(2**depth):
            for lower, upper in ((1, 100), (4, 8), (1, 3), (10, 9)):
                roots = [value for value in range(lower, upper + 1) if value % 4 == 3 and value % (2**depth) == residue]
                assert canonical_root_count(depth, residue, lower, upper) == len(roots)
                effective = canonical_root_cylinder(depth, residue)
                if roots:
                    assert effective is not None
                    assert interval_first(*effective, lower) == roots[0]


@pytest.mark.parametrize("row,interval,root", [(Row(13, 8), (4, 8), 7), (Row(22, 13), (1, 3), 3)])
def test_canonical_root_is_already_pinned_before_first_query(tmp_path, row, interval, root):
    assert root_interval(row) == interval
    lower, upper = interval
    assert canonical_root_count(0, 0, lower, upper) == 1
    assert canonical_root_count(1, 1, lower, upper) == 1
    output = PrefixOutput(tmp_path, {"test": True})
    try:
        run_row(
            row,
            output,
            deadline=time.monotonic() + 30,
            max_nodes=3,
            max_root_candidates=10000,
            max_dp_cells=10000,
        )
    finally:
        output.close("test_complete")
    with (tmp_path / "prefixes.csv").open() as handle:
        records = list(csv.DictReader(handle))
    assert records[0]["root_pinned"] == "True"
    assert records[0]["modulus"] == "1"
    assert records[0]["effective_root_modulus"] == "4"
    assert int(records[0]["candidate_first"]) == int(records[0]["candidate_last"]) == root
    assert records[1]["parent_root_pinned"] == "True"


@pytest.mark.parametrize("row", [Row(5, 3), Row(8, 5), Row(13, 8), Row(16, 9)])
def test_completion_counts_and_all_prefix_populations(row):
    words = [word_from_bridge(row, bridge) for bridge in iter_legal_bridges(row.u, row.z)]
    completions = completion_table(row)
    populations = prefix_population(row, completions)
    assert completions[0][0] == len(words)
    for depth in range(row.n + 1):
        prefixes = Counter(word[:depth] for word in words)
        assert populations[depth] == len(prefixes)
        for prefix, count in prefixes.items():
            assert legal_prefix(row.n, row.u, depth, sum(prefix))
            assert completions[depth][sum(prefix)] == count


def test_root_interval_encloses_every_integral_root_candidate():
    row = Row(13, 8)
    lower, upper = root_interval(row)
    for bridge in iter_legal_bridges(row.u, row.z):
        word = word_from_bridge(row, bridge)
        rho = 0
        for index, bit in enumerate(word):
            rho = 3**bit * rho + bit * 2**index
        assert 3**row.u - 2**row.u <= rho <= row.rho_mech
        if rho % row.d == 0:
            assert lower <= rho // row.d <= upper


def test_streamed_cover_matches_brute_prefix_filter_and_partition(tmp_path):
    row = Row(13, 8)
    output = PrefixOutput(tmp_path, {"test": True})
    try:
        status = run_row(
            row,
            output,
            deadline=time.monotonic() + 30,
            max_nodes=10_000,
            max_root_candidates=10_000,
            max_dp_cells=10_000,
        )
    finally:
        output.close("test_complete")
    assert status == "complete"
    words = [word_from_bridge(row, bridge) for bridge in iter_legal_bridges(row.u, row.z)]
    lower, upper = root_interval(row)
    with (tmp_path / "rows.csv").open() as handle:
        rows = list(csv.DictReader(handle))
    for record in rows:
        depth = int(record["depth"])
        expected = []
        for word in words:
            residue = endpoint = weight = 0
            for length, bit in enumerate(word[:depth]):
                residue, endpoint, weight = cylinder_step(length, residue, endpoint, weight, bit)
            if canonical_root_count(depth, residue, lower, upper):
                expected.append(word)
        assert int(record["surviving_completions"]) == len(expected)
        assert int(record["cumulative_pruned_completions"]) + len(expected) == len(words)
    with (tmp_path / "pruned.csv").open() as handle:
        rejected = list(csv.DictReader(handle))
    assert all(int(record["candidate_count"]) == 0 for record in rejected)
    pruned_count = sum(int(record["completion_count"]) for record in rejected)
    assert pruned_count + int(rows[-1]["surviving_completions"]) == len(words)


def test_partial_node_cap_preserves_full_unresolved_partition(tmp_path):
    row = Row(13, 8)
    output = PrefixOutput(tmp_path, {"test": True})
    try:
        status = run_row(
            row,
            output,
            deadline=time.monotonic() + 30,
            max_nodes=3,
            max_root_candidates=10_000,
            max_dp_cells=10_000,
        )
    finally:
        output.close("test_complete")
    with (tmp_path / "rows.csv").open() as handle:
        records = list(csv.DictReader(handle))
    final = records[-1]
    assert status == "node_cap"
    assert int(final["cumulative_pruned_completions"]) + int(final["unresolved_completions"]) == 99
    assert int(final["visited_nodes"]) <= 3


@pytest.mark.parametrize("root_cap,cell_cap,expected", [(1, 10000, "root_cap"), (10000, 1, "dp_cell_cap")])
def test_declared_caps_preserve_unsearched_root(tmp_path, root_cap, cell_cap, expected):
    row = Row(21, 13)
    output = PrefixOutput(tmp_path, {"test": True})
    try:
        status = run_row(
            row,
            output,
            deadline=time.monotonic() + 30,
            max_nodes=10000,
            max_root_candidates=root_cap,
            max_dp_cells=cell_cap,
        )
    finally:
        output.close("test_complete")
    assert status == expected
    with (tmp_path / "rows.csv").open() as handle:
        record = next(csv.DictReader(handle))
    assert int(record["unresolved_completions"]) == 9690
    assert int(record["cumulative_pruned_completions"]) == 0


def test_apparent_cycle_gate_flushes_witness_before_raising(tmp_path):
    output = PrefixOutput(tmp_path, {"test": True})
    # Synthetic corrupted endpoint, not an asserted legal cycle: test the audit gate.
    suspect = Prefix("11000", 3, 3, 2, 1, 1)
    try:
        with pytest.raises(ApparentCycleError):
            output.node(Row(5, 3), suspect, 3, 3, "survivor", 1)
        with (tmp_path / "prefixes.csv").open() as handle:
            witness = next(csv.DictReader(handle))
        assert witness["cycle_hits"] == "1"
        assert witness["candidate_first"] == "3"
        assert '"kind": "apparent_cycle"' in (tmp_path / "events.jsonl").read_text()
    finally:
        output.close("test_complete")
