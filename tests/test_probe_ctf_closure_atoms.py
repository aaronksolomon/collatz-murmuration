from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.probe_adversarial_admissibility_deficit import mechanical_increments
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues
from tools.probe_ctf_closure_atoms import (
    MEMBER_FIELDS,
    build_pair_catalog,
    character,
    load_members,
    lower_mechanical_word,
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
    fields = (
        "pair_id",
        "n",
        "u",
        "endpoint1_ordinal",
        "endpoint2_ordinal",
        "endpoint1_height",
        "endpoint2_height",
        "delta_v",
        "delta_y",
        "signed_digit_debt_history",
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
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


def test_probe_writes_complete_durable_outputs_and_m3_certificate(tmp_path: Path) -> None:
    input_path = tmp_path / "members.csv"
    input_hash = _write_members(input_path)
    m3_path = tmp_path / "m3.csv"
    m3_hash = _write_m3(m3_path)
    output_prefix = tmp_path / "atoms"
    metadata = run_probe(
        input_path=input_path,
        expected_input_sha256=input_hash,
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
    assert metadata["atoms"] == 2
    assert metadata["decomposable_pairs"] == 1
    assert metadata["m3_matches"] == 1
    assert metadata["m3_certified_matches"] == 1
    assert metadata["validation_failures"] == 0
    with (tmp_path / "atoms_pairs.csv").open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == 3
    matched = next(record for record in records if record["m3_match"] == "1")
    assert matched["m3_same_height"] == "1"
    assert matched["m3_delta_v_scaled_valid"] == "1"
    assert matched["m3_delta_y_scaled_valid"] == "1"
    assert matched["m3_certificate_valid"] == "1"
    parent = next(record for record in records if record["rank"] == "19")
    assert parent["atom"] == "0"
    assert parent["canonical_left_rank"] == "15"
    assert parent["canonical_right_rank"] == "16"
    assert parent["valuation_source_identity"] == "1"
    assert parent["valuation_class_identity"] == "1"
    assert parent["response_integral_valid"] == "1"
    assert (tmp_path / "atoms_checkpoint.json").exists()
    assert (tmp_path / "atoms_events.jsonl").read_text(encoding="utf-8").count("\n") >= 2
    assert (tmp_path / "atoms_failures.jsonl").read_text(encoding="utf-8") == ""
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=input_hash,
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
