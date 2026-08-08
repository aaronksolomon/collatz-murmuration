"""Focused tests for APS valuation-failure geometry."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_valuation_geometry import (
    bridge_profile,
    failure_geometry,
    iter_legal_bridges,
    run_probe,
)


def test_streaming_bridge_generator_matches_small_known_row() -> None:
    assert tuple(iter_legal_bridges(4, 3)) == (
        (0, 0, 0, 0, 0),
        (0, 0, 0, 1, 0),
        (0, 0, 1, 0, 0),
        (0, 0, 1, 1, 0),
        (0, 0, 1, 2, 0),
    )


def test_failure_geometry_sparse_and_dense_cases() -> None:
    sparse = failure_geometry((1, 0, 0, 0, -1, 0, 0, 0))
    assert sparse.phases == (0, 4)
    assert sparse.spacings == (4, 4)
    assert sparse.longest_coherent_window == 3
    assert sparse.covering_radius == 2
    assert sparse.minimum_arc == 5
    assert sparse.sign_changes == 2

    singleton = failure_geometry((0, 0, -1, 0, 0))
    assert singleton.longest_coherent_window == 4
    assert singleton.covering_radius == 2
    assert singleton.minimum_arc == 1

    dense = failure_geometry((1, -1, 1, -1))
    assert dense.longest_coherent_window == 0
    assert dense.covering_radius == 0
    assert dense.minimum_arc == 4


def test_bridge_profile_records_exact_failure_arrays() -> None:
    record = bridge_profile((0, 0, 0, 0), u=3, z=2, denominator=5, profile_index=1)
    assert record["failure_count"] > 0
    assert len(json.loads(str(record["target_valuations"]))) == 3
    assert len(json.loads(str(record["actual_valuations"]))) == 3


def test_closest_row_localized_failure_family() -> None:
    for u in range(5, 9):
        bridge = (0, 0, 1, 1, 2, *(0 for _ in range(5, u + 1)))
        denominator = (1 << (2 * u - 1)) - 3**u
        record = bridge_profile(bridge, u=u, z=u - 1, denominator=denominator, profile_index=1)
        assert json.loads(str(record["shadow"])) == [4, 8, 7, 6, 5, *([4] * (u - 5))]
        assert json.loads(str(record["residual"])) == [0, 0, 1, *([0] * (u - 3))]
        assert json.loads(str(record["failure_phases"])) == [1, 2]
        assert record["longest_coherent_window"] == u - 2


def test_probe_streams_all_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "geometry"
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
    assert totals["profiles"] > 0
    for suffix in ("profiles.csv", "rows.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
