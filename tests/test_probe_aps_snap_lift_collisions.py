"""Focused tests for the APS exact snap--lift collision census."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_snap_lift_collisions import (
    centered_residue,
    child_data,
    combined_period,
    cyclic_component_count,
    inverse_top_pair,
    iter_legal_inverse_top_pairs,
    lift_record,
    run_probe,
)
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import row_denominator


def test_centered_residue_uses_unique_odd_modulus_cell() -> None:
    assert [centered_residue(value, 5) for value in range(5)] == [0, 1, 2, -2, -1]


def test_top_clipping_bijection_exhausts_nonzero_legal_bridges() -> None:
    bridges = tuple(iter_legal_bridges(4, 3))
    pairs = tuple(iter_legal_inverse_top_pairs(4, 3))
    assert len(pairs) == len(bridges) - 1
    assert {parent for parent, _, _ in pairs} == {bridge for bridge in bridges if max(bridge) > 0}
    for parent, child, top_set in pairs:
        assert inverse_top_pair(parent) == (child, top_set)
        rebuilt = tuple(child[index] + int(index in top_set) for index in range(4)) + (0,)
        assert rebuilt == parent


def test_local_support_and_period_helpers() -> None:
    assert cyclic_component_count((1, 2, 4), 6) == 2
    assert cyclic_component_count(tuple(range(5)), 5) == 1
    assert combined_period((0, 1, 0, 1), (0, 1, 0, 1, 0)) == 2


def test_lift_record_matches_exact_character_gate() -> None:
    u, z = 4, 3
    denominator = row_denominator(u, z)
    parent, child_bridge, top_set = next(iter_legal_inverse_top_pairs(u, z))
    child = child_data(child_bridge, u=u, z=z, denominator=denominator)
    record = lift_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=denominator,
        lift_index=1,
    )
    assert int(record["absolute_character_defect"]) <= denominator // 2
    assert int(record["exact_collision"]) == (int(record["centered_character_defect"]) == 0)
    assert json.loads(str(record["top_set"]))


def test_probe_streams_all_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "snap_lift"
    totals = run_probe(
        Namespace(
            min_u=3,
            max_u=5,
            heartbeat_seconds=1000.0,
            checkpoint_interval=2,
            output_prefix=prefix,
        ),
        out=None,
    )
    assert totals["lifts"] > 0
    for suffix in ("lifts.csv", "collisions.csv", "rows.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert all(int(row["legal_inverse_top_lifts"]) == int(row["legal_bridges"]) - 1 for row in rows)
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
