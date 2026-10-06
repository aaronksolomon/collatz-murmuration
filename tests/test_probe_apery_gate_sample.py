"""Focused tests for the large-row gated Apéry sampler."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from tools.probe_apery_gate_sample import gate_profile, output_paths, run_probe


def test_known_witness_passes_off_gate() -> None:
    bridge = (0, 0, 0, 1, 2, 3, 4, 5, 3, 1, 0)
    state, local = gate_profile(u=10, bridge=bridge, gate_prime=17)
    assert state == "O"
    assert (local.binary_gcd_degree, local.ternary_gcd_degree) == (1, 2)


def test_small_gated_sample_is_complete_and_durable(tmp_path: Path) -> None:
    prefix = tmp_path / "gate"
    args = argparse.Namespace(
        u=10,
        gate_prime=17,
        samples=20,
        seed=9,
        checkpoint_samples=1,
        heartbeat_seconds=1000.0,
        output_prefix=prefix,
        session_name="test-gate",
        log_path=tmp_path / "gate.log",
        command="test command",
    )
    state = run_probe(args)
    paths = output_paths(prefix)

    assert state["status"] == "complete / no sampled global hit"
    assert state["samples_completed"] == 20
    assert sum(state["gate_state_counts"].values()) == 20
    assert paths.checkpoint.exists()
    assert paths.summary.exists()
    checkpoint = json.loads(paths.checkpoint.read_text())
    assert checkpoint["samples_completed"] == 20
