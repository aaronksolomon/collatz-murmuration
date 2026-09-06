"""Focused tests for the TFT-ZS0 population and power preflight."""

from __future__ import annotations

import csv
import hashlib
import io
from pathlib import Path

import pytest

from tools.probe_tft_zs0 import confirmatory_rows_required, output_paths, run_probe


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def test_optimistic_hoeffding_floor_is_seventeen() -> None:
    assert confirmatory_rows_required(0.05, 1 / 3) == 17
    with pytest.raises(ValueError):
        confirmatory_rows_required(0.0, 1 / 3)


def test_preflight_fast_fails_on_primary_upper_bound(tmp_path: Path) -> None:
    atlas = tmp_path / "atlas.csv"
    endpoints = tmp_path / "endpoints.csv"
    roots = tmp_path / "roots.csv"
    _write_csv(
        atlas,
        ("n", "u", "z", "denominator", "profiles", "occupied_targets"),
        [
            {
                "n": 5,
                "u": 3,
                "z": 2,
                "denominator": 5,
                "profiles": 2,
                "occupied_targets": 2,
            }
        ],
    )
    _write_csv(
        endpoints,
        ("n", "u", "z", "denominator", "flat_endpoint"),
        [
            {"n": 5, "u": 3, "z": 2, "denominator": 5, "flat_endpoint": 1},
            {"n": 5, "u": 3, "z": 2, "denominator": 5, "flat_endpoint": 3},
        ],
    )
    _write_csv(
        roots,
        (
            "n",
            "u",
            "z",
            "denominator",
            "legal_ideals",
            "zero_root_reject",
            "prime_status",
        ),
        [
            {
                "n": 5,
                "u": 3,
                "z": 2,
                "denominator": 5,
                "legal_ideals": 2,
                "zero_root_reject": 0,
                "prime_status": "certified_prime",
            },
            {
                "n": 7,
                "u": 4,
                "z": 3,
                "denominator": 47,
                "legal_ideals": 5,
                "zero_root_reject": 0,
                "prime_status": "certified_prime",
            },
            {
                "n": 8,
                "u": 5,
                "z": 3,
                "denominator": 13,
                "legal_ideals": 7,
                "zero_root_reject": 1,
                "prime_status": "certified_prime",
            },
        ],
    )
    prefix = tmp_path / "zs0"
    output = io.StringIO()
    state = run_probe(
        atlas_rows_path=atlas,
        endpoints_path=endpoints,
        root_rows_path=roots,
        output_prefix=prefix,
        expected_atlas_hash=_sha256(atlas),
        expected_endpoint_hash=_sha256(endpoints),
        expected_root_hash=_sha256(roots),
        expected_atlas_rows=1,
        expected_endpoints=2,
        ideal_ceiling=10,
        alpha=0.05,
        equivalence_margin=0.9,
        discovery_rows=1,
        validation_rows=1,
        checkpoint_interval=1,
        heartbeat_seconds=0.01,
        wall_seconds=30,
        output_mib=1,
        session_name="test-zs0",
        log_path=tmp_path / "zs0.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["disposition"] == "TFT-ZS0U"
    assert state["exact_primary_rows"] == 1
    assert state["feasible_possible_primary_rows"] == 2
    assert state["required_primary_rows"] == 5
    assert output_paths(prefix).summary.exists()
    assert "[complete]" in output.getvalue()


def test_preflight_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "zs0"
    output_paths(prefix).power.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            atlas_rows_path=tmp_path / "unused-a.csv",
            endpoints_path=tmp_path / "unused-e.csv",
            root_rows_path=tmp_path / "unused-r.csv",
            output_prefix=prefix,
            expected_atlas_hash="x",
            expected_endpoint_hash="x",
            expected_root_hash="x",
            expected_atlas_rows=1,
            expected_endpoints=1,
            ideal_ceiling=1,
            alpha=0.05,
            equivalence_margin=1 / 3,
            discovery_rows=1,
            validation_rows=1,
            checkpoint_interval=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            output_mib=1,
            session_name="test-zs0",
            log_path=tmp_path / "unused.log",
            command="focused-test",
        )
