import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.analyze_ctf_projected_atom_rank import (
    AGGREGATE_FIELDS,
    ARC_FIELDS,
    RECORD_FIELDS,
    REQUIRED_INPUT_FIELDS,
    analyze_input_record,
    run_analyzer,
)


def _decisive_row() -> dict[str, str]:
    return {
        "schema_version": "ctf-conditioned-incidence-e1-v1",
        "scope": "proper_prime_power",
        "n": "12",
        "u": "7",
        "z": "5",
        "denominator": "1909",
        "denominator_factorization": "[[23,1],[83,1]]",
        "prime": "23",
        "exponent": "1",
        "modulus": "23",
        "complementary_modulus": "83",
        "input_ordinal": "50",
        "height": "2",
        "bridge": "[0,0,1,2,0,0,1,0]",
        "native_full_residue": "1081",
        "fixed_residue": "1012",
        "complementary_full_residue": "44",
        "proper_cap_count": "2",
        "proper_raw_cap_residues": "[13,22]",
        "proper_normalized_cap_residues": "[13,11]",
        "proper_raw_zero_depths": "[]",
        "projected_c1_holds": "0",
        "q_cap_primitive_counterexample": "1",
        "proper_raw_collision_pairs": "[]",
        "proper_normalized_collision_pairs": "[]",
        "raw_proper_path_injective": "1",
        "normalized_proper_path_injective": "1",
        "ideal_rank": "4",
        "legal_predecessor_count": "2",
        "minimal_qzero": "1",
    }


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_input(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=sorted(REQUIRED_INPUT_FIELDS))
        writer.writeheader()
        writer.writerows(rows)


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _run_one(input_path: Path, prefix: Path, *, expected_sha256: str) -> dict[str, object]:
    return run_analyzer(
        input_path=input_path,
        output_prefix=prefix,
        expected_sha256=expected_sha256,
        expected_records=1,
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name="test_projected_atom",
        log_path=prefix.with_suffix(".log"),
        command="test projected atom",
    )


def test_decisive_row_12_7_q23_has_rank_three_and_exact_shortest_pins() -> None:
    analysis = analyze_input_record(_decisive_row())

    assert analysis.increments == (0, 1, 1, 0, 1, 1, 1)
    assert analysis.gaps == (0, 0, 0, 2, 1, 0, 2)
    assert analysis.descent_rank == 3
    assert tuple(arc.root_phase for arc in analysis.arcs) == (3, 4, 6)
    assert tuple((arc.h, arc.d, arc.source) for arc in analysis.arcs) == (
        (2, 1, 3),
        (1, 2, 3),
        (2, 4, 81),
    )
    assert tuple(audit.arc.root_phase for audit in analysis.shortest_audits) == (3, 4)
    assert tuple(
        (audit.complement.A, audit.complement.B, audit.complement.source) for audit in analysis.shortest_audits
    ) == (
        (512, 729, 891),
        (512, 243, 435),
    )
    assert 512 * 8 - 729 * 3 == 1909
    assert 512 * 8 - 243 * 9 == 1909
    assert all(audit.predicted_residue == audit.actual_residue == 3 for audit in analysis.shortest_audits)
    assert all(audit.source_positive_below_modulus for audit in analysis.shortest_audits)
    assert all(audit.exact_least_residue for audit in analysis.shortest_audits)
    assert not analysis.full_modulus_zero
    assert analysis.full_cap_primitive


def test_small_run_streams_records_arcs_aggregates_and_scoped_witness(tmp_path: Path) -> None:
    input_path = tmp_path / "minimal_qzero.csv"
    _write_input(input_path, [_decisive_row()])
    prefix = tmp_path / "projected_atom"
    metadata = _run_one(input_path, prefix, expected_sha256=_sha256(input_path))

    assert metadata["status"] == "complete"
    assert metadata["records_validated"] == 1
    assert metadata["rank_gt_two_records"] == 1
    assert metadata["shortest_arcs_written"] == 2
    assert metadata["shortest_exact_least_residues"] == 2
    assert metadata["full_modulus_zero_records"] == 0

    records = _csv_rows(prefix.with_name(prefix.name + "_records.csv"))
    arcs = _csv_rows(prefix.with_name(prefix.name + "_shortest_arcs.csv"))
    aggregates = _csv_rows(prefix.with_name(prefix.name + "_panel_rank_aggregates.csv"))
    assert len(records) == 1 and tuple(records[0]) == RECORD_FIELDS
    assert records[0]["descent_rank"] == "3"
    assert json.loads(records[0]["gap_word"]) == [0, 0, 0, 2, 1, 0, 2]
    assert len(arcs) == 2 and tuple(arcs[0]) == ARC_FIELDS
    assert {row["root_phase"] for row in arcs} == {"3", "4"}
    assert all(row["exact_least_residue"] == "1" for row in arcs)
    assert len(aggregates) == 1 and tuple(aggregates[0]) == AGGREGATE_FIELDS
    assert aggregates[0]["descent_rank"] == "3"
    assert aggregates[0]["shortest_exact_least_residues"] == "2"

    witnesses = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_witnesses.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert len(witnesses) == 1
    assert witnesses[0]["witness_type"] == "proper_quotient_minimal_cap_primitive_rank_gt_two"
    assert witnesses[0]["scope_boundary"] == "proper quotient only; not a full CTF-C2 counterexample"
    summary = prefix.with_name(prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "proper-quotient falsification control" in summary
    assert "do **not** test or" in summary
    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert checkpoint["by_panel_rank"]["12,7,23,3"]["profiles"] == 1
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        _run_one(input_path, prefix, expected_sha256=_sha256(input_path))


def test_integrity_failures_stop_on_hash_or_leave_durable_semantic_failure(tmp_path: Path) -> None:
    input_path = tmp_path / "minimal_qzero.csv"
    _write_input(input_path, [_decisive_row()])
    hash_prefix = tmp_path / "bad_hash"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        _run_one(input_path, hash_prefix, expected_sha256="0" * 64)
    assert not hash_prefix.with_name(hash_prefix.name + "_metadata.json").exists()

    invalid = _decisive_row()
    invalid["minimal_qzero"] = "0"
    invalid_path = tmp_path / "invalid.csv"
    _write_input(invalid_path, [invalid])
    semantic_prefix = tmp_path / "bad_semantics"
    with pytest.raises(ArithmeticError, match="inclusion-minimal projected-zero flag"):
        _run_one(invalid_path, semantic_prefix, expected_sha256=_sha256(invalid_path))

    metadata = json.loads(
        semantic_prefix.with_name(semantic_prefix.name + "_metadata.json").read_text(encoding="utf-8")
    )
    assert metadata["status"] == "failed / partial"
    assert metadata["records_validated"] == 0
    failures = [
        json.loads(line)
        for line in semantic_prefix.with_name(semantic_prefix.name + "_failures.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    assert failures[-1]["error_type"] == "ArithmeticError"
