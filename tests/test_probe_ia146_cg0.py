"""Focused tests for the IA14.6 determinant-carry oracle game."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia146_cg0 import output_paths, run_probe, unitary_splits
from tools.probe_ut_charged_bridge import legal_bridges, rooted_numerator, word_from_bridge


def _write_ap2a_fixture(path: Path, row_text: str = "12:7") -> None:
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


def test_unitary_splits_keep_prime_powers_together() -> None:
    assert tuple((item.q, item.r) for item in unitary_splits(1_805)) == ((5, 361), (361, 5))
    assert unitary_splits(1_319) == ()


def test_tiny_exact_game_streams_both_cover_values(tmp_path: Path) -> None:
    spec = parse_rows("12:7")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    prefix = tmp_path / "cg0"
    output = io.StringIO()
    state = run_probe(
        spec=spec,
        input_path=input_path,
        output_prefix=prefix,
        sg_nodes_path=None,
        sg_edges_path=None,
        checkpoint_every=5,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        max_nodes=100_000,
        max_edges=400_000,
        session_name="test-cg0",
        log_path=tmp_path / "cg0.log",
        command="focused-test",
        expected_hash=None,
        expected_denominator=None,
        expected_profiles=None,
        expected_mechanical_numerator=None,
        baseline_expected=None,
        expected_q_values=None,
        require_sg_overlap=False,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["panel_disposition"] in {"CG-0H", "CG-0M", "CG-0R"}
    assert int(state["false_hard_roots"]) > 0
    assert "[complete]" in output.getvalue()
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(prefix).roots.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert all(
        (int(row["marginal_variables"]), int(row["marginal_fiber"]))
        <= (int(row["full_variables"]), int(row["full_fiber"]))
        for row in rows
    )


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    spec = parse_rows("12:7")[0]
    input_path = tmp_path / "profiles.csv"
    _write_ap2a_fixture(input_path)
    prefix = tmp_path / "cg0"
    output_paths(prefix).nodes.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            spec=spec,
            input_path=input_path,
            output_prefix=prefix,
            sg_nodes_path=None,
            sg_edges_path=None,
            checkpoint_every=5,
            heartbeat_seconds=1,
            wall_seconds=30,
            max_nodes=100,
            max_edges=100,
            session_name="test-cg0",
            log_path=tmp_path / "cg0.log",
            command="focused-test",
            expected_hash=None,
            expected_denominator=None,
            expected_profiles=None,
            expected_mechanical_numerator=None,
            baseline_expected=None,
            expected_q_values=None,
            require_sg_overlap=False,
        )
