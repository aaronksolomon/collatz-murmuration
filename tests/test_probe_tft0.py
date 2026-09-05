"""Focused tests for the TFT-0 exact compressed target atlas."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_tft0 import output_paths, run_probe


def _write_row_source(path: Path) -> None:
    fields = (
        "schema_version",
        "n",
        "u",
        "z",
        "D",
        "profiles",
        "occupied_canonical_fibers",
        "canonical_zero_count",
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            {
                "schema_version": 1,
                "n": 5,
                "u": 3,
                "z": 2,
                "D": 5,
                "profiles": 2,
                "occupied_canonical_fibers": 2,
                "canonical_zero_count": 0,
            }
        )


def test_tiny_atlas_is_an_exact_compressed_partition(tmp_path: Path) -> None:
    source = tmp_path / "rows.csv"
    _write_row_source(source)
    prefix = tmp_path / "tft"
    output = io.StringIO()
    state = run_probe(
        small_rows_path=source,
        large_profiles_path=None,
        large_image_path=None,
        output_prefix=prefix,
        expected_small_hash=None,
        expected_large_profiles_hash=None,
        expected_large_image_hash=None,
        expected_small_profiles=2,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        session_name="test-tft",
        log_path=tmp_path / "tft.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["panel_disposition"] in {"TFT-0U", "TFT-0G", "TFT-0N"}
    paths = output_paths(prefix)
    for path in paths.all_paths():
        assert path.exists()
    assert paths.failures.read_text(encoding="utf-8") == ""
    with paths.rows.open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert int(row["occupied_targets"]) + int(row["missing_targets"]) == 5
    with paths.gcd_types.open(newline="", encoding="utf-8") as handle:
        gcd_rows = list(csv.DictReader(handle))
    assert sum(int(item["targets"]) for item in gcd_rows) == 5
    with paths.orbits.open(newline="", encoding="utf-8") as handle:
        orbit_rows = list(csv.DictReader(handle))
    assert sum(int(item["orbit_size"]) for item in orbit_rows) == 5
    assert "[complete]" in output.getvalue()


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    source = tmp_path / "rows.csv"
    _write_row_source(source)
    prefix = tmp_path / "tft"
    output_paths(prefix).rows.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            small_rows_path=source,
            large_profiles_path=None,
            large_image_path=None,
            output_prefix=prefix,
            expected_small_hash=None,
            expected_large_profiles_hash=None,
            expected_large_image_hash=None,
            expected_small_profiles=2,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-tft",
            log_path=tmp_path / "tft.log",
            command="focused-test",
        )
