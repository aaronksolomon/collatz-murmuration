"""Focused tests for the exact APS prescribed unit-seam solver."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

import z3

from tools.probe_aps_prescribed_unit_seam import (
    SeamTemplate,
    build_gate_problem,
    enumerate_parity_decoder,
    primitive_seam_templates,
    run_probe,
    validate_model,
)
from tools.probe_aps_quantizer_mismatch import mismatch_record
from tools.probe_aps_snap_lift_collisions import iter_legal_inverse_top_pairs
from tools.probe_aps_top_mask_parity_atlas import count_legal_binary_masks
from tools.probe_oac_variational_bottom_shapes import row_denominator


def _known_legal_mismatch() -> tuple[int, int, tuple[int, ...]]:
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
    return u, z, tuple(json.loads(str(record["quantizer_mismatch"])))


def test_primitive_templates_cover_signed_rotations() -> None:
    templates = primitive_seam_templates(8)
    assert len(templates) == 16
    assert len({template.delta for template in templates}) == 16
    assert all(sum(value != 0 for value in template.delta) == 4 for template in templates)


def test_full_solver_recovers_a_known_legal_mismatch() -> None:
    u, z, delta = _known_legal_mismatch()
    problem = build_gate_problem(u=u, z=z, delta=delta, gate="inverse_top", timeout_seconds=5)
    assert problem.solver.check() == z3.sat
    model = validate_model(problem=problem, model=problem.solver.model(), u=u, z=z, delta=delta, gate="inverse_top")
    assert model["top_set"]
    assert model["bridge"]


def test_centered_cell_rejects_impossible_large_delta() -> None:
    problem = build_gate_problem(u=5, z=3, delta=(100, 0, 0, 0, 0), gate="centered_cells", timeout_seconds=5)
    assert problem.solver.check() == z3.unsat


def test_probe_streams_gate_artifacts(tmp_path: Path) -> None:
    u, z, delta = _known_legal_mismatch()
    prefix = tmp_path / "prescribed"
    args = Namespace(
        rows=[(u, z)],
        maximum_templates=0,
        solver_timeout_seconds=5.0,
        parity_backend="enumerate",
        heartbeat_seconds=0.01,
        output_prefix=prefix,
        session_name="test",
        log_path=tmp_path / "probe.log",
    )
    counters = run_probe(
        args,
        out=None,
        templates_by_row={(u, z): (SeamTemplate(rotation=0, sign=1, delta=delta),)},
    )
    assert counters["templates"] == 1
    assert counters["full_sat"] == 1
    for suffix in ("outcomes.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_outcomes.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [row["gate"] for row in rows] == [
        "centered_cells",
        "parity_decoder",
        "dyadic_decoder",
        "bi_decoder",
        "inverse_top",
    ]
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"


def test_enumerate_parity_decoder_finds_known_sat() -> None:
    u, z, delta = _known_legal_mismatch()
    result = enumerate_parity_decoder(
        u=u,
        z=z,
        delta=delta,
        heartbeat_seconds=1000.0,
        progress=lambda *_: None,
    )
    assert result.status == "sat"
    assert result.parity_masks_tested >= 1
    assert result.model_data["top_set"]


def test_enumerate_parity_decoder_exhausts_masks_on_unsat() -> None:
    u, z = 5, 3
    delta = tuple(100 if phase == 0 else 0 for phase in range(u))
    result = enumerate_parity_decoder(
        u=u,
        z=z,
        delta=delta,
        heartbeat_seconds=1000.0,
        progress=lambda *_: None,
    )
    assert result.status == "unsat"
    assert result.parity_masks_tested == count_legal_binary_masks(u, z)
