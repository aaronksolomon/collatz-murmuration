from __future__ import annotations

import hashlib
import io
import json
from dataclasses import asdict
from pathlib import Path

from tools import probe_eis_witness_signatures as witness_signatures
from tools.probe_eis_hirow_closure import build_gap_poset, gap_values, local_context, parse_rows, sample_chain
from tools.probe_eis_witness_signatures import (
    SignatureRecord,
    _group_records,
    analyze_witness,
    frobenius_coordinate,
    output_paths,
    run_probe,
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _small_witness() -> tuple[dict[str, object], object, object]:
    spec = parse_rows("13:7:5")[0]
    context = local_context(spec)
    poset = build_gap_poset(context)
    _, witness = sample_chain(context, poset, seed=0)
    assert witness is not None
    record = {"kind": "chain_failure", **asdict(spec), **witness}
    return record, context, poset


def test_frobenius_coordinates_reconstruct_gap_triangle() -> None:
    for gap in gap_values(7, 6):
        p_value, q_value = frobenius_coordinate(gap, u=7, z=6)
        assert gap == 42 - 7 * p_value - 6 * q_value
        assert 1 <= p_value < 6
        assert 1 <= q_value < 7


def test_exact_replay_recovers_first_return_block() -> None:
    record, context, poset = _small_witness()
    block, cells, signature = analyze_witness(
        record,
        witness_id="tiny:1",
        context=context,
        poset=poset,
    )
    assert block["block_residue"] == 0
    assert block["proper_zero_prefixes"] == 0
    assert block["block_size"] == len(cells["ordered_cells"])
    assert cells["verified_endpoints"][0] == cells["verified_endpoints"][2] == 0
    assert cells["verified_endpoints"][1] != 0
    assert signature.residue[0] == 1


def test_group_records_keeps_only_recurrences_and_marks_exact_keys() -> None:
    common = dict(u=7, z=6, prime_power=5, block_size=2, shape=((0, 0), (1, 0)), residue=(1, 4))
    records = [
        SignatureRecord("a", 13, shape_digest="s", residue_digest="r", combined_digest="c", **common),
        SignatureRecord("b", 19, shape_digest="s", residue_digest="r", combined_digest="c", **common),
        SignatureRecord(
            "c",
            25,
            7,
            6,
            5,
            1,
            ((0, 0),),
            (1,),
            "s2",
            "r2",
            "c2",
        ),
    ]
    for kind in ("shape", "residue", "combined"):
        groups = _group_records(records, kind)
        assert len(groups) == 1
        assert [member.witness_id for member in groups[0][1]] == ["a", "b"]


def test_tiny_probe_streams_and_groups_a_replayed_witness(tmp_path: Path, monkeypatch) -> None:
    record, _, _ = _small_witness()
    witness_path = tmp_path / "tiny-witnesses.jsonl"
    witness_path.write_text(json.dumps(record) + "\n", encoding="utf-8")
    checkpoint_path = tmp_path / "tiny-checkpoint.json"
    checkpoint_path.write_text('{"status":"complete"}\n', encoding="utf-8")
    monkeypatch.setitem(witness_signatures.EXPECTED_HASHES, witness_path.name, _sha256(witness_path))
    monkeypatch.setitem(witness_signatures.EXPECTED_HASHES, checkpoint_path.name, _sha256(checkpoint_path))
    prefix = tmp_path / "witsig"
    output = io.StringIO()
    state = run_probe(
        witness_paths=(witness_path,),
        checkpoint_paths=(checkpoint_path,),
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        session_name="test-witsig",
        log_path=tmp_path / "witsig.log",
        command="test command",
        expected_witnesses=1,
        out=output,
    )
    assert state["status"] == "complete"
    assert state["blocks_verified"] == 1
    assert state["shape_groups"] == 0
    assert state["residue_groups"] == 0
    assert state["combined_groups"] == 0
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert "[complete]" in output.getvalue()
