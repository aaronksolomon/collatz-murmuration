from __future__ import annotations

import csv
import json

import pytest

from tools.probe_ctf_projected_single_cell import (
    RowSpec,
    analyze_one_cell,
    parse_rows,
    run_probe,
    validate_row,
)


def test_parse_rows_and_reject_nondivisor() -> None:
    assert parse_rows("197:123:5,323:201:47") == (
        RowSpec(197, 123, 5),
        RowSpec(323, 201, 47),
    )
    with pytest.raises(ValueError, match="proper nontrivial divisor"):
        validate_row(RowSpec(197, 123, 7))


def test_area_one_projected_atom_has_rank_seventy_three() -> None:
    record = analyze_one_cell(RowSpec(197, 123, 5), 4)

    assert record["generator_rank"] == 73
    assert record["ideal_area"] == 1
    assert record["zero_residue"] == 3
    assert record["cap_residue"] == 1
    assert record["full_residue"] == 0
    assert record["projected_zero"] == 1
    assert record["q_cap_primitive"] == 1
    assert record["inclusion_minimal_qzero"] == 1
    assert record["shortest_budget"] == 2
    assert record["shortest_arc_count"] == record["shortest_exact_least_count"]

    gaps = json.loads(str(record["gaps"]))
    assert sum(gaps) == 74
    assert gaps[3:5] == [0, 2]


def test_probe_streams_exact_high_rank_controls(tmp_path) -> None:
    prefix = tmp_path / "one_cell"
    metadata = run_probe(
        rows=(RowSpec(197, 123, 5),),
        output_prefix=prefix,
        checkpoint_every=7,
        progress_seconds=3.0,
        session_name="test-one-cell",
        log_path=tmp_path / "one_cell.log",
        command="test command",
    )

    assert metadata["status"] == "complete"
    assert metadata["profiles_scanned"] == 73
    assert metadata["minimal_projected_hits"] == 18
    assert metadata["rank_at_least_41_hits"] == 18
    assert metadata["maximum_hit_rank"] == 74
    assert metadata["shortest_arcs_checked"] == metadata["shortest_exact_least"]

    with prefix.with_name(prefix.name + "_hits.csv").open(newline="", encoding="utf-8") as handle:
        hits = list(csv.DictReader(handle))
    assert len(hits) == 18
    assert {int(row["generator_rank"]) for row in hits} == {73, 74}

    stored = json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert stored["status"] == "complete"
    assert stored["profiles_scanned"] == 73
    summary = prefix.with_name(prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "proper quotient" in summary
    assert "do not test or falsify" in summary
