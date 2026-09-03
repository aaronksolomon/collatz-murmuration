"""Focused tests for the FS-1 first-onset phase-deletion audit."""

from __future__ import annotations

import csv
import hashlib
import io
from pathlib import Path

import pytest

from tools.probe_ia142_fs1 import (
    PHASE_CHARTS,
    RowExpectation,
    _prime_power_factors,
    _proper_divisors_from_prime_powers,
    find_bit_aliases,
    output_paths,
    run_probe,
)


def _write_fixture(path: Path) -> str:
    fields = ("n", "u", "z", "denominator", "fixed_residue", "comparable", "validation_ok")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            {
                "n": 5,
                "u": 3,
                "z": 2,
                "denominator": 7,
                "fixed_residue": 6,
                "comparable": 1,
                "validation_ok": 1,
            }
        )
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_phase_charts_are_bijections() -> None:
    denominator = 101
    for chart in PHASE_CHARTS:
        codes = {chart.encode(phase, denominator) for phase in range(denominator)}
        assert len(codes) == denominator
        assert all(0 <= code < 1 << denominator.bit_length() for code in codes)
        assert all(chart.decode(chart.encode(phase, denominator), denominator) == phase for phase in range(denominator))


def test_single_positive_phase_can_witness_every_deleted_bit() -> None:
    for chart in PHASE_CHARTS:
        aliases, survivors = find_bit_aliases(
            denominator=7,
            positive_phases=frozenset({1}),
            chart=chart,
        )
        assert len(aliases) == 3
        assert survivors == []
        assert {record["bit"] for record in aliases} == {0, 1, 2}


def test_factorization_and_proper_divisors() -> None:
    factors = _prime_power_factors(5_077_565)
    assert factors == (5, 71, 14_303)
    assert _proper_divisors_from_prime_powers(factors) == (5, 71, 355, 14_303, 71_515, 1_015_513)


def test_probe_streams_exact_synthetic_audit(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "fs1"
    output = io.StringIO()
    state = run_probe(
        input_path=input_path,
        expected_input_sha256=digest,
        expected_panel={(5, 3, 2): RowExpectation(7, 1, 1, 1)},
        positive_row=(5, 3, 2),
        expected_prime_power_factors=None,
        output_prefix=prefix,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-fs1",
        log_path=tmp_path / "fs1.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["chart_aliases"] == 9
    assert state["chart_survivors"] == 0
    assert state["disposition"] == "chart_deletion_minimal"
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "fs1"
    output_paths(prefix).aliases.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=digest,
            expected_panel={(5, 3, 2): RowExpectation(7, 1, 1, 1)},
            positive_row=(5, 3, 2),
            expected_prime_power_factors=None,
            output_prefix=prefix,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-fs1",
            log_path=tmp_path / "fs1.log",
            command="focused-test",
            out=io.StringIO(),
        )
