"""Focused tests for the directed OAC high-row severity gate."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from tools.probe_oac_highrow_gate import DEFAULT_N, DEFAULT_U, certify, run_probe


def test_first_surviving_row_has_exposure_and_nonfiring_generator_bound() -> None:
    record = certify(DEFAULT_N, DEFAULT_U, precision=512)
    assert record["disposition"] == "HG1-E"
    assert record["er_certified"] is True
    assert record["window_certified"] is True
    assert record["generator_nonfiring_certified"] is True
    assert float(record["generator_margin_lower"]) > 1e22


def test_probe_streams_and_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "hg1"
    output = io.StringIO()
    record = run_probe(
        n=DEFAULT_N,
        u=DEFAULT_U,
        precision=512,
        prefix=prefix,
        session_name="test-hg1",
        log_path=tmp_path / "hg1.log",
        command="focused-test",
        out=output,
    )
    assert record["disposition"] == "HG1-E"
    checkpoint = json.loads(prefix.with_name(prefix.name + "-checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert "[complete]" in output.getvalue()
    with pytest.raises(FileExistsError):
        run_probe(
            n=DEFAULT_N,
            u=DEFAULT_U,
            precision=512,
            prefix=prefix,
            session_name="test-hg1",
            log_path=tmp_path / "hg1.log",
            command="focused-test",
            out=io.StringIO(),
        )
