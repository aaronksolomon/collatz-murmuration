from __future__ import annotations

import csv
import io
import json
from pathlib import Path

from tools.probe_ppa_atlas import (
    cyclic_spacings,
    inverse_boundary,
    profile_record,
    run_probe,
)


def test_manuscript_profile_boundary_orientation_and_spacings() -> None:
    record = profile_record(
        (0, 0, 1, 0, 1, 0),
        row_index=1,
        ordinal=1,
        u=5,
        z=3,
        denominator=(1 << 8) - 3**5,
    )
    assert json.loads(str(record["profile_coefficients"])) == [2, 1, 1, 2, 2]
    assert json.loads(str(record["boundary_coefficients"])) == [2, 0, 1, 0, -1]
    assert record["k_plateau"] == 3
    assert sum(json.loads(str(record["pulled_spacings"]))) == 5
    assert inverse_boundary((2, 0, 1, 0, -1)) == (2, 2, 1, 1, 2)


def test_cyclic_spacings_are_positive_and_sum_to_size() -> None:
    assert cyclic_spacings((1, 4, 6), 8) == (3, 2, 3)


def test_nonzero_profile_has_nested_exact_margins() -> None:
    record = profile_record(
        (0, 0, 1, 0, 1, 0),
        row_index=1,
        ordinal=1,
        u=5,
        z=3,
        denominator=(1 << 8) - 3**5,
    )
    assert record["mechanical"] == 0
    assert int(record["actual_margin"]) <= int(record["height_margin"]) <= int(record["k_margin"])
    assert int(record["boundary_l1"]) <= int(record["height_envelope"]) <= int(record["k_envelope"])


def test_mechanical_profile_has_no_theorem_eligible_bound_fields() -> None:
    record = profile_record(
        (0, 0, 0, 0),
        row_index=1,
        ordinal=1,
        u=3,
        z=2,
        denominator=(1 << 5) - 3**3,
    )
    assert record["mechanical"] == 1
    assert record["k_plateau"] == 1
    assert record["actual_margin"] == ""


def test_run_probe_streams_complete_small_exact_atlas(tmp_path: Path) -> None:
    prefix = tmp_path / "ppa"
    output = io.StringIO()
    metadata = run_probe(
        max_n=8,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_ppa",
        log_path=tmp_path / "ppa.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete_exact"
    assert metadata["completed_rows"] == 3
    assert metadata["profiles"] == 14
    for suffix in (
        "_profiles.csv",
        "_rows.csv",
        "_extrema.csv",
        "_events.jsonl",
        "_checkpoint.json",
        "_summary.md",
    ):
        assert prefix.with_name(prefix.name + suffix).exists()
    with prefix.with_name(prefix.name + "_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert sum(int(row["profiles"]) for row in rows) == 14
    assert all(int(row["profiles"]) == int(row["expected_profiles"]) for row in rows)
    assert "[complete]" in output.getvalue()
