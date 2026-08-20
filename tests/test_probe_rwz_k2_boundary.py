"""Focused tests for the RWZ Q=24 boundary-first continuation."""

from __future__ import annotations

import csv
import io
import json
import os
import signal
from pathlib import Path
from typing import Callable

import pytest

from tools.probe_rwz_k2_boundary import (
    BOUNDARY_DEPTH,
    _verified_witness,
    output_paths,
    run_probe,
    validate_prior_ledgers,
)
from tools.probe_rwz_k2_prefix import (
    Match,
    Schedule,
    TopTuple,
    compatible_q,
    generate_top_tuples,
    path_residue,
    validate_inputs,
)

DATA = Path("working_data/root-word-zero-exclusion")
TOP = DATA / "RWZ-k2-env-01-top-tuples.csv"
EDGES = DATA / "RWZ-k2-env-01-edges.csv"
DEPTHS = DATA / "RWZ-k2-prefix-01-depths.csv"
TUPLES = DATA / "RWZ-k2-prefix-01-tuples.csv"
CHECKPOINT = DATA / "RWZ-k2-prefix-01-checkpoint.json"


def test_pinned_stopped_run_reconstructs_exact_q20_boundary() -> None:
    expected = validate_inputs(TOP, EDGES)
    survivors = validate_prior_ledgers(DEPTHS, TUPLES, CHECKPOINT, expected)

    assert expected == generate_top_tuples()
    assert len(expected) == 18_206
    assert len(survivors) == 17_530
    assert max(item.edge_3 for item in survivors) == 21
    assert len({(item.edge_2, item.edge_3) for item in survivors}) == 499
    assert sum(item.edge_3 == 20 for item in survivors) == 12
    assert tuple(item for item in survivors if item.edge_3 == 21) == (
        TopTuple(5, 21, 5, 0, 2),
        TopTuple(7, 21, 7, 0, 4),
    )


def test_prior_reconstruction_ignores_partial_q24_eliminations(tmp_path: Path) -> None:
    copied_tuples = tmp_path / TUPLES.name
    copied_tuples.write_bytes(TUPLES.read_bytes())
    with copied_tuples.open("a", encoding="utf-8") as handle:
        handle.write("\n")

    with pytest.raises(ValueError, match="hash mismatch"):
        validate_prior_ledgers(DEPTHS, copied_tuples, CHECKPOINT, generate_top_tuples())

    with TUPLES.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert any(int(row["eliminating_depth"]) == 24 for row in rows)
    eliminated_through_20 = {
        tuple(int(row[field]) for field in ("edge_2", "edge_3", "first_phase", "prefix_depth", "first_generator"))
        for row in rows
        if int(row["eliminating_depth"]) <= 20
    }
    survivors = tuple(item for item in generate_top_tuples() if item.key not in eliminated_through_20)
    assert len(survivors) == 17_530


def test_q24_witness_is_checked_in_normalized_and_direct_coordinates() -> None:
    item = TopTuple(2, 0, 2, 0, 1)
    schedule = Schedule(None, None)
    path = (0,) * BOUNDARY_DEPTH
    residue = path_residue(item, schedule, path, BOUNDARY_DEPTH)
    q = compatible_q(item, residue, BOUNDARY_DEPTH)
    assert q is not None

    witness = _verified_witness(
        item,
        Match(q, "focused-test", schedule, path),
        lambda _stage, _current, _total: None,
    )
    assert witness["normalized_residue"] == witness["normalized_target"]
    assert witness["direct_residue"] == witness["direct_target"]
    assert witness["path"] == [0] * BOUNDARY_DEPTH


def test_boundary_orchestration_stops_after_first_nonempty_slice(tmp_path: Path) -> None:
    calls: list[TopTuple] = []

    def fake_evaluator(
        item: TopTuple,
        depth: int,
        progress: object,
    ) -> tuple[Match, dict[str, int]]:
        del progress
        assert depth == BOUNDARY_DEPTH
        calls.append(item)
        return Match(1, "test", Schedule(None, None), tuple(0 for _ in range(depth))), {
            "automatic": 0,
            "simple": 1,
            "schedule_searches": 1,
            "bitset_searches": 0,
            "target_checks": 1,
            "maximum_residue_count": 1,
        }

    def fake_verifier(item: TopTuple, match: Match, progress: object) -> dict[str, object]:
        del progress
        return {
            "edge_2": item.edge_2,
            "edge_3": item.edge_3,
            "first_phase": item.first_phase,
            "prefix_depth": item.prefix_depth,
            "first_generator": item.first_generator,
            "depth": BOUNDARY_DEPTH,
            "q": match.q,
            "mode": match.mode,
            "second_phase": None,
            "second_generator": None,
            "path": [0] * BOUNDARY_DEPTH,
            "normalized_residue": 1,
            "normalized_target": 1,
            "direct_residue": 1,
            "direct_target": 1,
        }

    prefix = tmp_path / "RWZ-k2-bdry-test"
    output = io.StringIO()
    metadata = run_probe(
        top_path=TOP,
        edge_path=EDGES,
        prior_depths_path=DEPTHS,
        prior_tuples_path=TUPLES,
        prior_checkpoint_path=CHECKPOINT,
        output_prefix=prefix,
        heartbeat_seconds=0.0,
        session_name="rwz_k2_bdry_test",
        log_path=tmp_path / "run.log",
        command="focused-test",
        out=output,
        evaluator=fake_evaluator,
        witness_verifier=fake_verifier,
    )

    assert calls == [TopTuple(5, 21, 5, 0, 2), TopTuple(7, 21, 7, 0, 4)]
    assert metadata["status"] == "complete"
    assert metadata["stopping_edge_3"] == 21
    assert metadata["stopping_slice_survivors"] == 2
    assert metadata["completed_slices"] == [21]
    assert metadata["evaluated_tuple_count"] == 2
    assert metadata["schema_version"] == 1
    assert (metadata["row_n"], metadata["row_u"], metadata["row_z"]) == (
        217_976_794_617,
        137_528_045_312,
        80_448_749_305,
    )
    assert len(str(metadata["tool_sha256"])) == 64
    assert "[complete] stopping_r=21 survivors=2" in output.getvalue()

    paths = output_paths(prefix)
    with paths.slices.open(newline="", encoding="utf-8") as handle:
        slice_rows = list(csv.DictReader(handle))
    assert [(row["edge_3"], row["survivor_tuples"], row["status"]) for row in slice_rows] == [("21", "2", "nonempty")]
    assert slice_rows[0]["maximum_residue_count"] == "1"
    with paths.tuples.open(newline="", encoding="utf-8") as handle:
        tuple_rows = list(csv.DictReader(handle))
    assert len(tuple_rows) == 2
    assert {row["status"] for row in tuple_rows} == {"survived"}
    assert len(paths.witnesses.read_text(encoding="utf-8").splitlines()) == 2
    assert json.loads(paths.checkpoint.read_text(encoding="utf-8"))["status"] == "complete"
    assert paths.summary.read_text(encoding="utf-8").startswith(
        "# RWZ K2 Boundary 01 Operational Manifest\n\nStatus: complete"
    )
    assert "displayed row: `(n,u,z)=(217976794617,137528045312,80448749305)`" in paths.summary.read_text(
        encoding="utf-8"
    )

    with pytest.raises(FileExistsError):
        run_probe(
            top_path=TOP,
            edge_path=EDGES,
            prior_depths_path=DEPTHS,
            prior_tuples_path=TUPLES,
            prior_checkpoint_path=CHECKPOINT,
            output_prefix=prefix,
            heartbeat_seconds=2.0,
            session_name="rwz_k2_bdry_test",
            log_path=tmp_path / "run.log",
            command="focused-test",
            out=io.StringIO(),
        )


def test_pending_signal_stops_at_durable_inner_boundary(tmp_path: Path) -> None:
    def signal_evaluator(
        item: TopTuple,
        depth: int,
        progress: Callable[[str, int, int], None] | None,
    ) -> tuple[Match | None, dict[str, int]]:
        del item, depth
        if progress is None:
            raise AssertionError("boundary evaluator requires progress callback")
        os.kill(os.getpid(), signal.SIGTERM)
        progress("dp_layer", 3, 23)
        raise AssertionError("pending signal was not honored at the inner boundary")

    prefix = tmp_path / "RWZ-k2-bdry-signal"
    output = io.StringIO()
    with pytest.raises(InterruptedError, match="SIGTERM"):
        run_probe(
            top_path=TOP,
            edge_path=EDGES,
            prior_depths_path=DEPTHS,
            prior_tuples_path=TUPLES,
            prior_checkpoint_path=CHECKPOINT,
            output_prefix=prefix,
            heartbeat_seconds=2.0,
            session_name="rwz_k2_bdry_signal_test",
            log_path=tmp_path / "run.log",
            command="focused-signal-test",
            out=output,
            evaluator=signal_evaluator,
        )

    paths = output_paths(prefix)
    checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
    assert checkpoint["status"] == "stopped"
    assert checkpoint["inner_stage"] == "dp_layer"
    assert checkpoint["inner_current"] == 3
    events = [json.loads(line) for line in paths.events.read_text(encoding="utf-8").splitlines()]
    assert any(event["event"] == "signal_boundary" and event["signal"] == "SIGTERM" for event in events)
    assert "[signal-boundary] signal=SIGTERM stage=dp_layer 3/23" in output.getvalue()
