"""Focused tests for the scale-safe TFT-1E larger-row engine."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import RowSpec
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_tft1_edge import TargetSpec
from tools.probe_tft1_edge2 import output_paths, run_probe
from tools.probe_ut_charged_bridge import legal_bridges

TINY_ROW = RowSpec(5, 3, 2, 5, 2)
TINY_TARGETS = (
    TargetSpec("zero", "primary_missing", 0, 0),
    TargetSpec("gap_alias", "matched_missing", 4, 0),
    TargetSpec("occupied_left", "occupied_control", 3, 1),
    TargetSpec("anchor", "occupied_control", 1, 1),
)


def _write_inputs(directory: Path) -> tuple[Path, Path]:
    profiles = directory / "profiles.csv"
    with profiles.open("w", newline="", encoding="utf-8") as handle:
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
    rows = directory / "rows.csv"
    with rows.open("w", newline="", encoding="utf-8") as handle:
        fields = (
            "row_index",
            "n",
            "u",
            "z",
            "denominator",
            "expected_profiles",
            "profiles",
            "distinct_targets",
            "zero_hits",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            {
                "row_index": 1,
                "n": TINY_ROW.n,
                "u": TINY_ROW.u,
                "z": TINY_ROW.z,
                "denominator": TINY_ROW.denominator,
                "expected_profiles": 2,
                "profiles": 2,
                "distinct_targets": 2,
                "zero_hits": 0,
            }
        )
    return profiles, rows


def _run(tmp_path: Path, prefix: Path) -> tuple[dict[str, object], str]:
    profiles, rows = _write_inputs(tmp_path)
    output = io.StringIO()
    state = run_probe(
        spec=TINY_ROW,
        targets=TINY_TARGETS,
        pinned_profiles_path=profiles,
        pinned_rows_path=rows,
        output_prefix=prefix,
        expected_profile_hash=None,
        expected_row_hash=None,
        expected_cells=1,
        expected_gap_length=2,
        checkpoint_interval=1,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        memory_gib=8,
        output_gib=1,
        session_name="test-tft-t1e2",
        log_path=tmp_path / "test.log",
        command="focused-test",
        out=output,
    )
    return state, output.getvalue()


def test_scale_safe_engine_completes_exact_tiny_audit(tmp_path: Path) -> None:
    prefix = tmp_path / "tft-t1e2"
    state, output = _run(tmp_path, prefix)
    assert state["status"] == "complete"
    assert state["panel_disposition"] == "TFT-1EG"
    assert state["profiles"] == 2
    assert state["edges"] == 1
    paths = output_paths(prefix)
    assert all(path.exists() for path in paths.all_paths())
    assert paths.failures.read_text(encoding="utf-8") == ""
    with paths.targets.open(newline="", encoding="utf-8") as handle:
        summaries = list(csv.DictReader(handle))
    missing = [item for item in summaries if item["target_role"].endswith("missing")]
    assert all(int(item["minimum_edge_cover_size"]) == 1 for item in missing)
    assert "[complete]" in output


def test_scale_safe_engine_refuses_overwrite(tmp_path: Path) -> None:
    profiles, rows = _write_inputs(tmp_path)
    prefix = tmp_path / "tft-t1e2"
    output_paths(prefix).profiles.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=TINY_ROW,
            targets=TINY_TARGETS,
            pinned_profiles_path=profiles,
            pinned_rows_path=rows,
            output_prefix=prefix,
            expected_profile_hash=None,
            expected_row_hash=None,
            expected_cells=1,
            expected_gap_length=2,
            checkpoint_interval=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            memory_gib=8,
            output_gib=1,
            session_name="test-tft-t1e2",
            log_path=tmp_path / "test.log",
            command="focused-test",
        )
