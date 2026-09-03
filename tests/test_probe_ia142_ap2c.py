"""Focused tests for the AP-2c cell-family scale deletion audit."""

from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ap2c import (
    Profile,
    bridge_contains,
    cell_coordinates,
    hasse_edge_counts,
    output_paths,
    run_probe,
    semigroup_gaps,
)


def _write_fixture(path: Path) -> str:
    fields = ("profile_index", "flat_endpoint", "bridge_json")
    rows = (((0, 0, 0, 0), 1), ((0, 0, 1, 0), 3))
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index, (bridge, endpoint) in enumerate(rows, start=1):
            writer.writerow(
                {
                    "profile_index": index,
                    "flat_endpoint": endpoint,
                    "bridge_json": json.dumps(bridge, separators=(",", ":")),
                }
            )
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_gap_coordinates_and_bridge_membership() -> None:
    assert semigroup_gaps(3, 2) == (1,)
    cells = cell_coordinates(3, 2)
    assert len(cells) == 1
    cell = cells[0]
    assert (cell.gap, cell.phase, cell.level) == (1, 2, 0)
    assert not bridge_contains((0, 0, 0, 0), cell)
    assert bridge_contains((0, 0, 1, 0), cell)


def test_hasse_edges_are_typed_by_removed_cell() -> None:
    profiles = (
        Profile(1, 1, bytes((0, 0, 0, 0))),
        Profile(2, 3, bytes((0, 0, 1, 0))),
    )
    assert hasse_edge_counts(profiles, u=3, z=2, gaps=frozenset({1})) == {1: 1}


def test_probe_finds_isolated_zero_after_only_cell_deletion(tmp_path: Path) -> None:
    input_path = tmp_path / "profiles.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "ap2c"
    output = io.StringIO()
    state = run_probe(
        input_path=input_path,
        expected_input_sha256=digest,
        u=3,
        z=2,
        denominator=7,
        output_prefix=prefix,
        checkpoint_every=1,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-ap2c",
        log_path=tmp_path / "ap2c.log",
        command="focused-test",
        expected_profiles=2,
        expected_image_size=2,
        expected_collision_excess=0,
        expected_gap_count=1,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["cells_completed"] == 1
    assert state["witnesses"] == 1
    assert state["survivors"] == 0
    assert state["disposition"] == "cell_family_deletion_minimal"
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    assert output_paths(prefix).survivors.read_text(encoding="utf-8") == ""
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "profiles.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "ap2c"
    output_paths(prefix).cells.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=digest,
            u=3,
            z=2,
            denominator=7,
            output_prefix=prefix,
            checkpoint_every=1,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-ap2c",
            log_path=tmp_path / "ap2c.log",
            command="focused-test",
            expected_profiles=2,
            expected_image_size=2,
            expected_collision_excess=0,
            expected_gap_count=1,
            out=io.StringIO(),
        )
