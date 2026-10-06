"""Focused tests for the IA14.3 SC-1a structural-capacity probe."""

from __future__ import annotations

import csv
import io

import pytest

from tools.probe_ia143_sc1a import (
    base_bridge,
    bridge_from_mask,
    complete_transport_shadow,
    cyclic_factor_count,
    output_paths,
    parse_rows,
    raisable_coordinates,
    run_probe,
    verify_legal_bridge,
    word_from_bridge,
)


def test_xrs_r28_coordinates_are_legal_and_complete() -> None:
    spec = parse_rows("89:56")[0]
    coordinates = raisable_coordinates(spec)
    assert len(coordinates) == spec.z - 2 == 31
    bridge = bridge_from_mask(spec, coordinates, (1 << len(coordinates)) - 1)
    verify_legal_bridge(spec, bridge)
    assert tuple(t for t, height in enumerate(bridge[:-1]) if height) == tuple(range(2, spec.u))
    word = word_from_bridge(spec, bridge)
    assert len(word) == spec.n
    assert sum(word) == spec.u
    assert len(complete_transport_shadow(spec, spec.z + 24)) == spec.n


def test_all_zero_vertex_is_a_discriminating_control() -> None:
    spec = parse_rows("89:56")[0]
    word = word_from_bridge(spec, base_bridge(spec))
    assert cyclic_factor_count(word, spec.z + 24) == 87 < spec.n


def test_probe_constructs_threshold_cube_on_row_89(tmp_path) -> None:
    prefix = tmp_path / "sc1a"
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("89:56"),
        seed=14311,
        output_prefix=prefix,
        checkpoint_every=16,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-sc1a",
        log_path=tmp_path / "sc1a.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["threshold_rows"] == 1
    row = state["row_summaries"][0]
    assert row["final_cube_dimension"] == 7
    assert row["final_cube_vertices"] == 128
    assert row["disposition"] == "threshold_cube"
    with output_paths(prefix).cube.open(newline="", encoding="utf-8") as handle:
        cube_rows = list(csv.DictReader(handle))
    assert len(cube_rows) == 128
    assert {int(record["factor_count"]) for record in cube_rows} == {89}
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path) -> None:
    prefix = tmp_path / "sc1a"
    output_paths(prefix).rows.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=parse_rows("89:56"),
            seed=14311,
            output_prefix=prefix,
            checkpoint_every=16,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-sc1a",
            log_path=tmp_path / "sc1a.log",
            command="focused-test",
            out=io.StringIO(),
        )
