"""Focused tests for the targeted APS global-minimax optimizer."""

from __future__ import annotations

import csv
import json
import random
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_global_minimax_optimizer import (
    LegalBridgeSampler,
    legal_one_cell_neighbors,
    parse_u_values,
    run_probe,
)
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments


def test_completion_count_matches_exact_small_bridge_enumeration() -> None:
    sampler = LegalBridgeSampler.build(4, 3)
    assert sampler.legal_bridge_count == len(tuple(iter_legal_bridges(4, 3))) == 5


def test_uniform_sampler_is_reproducible_and_legal() -> None:
    sampler = LegalBridgeSampler.build(5, 3)
    left = random.Random(17)
    right = random.Random(17)
    left_samples = tuple(sampler.sample(left) for _ in range(20))
    right_samples = tuple(sampler.sample(right) for _ in range(20))
    assert left_samples == right_samples
    increments = lower_mechanical_increments(5, 3)
    for bridge in left_samples:
        legal_gap_word(bridge, increments)


def test_one_cell_neighbors_are_distinct_and_legal() -> None:
    increments = lower_mechanical_increments(5, 4)
    parent = (0, 0, 1, 1, 2, 0)
    neighbors = tuple(legal_one_cell_neighbors(parent, increments))
    assert neighbors
    assert len(neighbors) == len(set(neighbors))
    assert all(legal_gap_word(bridge, increments) for bridge in neighbors)
    assert all(sum(left != right for left, right in zip(parent, bridge, strict=True)) == 1 for bridge in neighbors)


def test_u_value_parser_normalizes_input() -> None:
    assert parse_u_values("20, 10,20") == (10, 20)


def test_optimizer_streams_all_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "optimizer"
    counters = run_probe(
        Namespace(
            u_values=(5,),
            seed=41,
            screen_samples=4,
            rows_per_u=1,
            screen_top=3,
            beam_size=3,
            rounds=2,
            immigrants=1,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
            session_name="test",
            log_path=tmp_path / "test.log",
            output_prefix=prefix,
        ),
        out=None,
    )
    assert counters["rows_screened"] > 0
    assert counters["rows_optimized"] == 1
    for suffix in (
        "screen_rows.csv",
        "search_rows.csv",
        "candidates.csv",
        "events.jsonl",
        "checkpoint.json",
        "summary.md",
    ):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_search_rows.csv").open(newline="", encoding="utf-8") as handle:
        assert list(csv.DictReader(handle))
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
