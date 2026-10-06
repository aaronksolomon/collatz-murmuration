"""Focused tests for the streamed OAC first-crossing core probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_oac_first_crossing_cores import (
    componentwise_leq,
    filter_corner_count,
    run_probe,
    strictly_componentwise_lt,
)
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments


def test_componentwise_comparability_and_generator_count() -> None:
    child = (0, 0, 0, 0)
    parent = (0, 0, 1, 0)
    assert componentwise_leq(child, parent)
    assert strictly_componentwise_lt(child, parent)
    assert filter_corner_count(parent, child, lower_mechanical_increments(3, 2)) == 1


def test_probe_streams_panel_artifacts(tmp_path: Path) -> None:
    csv_path = tmp_path / "cores.csv"
    jsonl_path = tmp_path / "cores.jsonl"
    md_path = tmp_path / "cores.md"
    result = run_probe(
        Namespace(
            min_u=3,
            max_u=5,
            heartbeat_seconds=1000.0,
            output_csv=csv_path,
            output_jsonl=jsonl_path,
            output_md=md_path,
        ),
        out=None,
    )
    assert result["rows_completed"] > 0
    with csv_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert set(rows[0]) == {
        "n",
        "u",
        "z",
        "denominator",
        "profiles_checked",
        "parent_bridge",
        "child_bridge",
        "filter_normalized_mass",
        "overshoot",
        "corner_count",
        "principal",
    } if rows else True
    events = [json.loads(line) for line in jsonl_path.read_text(encoding="utf-8").splitlines()]
    assert events[0]["event"] == "start"
    assert any(event["event"] == "row_complete" for event in events)
    assert "OAC First-Crossing Core Probe" in md_path.read_text(encoding="utf-8")
