"""Focused tests for the FS-3a held-out row and carrier replay probe."""

from __future__ import annotations

import io
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_ia142_fs2 import FiberFeatures, evaluate_carrier
from tools.probe_ia142_fs3a import (
    CARRIER_MASKS,
    SCHEMA_VERSION,
    build_fiber_feature,
    output_paths,
    run_probe,
)

CALIBRATION_OVERRIDE = {
    "input_sha256": "focused-test",
    "fibers": 5_092,
    "positive_fibers": 1_298,
    "carriers": {},
}


def test_coherent_control_builds_positive_fiber_response() -> None:
    row = parse_rows("27:17")[0]
    child, _ = _profile_from_bridge(
        row,
        7,
        (0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 1, 2, 3, 3, 3, 0, 1, 0),
    )
    parent, _ = _profile_from_bridge(
        row,
        1,
        (0, 0, 1, 1, 2, 2, 3, 3, 2, 3, 3, 4, 5, 5, 6, 5, 2, 0),
    )
    assert child.endpoint == parent.endpoint
    feature, record, comparable_pairs = build_fiber_feature(
        child.endpoint,
        (parent, child),
        spec=row,
    )
    assert feature.label == 1
    assert comparable_pairs == 1
    assert record["label"] == 1
    assert len(feature.blocks["R"]) == 1
    assert len(feature.blocks["S"]) == 1
    assert len(feature.blocks["V"]) == 1


def test_frozen_carrier_masks_detect_aliases() -> None:
    common = {
        "A": ((1, 1, 1, 2),),
        "R": (3,),
        "S": ((1, "+", 1, 1, 1, 1),),
        "V": ((1,),),
    }
    features = [FiberFeatures(10, 0, common), FiberFeatures(20, 1, common)]
    for mask in CARRIER_MASKS.values():
        result = evaluate_carrier(features, mask)
        assert result.classification == "alias"
        assert result.alias == (10, 20)


def test_tiny_panel_streams_complete_negative_search(tmp_path: Path) -> None:
    prefix = tmp_path / "fs3a"
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("5:3,7:4"),
        calibration_input=tmp_path / "unused.csv",
        output_prefix=prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-fs3a",
        log_path=tmp_path / "fs3a.log",
        command="focused-test",
        pinned_profile_total=None,
        calibration_override=CALIBRATION_OVERRIDE,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["profiles"] == 7
    assert state["panel_disposition"] == "no_held_out_positive_row"
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    assert output_paths(prefix).profiles.read_text(encoding="utf-8").splitlines()[1].startswith(
        SCHEMA_VERSION
    )
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "fs3a"
    output_paths(prefix).profiles.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=parse_rows("5:3"),
            calibration_input=tmp_path / "unused.csv",
            output_prefix=prefix,
            profile_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-fs3a",
            log_path=tmp_path / "fs3a.log",
            command="focused-test",
            pinned_profile_total=None,
            calibration_override=CALIBRATION_OVERRIDE,
            out=io.StringIO(),
        )
