from __future__ import annotations

import csv
import io
import json
import os
import signal
from pathlib import Path

import pytest

import tools.probe_rwz_r22_cert as r22_cert
from tools.probe_rwz_r22_cert import (
    FINITE_OBLIGATIONS,
    Obligation,
    backward_reachable,
    brute_force_union,
    certify_partition_controls,
    forward_reachable,
    output_paths,
    partition_rows,
    reachable_union,
    reconstruct_path,
    regenerate_r22_cells,
    run_probe,
    schedules,
    target_residue,
    verified_witness,
)


def _cell_map():
    return {cell.key: cell for cell in regenerate_r22_cells()}


def test_regenerates_pinned_24_case_partition() -> None:
    cells = regenerate_r22_cells()
    rows = partition_rows(cells)

    assert len(cells) == 11
    assert len(rows) == 24
    assert sum(row["disposition"] == "finite" for row in rows) == 13
    assert sum(row["disposition"] == "analytic" for row in rows) == 11
    assert len(FINITE_OBLIGATIONS) == 6
    assert sum(len(item.multipliers) for item in FINITE_OBLIGATIONS) == 13


def test_recomputes_analytic_partition_and_late_grouping() -> None:
    controls = certify_partition_controls(regenerate_r22_cells())
    margins = controls["envelope_margins"]
    assert len(margins) == 7
    assert all(value >= 0 for value in margins.values())
    assert controls["lower_pin_margin"] > 0
    assert controls["mod8_reachable"] == [1, 3, 7]
    assert controls["mod8_target"] == 5
    assert set(controls["late_branch_valuations"].values()) == {12, 16, 20}

    by_key = _cell_map()
    for obligation in FINITE_OBLIGATIONS:
        cell = by_key[obligation.cell_key]
        first_late_phase = cell.first_phase + obligation.depth
        terminal_ceiling = r22_cert.upper_zero(first_late_phase - 1)
        for terminal_prefix in range(cell.prefix_depth, terminal_ceiling + 1):
            required_generator = max(cell.first_generator + 1, terminal_prefix + 1)
            assert any(
                required_generator <= (r22_cert.ROW_Z * phase - 1) // r22_cert.ROW_U
                for phase in range(first_late_phase, r22_cert.ROW_U - r22_cert.EDGE_3)
            )


def test_exact_remaining_obligation_matrix() -> None:
    observed = {(item.cell_key, item.multipliers, item.depth) for item in FINITE_OBLIGATIONS}
    assert observed == {
        ((4, 4, 0, 1), (1,), 12),
        ((4, 4, 0, 2), (1, 3), 12),
        ((5, 5, 0, 1), (1,), 12),
        ((5, 5, 0, 2), (1,), 12),
        ((2, 2, 0, 1), (3, 5, 7, 9, 11), 16),
        ((3, 3, 0, 1), (1, 3, 5), 20),
    }
    by_key = _cell_map()
    assert [len(schedules(by_key[item.cell_key], item.depth)) for item in FINITE_OBLIGATIONS] == [
        49,
        38,
        56,
        45,
        66,
        117,
    ]


def test_runner_refuses_log_clobber_by_shell_policy() -> None:
    runner = (Path(__file__).parents[1] / "tools" / "run_rwz_r22_cert.zsh").read_text(encoding="utf-8")
    assert "setopt noclobber" in runner
    assert "RWZ_RUN_ID=${1:-01}" in runner
    assert "RWZ-r22-cert-${RWZ_RUN_ID}" in runner
    assert '>>"${RWZ_LOG_PATH}"' not in runner
    assert '>"${RWZ_LOG_PATH}" 2>&1' in runner


def test_forward_backward_engines_reproduce_early_cap_mod8_control() -> None:
    cell = _cell_map()[(5, 4, 1, 2)]
    union = 0
    observed_geometry: set[str] = set()
    for schedule in schedules(cell, 3):
        forward = forward_reachable(cell, schedule, 3)
        backward = backward_reachable(cell, schedule, 3)
        assert forward.residues == backward
        union |= forward.residues
        observed_geometry.update(forward.geometry_residues)

    assert {value for value in range(8) if (union >> value) & 1} == {1, 3, 7}
    assert target_residue(cell, 1, 3) == 5
    assert not (union >> 5) & 1
    assert "late" in observed_geometry
    assert brute_force_union(cell, 3) == union


def test_reconstructs_and_cross_checks_a_reachable_target() -> None:
    cell = _cell_map()[(5, 4, 1, 2)]
    target = target_residue(cell, 3, 3)
    assert target == 7

    for schedule in schedules(cell, 3):
        if not (backward_reachable(cell, schedule, 3) >> target) & 1:
            continue
        path = reconstruct_path(cell, schedule, 3, target)
        assert path is not None
        witness = verified_witness(cell, schedule, 3, 3, path)
        assert witness["normalized_residue"] == target
        assert witness["direct_residue"] == witness["direct_target"]
        assert witness["raw_residue"] == witness["raw_target"]
        break
    else:
        raise AssertionError("expected a reconstructible mod-8 control witness")


def test_reachable_union_is_dual_verified() -> None:
    cell = _cell_map()[(4, 4, 0, 1)]
    union, geometry = reachable_union(cell, 4)
    assert union
    assert geometry
    assert union == 0 or union.bit_length() <= 1 << 4


def test_small_integration_run_streams_complete_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "r22-mini"
    obligation = Obligation((4, 4, 0, 1), (1,), 3)
    metadata = run_probe(
        output_prefix=prefix,
        heartbeat_seconds=60.0,
        session_name="r22_test",
        log_path=tmp_path / "r22-mini.log",
        command="test command",
        out=io.StringIO(),
        obligations=(obligation,),
    )
    paths = output_paths(prefix)

    assert metadata["status"] == "complete"
    assert metadata["partition_case_count"] == 24
    assert metadata["completed_cell_count"] == 1
    assert metadata["completed_target_count"] == 1
    assert all(path.exists() for path in paths.all_paths())

    with paths.checkpoint.open(encoding="utf-8") as handle:
        checkpoint = json.load(handle)
    assert checkpoint["status"] == "complete"

    with paths.targets.open(newline="", encoding="utf-8") as handle:
        targets = list(csv.DictReader(handle))
    assert len(targets) == 1
    assert targets[0]["status"] in {"eliminated", "survived"}
    if targets[0]["status"] == "survived":
        assert targets[0]["witness_id"]
        assert paths.witnesses.read_text(encoding="utf-8").strip()

    with pytest.raises(FileExistsError):
        run_probe(
            output_prefix=prefix,
            heartbeat_seconds=60.0,
            session_name="r22_test",
            log_path=tmp_path / "r22-mini.log",
            command="test command",
            out=io.StringIO(),
            obligations=(obligation,),
        )


def test_sigterm_is_deferred_to_durable_inner_boundary(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    prefix = tmp_path / "r22-signal"
    obligation = Obligation((4, 4, 0, 1), (1,), 3)
    original = r22_cert.forward_reachable
    sent = False

    def signal_after_forward(cell, schedule, depth, *, progress=None):
        nonlocal sent
        outcome = original(cell, schedule, depth, progress=progress)
        if not sent and cell.key == obligation.cell_key:
            sent = True
            os.kill(os.getpid(), signal.SIGTERM)
            assert progress is not None
            progress("test-signal", 1, 1)
        return outcome

    monkeypatch.setattr(r22_cert, "forward_reachable", signal_after_forward)
    with pytest.raises(InterruptedError):
        run_probe(
            output_prefix=prefix,
            heartbeat_seconds=60.0,
            session_name="r22_signal_test",
            log_path=tmp_path / "r22-signal.log",
            command="test signal command",
            out=io.StringIO(),
            obligations=(obligation,),
        )

    paths = output_paths(prefix)
    with paths.checkpoint.open(encoding="utf-8") as handle:
        checkpoint = json.load(handle)
    assert sent
    assert checkpoint["status"] == "stopped"
    assert paths.partition.exists()
    assert paths.events.exists()
    assert "signal-boundary" in paths.events.read_text(encoding="utf-8")
