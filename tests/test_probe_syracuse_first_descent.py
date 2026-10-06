import csv
import json

import pytest

from collatz.syracuse_descent import (
    bare_skeleton_expands,
    positive_descent_transition,
    valuation_two,
)
from tools.probe_syracuse_first_descent import run_probe, trace_start


def test_positive_descent_transition_matches_induced_syracuse_blocks() -> None:
    assert valuation_two(40) == 3
    with pytest.raises(ValueError, match="positive"):
        valuation_two(0)

    transition = positive_descent_transition(7)
    assert (transition.p, transition.quotient, transition.h, transition.target) == (3, 1, 1, 13)
    assert positive_descent_transition(13).target == 5

    with pytest.raises(ValueError, match="positive and odd"):
        positive_descent_transition(4)


def test_bare_skeleton_comparison_is_exact() -> None:
    assert bare_skeleton_expands(2, 1)
    assert not bare_skeleton_expands(3, 2)


def test_trace_records_first_descent_and_rescued_prefixes() -> None:
    progress = []
    record = trace_start(start=7, step_limit=20, bit_limit=1_000, on_progress=progress.append)

    assert record["status"] == "descent"
    assert record["steps"] == 2
    assert record["terminal_state"] == "5"
    assert record["sum_p"] == 4
    assert record["sum_h"] == 3
    assert len(progress) == 2

    rescued = trace_start(start=1, step_limit=10, bit_limit=100, on_progress=lambda _item: None)
    assert rescued["status"] == "cycle"
    assert rescued["rescued_prefixes"] == 1
    assert rescued["first_rescued_step"] == 1
    assert (rescued["first_rescued_sum_p"], rescued["first_rescued_sum_h"]) == (1, 1)


def test_probe_streams_rows_checkpoints_and_status(tmp_path) -> None:
    prefix = tmp_path / "syracuse_first_descent"
    state = run_probe(
        min_start=3,
        max_start=15,
        step_limit=100,
        bit_limit=10_000,
        checkpoint_steps=2,
        checkpoint_starts=2,
        heartbeat_seconds=0.001,
        output_prefix=prefix,
    )

    assert state.complete
    assert state.starts_completed == 7
    assert state.transitions_completed > 0
    with prefix.with_suffix(".csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 7
    assert {row["status"] for row in rows} == {"descent"}

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text())
    assert checkpoint["complete"] is True
    assert checkpoint["starts_completed"] == 7
    metadata = json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text())
    assert metadata["random_seed"] is None
    status = prefix.with_name(prefix.name + "_status.md").read_text()
    assert "Structural question" in status
    assert "does not establish a uniform first-descent theorem" in status
