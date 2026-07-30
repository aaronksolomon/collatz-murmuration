from __future__ import annotations

import csv
import hashlib
import json
import os
import signal
from pathlib import Path

import pytest

import tools.probe_ctf_closure_atoms as closure_atoms
from tools.probe_adversarial_admissibility_deficit import mechanical_increments
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues
from tools.probe_ctf_closure_atoms import (
    ATOM_FIELDS,
    MEMBER_FIELDS,
    PAIR_FIELDS,
    build_pair_catalog,
    character,
    load_members,
    lower_mechanical_word,
    reconstruct_member,
    run_probe,
    standard_tree_word,
    standard_word_tree,
)
from tools.probe_ctf_exchange_incidence import exchange_response

INPUT_SCHEMA = "ctf-closure-incidence-repeated-members-v1"
ROW = (27, 17)
BRIDGES = (
    (0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 3, 2, 2, 0),
    (0, 0, 1, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 1, 1, 0),
    (0, 0, 1, 1, 1, 1, 2, 3, 2, 2, 1, 2, 2, 2, 1, 1, 0, 0),
)
EXPECTED_COUNTS = {
    "expected_members": 3,
    "expected_fibers": 1,
    "expected_max_fiber_size": 3,
    "expected_pairs": 3,
    "expected_splitter_checks": 3,
}
M3_FIELDS = (
    "pair_id",
    "n",
    "u",
    "endpoint1_ordinal",
    "endpoint2_ordinal",
    "endpoint1_height",
    "endpoint2_height",
    "endpoint1_bridge",
    "endpoint2_bridge",
    "delta_v",
    "delta_y",
    "signed_digit_debt_history",
)


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"))


def _member_rows() -> list[dict[str, object]]:
    n, u = ROW
    z = n - u
    denominator = (1 << n) - 3**u
    weights = mechanical_weights(u, z)
    rows: list[dict[str, object]] = []
    fixed_residue: int | None = None
    for ordinal, bridge in enumerate(BRIDGES, start=1):
        height = max(bridge)
        native_source = tuple(1 << (height - value) for value in bridge[:-1])
        native_residue = character(native_source, weights) % denominator
        multiplier = 1 << (z - height)
        source = tuple(1 << (z - value) for value in bridge[:-1])
        direct = character(source, weights) % denominator
        fixed_residue = direct if fixed_residue is None else fixed_residue
        assert direct == fixed_residue
        caps = cap_residues(bridge, weights=weights, denominator=denominator)
        proper_zeros = tuple(index for index, residue in enumerate(caps[:-1]) if residue == 0)
        rows.append(
            {
                "schema_version": INPUT_SCHEMA,
                "n": n,
                "u": u,
                "z": z,
                "denominator": denominator,
                "fixed_residue": direct,
                "class_size": len(BRIDGES),
                "contains_zero_control": 0,
                "member_kind": "positive",
                "member_key": f"positive:{ordinal}",
                "input_ordinal": ordinal,
                "height": height,
                "bridge": _json(bridge),
                "native_source": _json(native_source),
                "native_residue": native_residue,
                "homogenization_multiplier": multiplier,
                "fixed_source": _json(source),
                "fixed_residue_scaled": multiplier * native_residue % denominator,
                "fixed_residue_direct": direct,
                "cap_residues": _json(caps),
                "proper_zero_depths": _json(proper_zeros),
                "cap_primitive": int(not proper_zeros),
                "full_zero": int(caps[-1] == 0),
            }
        )
    return rows


def _write_members(path: Path) -> str:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=MEMBER_FIELDS)
        writer.writeheader()
        writer.writerows(_member_rows())
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_m3(path: Path) -> str:
    n, u = ROW
    z = n - u
    denominator = (1 << n) - 3**u
    increments = mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    first = _member_rows()[0]
    third = _member_rows()[2]
    first_source = tuple(json.loads(str(first["native_source"])))
    third_source = tuple(json.loads(str(third["native_source"])))
    delta = tuple(right - left for left, right in zip(first_source, third_source, strict=True))
    response = exchange_response(
        increments=increments,
        source_difference=delta,
        weights=weights,
        denominator=denominator,
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=M3_FIELDS)
        writer.writeheader()
        writer.writerow(
            {
                "pair_id": 99,
                "n": n,
                "u": u,
                "endpoint1_ordinal": 1,
                "endpoint2_ordinal": 3,
                "endpoint1_height": 3,
                "endpoint2_height": 3,
                "endpoint1_bridge": first["bridge"],
                "endpoint2_bridge": third["bridge"],
                "delta_v": _json(delta),
                "delta_y": _json(response),
                "signed_digit_debt_history": _json(
                    {
                        "tail_shared_exactly": True,
                        "terminal_delta_debt": [0] * u,
                        "terminal_delta_response": [0] * u,
                        "common_tail_scale": 12,
                    }
                ),
            }
        )
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_empty_m3(path: Path) -> str:
    with path.open("w", newline="", encoding="utf-8") as handle:
        csv.DictWriter(handle, fieldnames=M3_FIELDS).writeheader()
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _zero_positive_member_row() -> dict[str, str]:
    n, u = ROW
    z = n - u
    denominator = (1 << n) - 3**u
    weights = mechanical_weights(u, z)
    bridge = (0,) * (u + 1)
    native_source = (1,) * u
    native_residue = character(native_source, weights) % denominator
    multiplier = 1 << z
    source = (multiplier,) * u
    fixed_residue = character(source, weights) % denominator
    caps = cap_residues(bridge, weights=weights, denominator=denominator)
    row = {
        "schema_version": INPUT_SCHEMA,
        "n": n,
        "u": u,
        "z": z,
        "denominator": denominator,
        "fixed_residue": fixed_residue,
        "class_size": 2,
        "contains_zero_control": 0,
        "member_kind": "positive",
        "member_key": "positive:1",
        "input_ordinal": 1,
        "height": 0,
        "bridge": _json(bridge),
        "native_source": _json(native_source),
        "native_residue": native_residue,
        "homogenization_multiplier": multiplier,
        "fixed_source": _json(source),
        "fixed_residue_scaled": multiplier * native_residue % denominator,
        "fixed_residue_direct": fixed_residue,
        "cap_residues": _json(caps),
        "proper_zero_depths": "[]",
        "cap_primitive": 1,
        "full_zero": int(caps[-1] == 0),
    }
    return {field: str(row[field]) for field in MEMBER_FIELDS}


def test_standard_farey_tree_reconstructs_phase_zero_word() -> None:
    tree = standard_word_tree(5, 3)
    assert standard_tree_word(tree) == lower_mechanical_word(5, 3)
    assert standard_tree_word(tree) == (0, 1, 0, 1, 1)
    assert tree.left is not None and (tree.left.u, tree.left.z) == (2, 1)
    assert tree.right is not None and (tree.right.u, tree.right.z) == (3, 2)


def test_catalog_uses_strictly_decreasing_canonical_splitter(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    _write_members(input_path)
    groups, schema = load_members(input_path)
    catalog, _ = build_pair_catalog(groups)
    assert schema == INPUT_SCHEMA
    assert len(catalog) == 3
    parent = next(node for node in catalog if node.rank == 19)
    assert parent.canonical_splitter is not None
    assert parent.canonical_splitter.input_ordinal == 3
    assert parent.canonical_child_ranks == (15, 16)
    assert parent.canonical_child_ids is not None
    assert all(node.rank < parent.rank for node in catalog if node.pair_id in parent.canonical_child_ids)
    assert sum(node.canonical_splitter is None for node in catalog) == 2
    assert parent.left.numeric_key == (3, BRIDGES[0], 1, 1)
    assert parent.right.numeric_key == (4, BRIDGES[1], 1, 2)


def test_probe_writes_complete_durable_outputs_and_m3_certificate(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    m3_path = tmp_path / "m3.csv"
    m3_hash = _write_m3(m3_path)
    output_prefix = tmp_path / "atoms"
    metadata = run_probe(
        input_path=input_path,
        expected_input_sha256=input_hash,
        **EXPECTED_COUNTS,
        m3_pair_path=m3_path,
        expected_m3_sha256=m3_hash,
        output_prefix=output_prefix,
        max_pairs=3,
        max_splitter_checks=3,
        checkpoint_every=1,
        progress_seconds=3,
        session_name="test_atoms",
        log_path=tmp_path / "atoms.log",
        command="test command",
    )
    assert metadata["status"] == "complete"
    assert metadata["pairs_processed"] == 3
    assert metadata["interval_atoms"] == 3
    assert metadata["strict_rank_atoms"] == 2
    assert metadata["atom_union_records"] == 3
    assert metadata["decomposable_pairs"] == 1
    assert metadata["m3_expected_matches"] == 1
    assert metadata["m3_matches"] == 1
    assert metadata["m3_certified_matches"] == 1
    assert metadata["m3_missing_expected_matches"] == 0
    assert metadata["validation_failures"] == 0
    with (tmp_path / "atoms_pairs.csv").open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == 3
    matched = next(record for record in records if record["m3_match"] == "1")
    assert matched["m3_expected_match"] == "1"
    assert matched["m3_same_height"] == "1"
    assert matched["m3_delta_v_scaled_valid"] == "1"
    assert matched["m3_delta_y_scaled_valid"] == "1"
    assert matched["m3_certificate_valid"] == "1"
    parent = next(record for record in records if record["rank"] == "19")
    assert parent["fixed_height_interval_atom"] == "1"
    assert parent["fixed_height_strict_rank_atom"] == "0"
    assert parent["canonical_left_rank"] == "15"
    assert parent["canonical_right_rank"] == "16"
    assert parent["valuation_source_identity"] == "1"
    assert parent["valuation_class_identity"] == "1"
    assert parent["response_integral_valid"] == "1"
    assert int(parent["response_support_size"]) == len(json.loads(parent["response_support"]))
    assert int(parent["response_l1"]) >= int(parent["response_linf"]) > 0
    assert parent["least_standard_node"]
    assert parent["least_standard_node_depth"]
    assert parent["standard_seam_splittable"] == "0"
    with (tmp_path / "atoms_atoms.csv").open(newline="", encoding="utf-8") as handle:
        atom_reader = csv.DictReader(handle)
        atoms = list(atom_reader)
    assert tuple(atom_reader.fieldnames or ()) == ATOM_FIELDS == PAIR_FIELDS
    assert len(atoms) == 3
    assert sum(atom["fixed_height_strict_rank_atom"] == "1" for atom in atoms) == 2
    atom_parent = next(record for record in atoms if record["pair_id"] == parent["pair_id"])
    assert atom_parent["response_numerators"] == parent["response_numerators"]
    assert atom_parent["meet_bridge"] == parent["meet_bridge"]
    assert atom_parent["m3_expected_match"] == parent["m3_expected_match"]
    catalog = [json.loads(line) for line in (tmp_path / "atoms_catalog.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(catalog) == 3
    assert all(record["record_type"] == "pair_catalog" for record in catalog)
    assert {record["pair_id"] for record in catalog} == {record["pair_id"] for record in records}
    decompositions = [
        json.loads(line) for line in (tmp_path / "atoms_decompositions.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    parent_decomposition = next(item for item in decompositions if item["pair_id"] == parent["pair_id"])
    assert parent_decomposition["leaf_atom_multiset"] == parent_decomposition["leaf_atom_pair_ids"]
    assert len(parent_decomposition["leaf_atom_multiset"]) == 2
    assert set(parent_decomposition["leaf_atom_multiset"]) == set(parent_decomposition["distinct_leaf_atom_pair_ids"])
    with (tmp_path / "atoms_fibers.csv").open(newline="", encoding="utf-8") as handle:
        fibers = list(csv.DictReader(handle))
    assert fibers == [
        {
            "n": "27",
            "u": "17",
            "z": "10",
            "denominator": str((1 << 27) - 3**17),
            "fixed_residue": str(_member_rows()[0]["fixed_residue"]),
            "members": "3",
            "pairs": "3",
            "interval_atoms": "3",
            "strict_rank_atoms": "2",
            "interval_only_atoms": "1",
            "atom_union_records": "3",
            "decomposable_pairs": "1",
            "geodesically_splittable_pairs": "0",
            "standard_seam_splittable_pairs": "0",
            "comparable_pairs": "0",
            "meet_in_fiber_pairs": "0",
            "join_in_fiber_pairs": "0",
            "m3_expected_matches": "1",
            "m3_matches": "1",
            "m3_certified_matches": "1",
            "m3_missing_expected_matches": "0",
            "validation_failures": "0",
            "maximum_rank": "19",
            "maximum_decomposition_depth": "1",
        }
    ]
    assert (tmp_path / "atoms_checkpoint.json").exists()
    assert (tmp_path / "atoms_status.txt").exists()
    assert (tmp_path / "atoms_events.jsonl").read_text(encoding="utf-8").count("\n") >= 2
    assert (tmp_path / "atoms_failures.jsonl").read_text(encoding="utf-8") == ""
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
            **EXPECTED_COUNTS,
            m3_pair_path=None,
            expected_m3_sha256=None,
            output_prefix=output_prefix,
            max_pairs=3,
            max_splitter_checks=3,
            checkpoint_every=1,
            progress_seconds=3,
            session_name="test_atoms",
            log_path=tmp_path / "atoms.log",
            command="test command",
        )


def test_pair_resource_gate_precedes_output_creation(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    output_prefix = tmp_path / "gated"
    with pytest.raises(ValueError, match="pair resource gate"):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
            **EXPECTED_COUNTS,
            m3_pair_path=None,
            expected_m3_sha256=None,
            output_prefix=output_prefix,
            max_pairs=2,
            max_splitter_checks=3,
            checkpoint_every=1,
            progress_seconds=3,
            session_name="test_atoms",
            log_path=tmp_path / "gated.log",
            command="test command",
        )
    assert not tuple(tmp_path.glob("gated_*"))


def test_exact_incidence_gate_rejects_an_undercount_before_output_creation(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    output_prefix = tmp_path / "undercounted"
    with pytest.raises(
        ValueError,
        match=r"exact incidence gate failed: actual=\(3, 1, 3, 3, 3\), expected=\(2, 1, 3, 3, 3\)",
    ):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
            expected_members=2,
            expected_fibers=1,
            expected_max_fiber_size=3,
            expected_pairs=3,
            expected_splitter_checks=3,
            m3_pair_path=None,
            expected_m3_sha256=None,
            output_prefix=output_prefix,
            max_pairs=3,
            max_splitter_checks=3,
            checkpoint_every=1,
            progress_seconds=3,
            session_name="test_atoms",
            log_path=tmp_path / "undercounted.log",
            command="test command",
        )
    assert not tuple(tmp_path.glob("undercounted_*"))


def test_positive_member_cannot_encode_the_zero_profile() -> None:
    with pytest.raises(ValueError, match="positive member is the zero ideal"):
        reconstruct_member(_zero_positive_member_row(), expected_schema=INPUT_SCHEMA)


def test_authoritative_m3_requires_every_positive_same_height_pair(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    m3_path = tmp_path / "empty_m3.csv"
    m3_hash = _write_empty_m3(m3_path)
    output_prefix = tmp_path / "missing_m3"
    with pytest.raises(ArithmeticError, match="recorded 1 validation failures"):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
            **EXPECTED_COUNTS,
            m3_pair_path=m3_path,
            expected_m3_sha256=m3_hash,
            output_prefix=output_prefix,
            max_pairs=3,
            max_splitter_checks=3,
            checkpoint_every=1,
            progress_seconds=3,
            session_name="test_atoms",
            log_path=tmp_path / "missing_m3.log",
            command="test command",
        )
    metadata = json.loads((tmp_path / "missing_m3_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "failed validation"
    assert metadata["m3_expected_matches"] == 1
    assert metadata["m3_missing_expected_matches"] == 1
    failures = [
        json.loads(line) for line in (tmp_path / "missing_m3_failures.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert failures == [
        {
            "schema_version": closure_atoms.SCHEMA_VERSION,
            "pair_id": failures[0]["pair_id"],
            "failures": ["m3_expected_same_height_match_missing"],
        }
    ]


def test_sigterm_is_deferred_until_a_catalog_record_is_durable(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    output_prefix = tmp_path / "interrupted"
    original_build_pair_catalog = closure_atoms.build_pair_catalog
    sent_signal = False

    def interrupting_build_pair_catalog(
        groups: dict[tuple[int, int, int], tuple[closure_atoms.Member, ...]],
        *,
        on_progress=None,
        on_pair=None,
    ):
        def interrupt_before_first_durable_record(node: closure_atoms.PairNode) -> None:
            nonlocal sent_signal
            if not sent_signal:
                sent_signal = True
                os.kill(os.getpid(), signal.SIGTERM)
            assert on_pair is not None
            on_pair(node)

        return original_build_pair_catalog(
            groups,
            on_progress=on_progress,
            on_pair=interrupt_before_first_durable_record,
        )

    monkeypatch.setattr(closure_atoms, "build_pair_catalog", interrupting_build_pair_catalog)
    with pytest.raises(closure_atoms._SignalStop, match="SIGTERM"):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
            **EXPECTED_COUNTS,
            m3_pair_path=None,
            expected_m3_sha256=None,
            output_prefix=output_prefix,
            max_pairs=3,
            max_splitter_checks=3,
            checkpoint_every=3,
            progress_seconds=3,
            session_name="test_atoms",
            log_path=tmp_path / "interrupted.log",
            command="test command",
        )
    assert sent_signal
    metadata = json.loads((tmp_path / "interrupted_metadata.json").read_text(encoding="utf-8"))
    checkpoint = json.loads((tmp_path / "interrupted_checkpoint.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "terminated / partial (SIGTERM)"
    assert checkpoint["status"] == metadata["status"]
    assert checkpoint["stage"] == "terminated"
    catalog_lines = (tmp_path / "interrupted_catalog.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(catalog_lines) == 1
    assert json.loads(catalog_lines[0])["pair_id"] == "CSA-000000001"
    event_lines = (tmp_path / "interrupted_events.jsonl").read_text(encoding="utf-8").splitlines()
    assert all(json.loads(line) for line in event_lines)
