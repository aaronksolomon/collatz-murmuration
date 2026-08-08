"""Focused tests for the APS global phase minimax probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from fractions import Fraction
from pathlib import Path

from tools.probe_aps_global_minimax import (
    TARGET_SCORE,
    all_transfer_characters,
    candidate_record,
    run_probe,
)
from tools.probe_aps_pseudocycles import transfer_character
from tools.probe_aps_snap_lift_collisions import inverse_top_pair, iter_legal_inverse_top_pairs
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments, row_denominator


def test_fast_phase_character_transport_matches_direct_characters() -> None:
    u, z = 5, 3
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    source = (2, -1, 3, 0, -4)
    assert all_transfer_characters(source, increments, denominator) == tuple(
        transfer_character(source, increments, phase) for phase in range(u)
    )


def test_candidate_score_is_exact_phase_maximum() -> None:
    u, z = 5, 3
    denominator = row_denominator(u, z)
    parent, child, top_set = next(iter_legal_inverse_top_pairs(u, z))
    record = candidate_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=denominator,
        lift_index=1,
        target_score=TARGET_SCORE,
    )
    defects = json.loads(str(record["phase_centered_defects"]))
    assert Fraction(str(record["global_minimax_score"])) == Fraction(max(abs(value) for value in defects), denominator)


def test_known_u12_panel_minimizer_reproduces_previous_score() -> None:
    u, z = 11, 9
    parent = (0, 0, 1, 1, 2, 1, 0, 1, 0, 1, 0, 0)
    child, top_set = inverse_top_pair(parent)
    record = candidate_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=row_denominator(u, z),
        lift_index=3681,
        target_score=TARGET_SCORE,
    )
    assert Fraction(str(record["global_minimax_score"])) == TARGET_SCORE


def test_probe_streams_top_candidates_and_checkpoints(tmp_path: Path) -> None:
    prefix = tmp_path / "minimax"
    totals = run_probe(
        Namespace(
            min_u=3,
            max_u=5,
            target_score=TARGET_SCORE,
            top_k=3,
            heartbeat_seconds=1000.0,
            checkpoint_interval=2,
            session_name="test",
            log_path=tmp_path / "test.log",
            output_prefix=prefix,
        ),
        out=None,
    )
    assert totals["lifts"] > 0
    for suffix in ("candidates.csv", "rows.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_candidates.csv").open(newline="", encoding="utf-8") as handle:
        candidates = list(csv.DictReader(handle))
    assert candidates
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
