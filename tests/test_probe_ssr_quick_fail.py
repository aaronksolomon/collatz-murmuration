from __future__ import annotations

import csv
import io
import math
from pathlib import Path

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import row_denominator
from tools.probe_ssr_quick_fail import atlas_rows, boundary_events, bridge_data, run_probe


def test_atlas_rows_are_exactly_the_common_context_panel() -> None:
    rows = atlas_rows(8)
    assert rows
    assert (5, 3, 13) in rows
    assert all(u + z <= 8 and math.gcd(u, z) == 1 and denominator > 1 for u, z, denominator in rows)


def test_bridge_data_verifies_boundary_tower_and_signatures() -> None:
    u, z = 5, 3
    denominator = row_denominator(u, z)
    bridge = next(candidate for candidate in iter_legal_bridges(u, z) if max(candidate) == 2)
    data = bridge_data(bridge, u=u, z=z, denominator=denominator)
    rise = sum(max(0, bridge[phase + 1] - bridge[phase]) for phase in range(u))
    assert len(boundary_events(bridge, u=u, z=z)) == data.boundary_budget == 2 * rise
    assert len(data.kappa_classes) == data.tower.height
    assert len(data.signatures["carry"]) == u * data.tower.height
    assert (data.endpoint_class == 0) == data.terminal_hit


def test_run_probe_streams_complete_qf0_qf1_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "ssr"
    output = io.StringIO()
    metadata = run_probe(
        max_n=8,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_ssr",
        log_path=tmp_path / "ssr.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["completed_rows"] == len(atlas_rows(8))
    for suffix in (
        "_bridges.csv",
        "_rows.csv",
        "_qf0_witnesses.csv",
        "_qf1_worst.csv",
        "_events.jsonl",
        "_checkpoint.json",
        "_summary.md",
    ):
        assert prefix.with_name(prefix.name + suffix).exists()
    with prefix.with_name(prefix.name + "_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert sum(int(row["legal_bridges_including_zero"]) for row in rows) == int(
        metadata["legal_bridges_including_zero"]
    )
    assert "[complete]" in output.getvalue()
