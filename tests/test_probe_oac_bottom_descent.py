"""Focused tests for the exact OAC ambient bottom-descent probe."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from tools.probe_ia11_endpoint_audit import ideal_from_bridge
from tools.probe_oac_bottom_descent import (
    Row,
    ambient_bottom_spectrum,
    boundary_minima,
    bridge_from_gaps,
    decide_subset,
    label_mass,
    output_paths,
    poset_minima,
    preflight_row,
    run_probe,
)
from tools.probe_oac_variational_bottom_shapes import (
    enumerate_legal_bridges,
    legal_gap_word,
    lower_mechanical_increments,
)


def test_bridge_ideal_bottom_and_mass_maps_agree() -> None:
    row = Row(n=8, u=5, z=3, denominator=(1 << 8) - 3**5)
    bridges = tuple(enumerate_legal_bridges(row.u, row.z))
    audit = preflight_row(row, bridges)
    assert audit["bridges"] == 7
    bridge = max(bridges, key=sum)
    gaps = legal_gap_word(bridge, lower_mechanical_increments(row.u, row.z))
    assert bridge_from_gaps(gaps, u=row.u, z=row.z) == bridge
    ideal = ideal_from_bridge(row.u, row.z, bridge)
    assert poset_minima(ideal, u=row.u, z=row.z) == boundary_minima(bridge, u=row.u, z=row.z)
    assert ambient_bottom_spectrum(u=row.u, z=row.z) == ((2, 8), (1, 9))


def test_subset_decision_returns_witness_and_complete_failure_table() -> None:
    witness = decide_subset(((1, 2), (2, 3), (3, 5)), ideal_mass=12, denominator=7)
    assert witness.witness_mass == 5
    failure = decide_subset(((1, 2), (2, 4), (3, 8)), ideal_mass=16, denominator=11)
    assert failure.witness_mask is None
    assert failure.subset_count == 7
    assert all(not record["same_class"] for record in failure.table)


def test_tiny_probe_streams_manifest_and_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "bc1"
    output = io.StringIO()
    state = run_probe(
        min_u=3,
        max_u=5,
        wall_seconds=30,
        heartbeat_seconds=0.001,
        prefix=prefix,
        session_name="test-bc1",
        log_path=tmp_path / "bc1.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["preflight_rows"] == state["panel_rows"]
    assert state["disposition"] in {"BC1-X", "BC1-S", "BC1-N"}
    assert output_paths(prefix).manifest.exists()
    checkpoint = json.loads(output_paths(prefix).checkpoint.read_text(encoding="utf-8"))
    assert checkpoint["disposition"] == state["disposition"]
    assert "[complete]" in output.getvalue()
    with pytest.raises(FileExistsError):
        run_probe(
            min_u=3,
            max_u=5,
            wall_seconds=30,
            heartbeat_seconds=1,
            prefix=prefix,
            session_name="test-bc1",
            log_path=tmp_path / "bc1.log",
            command="focused-test",
            out=io.StringIO(),
        )


def test_known_label_mass() -> None:
    assert label_mass(1, u=5, z=3) == 9
    assert label_mass(2, u=5, z=3) == 8


def test_legal_exposed_counterexample_replays_exactly() -> None:
    u, z = 8, 5
    denominator = (1 << (u + z)) - 3**u
    bridge = (0, 0, 1, 1, 2, 2, 2, 3, 0)
    ideal = ideal_from_bridge(u, z, bridge)
    assert ideal == frozenset({1, 2, 3, 4, 6, 7, 9, 11, 12, 14, 19})
    minima = poset_minima(ideal, u=u, z=z)
    assert minima == (1, 2, 3, 4)
    bottom = tuple((label, label_mass(label, u=u, z=z)) for label in minima)
    assert bottom == ((1, 288), (2, 243), (3, 256), (4, 216))
    ideal_mass = sum(label_mass(label, u=u, z=z) for label in ideal)
    assert denominator == 1631
    assert ideal_mass == 1897
    assert ideal_mass - min(mass for _, mass in bottom) == 1681
    decision = decide_subset(bottom, ideal_mass=ideal_mass, denominator=denominator)
    assert decision.witness_mask is None
