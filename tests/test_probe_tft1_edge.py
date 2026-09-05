"""Focused tests for the TFT-1E incident-edge audit."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import RowSpec
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_tft1_edge import TargetSpec, edge_rejects, output_paths, run_probe
from tools.probe_ut_charged_bridge import legal_bridges

TINY_ROW = RowSpec(5, 3, 2, 5, 2)
TINY_TARGETS = (
    TargetSpec("zero", "primary_missing", 0, 0),
    TargetSpec("gap_alias", "matched_missing", 2, 0),
    TargetSpec("occupied_left", "occupied_control", 3, 1),
    TargetSpec("anchor", "occupied_control", 1, 1),
)


def _write_inputs(directory: Path) -> tuple[Path, Path]:
    profiles_path = directory / "profiles.csv"
    with profiles_path.open("w", newline="", encoding="utf-8") as handle:
        fields = ("row_index", "n", "u", "z", "denominator", "profile_index", "flat_endpoint")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index, bridge in enumerate(legal_bridges(TINY_ROW.u, TINY_ROW.z), start=1):
            profile, _ = _profile_from_bridge(TINY_ROW, index, bridge)
            writer.writerow(
                {
                    "row_index": 1,
                    "n": TINY_ROW.n,
                    "u": TINY_ROW.u,
                    "z": TINY_ROW.z,
                    "denominator": TINY_ROW.denominator,
                    "profile_index": index,
                    "flat_endpoint": profile.endpoint,
                }
            )
    targets_path = directory / "targets.csv"
    with targets_path.open("w", newline="", encoding="utf-8") as handle:
        fields = ("n", "u", "z", "denominator", "target", "multiplicity")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for target in TINY_TARGETS:
            writer.writerow(
                {
                    "n": TINY_ROW.n,
                    "u": TINY_ROW.u,
                    "z": TINY_ROW.z,
                    "denominator": TINY_ROW.denominator,
                    "target": target.value,
                    "multiplicity": target.expected_multiplicity,
                }
            )
    return profiles_path, targets_path


def _run_tiny(tmp_path: Path, prefix: Path) -> tuple[dict[str, object], str]:
    profiles, targets = _write_inputs(tmp_path)
    output = io.StringIO()
    state = run_probe(
        spec=TINY_ROW,
        targets=TINY_TARGETS,
        pinned_profiles_path=profiles,
        pinned_targets_path=targets,
        output_prefix=prefix,
        expected_profile_hash=None,
        expected_target_hash=None,
        expected_cells=1,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        checkpoint_interval=1,
        session_name="test-tft-t1e",
        log_path=tmp_path / "test.log",
        command="focused-test",
        out=output,
    )
    return state, output.getvalue()


def test_edge_predicate_uses_strict_interval_miss() -> None:
    assert edge_rejects(target_phase=8, lower_mass=3, cell_mass=5, denominator=13) == (5, 0, 0)
    assert edge_rejects(target_phase=9, lower_mass=3, cell_mass=5, denominator=13) == (6, 1, 1)


def test_tiny_exact_edge_audit_and_replay(tmp_path: Path) -> None:
    prefix = tmp_path / "tft-t1e"
    state, output = _run_tiny(tmp_path, prefix)
    assert state["status"] == "complete"
    assert state["panel_disposition"] == "TFT-1EG"
    assert state["profiles"] == 2
    assert state["edges"] == 1
    paths = output_paths(prefix)
    for path in paths.all_paths():
        assert path.exists()
    assert paths.failures.read_text(encoding="utf-8") == ""
    with paths.targets.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    missing = [row for row in rows if row["target_role"].endswith("missing")]
    assert all(int(row["uncovered_vertices"]) == 0 for row in missing)
    assert all(int(row["minimum_edge_cover_size"]) == 1 for row in missing)
    occupied = [row for row in rows if row["target_role"] == "occupied_control"]
    assert all(int(row["uncovered_vertices"]) == 2 for row in occupied)
    assert "[complete]" in output


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    profiles, targets = _write_inputs(tmp_path)
    prefix = tmp_path / "tft-t1e"
    output_paths(prefix).edges.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=TINY_ROW,
            targets=TINY_TARGETS,
            pinned_profiles_path=profiles,
            pinned_targets_path=targets,
            output_prefix=prefix,
            expected_profile_hash=None,
            expected_target_hash=None,
            expected_cells=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            checkpoint_interval=1,
            session_name="test-tft-t1e",
            log_path=tmp_path / "test.log",
            command="focused-test",
        )
