"""Focused tests for the exact OAC support-scale severity map."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from tools.probe_oac_bottom_descent import label_mass
from tools.probe_oac_severity_map import (
    analyze_row,
    bottom_spectrum,
    bottom_weight,
    closest_coprime_rows,
    largest_positive_u,
    output_paths,
    rho_mechanical,
    run_probe,
)
from tools.probe_ut_charged_bridge import rooted_numerator


def test_row_and_bottom_recurrences_match_independent_formulas() -> None:
    assert largest_positive_u(3) == 5
    row = closest_coprime_rows(3, 1)[0]
    assert (row.n, row.u, row.z, row.denominator) == (8, 5, 3, 13)
    spectrum = bottom_spectrum(u=row.u, z=row.z)
    assert spectrum == ((1, 9), (2, 8))
    assert all(weight == bottom_weight(label, u=row.u, z=row.z) for label, weight in spectrum)
    assert all(weight == label_mass(label, u=row.u, z=row.z) for label, weight in spectrum)
    assert rho_mechanical(u=row.u, z=row.z) == rooted_numerator((0,) * 6, u=row.u, z=row.z)


def test_exact_row_analysis_keeps_empty_window_distinct() -> None:
    row = closest_coprime_rows(3, 1)[0]
    record, certificate = analyze_row(row, support_count=2)
    assert record["mu_lower"] == 8
    assert record["mu_support"] == 17
    assert record["delta_er"] == -5
    assert record["disposition"] == "SM1-N"
    assert record["delta_gw"] is None
    assert certificate["lightest_labels"] == [2, 1]


def test_tiny_streaming_probe_and_overwrite_guard(tmp_path: Path) -> None:
    prefix = tmp_path / "sm1"
    state = run_probe(
        min_z=3,
        max_z=4,
        core_ranks=1,
        support_count=2,
        scout_max_z=5,
        scout_ranks=1,
        scout_ceiling=6,
        prime_target=1,
        wall_seconds=30,
        heartbeat_seconds=0.001,
        prefix=prefix,
        session_name="test-sm1",
        log_path=tmp_path / "sm1.log",
        command="focused-test",
        out=io.StringIO(),
    )
    assert state["status"] == "complete"
    assert state["rows_completed"] == state["panel_rows"]
    assert output_paths(prefix).manifest.exists()
    checkpoint = json.loads(output_paths(prefix).checkpoint.read_text(encoding="utf-8"))
    assert checkpoint["disposition"] == state["disposition"]
    with pytest.raises(FileExistsError):
        run_probe(
            min_z=3,
            max_z=4,
            core_ranks=1,
            support_count=2,
            scout_max_z=5,
            scout_ranks=1,
            scout_ceiling=6,
            prime_target=1,
            wall_seconds=30,
            heartbeat_seconds=1,
            prefix=prefix,
            session_name="test-sm1",
            log_path=tmp_path / "sm1.log",
            command="focused-test",
            out=io.StringIO(),
        )
