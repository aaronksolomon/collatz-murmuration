"""Focused tests for APS near-collision geometry."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_near_collision_geometry import (
    analyze_lift,
    factor_complexity,
    interval_source_holonomy,
    run_probe,
    separation_width,
)
from tools.probe_aps_snap_lift_collisions import child_data, iter_legal_inverse_top_pairs, lift_record
from tools.probe_oac_variational_bottom_shapes import row_denominator


def small_lift_row() -> dict[str, str]:
    u, z = 4, 3
    denominator = row_denominator(u, z)
    parent, child_bridge, top_set = next(iter_legal_inverse_top_pairs(u, z))
    child = child_data(child_bridge, u=u, z=z, denominator=denominator)
    raw = lift_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=denominator,
        lift_index=1,
    )
    return {key: str(value) for key, value in raw.items()}


def test_factor_complexity_and_separation() -> None:
    values = factor_complexity((0, 1, 2, 3), 3)
    assert values == (4, 4, 4)
    assert separation_width(values, 4) == 1
    assert factor_complexity((0, 1, 0, 1), 3) == (2, 2, 2)


def test_interval_source_holonomy_matches_two_step_expansion() -> None:
    increments = (0, 1, 0)
    source = (5, -2, 7)
    assert interval_source_holonomy(source, increments, 0, 2) == 3 * 5 + 2 * (-2)


def test_analyze_lift_recomputes_full_phase_geometry() -> None:
    record = analyze_lift(small_lift_row(), maximum_factor_width=4)
    assert len(json.loads(str(record["phase_centered_defects"]))) == 4
    assert len(json.loads(str(record["nearest_response_state"]))) == 4
    assert int(record["maximum_phase_absolute_defect"]) >= int(record["root_absolute_defect"])
    assert record["shortest_contracting_interval"]


def test_probe_streams_all_artifacts(tmp_path: Path) -> None:
    input_path = tmp_path / "lifts.csv"
    row = small_lift_row()
    with input_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=row)
        writer.writeheader()
        writer.writerow(row)
    prefix = tmp_path / "near"
    counters = run_probe(
        Namespace(
            input_lifts=input_path,
            output_prefix=prefix,
            maximum_factor_width=4,
            heartbeat_seconds=1000.0,
            checkpoint_interval=1,
            session_name="test",
            log_path=tmp_path / "test.log",
        ),
        out=None,
    )
    assert counters["rows"] == 1
    for suffix in ("diagnostics.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
