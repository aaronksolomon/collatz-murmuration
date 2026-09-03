"""Focused tests for the AP-2b anchored-affine isolated-zero census."""

from __future__ import annotations

import csv
import hashlib
import io
from pathlib import Path

import pytest

from tools.probe_ia142_ap2b import affine_planting_data, output_paths, run_probe


def _write_fixture(path: Path) -> str:
    fields = ("profile_index", "flat_endpoint", "bridge_json")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index, residue in enumerate((1, 2, 2, 3), start=1):
            writer.writerow(
                {
                    "profile_index": index,
                    "flat_endpoint": residue,
                    "bridge_json": f"[{index}]",
                }
            )
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_affine_planting_fixes_anchor_and_plants_singleton() -> None:
    record = affine_planting_data(3, 1, 7)
    assert record["shifted_gcd"] == 1
    assert record["isolated_zero_plantable"] == 1
    assert record["unit_a"] == 3
    assert record["transformed_endpoint"] == 0
    assert record["transformed_anchor"] == 1
    assert record["zero_hits"] == 1
    assert record["neutral_descent"] == 0


def test_nonunit_or_repeated_fiber_is_not_plantable() -> None:
    assert affine_planting_data(1, 1, 7)["isolated_zero_plantable"] == 0
    record = affine_planting_data(3, 2, 7)
    assert record["unit_eligible"] == 1
    assert record["isolated_zero_plantable"] == 0
    assert record["verification"] == "fiber_not_singleton"


def test_probe_streams_complete_synthetic_census(tmp_path: Path) -> None:
    input_path = tmp_path / "profiles.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "ap2b"
    output = io.StringIO()
    state = run_probe(
        input_path=input_path,
        expected_input_sha256=digest,
        denominator=7,
        output_prefix=prefix,
        checkpoint_every=2,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-ap2b",
        log_path=tmp_path / "ap2b.log",
        command="focused-test",
        expected_profiles=4,
        expected_image_size=3,
        expected_collision_excess=1,
        expected_repeated_fibers=1,
        expected_singleton_fibers=2,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["plantable_singletons"] == 1
    assert state["fibers_audited"] == 3
    assert state["disposition"] == "anchored_affine_class_admits_isolated_zero"
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "profiles.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "ap2b"
    output_paths(prefix).fibers.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=digest,
            denominator=7,
            output_prefix=prefix,
            checkpoint_every=2,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-ap2b",
            log_path=tmp_path / "ap2b.log",
            command="focused-test",
            expected_profiles=4,
            expected_image_size=3,
            expected_collision_excess=1,
            expected_repeated_fibers=1,
            expected_singleton_fibers=2,
            out=io.StringIO(),
        )
