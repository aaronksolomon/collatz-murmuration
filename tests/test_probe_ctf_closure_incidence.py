import csv
import hashlib
import json
import sqlite3
from pathlib import Path

import pytest

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues
from tools.probe_ctf_closure_incidence import (
    PROJECTED_CAP_FIELDS,
    RAW_COLLISION_FIELDS,
    _row_context,
    nonnegative_partition,
    prime_factorization,
    proper_prime_power_divisors,
    raw_collision_pairs,
    run_probe,
    validate_profile,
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


def test_exact_factorization_includes_every_proper_primary_power() -> None:
    assert prime_factorization(1909) == ((23, 1), (83, 1))
    assert proper_prime_power_divisors(1909) == ((23, 1, 23), (83, 1, 83))
    assert proper_prime_power_divisors(3**2 * 13) == (
        (3, 1, 3),
        (3, 2, 9),
        (13, 1, 13),
    )
    assert proper_prime_power_divisors(47) == ()


def test_raw_collision_pairs_are_unordered_and_modulus_specific() -> None:
    assert raw_collision_pairs((3, 8, 3), 5) == (
        (0, 1, 3),
        (0, 2, 3),
        (1, 2, 3),
    )
    assert raw_collision_pairs((3, 8, 3), 7) == ((0, 2, 3),)


def test_projected_counts_partition_into_full_lifts_and_quotient_only_failures() -> None:
    assert nonnegative_partition(17, 5, label="test") == (5, 12)
    with pytest.raises(ArithmeticError, match="partition is invalid"):
        nonnegative_partition(4, 5, label="test")


def test_validate_profile_checks_fixed_class_by_two_exact_routes() -> None:
    context = _row_context(5, 3)
    raw = {
        key: str(value)
        for key, value in _input_row(
            ordinal=1,
            n=5,
            u=3,
            bridge=(0, 0, 1, 0),
        ).items()
    }
    profile = validate_profile(raw, expected_ordinal=1, context=context)
    assert profile.fixed_residue == (profile.multiplier * profile.native_residue % context.denominator)
    assert profile.fixed_source == tuple(1 << (context.z - level) for level in profile.bridge[:-1])

    tampered = {**raw, "cap_primitive": "0"}
    with pytest.raises(ArithmeticError, match="status flag"):
        validate_profile(tampered, expected_ordinal=1, context=context)


def test_complete_small_row_run_is_durable_and_recovers_repeated_members(
    tmp_path: Path,
) -> None:
    input_path = tmp_path / "e1_row_12_7.csv"
    record_count = _write_complete_row(input_path, n=12, u=7)
    assert record_count == 65
    prefix = tmp_path / "closure"
    metadata = run_probe(
        input_path=input_path,
        expected_sha256=_sha256(input_path),
        output_prefix=prefix,
        checkpoint_every=7,
        progress_seconds=3.0,
        session_name="test_closure",
        log_path=tmp_path / "closure.log",
        command="test closure census",
        expected_rows=((12, 7),),
        expected_records=record_count,
    )

    assert metadata["status"] == "complete"
    assert metadata["input_records_validated"] == record_count
    assert metadata["second_pass_records_validated"] == record_count
    assert metadata["zero_controls_added"] == 1
    assert metadata["augmented_profiles"] == record_count + 1

    database_path = prefix.with_name(prefix.name + "_classes.sqlite")
    connection = sqlite3.connect(database_path)
    assert connection.execute("SELECT SUM(count) FROM fixed_classes").fetchone()[0] == record_count + 1
    connection.close()

    fiber_rows = _csv_rows(prefix.with_name(prefix.name + "_repeated_fibers.csv"))
    member_rows = _csv_rows(prefix.with_name(prefix.name + "_repeated_members.csv"))
    assert sum(int(row["class_size"]) for row in fiber_rows) == len(member_rows)
    assert len(member_rows) == metadata["repeated_members_recovered"]
    assert all(row["fixed_residue"] == row["fixed_residue_direct"] for row in member_rows)

    primary_rows = _csv_rows(prefix.with_name(prefix.name + "_primary_quotients.csv"))
    assert {int(row["modulus"]) for row in primary_rows} == {23, 83}
    assert all(row["scope"] == "quotient_only" for row in primary_rows)
    for row in primary_rows:
        assert int(row["projected_neutral_pairs"]) == (
            int(row["full_lift_pairs"]) + int(row["quotient_only_failure_pairs"])
        )
        assert int(row["full_lift_pairs"]) == metadata["fixed_neutral_pairs"]
        witnesses = json.loads(row["projected_zero_nonzero_full_class_witnesses"])
        assert len(witnesses) <= 2
        assert all(int(witness["full_residue"]) % int(row["modulus"]) == 0 for witness in witnesses)
        assert all(
            witness["kind_code"] in {0, 1}
            and witness["ordinal_sentinel"] == (-1 if witness["input_ordinal"] is None else witness["input_ordinal"])
            for witness in witnesses
        )

    projected_rows = _csv_rows(prefix.with_name(prefix.name + "_projected_cap.csv"))
    assert len(projected_rows) == 2
    assert tuple(projected_rows[0]) == PROJECTED_CAP_FIELDS
    for row in projected_rows:
        assert int(row["projected_collision_pairs"]) == (
            int(row["full_collision_pairs"]) + int(row["quotient_only_collision_pairs"])
        )
        assert int(row["full_collision_pairs"]) == metadata["full_raw_cap_collisions"]
    raw_rows = _csv_rows(prefix.with_name(prefix.name + "_raw_cap_collisions.csv"))
    assert not raw_rows or tuple(raw_rows[0]) == RAW_COLLISION_FIELDS
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""
    events = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_events.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert events[0]["event"] == "started"
    assert events[-1]["event"] == "complete"

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            output_prefix=prefix,
            checkpoint_every=7,
            progress_seconds=3.0,
            session_name="test_closure",
            log_path=tmp_path / "closure.log",
            command="test closure census",
            expected_rows=((12, 7),),
            expected_records=record_count,
        )


def test_hash_mismatch_stops_before_creating_outputs(tmp_path: Path) -> None:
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
            session_name="test_bad_hash",
            log_path=tmp_path / "bad.log",
            command="test bad hash",
            expected_rows=((5, 3),),
            expected_records=1,
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()


def test_progress_bound_and_stale_temporary_file_are_rejected(tmp_path: Path) -> None:
    input_path = tmp_path / "input.csv"
    record_count = _write_complete_row(input_path, n=5, u=3)
    digest = _sha256(input_path)
    with pytest.raises(ValueError, match="progress seconds"):
        run_probe(
            input_path=input_path,
            expected_sha256=digest,
            output_prefix=tmp_path / "slow",
            checkpoint_every=1,
            progress_seconds=3.1,
            session_name="test_slow",
            log_path=tmp_path / "slow.log",
            command="test slow",
            expected_rows=((5, 3),),
            expected_records=record_count,
        )

    prefix = tmp_path / "stale"
    stale = prefix.with_name(prefix.name + "_metadata.json.tmp")
    stale.touch()
    with pytest.raises(FileExistsError, match=r"\.tmp"):
        run_probe(
            input_path=input_path,
            expected_sha256=digest,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=3.0,
            session_name="test_stale",
            log_path=tmp_path / "stale.log",
            command="test stale",
            expected_rows=((5, 3),),
            expected_records=record_count,
        )
