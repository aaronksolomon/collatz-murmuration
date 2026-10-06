"""Focused tests for the IA14.5 SG-1 coupled-slack survivor game."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import CarrierKey, parse_rows
from tools.probe_ia145_sg1 import (
    missing_suffix_lift,
    output_paths,
    prefix_lifts,
    run_probe,
)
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


def test_binary_and_ternary_lifts_are_complete_and_missing() -> None:
    key = CarrierKey(support=(2, 3), prefix=(1, 0), suffix=(1, 0, 0))
    binary = prefix_lifts(key, target=7, n=11, u=6, b=2, c=1)
    assert len(set(binary)) == 2
    parent = target_parent_state(key, target=7)
    assert {value % 12 for value in binary} == {parent}
    missing = missing_suffix_lift(key, target=7, n=11, u=6, b=2, c=1)
    assert missing % 12 == parent


def target_parent_state(key: CarrierKey, *, target: int) -> int:
    from tools.probe_ia142_ar0b import target_jet_state

    return target_jet_state(key, target_residue=target, n=11, u=6, b=2, c=1)


def test_tiny_probe_streams_a_complete_game(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    prefix = tmp_path / "sg1"
    output = io.StringIO()
    state = run_probe(
        spec=spec,
        input_path=input_path,
        output_prefix=prefix,
        checkpoint_every=5,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        session_name="test-sg1",
        log_path=tmp_path / "sg1.log",
        command="focused-test",
        expected_hash=None,
        expected_denominator=None,
        expected_profiles=None,
        expected_mechanical_numerator=None,
        baseline_expected=None,
        require_hq2h_checksums=False,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["panel_disposition"] in {"SG-1P", "SG-1W", "SG-1M", "SG-1N"}
    assert state["selectivity"] in {"SG-1Z", "SG-1G"}
    assert "[complete]" in output.getvalue()
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    prefix = tmp_path / "sg1"
    output_paths(prefix).nodes.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=spec,
            input_path=input_path,
            output_prefix=prefix,
            checkpoint_every=5,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-sg1",
            log_path=tmp_path / "sg1.log",
            command="focused-test",
            expected_hash=None,
            expected_denominator=None,
            expected_profiles=None,
            expected_mechanical_numerator=None,
            baseline_expected=None,
            require_hq2h_checksums=False,
        )
