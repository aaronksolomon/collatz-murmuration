from __future__ import annotations

import csv
import io
import json
import os
import signal
from pathlib import Path

import pytest

import tools.probe_rwz_r21_cert as r21_cert
from tools.probe_rwz_k2_prefix import reachable_residues as prefix_reachable
from tools.probe_rwz_r21_cert import (
    CELL,
    DEPTH,
    EXPECTED_R14_MARGIN,
    EXPECTED_SCHEDULE_COUNT,
    PREFIX_ITEM,
    TARGET_MULTIPLIERS,
    ProvenancePaths,
    output_paths,
    run_probe,
    target_residue,
    validate_provenance,
    verified_witness,
)
from tools.probe_rwz_r22_cert import (
    backward_reachable,
    brute_force_reachable,
    forward_reachable,
    reconstruct_path,
    schedules,
)

REPO_ROOT = Path(__file__).parents[1]
DATA_DIR = REPO_ROOT / "working_data" / "root-word-zero-exclusion"


def _provenance_paths() -> ProvenancePaths:
    return ProvenancePaths(
        top_tuples=DATA_DIR / "RWZ-k2-env-01-top-tuples.csv",
        edges=DATA_DIR / "RWZ-k2-env-01-edges.csv",
        q20_depths=DATA_DIR / "RWZ-k2-prefix-01-depths.csv",
        q20_tuples=DATA_DIR / "RWZ-k2-prefix-01-tuples.csv",
        q20_checkpoint=DATA_DIR / "RWZ-k2-prefix-01-checkpoint.json",
        q24_tuples=DATA_DIR / "RWZ-k2-bdry-01-tuples.csv",
        q24_slices=DATA_DIR / "RWZ-k2-bdry-01-slices.csv",
        q24_checkpoint=DATA_DIR / "RWZ-k2-bdry-01-checkpoint.json",
        q24_witnesses=DATA_DIR / "RWZ-k2-bdry-01-witnesses.jsonl",
    )


def test_provenance_reconstructs_exact_successor_scope() -> None:
    controls = validate_provenance(_provenance_paths())

    assert controls["dependency_hashes"] == r21_cert.PINNED_DEPENDENCY_HASHES
    assert controls["base_artifact_hashes"] == {
        "top_tuples": "d04dad6a949271a4ce8b2b9459fdb8f0d8602d9cc32e2191f1bc149a6a78dcf9",
        "edges": "9075e6014b707846e8b4391eeba3549c4e9192ed850ad899710e35f6fc162672",
    }
    assert controls["q20"]["boundary_tuples"] == [
        [5, 21, 5, 0, 2],
        [7, 21, 7, 0, 4],
    ]
    assert controls["q20"]["survivor_count"] == 17_530
    assert controls["q24_old_boundary"] == {
        "hashes": r21_cert.PINNED_Q24_HASHES,
        "tuple_count": 2,
        "fixed_first_hit_schedule_ordinal": 43,
        "fixed_total_schedule_count": 173,
        "other_exhausted_schedule_count": 153,
        "aggregate_evaluated_schedule_count": 196,
        "fixed_decision": ("first compatible multiplier hit; not a decision for mu=1 or mu=3 over later schedules"),
        "other_decision": "exhaustively eliminated through Q=24",
    }
    assert controls["r14"] == {
        "allowed_odd_multipliers_before_screen": [1, 3, 5],
        "excluded_multiplier": 5,
        "exact_margin": EXPECTED_R14_MARGIN,
        "remaining_multipliers": [1, 3],
    }
    assert controls["successor"]["schedule_count"] == EXPECTED_SCHEDULE_COUNT
    assert controls["successor"]["late_grouping"] == {
        "first_late_phase": 29,
        "first_omitted_valuation": 24,
        "boundary_second_generator": 3,
        "terminal_prefix_max": 16,
    }


def test_fixed_matrix_has_173_schedules_and_two_targets() -> None:
    all_schedules = schedules(CELL, DEPTH)
    assert CELL.key == (5, 5, 0, 2)
    assert TARGET_MULTIPLIERS == (1, 3)
    assert len(all_schedules) == EXPECTED_SCHEDULE_COUNT
    assert sum(item.second_phase is None for item in all_schedules) == 1
    assert sum(item.second_phase is not None for item in all_schedules) == 172
    assert all_schedules[42].label == "t2=16,a2=7"


def test_dual_engines_match_prefix_tool_and_brute_force_small_control() -> None:
    depth = 4
    union = 0
    brute_union = 0
    for schedule in schedules(CELL, depth):
        forward = forward_reachable(CELL, schedule, depth)
        backward = backward_reachable(CELL, schedule, depth)
        prefix_bits, _peak = prefix_reachable(
            PREFIX_ITEM,
            r21_cert._prefix_schedule(schedule),
            depth,
        )
        brute = brute_force_reachable(CELL, schedule, depth)
        assert forward.residues == backward == prefix_bits == brute
        union |= forward.residues
        brute_union |= brute

    assert union == brute_union
    assert union


def test_reconstructs_hit_in_all_coordinate_systems() -> None:
    depth = 4
    schedule = schedules(CELL, depth)[0]
    multiplier = 1
    target = target_residue(multiplier, depth)
    assert (backward_reachable(CELL, schedule, depth) >> target) & 1
    path = reconstruct_path(CELL, schedule, depth, target)
    assert path is not None

    witness = verified_witness(schedule, depth, multiplier, path)
    assert witness["engine_residue"] == target
    assert witness["prefix_residue"] == target
    assert witness["direct_residue"] == witness["direct_target"]
    assert witness["raw_residue"] == witness["raw_target"]


def test_small_run_streams_all_schedules_and_refuses_collision(
    tmp_path: Path,
) -> None:
    prefix = tmp_path / "r21-mini"
    metadata = run_probe(
        provenance_paths=_provenance_paths(),
        output_prefix=prefix,
        heartbeat_seconds=60.0,
        session_name="r21_test",
        log_path=tmp_path / "r21-mini.log",
        command="test command",
        out=io.StringIO(),
        depth=3,
    )
    paths = output_paths(prefix)

    assert metadata["status"] == "complete"
    assert metadata["completed_schedule_count"] == len(schedules(CELL, 3)) == 4
    assert metadata["dual_check_count"] == 4
    assert metadata["completed_target_count"] == 2
    assert all(path.exists() for path in paths.all_paths())

    with paths.schedules.open(newline="", encoding="utf-8") as handle:
        schedule_rows = list(csv.DictReader(handle))
    assert len(schedule_rows) == 4
    assert all(row["forward_backward_equal"] == "1" for row in schedule_rows)

    with paths.targets.open(newline="", encoding="utf-8") as handle:
        target_rows = list(csv.DictReader(handle))
    assert [int(row["multiplier"]) for row in target_rows] == [1, 3]
    assert all(int(row["matched_schedule_count"]) == 4 for row in target_rows)
    assert all(row["witness_id"] for row in target_rows)

    with pytest.raises(FileExistsError):
        run_probe(
            provenance_paths=_provenance_paths(),
            output_prefix=prefix,
            heartbeat_seconds=60.0,
            session_name="r21_test",
            log_path=tmp_path / "r21-mini.log",
            command="test command",
            out=io.StringIO(),
            depth=3,
        )


def test_sigterm_is_deferred_to_durable_inner_boundary(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    prefix = tmp_path / "r21-signal"
    original = r21_cert.forward_reachable
    sent = False

    def signal_after_forward(cell, schedule, depth, *, progress=None):
        nonlocal sent
        outcome = original(cell, schedule, depth, progress=progress)
        if not sent:
            sent = True
            os.kill(os.getpid(), signal.SIGTERM)
            assert progress is not None
            progress("test-signal", 1, 1)
        return outcome

    monkeypatch.setattr(r21_cert, "forward_reachable", signal_after_forward)
    with pytest.raises(InterruptedError):
        run_probe(
            provenance_paths=_provenance_paths(),
            output_prefix=prefix,
            heartbeat_seconds=60.0,
            session_name="r21_signal_test",
            log_path=tmp_path / "r21-signal.log",
            command="test signal command",
            out=io.StringIO(),
            depth=3,
        )

    paths = output_paths(prefix)
    with paths.checkpoint.open(encoding="utf-8") as handle:
        checkpoint = json.load(handle)
    assert sent
    assert checkpoint["status"] == "stopped"
    assert checkpoint["completed_schedule_count"] == 0
    assert paths.controls.exists()
    assert "signal-boundary" in paths.events.read_text(encoding="utf-8")


def test_runner_enforces_two_digit_collision_safe_outputs() -> None:
    runner = (REPO_ROOT / "tools" / "run_rwz_r21_cert.zsh").read_text(encoding="utf-8")
    assert "setopt noclobber" in runner
    assert "RWZ_RUN_ID=${1:-01}" in runner
    assert "RWZ-r21-cert-${RWZ_RUN_ID}" in runner
    assert '>>"${RWZ_LOG_PATH}"' not in runner
    assert '>"${RWZ_LOG_PATH}" 2>&1' in runner
