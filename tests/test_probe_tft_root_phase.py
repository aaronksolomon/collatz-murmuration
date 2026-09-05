"""Focused tests for the TFT-RP0 root-phase family atlas."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_tft_root_phase import output_paths, prime_status, run_probe


def test_prime_typing_separates_proof_and_candidate_status() -> None:
    trial_primes = (2, 3, 5, 7, 11)
    assert prime_status(47, trial_primes) == ("certified_prime", "")
    assert prime_status(49, trial_primes) == ("composite_small_factor", 7)


def test_root_phase_atlas_reproduces_both_calibrations(tmp_path: Path) -> None:
    prefix = tmp_path / "rp0"
    output = io.StringIO()
    state = run_probe(
        minimum_n=5,
        maximum_n=30,
        high_minimum_n=20,
        output_prefix=prefix,
        trial_limit=100,
        checkpoint_interval=10,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        output_gib=1,
        session_name="test-rp0",
        log_path=tmp_path / "rp0.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["panel_disposition"] in {"TFT-RP0E", "TFT-RP0N", "TFT-RP0M", "TFT-RP0V"}
    paths = output_paths(prefix)
    assert all(path.exists() for path in paths.all_paths())
    assert paths.failures.read_text(encoding="utf-8") == ""
    with paths.rows.open(newline="", encoding="utf-8") as handle:
        rows = {(int(row["n"]), int(row["u"])): row for row in csv.DictReader(handle)}
    assert int(rows[(22, 13)]["root_width"]) == 1_649_727
    assert int(rows[(22, 13)]["zero_root_reject"]) == 0
    assert int(rows[(27, 14)]["root_width"]) == 31_964_205
    assert int(rows[(27, 14)]["zero_root_reject"]) == 1
    assert "[complete]" in output.getvalue()


def test_root_phase_atlas_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "rp0"
    output_paths(prefix).rows.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            minimum_n=5,
            maximum_n=10,
            high_minimum_n=5,
            output_prefix=prefix,
            trial_limit=100,
            checkpoint_interval=10,
            heartbeat_seconds=1,
            wall_seconds=30,
            output_gib=1,
            session_name="test-rp0",
            log_path=tmp_path / "rp0.log",
            command="focused-test",
        )
