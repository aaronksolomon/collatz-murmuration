"""Focused tests for the ED-1 first-comparability transition audit."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia142_ed1 import (
    _binary_seam_transition,
    _pre_onset_rank_multiplier,
    output_paths,
    run_probe,
    verify_controls,
)


def test_controls_separate_balanced_and_coherent_collisions() -> None:
    controls = verify_controls()
    assert controls["balanced_n21_signs"] == "[1,-1]"
    assert controls["coherent_n27_endpoint"] != 0
    assert controls["coherent_n27_multiplier"] == 7
    assert controls["coherent_n27_generators"] == 6


def test_rwz_r34_rank_multiplier_and_seam_gates() -> None:
    row = parse_rows("24:13")[0]
    _pre_onset_rank_multiplier(row, generators=4, multiplier=1)
    _pre_onset_rank_multiplier(row, generators=8, multiplier=2)
    with pytest.raises(ArithmeticError):
        _pre_onset_rank_multiplier(row, generators=3, multiplier=1)
    with pytest.raises(ArithmeticError):
        _pre_onset_rank_multiplier(row, generators=7, multiplier=2)

    def gap(a: int, b: int) -> int:
        return row.u * row.z - a * row.u - b * row.z

    c0 = gap(1, row.u - 2)
    c1 = gap(1, row.u - 3)
    c2 = gap(1, row.u - 4)
    d2 = gap(2, row.u - 3)
    assert _binary_seam_transition(frozenset({c0, d2}), frozenset(), u=row.u, z=row.z, multiplier=1) == "empty->c0+d2"
    assert (
        _binary_seam_transition(
            frozenset({c0, d2, c1}),
            frozenset({c0}),
            u=row.u,
            z=row.z,
            multiplier=2,
        )
        == "c0->c0+d2+c1"
    )
    assert (
        _binary_seam_transition(
            frozenset({c0, d2, c1, c2}),
            frozenset(),
            u=row.u,
            z=row.z,
            multiplier=3,
        )
        == "empty->c0+d2+c1+c2"
    )
    with pytest.raises(ArithmeticError):
        _binary_seam_transition(frozenset({c0}), frozenset(), u=row.u, z=row.z, multiplier=1)


def test_tiny_exact_rows_stream_target_isolation(tmp_path: Path) -> None:
    rows = parse_rows("5:3,7:4")
    prefix = tmp_path / "ed1"
    output = io.StringIO()
    state = run_probe(
        rows=rows,
        output_prefix=prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-ed1",
        log_path=tmp_path / "ed1.log",
        command="focused-test",
        pinned_profile_total=None,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["profiles"] == 7
    assert state["collision_pairs"] == 0
    assert state["comparable_pairs"] == 0
    assert state["panel_disposition"] == "exact_n27_onset"
    assert "[complete]" in output.getvalue()
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(prefix).rows.open(newline="", encoding="utf-8") as handle:
        row_records = list(csv.DictReader(handle))
    assert [record["disposition"] for record in row_records] == ["target_isolation", "target_isolation"]


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    prefix = tmp_path / "ed1"
    output_paths(prefix).profiles.parent.mkdir(parents=True, exist_ok=True)
    output_paths(prefix).profiles.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=parse_rows("5:3"),
            output_prefix=prefix,
            profile_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-ed1",
            log_path=tmp_path / "ed1.log",
            command="focused-test",
            pinned_profile_total=None,
            out=io.StringIO(),
        )
