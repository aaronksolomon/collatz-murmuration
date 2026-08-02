import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.analyze_ctf_full_neutral_filter_atoms import (
    AGGREGATE_FIELDS,
    PARENT_FIELDS,
    RECORD_FIELDS,
    SOURCE_SCHEMA_VERSION,
    analyze_filter,
    parse_comparable_pair,
    run_analyzer,
)
from tools.probe_constrained_rho_floor_loss import mechanical_weights

N = 27
U = 17
Z = 10
D = (1 << N) - 3**U
CHILD = (0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 1, 2, 3, 3, 3, 0, 1, 0)
PARENT = (0, 0, 1, 1, 2, 2, 3, 3, 2, 3, 3, 4, 5, 5, 6, 5, 2, 0)


def _fixed_residue(bridge: tuple[int, ...]) -> int:
    weights = mechanical_weights(U, Z)
    return sum((1 << (Z - level)) * weight for level, weight in zip(bridge[:-1], weights, strict=True)) % D


def _deletion_charge() -> int:
    weights = mechanical_weights(U, Z)
    return sum(
        (1 << (Z - height)) * weights[phase]
        for phase in range(1, U)
        for height in range(CHILD[phase] + 1, PARENT[phase] + 1)
    )


def _source_row() -> dict[str, object]:
    return {
        "schema_version": SOURCE_SCHEMA_VERSION,
        "pair_id": "CSA-000000007",
        "n": N,
        "u": U,
        "z": Z,
        "denominator": D,
        "fixed_residue": _fixed_residue(CHILD),
        "left_height": max(CHILD),
        "right_height": max(PARENT),
        "left_bridge": json.dumps(CHILD, separators=(",", ":")),
        "right_bridge": json.dumps(PARENT, separators=(",", ":")),
        "rank": sum(parent - child for child, parent in zip(CHILD, PARENT, strict=True)),
        "comparable": 1,
        "comparability_direction": "left_le_right",
        "fixed_height_interval_atom": 1,
        "response_character_quotient": -_deletion_charge() // D,
        "response_integral_valid": 1,
        "validation_ok": 1,
    }


def _as_strings(row: dict[str, object]) -> dict[str, str]:
    return {key: str(value) for key, value in row.items()}


def _write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_known_full_neutral_atom_has_six_generator_positive_path() -> None:
    pair = parse_comparable_pair(_as_strings(_source_row()))
    assert pair is not None
    record = analyze_filter(pair)

    assert record["filter_area"] == 27
    assert record["filter_generators"] == 6
    assert record["cone_blocks"] == 1
    assert record["path_terms"] == 11
    assert record["deletion_character_quotient"] == 28_672
    assert record["positive_weight_quotient"] == 168
    assert record["positive_winding"] == 56
    assert record["root_state_gap"] == 28
    assert record["minimum_forced_state_gap"] == 4
    assert record["dyadic_state_gap_quotient"] == 7
    assert record["common_height_character_identity"] == 1
    assert record["full_neutral_proper_subset_count"] == 0
    assert record["maximum_neutral_proper_divisor"] == 355
    assert record["minimum_unmatched_cofactor"] == 14_303
    assert json.loads(str(record["positive_prefix_residues"]))[-1] == 0
    assert all(json.loads(str(record["generator_cone_staircase_flags"])))
    assert int(record["positive_filter_weight"]) <= int(record["rectangle_domination_bound"])
    assert int(record["thin_corner_gap_slack"]) > 0
    assert int(record["thin_corner_gate_slack_integer"]) > 0
    assert int(record["reduced_positive_weight_quotient"]) > 0
    assert int(record["path_union_exposure_slack"]) >= 0
    assert record["ambient_no_wrap_certificate"] == 0


def test_small_run_streams_records_parent_minima_and_provenance(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    _write_rows(input_path, [_source_row()])
    prefix = tmp_path / "full_atoms"
    metadata = run_analyzer(
        input_path=input_path,
        expected_sha256=_sha256(input_path),
        expected_records=1,
        expected_comparable=1,
        expected_parents=1,
        output_prefix=prefix,
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name="test-full-atoms",
        log_path=tmp_path / "full_atoms.log",
        command="test full atoms",
    )

    assert metadata["status"] == "complete"
    assert metadata["comparable_pairs_completed"] == 1
    assert metadata["distinct_parents"] == 1
    assert metadata["filter_generator_distribution"] == {6: 1}
    assert metadata["parent_minimum_generator_distribution"] == {6: 1}
    records = _csv_rows(prefix.with_name(prefix.name + "_records.csv"))
    parents = _csv_rows(prefix.with_name(prefix.name + "_parents.csv"))
    aggregates = _csv_rows(prefix.with_name(prefix.name + "_aggregates.csv"))
    assert len(records) == len(parents) == len(aggregates) == 1
    assert tuple(records[0]) == RECORD_FIELDS
    assert tuple(parents[0]) == PARENT_FIELDS
    assert tuple(aggregates[0]) == AGGREGATE_FIELDS
    assert parents[0]["minimum_filter_generators"] == "6"
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""
    assert json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text()) == json.loads(
        prefix.with_name(prefix.name + "_checkpoint.json").read_text()
    )

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_analyzer(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            expected_records=1,
            expected_comparable=1,
            expected_parents=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-full-atoms",
            log_path=tmp_path / "full_atoms.log",
            command="test duplicate",
        )


def test_hash_mismatch_stops_before_outputs(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    _write_rows(input_path, [_source_row()])
    prefix = tmp_path / "bad_hash"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_analyzer(
            input_path=input_path,
            expected_sha256="0" * 64,
            expected_records=1,
            expected_comparable=1,
            expected_parents=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-full-atoms",
            log_path=tmp_path / "bad.log",
            command="test bad hash",
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()


def test_bad_response_quotient_leaves_a_durable_failure(tmp_path: Path) -> None:
    row = _source_row()
    row["response_character_quotient"] = int(row["response_character_quotient"]) + 1
    input_path = tmp_path / "bad_pair.csv"
    _write_rows(input_path, [row])
    prefix = tmp_path / "failed"
    with pytest.raises(ArithmeticError, match="response quotient"):
        run_analyzer(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            expected_records=1,
            expected_comparable=1,
            expected_parents=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-full-atoms",
            log_path=tmp_path / "failed.log",
            command="test bad response",
        )
    metadata = json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text())
    assert metadata["status"] == "failed / partial"
    failures = [json.loads(line) for line in prefix.with_name(prefix.name + "_failures.jsonl").read_text().splitlines()]
    assert failures[-1]["error_type"] == "ArithmeticError"
