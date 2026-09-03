"""Focused tests for the AP-2a standard-chart occupancy audit."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_ia142_ap2a import output_paths, run_probe, scan_deleted_bit
from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia142_fs1 import PHASE_CHARTS


def test_each_chart_finds_one_bit_occupancy_aliases() -> None:
    for chart in PHASE_CHARTS:
        for bit in range(3):
            witness, audit = scan_deleted_bit(
                denominator=7,
                occupied_phases=frozenset({1}),
                chart=chart,
                bit=bit,
            )
            assert witness is not None
            assert witness["bit"] == bit
            assert witness["occupied_phase"] == 1
            assert witness["empty_phase"] != 1
            assert witness["retained_key"] == witness["empty_code"] & ~(1 << bit)
            assert audit["empty_neighbor"] == 1
            assert audit["scan_complete"] is False


def test_full_occupancy_produces_exact_survivor_digest() -> None:
    witness, audit = scan_deleted_bit(
        denominator=7,
        occupied_phases=frozenset(range(7)),
        chart=PHASE_CHARTS[0],
        bit=0,
    )
    assert witness is None
    assert audit["checked"] == 7
    assert audit["scan_complete"] is True
    assert len(str(audit["scan_sha256"])) == 64
    assert audit["empty_neighbor"] == 0


def test_probe_streams_complete_small_row(tmp_path: Path) -> None:
    spec = parse_rows("7:4")[0]
    prefix = tmp_path / "ap2a"
    output = io.StringIO()
    state = run_probe(
        spec=spec,
        output_prefix=prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-ap2a",
        log_path=tmp_path / "ap2a.log",
        command="focused-test",
        expected_denominator=None,
        expected_profiles=None,
        expected_image_size=None,
        expected_collision_excess=None,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["profiles"] == spec.expected_profiles
    assert state["deletions_completed"] == 3 * spec.denominator.bit_length()
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(prefix).profiles.open(newline="", encoding="utf-8") as handle:
        assert len(list(csv.DictReader(handle))) == spec.expected_profiles
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    spec = parse_rows("7:4")[0]
    prefix = tmp_path / "ap2a"
    output_paths(prefix).aliases.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=spec,
            output_prefix=prefix,
            profile_checkpoint_every=2,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-ap2a",
            log_path=tmp_path / "ap2a.log",
            command="focused-test",
            expected_denominator=None,
            expected_profiles=None,
            expected_image_size=None,
            expected_collision_excess=None,
            out=io.StringIO(),
        )
