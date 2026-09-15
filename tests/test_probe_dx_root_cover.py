import csv
import time

import pytest

from tools.probe_dx_family_lab import Row
from tools.probe_dx_prefix_cover import root_interval
from tools.probe_dx_root_cover import RootOutput, first_root, forbidden_reason, root_count, run_row


@pytest.mark.parametrize("omit_three", [False, True])
def test_masked_counts_against_enumeration(omit_three):
    for depth in range(7):
        for residue in range(1 << depth):
            expected = [
                x for x in range(2, 152) if x % 4 == 3 and x % (1 << depth) == residue and (not omit_three or x % 3)
            ]
            assert root_count(depth, residue, 2, 151, omit_three) == len(expected)
            if expected:
                assert first_root(depth, residue, 2, omit_three) == expected[0]


@pytest.mark.parametrize("row", [Row(8, 5), Row(13, 8), Row(27, 17)])
@pytest.mark.parametrize("omit_three", [False, True])
def test_cover_is_disjoint_complete_and_every_prefix_is_actual(tmp_path, row, omit_three):
    output = RootOutput(tmp_path, {"test": True})
    try:
        result = run_row(row, omit_three, output, time.monotonic() + 30, 100000)
    finally:
        output.close("test_complete")
    lower, upper = root_interval(row)
    roots = {x for x in range(lower, upper + 1) if x % 4 == 3 and (not omit_three or x % 3)}
    seen = set()
    with (tmp_path / "rows.csv").open() as handle:
        records = list(csv.DictReader(handle))
    for record in records:
        if record["reason"] == "split":
            continue
        depth, residue = int(record["depth"]), int(record["residue"])
        members = {x for x in roots if x % (1 << depth) == residue}
        assert len(members) == int(record["root_count"])
        assert not seen.intersection(members)
        seen.update(members)
        for root in members:
            x, bits, weight = root, "", 0
            for step in range(depth):
                bit = x % 2
                bits += str(bit)
                x = (3 * x + 1) // 2 if bit else x // 2
                weight += bit
                if step < depth - 1:
                    assert not forbidden_reason(row, step + 1, weight)
            assert bits == record["prefix"]
            assert forbidden_reason(row, depth, weight) == record["reason"] or (
                record["reason"] == "nonreturn" and depth == row.n and x != root
            )
    assert result["status"] == "closed"
    assert seen == roots
    assert result["covered_roots"] == len(roots)


def test_cap_preserves_unresolved_root_partition(tmp_path):
    output = RootOutput(tmp_path, {"test": True})
    try:
        result = run_row(Row(27, 17), False, output, time.monotonic() + 30, 3)
    finally:
        output.close("test_complete")
    assert result["status"] == "node_cap"
    assert result["covered_roots"] + result["unresolved_roots"] == result["eligible_roots"]
    assert result["unresolved_roots"] > 0
    assert (tmp_path / "frontier.jsonl").stat().st_size > 0
