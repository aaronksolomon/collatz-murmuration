"""Toy physical orbits only: never run the sixteen registered research trajectories."""

from __future__ import annotations

import csv
import json
import threading
from pathlib import Path

import pytest

from tools import probe_mcc_pinned as probe


def records(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_physical_parity_and_invalid_state() -> None:
    assert probe.physical_step(3) == (1, 5)
    assert probe.physical_step(8) == (0, 4)
    with pytest.raises(ValueError):
        probe.physical_step(0)


def test_first_density_witness_and_exact_durable_records(tmp_path: Path) -> None:
    result = probe.run_probe(tmp_path, test_roots=(3, 5))
    assert result["status"] == "complete" and result["transitions"] == 6
    first, second = result["root_summaries"]
    assert (first["N"], first["A"], first["state"], first["density"], first["prefix"]) == (4, 2, 2, -34, "1100")
    assert (second["N"], second["A"], second["state"]) == (2, 1, 4)
    rows = records(tmp_path / "transitions.jsonl")
    assert [row["density"] for row in rows[:4]] == [24, 48, 7, -34]
    with (tmp_path / "transitions.csv").open() as handle:
        csv_rows = [{key: int(value) for key, value in row.items()} for row in csv.DictReader(handle)]
    assert csv_rows == rows
    assert json.loads((tmp_path / "checkpoint.json").read_text()) == json.loads((tmp_path / "summary.json").read_text())
    assert result["unstarted_root_indices"] == result["unresolved_root_indices"] == []


def test_state_one_is_recorded_separately(tmp_path: Path) -> None:
    result = probe.run_probe(tmp_path, test_roots=(1, 2))
    one, two = result["root_summaries"]
    assert one["N"] == 0 and one["reason"] == "state_one" and not one["density_witness"]
    assert two["N"] == 1 and two["state_one_witness"] and two["density_witness"]
    # Only a bookkeeping fixture on the known 1,2 cycle, not a new cycle search.
    assert probe.terminal_reason(dict(state=2, density=1), {2: 0}) == "repeated_nontrivial_cycle"


def test_local_limits_continue_and_global_limit_preserves_unstarted(tmp_path: Path) -> None:
    local = probe.run_probe(tmp_path / "local", probe.Config(max_per_root=1), test_roots=(3, 2))
    assert local["status"] == "partial" and local["transitions"] == 2
    assert local["root_summaries"][0]["reason"] == "root_transition_limit"
    assert local["certified_root_indices"] == [1] and local["unresolved_root_indices"] == [0]
    total = probe.run_probe(tmp_path / "total", probe.Config(max_total=1), test_roots=(3, 2))
    assert total["transitions"] == 1 and total["unstarted_root_indices"] == [1]
    assert total["root_summaries"][0]["reason"] == "total_transition_limit"
    size = probe.run_probe(tmp_path / "size", probe.Config(max_bits=2), test_roots=(3, 2))
    assert size["transitions"] == 1 and size["root_summaries"][0]["N"] == 0
    assert size["root_summaries"][0]["unaccepted_next_state_bits"] == 3


def test_cancellation_after_commit_preserves_prefix_and_checkpoint(tmp_path: Path) -> None:
    cancel = threading.Event()

    def cancel_after_commit(row: dict[str, int]) -> None:
        assert records(tmp_path / "transitions.jsonl")[-1] == row
        checkpoint = json.loads((tmp_path / "checkpoint.json").read_text())
        assert checkpoint["transitions"] == row["N"] == 1
        cancel.set()

    result = probe.run_probe(tmp_path, test_roots=(3, 5), cancel=cancel, callback=cancel_after_commit)
    assert result["status"] == "partial" and result["reason"] == "interrupted"
    assert result["transitions"] == 1 and result["unstarted_root_indices"] == [1]
    assert result["root_summaries"][0]["prefix"] == "1"
    assert result["root_summaries"][0]["state"] == 5


def test_overwrite_resource_expansion_and_corrupt_step_are_rejected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    orphan = tmp_path / "orphan"
    orphan.mkdir()
    (orphan / "transitions.jsonl").write_text("preserve")
    with pytest.raises(FileExistsError):
        probe.run_probe(orphan, test_roots=(3,))
    assert (orphan / "transitions.jsonl").read_text() == "preserve"
    for config in (probe.Config(max_per_root=4097), probe.Config(max_total=True), probe.Config(seconds=float("nan"))):
        with pytest.raises(ValueError):
            config.validate()
    monkeypatch.setattr(probe, "physical_step", lambda value: (value % 2, value))
    result = probe.run_probe(tmp_path / "corrupt", test_roots=(3,))
    assert result["status"] == "model_audit" and result["transitions"] == 0
    assert "recurrence disagreement" in records(tmp_path / "corrupt/errors.jsonl")[0]["error"]


def test_registered_domain_metadata_and_mutual_exclusion(tmp_path: Path) -> None:
    sources = ("tools/probe_mcc_pinned.py", "tests/test_probe_mcc_pinned.py")
    result = probe.run_probe(
        tmp_path / "registered",
        registered_roots=(3,),
        domain="registered fixture",
        sources=sources,
    )
    assert result["domain"] == "registered fixture"
    assert set(result["source_hashes"]) == set(sources)
    with pytest.raises(ValueError, match="mutually exclusive"):
        probe.run_probe(tmp_path / "invalid", test_roots=(3,), registered_roots=(5,))
