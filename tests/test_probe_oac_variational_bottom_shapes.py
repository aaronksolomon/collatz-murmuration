"""Focused tests for the OAC variational bottom-shape probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_oac_variational_bottom_shapes import (
    bottom_phases,
    coprime_positive_rows,
    enumerate_legal_bridges,
    lower_mechanical_increments,
    positive_mass,
    run_probe,
    summarize_row,
)


def test_small_row_enumeration_and_bottom_phases_are_exact() -> None:
    bridges = enumerate_legal_bridges(3, 2)
    assert bridges == [
        (0, 0, 0, 0),
        (0, 0, 1, 0),
    ]
    increments = lower_mechanical_increments(3, 2)
    assert bottom_phases((0, 0, 1, 0), increments) == (2,)
    assert positive_mass((0, 0, 1, 0), u=3, z=2) == 24


def test_small_row_summary_matches_known_minima() -> None:
    summaries, profiles = summarize_row(3, 2)
    assert profiles == 1
    assert len(summaries) == 1
    only = summaries[0]
    assert only.bottom_count == 1
    assert only.minimum_mass == 24
    assert only.second_minimum_mass is None
    assert only.canonical_bridge == (0, 0, 1, 0)
    assert only.canonical_bottom_phases == (2,)


def test_probe_streams_csv_jsonl_and_markdown(tmp_path: Path) -> None:
    csv_path = tmp_path / "oac_variational.csv"
    jsonl_path = tmp_path / "oac_variational.jsonl"
    md_path = tmp_path / "oac_variational.md"
    args = Namespace(
        min_u=3,
        max_u=4,
        heartbeat_seconds=1000.0,
        output_csv=csv_path,
        output_jsonl=jsonl_path,
        output_md=md_path,
    )

    result = run_probe(args, out=None)

    assert result["rows_scanned"] == len(coprime_positive_rows(3, 4))
    with csv_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert set(rows[0]) == {
        "n",
        "u",
        "z",
        "denominator",
        "profiles_checked",
        "bottom_count",
        "minimum_raw_mass",
        "second_minimum_raw_mass",
        "minimum_raw_gap",
        "minimizer_count",
        "canonical_bridge",
        "canonical_bottom_phases",
        "canonical_first_phase",
        "canonical_terminal_distance",
        "canonical_area",
        "canonical_max_height",
    }
    assert any(row["u"] == "3" and row["z"] == "2" and row["minimum_raw_mass"] == "24" for row in rows)

    witness_rows = [json.loads(line) for line in jsonl_path.read_text(encoding="utf-8").splitlines()]
    assert witness_rows
    assert any(item["u"] == 3 and item["z"] == 2 and item["canonical_bridge"] == [0, 0, 1, 0] for item in witness_rows)

    md_text = md_path.read_text(encoding="utf-8")
    assert "OAC Variational Bottom-Shape Probe" in md_text
    assert "exact finite-domain census" in md_text
