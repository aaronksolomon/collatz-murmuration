"""Focused tests for the GES dynamic probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_ges_dynamic import (
    CommonClockProfile,
    collision_record,
    common_clock_states,
    monotone_paths,
    run_probe,
    source_numerator,
)
from tools.probe_oac_variational_bottom_shapes import row_denominator


def test_common_clock_paths_and_boundary() -> None:
    paths = tuple(monotone_paths(5, 3))
    assert paths
    denominator = row_denominator(5, 3)
    for path in paths:
        states = common_clock_states(path, denominator)
        assert states[-1] == 8 * states[0]


def test_crossing_record_verifies_flux_identities_when_present() -> None:
    u, z = 13, 8
    denominator = row_denominator(u, z)
    paths = (
        (0, 0, 0, 0, 0, 3, 3, 4, 4, 5, 6, 6, 6, 8),
        (0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 8),
    )
    profiles = tuple(
        CommonClockProfile(path, source_numerator(path), common_clock_states(path, denominator)) for path in paths
    )
    record = collision_record(*profiles, u=u, z=z, denominator=denominator)
    assert record is not None
    assert record["delta_0"] == 4
    assert record["identity_ok"]


def test_probe_streams_all_artifacts(tmp_path: Path) -> None:
    core_csv = tmp_path / "cores.csv"
    with core_csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "n",
                "u",
                "z",
                "denominator",
                "parent_bridge",
                "child_bridge",
                "filter_normalized_mass",
                "overshoot",
                "corner_count",
            ],
        )
        writer.writeheader()
    prefix = tmp_path / "probe"
    totals = run_probe(
        Namespace(
            min_u=3,
            max_u=5,
            heartbeat_seconds=1000.0,
            checkpoint_interval=2,
            ctf_pairs_csv=[],
            core_csv=[core_csv],
            output_prefix=prefix,
            log_path=tmp_path / "probe.log",
        ),
        out=None,
    )
    assert totals.rows_completed > 0
    assert Path(f"{prefix}_rows.csv").exists()
    assert Path(f"{prefix}_collisions.csv").exists()
    assert Path(f"{prefix}_pseudo_orbits.csv").exists()
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
