"""Focused tests for the IA14.4 HQ-2H hard-survivor frontier."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import CarrierKey, parse_rows
from tools.probe_ia144_hq2h import frontier_paths, output_paths, parent_key, run_probe
from tools.probe_ut_charged_bridge import legal_bridges, rooted_numerator, word_from_bridge


def _write_ap2a_fixture(path: Path, row_text: str = "11:6") -> None:
    spec = parse_rows(row_text)[0]
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "schema_version",
        "n",
        "u",
        "z",
        "denominator",
        "profile_index",
        "bridge_json",
        "word",
        "rho",
        "flat_endpoint",
        "occupied_phase",
        "ideal_area",
        "height",
        "support_size",
        "zero_hit",
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
            word = word_from_bridge(bridge, u=spec.u, z=spec.z)
            numerator = rooted_numerator(bridge, u=spec.u, z=spec.z)
            writer.writerow(
                {
                    "schema_version": "ia14.2-ap2a-v1",
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profile_index": index,
                    "bridge_json": json.dumps(bridge, separators=(",", ":")),
                    "word": "".join(map(str, word)),
                    "rho": numerator,
                    "flat_endpoint": index,
                    "occupied_phase": index,
                    "ideal_area": sum(bridge),
                    "height": max(bridge),
                    "support_size": sum(value > 0 for value in bridge[:-1]),
                    "zero_hit": int(numerator % spec.denominator == 0),
                }
            )


def test_frontier_paths_are_nested_and_complete() -> None:
    paths = frontier_paths(27, 17)
    assert len(paths["prefix"]) == 26
    assert len(paths["suffix"]) == 17
    assert len(paths["balanced"]) == 42
    for path in paths.values():
        assert path[0] == (2, 1)
        for left, right in zip(path, path[1:]):
            assert right[0] >= left[0] and right[1] >= left[1]
            assert (right[0] - left[0]) + (right[1] - left[1]) == 1


def test_parent_key_truncates_prefix_and_suffix() -> None:
    child = CarrierKey(
        support=(2, 3),
        prefix=(1, 1, 0, 1),
        suffix=(1, 0, 1, 0, 0, 1, 0),
    )
    assert parent_key(child, b=2, c=2) == CarrierKey(
        support=(2, 3),
        prefix=(1, 1),
        suffix=(1, 0, 0, 1, 0),
    )


def test_tiny_probe_streams_complete_frontiers(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    output_prefix = tmp_path / "hq2h"
    output = io.StringIO()
    state = run_probe(
        spec=spec,
        input_path=input_path,
        output_prefix=output_prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        session_name="test-hq2h",
        log_path=tmp_path / "hq2h.log",
        command="focused-test",
        expected_hash=None,
        expected_denominator=None,
        expected_profiles=None,
        expected_mechanical_numerator=None,
        baseline_expected=None,
        baseline_worst=None,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["paths_completed"] == 3
    assert state["panel_disposition"] in {"HQ-2W", "HQ-2N", "HQ-2S", "HQ-2M"}
    assert state["control_relation"] in {"control_overlap", "zero_separated"}
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(output_prefix).paths.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == 12
    assert all(int(record["step_margin"]) >= 0 for record in records)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    output_prefix = tmp_path / "hq2h"
    output_paths(output_prefix).pairs.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=spec,
            input_path=input_path,
            output_prefix=output_prefix,
            profile_checkpoint_every=2,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-hq2h",
            log_path=tmp_path / "hq2h.log",
            command="focused-test",
            expected_hash=None,
            expected_denominator=None,
            expected_profiles=None,
            expected_mechanical_numerator=None,
            baseline_expected=None,
            baseline_worst=None,
        )
