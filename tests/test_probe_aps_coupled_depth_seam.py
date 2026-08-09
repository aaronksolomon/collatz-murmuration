"""Focused tests for direct coupled parent-depth seam solving."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_coupled_depth_seam import evaluate_coupled_height, run_probe
from tools.probe_aps_quantizer_mismatch import mismatch_record
from tools.probe_aps_snap_lift_collisions import iter_legal_inverse_top_pairs
from tools.probe_oac_variational_bottom_shapes import row_denominator


def _known_pair() -> tuple[int, int, tuple[int, ...], int]:
    u, z = 5, 3
    parent, child, top_set = next(iter_legal_inverse_top_pairs(u, z))
    record = mismatch_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=row_denominator(u, z),
        lift_index=1,
        parity_cache={},
    )
    return u, z, tuple(json.loads(str(record["quantizer_mismatch"]))), max(child)


def test_fixed_height_solver_recovers_known_coupled_mismatch() -> None:
    u, z, delta, child_height = _known_pair()
    outcome = evaluate_coupled_height(
        u=u,
        z=z,
        delta=delta,
        child_height=child_height,
        timeout_seconds=5.0,
        heartbeat_seconds=1000.0,
        heartbeat=lambda *_: None,
    )
    assert outcome.status == "sat"
    assert outcome.model_data["height"] == child_height
    assert outcome.model_data["top_set"]


def test_fixed_height_solver_rejects_impossible_mismatch() -> None:
    outcome = evaluate_coupled_height(
        u=5,
        z=3,
        delta=(100, 0, 0, 0, 0),
        child_height=0,
        timeout_seconds=5.0,
        heartbeat_seconds=1000.0,
        heartbeat=lambda *_: None,
    )
    assert outcome.status == "unsat"


def test_probe_streams_height_slices(tmp_path: Path) -> None:
    prefix = tmp_path / "coupled"
    args = Namespace(
        row=(8, 5),
        template_indices=[1],
        child_heights=[0],
        solver_timeout_seconds=5.0,
        heartbeat_seconds=1000.0,
        continue_after_sat=False,
        output_prefix=prefix,
        session_name="test",
        log_path=tmp_path / "probe.log",
    )
    counters = run_probe(args, out=None)
    assert counters["templates"] == 1
    assert counters["slices"] == 1
    assert counters["sat"] + counters["unsat"] + counters["unknown"] == 1
    with Path(f"{prefix}_outcomes.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
