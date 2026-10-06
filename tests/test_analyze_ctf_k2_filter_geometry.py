import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.analyze_ctf_k2_filter_geometry import (
    PAIR_FIELDS,
    PANEL_FIELDS,
    PROFILE_FIELDS,
    analyze_pair,
    build_cell_poset,
    classify_profile_ladder,
    parse_profile,
    run_analyzer,
)

Q23_PARENT = (0, 0, 1, 2, 2, 3, 1, 0)
Q7_PARENT = (0, 0, 0, 0, 0, 1, 1, 1, 0)


def _increments(u: int, z: int) -> tuple[int, ...]:
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def _descent_rank(bridge: tuple[int, ...], u: int, z: int) -> int:
    increments = _increments(u, z)
    return sum(increments[phase] + bridge[phase] - bridge[phase + 1] > 0 for phase in range(u))


def _source_row(
    *,
    n: int,
    u: int,
    modulus: int,
    ordinal: int,
    bridge: tuple[int, ...],
    classification: str = "upper_filter_k2",
) -> dict[str, object]:
    return {
        "schema_version": "ctf-neutral-filter-hierarchy-v4",
        "source_label": "test",
        "scope": "proper_prime_power",
        "n": n,
        "u": u,
        "z": n - u,
        "denominator": (1 << n) - 3**u,
        "modulus": modulus,
        "input_ordinal": ordinal,
        "height": max(bridge),
        "ideal_area": sum(bridge[:-1]),
        "descent_rank": _descent_rank(bridge, u, n - u),
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "proper_cap_zero_depths": "[]",
        "classification": classification,
        "generator_minimum_status": "exact" if classification == "upper_filter_k2" else "none",
        "exact_minimum_generators": "2" if classification == "upper_filter_k2" else "",
        "witness_generator_count": "2" if classification == "upper_filter_k2" else "",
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


def _neutral_pairs(row: dict[str, object]):
    profile = parse_profile(_as_strings(row))
    poset = build_cell_poset(profile)
    pairs = []
    for left in range(len(poset.cells)):
        for right in range(left + 1, len(poset.cells)):
            if poset.upper_masks[left] & (1 << right) or poset.upper_masks[right] & (1 << left):
                continue
            pair = analyze_pair(profile, poset, left, right)
            if pair is not None:
                pairs.append((profile, poset, pair))
    return pairs


def test_q23_witness_is_single_join_and_q7_has_one_layer_disjoint_pair() -> None:
    q23 = _neutral_pairs(_source_row(n=12, u=7, modulus=23, ordinal=73, bridge=Q23_PARENT))
    assert len(q23) == 1
    profile, poset, pair = q23[0]
    assert pair.topology == "single_join"
    assert len(pair.intersection_generators) == 1
    assert pair.child_bridge == (0, 0, 1, 2, 0, 0, 1, 0)
    assert (
        poset.cone_residues[pair.x_index]
        + poset.cone_residues[pair.y_index]
        - sum(cell.charge for index, cell in enumerate(poset.cells) if pair.intersection_mask & (1 << index))
    ) % profile.modulus == 0

    q7 = _neutral_pairs(_source_row(n=13, u=8, modulus=7, ordinal=81, bridge=Q7_PARENT))
    assert q7
    assert any(pair.topology == "disjoint" and pair.one_layer for _, _, pair in q7)


def test_profile_ladder_priority_is_exact() -> None:
    assert classify_profile_ladder(one_layer_pairs=1, disjoint_pairs=4, single_join_pairs=2) == "one_layer_pair"
    assert classify_profile_ladder(one_layer_pairs=0, disjoint_pairs=1, single_join_pairs=3) == "disjoint_thick_pair"
    assert classify_profile_ladder(one_layer_pairs=0, disjoint_pairs=0, single_join_pairs=2) == "single_join_only"
    with pytest.raises(ArithmeticError, match="no neutral pair"):
        classify_profile_ladder(one_layer_pairs=0, disjoint_pairs=0, single_join_pairs=0)


def test_small_streaming_run_writes_all_pairs_profiles_panels_and_provenance(tmp_path: Path) -> None:
    rows = [
        _source_row(n=12, u=7, modulus=23, ordinal=73, bridge=Q23_PARENT),
        _source_row(n=13, u=8, modulus=7, ordinal=81, bridge=Q7_PARENT),
        _source_row(
            n=13,
            u=8,
            modulus=7,
            ordinal=78,
            bridge=(0, 0, 0, 0, 0, 1, 0, 0, 0),
            classification="atomic_no_strict_neutral_filter",
        ),
    ]
    input_path = tmp_path / "v4_records.csv"
    _write_rows(input_path, rows)
    prefix = tmp_path / "k2_geometry"
    metadata = run_analyzer(
        input_path=input_path,
        expected_sha256=_sha256(input_path),
        expected_records=3,
        expected_k2_profiles=2,
        output_prefix=prefix,
        checkpoint_every=1,
        candidate_batch=2,
        progress_seconds=1.0,
        session_name="test-k2-geometry",
        log_path=tmp_path / "k2.log",
        command="test k2 geometry",
    )

    assert metadata["status"] == "complete"
    assert metadata["input_rows_read"] == 3
    assert metadata["k2_profiles_completed"] == 2
    assert metadata["neutral_pairs_written"] >= 2
    assert metadata["single_join_only_profiles"] == 1
    assert metadata["one_layer_pair_profiles"] == 1
    assert metadata["analyzer_sha256"]
    pairs = _csv_rows(prefix.with_name(prefix.name + "_neutral_pairs.csv"))
    profiles = _csv_rows(prefix.with_name(prefix.name + "_profiles.csv"))
    panels = _csv_rows(prefix.with_name(prefix.name + "_panel_aggregates.csv"))
    assert pairs and tuple(pairs[0]) == PAIR_FIELDS
    assert len(profiles) == 2 and tuple(profiles[0]) == PROFILE_FIELDS
    assert len(panels) == 2 and tuple(panels[0]) == PANEL_FIELDS
    assert all(row["x_is_staircase_arc"] == row["y_is_staircase_arc"] == "1" for row in pairs)
    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert checkpoint["input_sha256"] == _sha256(input_path)
    summary = prefix.with_name(prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "proper-quotient" in summary
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_analyzer(
            input_path=input_path,
            expected_sha256=_sha256(input_path),
            expected_records=3,
            expected_k2_profiles=2,
            output_prefix=prefix,
            checkpoint_every=1,
            candidate_batch=2,
            progress_seconds=1.0,
            session_name="test-k2-geometry",
            log_path=tmp_path / "k2.log",
            command="test duplicate",
        )


def test_hash_and_semantic_failures_are_durable_at_the_correct_boundary(tmp_path: Path) -> None:
    row = _source_row(n=12, u=7, modulus=23, ordinal=73, bridge=Q23_PARENT)
    input_path = tmp_path / "v4_records.csv"
    _write_rows(input_path, [row])
    bad_hash_prefix = tmp_path / "bad_hash"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_analyzer(
            input_path=input_path,
            expected_sha256="0" * 64,
            expected_records=1,
            expected_k2_profiles=1,
            output_prefix=bad_hash_prefix,
            checkpoint_every=1,
            candidate_batch=2,
            progress_seconds=1.0,
            session_name="test-k2-geometry",
            log_path=tmp_path / "bad.log",
            command="test bad hash",
        )
    assert not bad_hash_prefix.with_name(bad_hash_prefix.name + "_metadata.json").exists()

    invalid = dict(row)
    invalid["descent_rank"] = int(invalid["descent_rank"]) + 1
    invalid_path = tmp_path / "invalid.csv"
    _write_rows(invalid_path, [invalid])
    failed_prefix = tmp_path / "failed"
    with pytest.raises(ArithmeticError, match="descent rank"):
        run_analyzer(
            input_path=invalid_path,
            expected_sha256=_sha256(invalid_path),
            expected_records=1,
            expected_k2_profiles=1,
            output_prefix=failed_prefix,
            checkpoint_every=1,
            candidate_batch=2,
            progress_seconds=1.0,
            session_name="test-k2-geometry",
            log_path=tmp_path / "failed.log",
            command="test semantic failure",
        )
    metadata = json.loads(failed_prefix.with_name(failed_prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "failed / partial"
    failures = [
        json.loads(line)
        for line in failed_prefix.with_name(failed_prefix.name + "_failures.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    assert failures[-1]["error_type"] == "ArithmeticError"
