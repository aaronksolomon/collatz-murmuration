"""Focused tests for high-row Apéry split-cover sampling."""

from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

from tools.probe_apery_split_cover import exact_squarefree_metrics, factor_denominator, row_denominator
from tools.probe_apery_split_sample import (
    legal_profile_count,
    mutate_legal_bridge,
    output_paths,
    profile_score,
    random_legal_bridge,
    run_probe,
    signature,
)


def _is_legal(bridge: tuple[int, ...]) -> bool:
    return bridge[0] == bridge[-1] == 0 and all(
        bridge[t + 1] <= bridge[t] + (0 if t == 0 else 1) for t in range(len(bridge) - 1)
    )


def test_uniform_completion_count_matches_catalan_rows() -> None:
    for u in range(3, 11):
        assert legal_profile_count(u) == math.comb(2 * u - 2, u - 1) // u


def test_uniform_draws_and_mutations_remain_legal() -> None:
    rng = random.Random(42)
    for u in (10, 30):
        bridge = random_legal_bridge(u, rng)
        assert _is_legal(bridge)
        for _ in range(500):
            bridge = mutate_legal_bridge(bridge, rng)
            assert _is_legal(bridge)


def test_known_unramified_witness_has_off_score() -> None:
    u, z = 10, 9
    bridge = (0, 0, 0, 1, 2, 3, 4, 5, 3, 1, 0)
    metrics = exact_squarefree_metrics(u, z, bridge, factor_denominator(row_denominator(u, z)))
    assert profile_score(metrics["local"])[0] == 1
    assert signature(metrics["local"]) == "17:O|27367:0"


def test_small_streamed_run_writes_durable_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "sample"
    args = argparse.Namespace(
        rows="10",
        uniform_per_row=10,
        adversarial_per_row=20,
        restart_interval=5,
        random_acceptance=0.02,
        seed=7,
        checkpoint_profiles=1,
        heartbeat_seconds=1000.0,
        stop_after_attempts=None,
        output_prefix=prefix,
        session_name="test-sample",
        log_path=tmp_path / "sample.log",
        command="test command",
    )
    state = run_probe(args)
    paths = output_paths(prefix)

    assert state["status"] == "complete / no sampled global hit"
    assert state["rows_completed"] == 1
    assert paths.checkpoint.exists()
    assert paths.summary.exists()
    row = json.loads(paths.rows.read_text().splitlines()[0])
    assert row["u"] == 10
    assert row["attempts"] == 31
