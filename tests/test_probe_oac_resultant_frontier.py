"""Focused tests for the directed two-run resultant frontier."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from tools.probe_oac_highrow_gate import DEFAULT_N, DEFAULT_U
from tools.probe_oac_resultant_frontier import certify_frontier, run_probe


def test_two_run_half_pattern_fast_fails_and_boundary_is_adjacent() -> None:
    record, events = certify_frontier(DEFAULT_N, DEFAULT_U, precision=512)
    assert record["disposition"] == "RF1-X"
    assert float(record["half_margin_lower"]) > 1e9
    assert record["first_negative_ell"] == record["last_positive_ell"] + 1
    assert float(record["last_positive_margin_lower"]) > 0
    assert float(record["first_negative_margin_upper"]) < 0
    assert any(event["event"] == "bisection" for event in events)


def test_probe_streams_and_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "rf1"
    output = io.StringIO()
    record = run_probe(
        n=DEFAULT_N,
        u=DEFAULT_U,
        precision=512,
        prefix=prefix,
        session_name="test-rf1",
        log_path=tmp_path / "rf1.log",
        command="focused-test",
        out=output,
    )
    assert record["disposition"] == "RF1-X"
    checkpoint = json.loads(prefix.with_name(prefix.name + "-checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert "[complete]" in output.getvalue()
    with pytest.raises(FileExistsError):
        run_probe(
            n=DEFAULT_N,
            u=DEFAULT_U,
            precision=512,
            prefix=prefix,
            session_name="test-rf1",
            log_path=tmp_path / "rf1.log",
            command="focused-test",
            out=io.StringIO(),
        )
