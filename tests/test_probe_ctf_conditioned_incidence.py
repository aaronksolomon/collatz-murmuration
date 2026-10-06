import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues
from tools.probe_ctf_conditioned_incidence import (
    AGGREGATE_FIELDS,
    LARGE_COLLISION_FIELDS,
    MINIMAL_FIELDS,
    PROFILE_FIELDS,
    complementary_collision_residual,
    normalized_cap_values,
    path_diagnostics,
    run_probe,
)
from tools.probe_rt_reduced_code_fibers import legal_bridges

INPUT_FIELDS = (
    "ordinal",
    "n",
    "u",
    "height",
    "bridge",
    "cap_residues",
    "proper_zero_depths",
    "cap_primitive",
    "full_zero",
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _input_row(
    *,
    ordinal: int,
    n: int,
    u: int,
    bridge: tuple[int, ...],
) -> dict[str, object]:
    denominator = 2**n - 3**u
    residues = cap_residues(
        bridge,
        weights=mechanical_weights(u, n - u),
        denominator=denominator,
    )
    proper_zeros = tuple(depth for depth, residue in enumerate(residues[:-1]) if residue == 0)
    return {
        "ordinal": ordinal,
        "n": n,
        "u": u,
        "height": max(bridge),
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "cap_residues": json.dumps(residues, separators=(",", ":")),
        "proper_zero_depths": json.dumps(proper_zeros, separators=(",", ":")),
        "cap_primitive": int(not proper_zeros),
        "full_zero": int(residues[-1] == 0),
    }


def _write_complete_row(path: Path, *, n: int, u: int) -> int:
    records = [bridge for bridge in legal_bridges(n, u, height=n - u) if max(bridge) > 0]
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=INPUT_FIELDS)
        writer.writeheader()
        for ordinal, bridge in enumerate(records, start=1):
            writer.writerow(_input_row(ordinal=ordinal, n=n, u=u, bridge=bridge))
    return len(records)


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_normalized_proper_path_and_projected_c1_predicate_are_exact() -> None:
    values = (3, 8, 12)
    assert normalized_cap_values(values, 5) == (3, 4, 3)
    diagnostics = path_diagnostics(values, 5)
    assert diagnostics.raw_values == (3, 3, 2)
    assert diagnostics.normalized_values == (3, 4, 3)
    assert diagnostics.raw_zero_depths == ()
    assert not diagnostics.projected_c1_holds
    assert diagnostics.raw_collisions == ((0, 1, 3),)
    assert diagnostics.normalized_collisions == ((0, 2, 3),)

    zero_diagnostics = path_diagnostics((3, 10, 12), 5)
    assert zero_diagnostics.raw_zero_depths == (1,)
    assert zero_diagnostics.projected_c1_holds


def test_complementary_collision_residual_preserves_sign_and_detects_full_lift() -> None:
    assert complementary_collision_residual(3, 38, modulus=5, denominator=355) == (7, 7)
    assert complementary_collision_residual(38, 3, modulus=5, denominator=355) == (-7, 64)
    assert complementary_collision_residual(3, 358, modulus=5, denominator=355) == (71, 0)
    with pytest.raises(ValueError, match="do not collide"):
        complementary_collision_residual(3, 39, modulus=5, denominator=355)


def test_complete_small_row_streams_conditioned_records_and_exact_aggregates(
    tmp_path: Path,
) -> None:
    input_path = tmp_path / "e1_row_12_7.csv"
    record_count = _write_complete_row(input_path, n=12, u=7)
    assert record_count == 65
    prefix = tmp_path / "conditioned"
    metadata = run_probe(
        input_path=input_path,
        expected_sha256=_sha256(input_path),
        output_prefix=prefix,
        checkpoint_every=7,
        progress_seconds=3.0,
        session_name="test_conditioned",
        log_path=tmp_path / "conditioned.log",
        command="test conditioned incidence",
        expected_rows=((12, 7),),
        expected_records=record_count,
        expected_projected_zero_records=2,
        expected_large_factor_zero_records=0,
        expected_large_factor_collision_records=2,
        expected_ladder_zero_counts={},
    )

    assert metadata["status"] == "complete"
    assert metadata["input_records_validated"] == record_count
    assert metadata["projected_zero_records_written"] == 2
    assert metadata["large_factor_zero_records_written"] == 0
    assert metadata["large_factor_collision_records_written"] == 2

    projected = _csv_rows(prefix.with_name(prefix.name + "_projected_zero_profiles.csv"))
    assert len(projected) == 2
    assert tuple(projected[0]) == PROFILE_FIELDS
    assert {int(row["modulus"]) for row in projected} == {23}
    for row in projected:
        assert int(row["fixed_residue"]) % int(row["modulus"]) == 0
        proper = json.loads(row["proper_raw_cap_residues"])
        zero_depths = [depth for depth, value in enumerate(proper) if value == 0]
        assert json.loads(row["proper_raw_zero_depths"]) == zero_depths
        assert int(row["projected_c1_holds"]) == int(bool(zero_depths))
        assert int(row["q_cap_primitive_counterexample"]) == int(not zero_depths)

    aggregates = _csv_rows(prefix.with_name(prefix.name + "_divisor_aggregates.csv"))
    assert len(aggregates) == 2
    assert tuple(aggregates[0]) == AGGREGATE_FIELDS
    by_modulus = {int(row["modulus"]): row for row in aggregates}
    assert set(by_modulus) == {23, 83}
    assert int(by_modulus[23]["projected_zero_profiles"]) == 2
    assert int(by_modulus[83]["projected_zero_profiles"]) == 0
    assert int(by_modulus[83]["all_profile_raw_collision_pairs"]) == 2

    collisions = _csv_rows(prefix.with_name(prefix.name + "_large_factor_raw_cap_collisions.csv"))
    assert len(collisions) == 2
    assert tuple(collisions[0]) == LARGE_COLLISION_FIELDS
    assert all(int(row["modulus"]) == 83 for row in collisions)
    assert all(int(row["complementary_residue"]) != 0 for row in collisions)
    assert all(int(row["full_raw_collision"]) == 0 for row in collisions)

    assert _csv_rows(prefix.with_name(prefix.name + "_large_factor_zero_profiles.csv")) == []
    assert _csv_rows(prefix.with_name(prefix.name + "_row_27_ladder_profiles.csv")) == []
    assert _csv_rows(prefix.with_name(prefix.name + "_row_27_ladder_aggregates.csv")) == []
    minimal = _csv_rows(prefix.with_name(prefix.name + "_minimal_qzero_profiles.csv"))
    assert minimal
    assert tuple(minimal[0]) == MINIMAL_FIELDS
    projected_bridges = [(int(row["modulus"]), tuple(json.loads(row["bridge"]))) for row in projected]
    for row in minimal:
        modulus = int(row["modulus"])
        bridge = tuple(json.loads(row["bridge"]))
        assert not any(
            other_modulus == modulus
            and other_bridge != bridge
            and all(other <= current for other, current in zip(other_bridge, bridge, strict=True))
            for other_modulus, other_bridge in projected_bridges
        )
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""
    events = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_events.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert events[0]["event"] == "started"
    assert events[-1]["event"] == "complete"

    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert checkpoint["by_panel"]["12,7,23"]["projected_zero_profiles"] == 2

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            output_prefix=prefix,
            checkpoint_every=7,
            progress_seconds=3.0,
            session_name="test_conditioned",
            log_path=tmp_path / "conditioned.log",
            command="test duplicate",
            expected_rows=((12, 7),),
            expected_records=record_count,
            expected_projected_zero_records=2,
            expected_large_factor_zero_records=0,
            expected_large_factor_collision_records=2,
            expected_ladder_zero_counts={},
        )


def test_invalid_partial_input_leaves_durable_failure_and_checkpoint(tmp_path: Path) -> None:
    input_path = tmp_path / "partial.csv"
    _write_complete_row(input_path, n=5, u=3)
    rows = _csv_rows(input_path)
    rows[0]["cap_primitive"] = "0"
    with input_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=INPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    prefix = tmp_path / "partial_output"
    with pytest.raises(ArithmeticError, match="status flag"):
        run_probe(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test_partial",
            log_path=tmp_path / "partial.log",
            command="test partial failure",
            expected_rows=((5, 3),),
            expected_records=len(rows),
            expected_projected_zero_records=0,
            expected_large_factor_zero_records=0,
            expected_large_factor_collision_records=0,
            expected_ladder_zero_counts={},
        )

    metadata = json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "failed / partial"
    assert metadata["input_records_validated"] == 0
    failures = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert failures[-1]["error_type"] == "ArithmeticError"
    events = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_events.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert events[-1]["event"] == "failed"


def test_hash_mismatch_stops_before_output_creation(tmp_path: Path) -> None:
    input_path = tmp_path / "input.csv"
    _write_complete_row(input_path, n=5, u=3)
    prefix = tmp_path / "bad_hash"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_probe(
            input_path=input_path,
            expected_sha256="0" * 64,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test_hash",
            log_path=tmp_path / "hash.log",
            command="test bad hash",
            expected_rows=((5, 3),),
            expected_records=1,
            expected_projected_zero_records=0,
            expected_large_factor_zero_records=0,
            expected_large_factor_collision_records=0,
            expected_ladder_zero_counts={},
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()
