"""Focused tests for the IA14.4 HQ-1a unsaturated-prefix audit."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia144_hq1a import candidate_window, output_paths, run_probe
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
                    "occupied_phase": spec.denominator - numerator % spec.denominator,
                    "ideal_area": sum(bridge),
                    "height": max(bridge),
                    "support_size": sum(value > 0 for value in bridge[:-1]),
                    "zero_hit": int(numerator % spec.denominator == 0),
                }
            )


def test_candidate_window_lists_unsaturated_congruence_class() -> None:
    window = candidate_window(
        residue=0,
        denominator=10,
        rho_minus=5,
        rho_plus=130,
        state=1,
        modulus=6,
    )
    assert window.first == 1
    assert window.last == 13
    assert window.count == 3
    refined = candidate_window(
        residue=0,
        denominator=10,
        rho_minus=5,
        rho_plus=130,
        state=7,
        modulus=12,
    )
    assert refined.first == refined.last == 7
    assert refined.count == 1


def test_tiny_probe_streams_exact_multi_quotient_audit(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    output_prefix = tmp_path / "hq1a"
    output = io.StringIO()
    state = run_probe(
        spec=spec,
        input_path=input_path,
        output_prefix=output_prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        session_name="test-hq1a",
        log_path=tmp_path / "hq1a.log",
        command="focused-test",
        expected_hash=None,
        expected_denominator=None,
        expected_profiles=None,
        expected_mechanical_numerator=None,
        require_unsaturated=False,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["profiles"] == spec.expected_profiles
    assert state["targets"] == 4
    assert state["fiber_checks"] == 4 * int(state["fibers"])
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(output_prefix).transitions.open(newline="", encoding="utf-8") as handle:
        transitions = list(csv.DictReader(handle))
    assert transitions
    assert all(int(record["candidates_2"]) <= int(record["candidates_1"]) for record in transitions)
    assert all(record["disposition"] != "enter" for record in transitions)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    spec = parse_rows("11:6")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    output_prefix = tmp_path / "hq1a"
    output_paths(output_prefix).targets.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=spec,
            input_path=input_path,
            output_prefix=output_prefix,
            profile_checkpoint_every=2,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-hq1a",
            log_path=tmp_path / "hq1a.log",
            command="focused-test",
            expected_hash=None,
            expected_denominator=None,
            expected_profiles=None,
            expected_mechanical_numerator=None,
            require_unsaturated=False,
        )
