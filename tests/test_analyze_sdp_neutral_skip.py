import csv
import hashlib
import json
from pathlib import Path

import pytest

from tools.analyze_sdp_neutral_skip import (
    RECORD_FIELDS,
    InputPin,
    analyze_source_row,
    run_replay,
)


def _known_row() -> dict[str, str]:
    return {
        "schema_version": "ctf-full-neutral-filter-atoms-v2",
        "pair_id": "CSA-000000007",
        "n": "27",
        "u": "17",
        "z": "10",
        "denominator": "5077565",
        "child_height": "3",
        "parent_height": "6",
        "child_area": "20",
        "parent_area": "47",
        "filter_area": "27",
        "child_bridge": "[0,0,0,0,1,1,1,1,1,2,1,2,3,3,3,0,1,0]",
        "parent_bridge": "[0,0,1,1,2,2,3,3,2,3,3,4,5,5,6,5,2,0]",
        "filter_generators": "6",
        "positive_filter_weight": "853030920",
        "positive_weight_quotient": "168",
        "positive_winding": "56",
        "root_state_gap": "28",
    }


def _write_source(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _pin(path: Path, records: int) -> InputPin:
    return InputPin(path, hashlib.sha256(path.read_bytes()).hexdigest(), records)


def test_known_interval_reconstructs_losses_and_exact_contacts() -> None:
    record = analyze_source_row(_known_row(), source_ordinal=1)

    assert record["d"] == 7
    assert record["first_contact_p"] == 2
    assert record["last_contact_q"] == 16
    assert record["first_contact_exponent_e_p"] == 2
    assert record["terminal_distance_Q"] == 1
    assert record["root_loss_difference"] == 142_171_820
    assert record["recomputed_positive_filter_weight"] == 853_030_920
    assert record["recomputed_positive_weight_quotient"] == 168 == 24 * 7
    assert record["recomputed_root_state_gap"] == 28 == 4 * 7
    assert record["odd_skip_inequality"] == 1
    assert record["scaled_skip_inequality"] == 1
    assert record["all_checks_hold"] == 1


def test_source_weight_mismatch_is_rejected() -> None:
    row = _known_row()
    row["positive_filter_weight"] = str(int(row["positive_filter_weight"]) + 1)
    with pytest.raises(ArithmeticError, match="positive weight"):
        analyze_source_row(row, source_ordinal=1)


def test_small_run_streams_outputs_and_refuses_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "source.csv"
    _write_source(input_path, [_known_row()])
    prefix = tmp_path / "replay"
    metadata = run_replay(
        input_pin=_pin(input_path, 1),
        output_prefix=prefix,
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name="test-neutral-skip",
        log_path=tmp_path / "replay.log",
        command="test neutral skip",
    )

    assert metadata["status"] == "complete"
    with prefix.with_name(prefix.name + "_records.csv").open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == 1
    assert tuple(records[0]) == RECORD_FIELDS
    assert records[0]["pair_id"] == "CSA-000000007"
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""
    checkpoint = json.loads(prefix.with_name(prefix.name + "_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert checkpoint["state"]["accepted"] == 1
    assert checkpoint["state"]["failed"] == 0
    summary = prefix.with_name(prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "all exact checks passed" in summary
    assert "no claim is made outside this finite catalog" in summary

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_replay(
            input_pin=_pin(input_path, 1),
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-neutral-skip",
            log_path=tmp_path / "replay.log",
            command="duplicate neutral skip",
        )


def test_hash_mismatch_stops_before_outputs(tmp_path: Path) -> None:
    input_path = tmp_path / "source.csv"
    _write_source(input_path, [_known_row()])
    prefix = tmp_path / "bad-pin"
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_replay(
            input_pin=InputPin(input_path, "0" * 64, 1),
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-neutral-skip",
            log_path=tmp_path / "bad-pin.log",
            command="bad pin",
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()
