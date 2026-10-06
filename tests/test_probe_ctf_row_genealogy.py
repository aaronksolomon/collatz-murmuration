from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import pytest

from tools import probe_ctf_row_genealogy as probe


def _run_paths(tmp_path: Path, name: str) -> tuple[Path, Path, Path]:
    prefix = tmp_path / name
    log_path = tmp_path / f"{name}.log"
    launcher_path = tmp_path / f"run_{name}.zsh"
    return prefix, log_path, launcher_path


def test_parse_rows_and_invalid_domains() -> None:
    assert probe.parse_rows("65:41,100:63") == ((65, 41), (100, 63))
    with pytest.raises(Exception):
        probe.parse_rows("")
    with pytest.raises(Exception):
        probe.parse_rows("65:41,65:41")
    with pytest.raises(ValueError):
        probe.make_row(65, 40)
    with pytest.raises(ValueError):
        probe.make_row(100, 64)


def test_known_farey_genealogies_are_ordered_and_literal() -> None:
    first = probe.farey_genealogy(65, 41)
    second = probe.farey_genealogy(100, 63)
    assert first.lower.key == (19, 12)
    assert first.upper.key == (46, 29)
    assert second.lower.key == (73, 46)
    assert second.upper.key == (27, 17)
    assert first.lower.increments + first.upper.increments == first.child.increments
    assert second.lower.increments + second.upper.increments == second.child.increments


def test_row_record_rebases_parent_blocks_in_child_coordinates() -> None:
    first = probe.genealogy_record(probe.farey_genealogy(65, 41))
    second = probe.genealogy_record(probe.farey_genealogy(100, 63))
    assert first["child_rebased_baseline_blocks"] == {
        "leaf_rule": "u_child * gamma_t - z_child",
        "lower": {"length": 12, "total": -1, "low": -38, "high": 0, "arg_high": 0},
        "upper": {"length": 29, "total": 1, "low": -39, "high": 1, "arg_high": 29},
        "composed": {"length": 41, "total": 0, "low": -40, "high": 0, "arg_high": 0},
        "direct": {"length": 41, "total": 0, "low": -40, "high": 0, "arg_high": 0},
    }
    assert second["child_rebased_baseline_blocks"] == {
        "leaf_rule": "u_child * gamma_t - z_child",
        "lower": {"length": 46, "total": -1, "low": -62, "high": 0, "arg_high": 0},
        "upper": {"length": 17, "total": 1, "low": -59, "high": 1, "arg_high": 17},
        "composed": {"length": 63, "total": 0, "low": -62, "high": 0, "arg_high": 0},
        "direct": {"length": 63, "total": 0, "low": -62, "high": 0, "arg_high": 0},
    }


def test_determinant_and_relative_defect_composition_are_exact() -> None:
    genealogy = probe.farey_genealogy(65, 41)
    record = probe.genealogy_record(genealogy)
    left_term = 2**genealogy.upper.n * genealogy.lower.determinant
    right_term = 3**genealogy.lower.u * genealogy.upper.determinant
    assert left_term + right_term == genealogy.child.determinant
    lower = probe.relative_defect(genealogy.lower)
    upper = probe.relative_defect(genealogy.upper)
    assert lower + upper - lower * upper == probe.relative_defect(genealogy.child)
    condition = record["determinant_composition"]["cancellation_condition"]
    assert Fraction(int(condition["numerator"]), int(condition["denominator"])) > 3


def test_prefix_summary_composition_uses_earliest_tie() -> None:
    left = probe.summarize((2, -2))
    right = probe.summarize((2, -2))
    combined = probe.combine(left, right)
    assert combined == probe.summarize((2, -2, 2, -2))
    assert combined.arg_high == 1
    assert probe.combine(probe.IDENTITY_SUMMARY, left) == left


def test_singleton_count_and_boundary_reroot() -> None:
    row = probe.make_row(65, 41)
    assert len(probe.singleton_phases(row)) == row.z == 24
    assert 0 in probe.singleton_phases(row)
    record, _internal = probe.profile_record(
        row,
        phase=0,
        debt_depth=8,
        roles=("child:65:41",),
        block_split=12,
    )
    assert record["indexed_height"] == 1
    assert record["root_shift"] == 12
    assert record["rooted_height"] == 0
    assert record["child_rebased_blocks"]["exact"]
    assert record["child_rebased_blocks"]["composed"] == record["child_rebased_blocks"]["direct"]
    assert record["indexed_debt"]["class_shadow_exact"]
    assert record["indexed_debt"]["source_reconstruction_exact"]


def test_parent_child_debt_mismatches_stay_in_seam_cone() -> None:
    genealogy = probe.farey_genealogy(65, 41)
    phase = probe.singleton_phases(genealogy.lower)[0]
    _parent_record, parent_internal = probe.profile_record(
        genealogy.lower,
        phase=phase,
        debt_depth=8,
        roles=("lower_parent",),
    )
    record = probe.lift_record(
        genealogy,
        parent_name="lower",
        phase=phase,
        parent_internal=parent_internal,
        debt_depth=8,
    )
    comparison = record["indexed_debt_comparison"]
    assert record["child_legal"]
    assert comparison["seam_cone_exact"]
    assert all(not item["outside_cone"] for item in comparison["state_comparisons"])
    assert all(not item["outside_cone"] for item in comparison["bit_comparisons"])


def test_parent_singletons_partition_each_child_singleton_family() -> None:
    for child in ((65, 41), (100, 63)):
        genealogy = probe.farey_genealogy(*child)
        inherited = {
            *probe.singleton_phases(genealogy.lower),
            *(genealogy.lower.u + phase for phase in probe.singleton_phases(genealogy.upper)),
        }
        assert inherited == set(probe.singleton_phases(genealogy.child))


def test_run_probe_writes_reconciled_durable_artifacts(tmp_path: Path) -> None:
    prefix, log_path, launcher_path = _run_paths(tmp_path, "genealogy")
    metadata = probe.run_probe(
        children=((46, 29),),
        debt_depth=3,
        output_prefix=prefix,
        checkpoint_every=7,
        progress_seconds=60.0,
        session_name="test_genealogy",
        log_path=log_path,
        launcher_path=launcher_path,
    )
    records_path = prefix.with_name(prefix.name + "_records.jsonl")
    failures_path = prefix.with_name(prefix.name + "_failures.jsonl")
    checkpoint_path = prefix.with_name(prefix.name + "_checkpoint.json")
    metadata_path = prefix.with_name(prefix.name + "_metadata.json")
    summary_path = prefix.with_name(prefix.name + "_summary.md")
    assert metadata["status"] == "complete"
    assert metadata["metrics"]["row_records"] == 1
    assert metadata["failure_stream_records"] == 0
    assert records_path.exists()
    assert failures_path.read_text(encoding="utf-8") == ""
    assert json.loads(checkpoint_path.read_text(encoding="utf-8"))["status"] == "complete"
    assert json.loads(metadata_path.read_text(encoding="utf-8"))["status"] == "complete"
    assert "CTF Larger-Row Genealogy First Pass" in summary_path.read_text(encoding="utf-8")
    assert probe._jsonl_count(records_path) == metadata["record_stream_records"]


def test_run_probe_refuses_overwrite(tmp_path: Path) -> None:
    prefix, log_path, launcher_path = _run_paths(tmp_path, "overwrite")
    prefix.with_name(prefix.name + "_records.jsonl").write_text("occupied\n", encoding="utf-8")
    with pytest.raises(FileExistsError):
        probe.run_probe(
            children=((46, 29),),
            debt_depth=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=60.0,
            session_name="test_overwrite",
            log_path=log_path,
            launcher_path=launcher_path,
        )


def test_failed_run_persists_failure_and_checkpoint(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    prefix, log_path, launcher_path = _run_paths(tmp_path, "failure")

    def fail_record(_genealogy: probe.Genealogy) -> dict[str, object]:
        raise probe.ProbeInvariantError("deliberate test failure")

    monkeypatch.setattr(probe, "genealogy_record", fail_record)
    with pytest.raises(probe.ProbeInvariantError, match="deliberate"):
        probe.run_probe(
            children=((46, 29),),
            debt_depth=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=60.0,
            session_name="test_failure",
            log_path=log_path,
            launcher_path=launcher_path,
        )
    failure_path = prefix.with_name(prefix.name + "_failures.jsonl")
    checkpoint_path = prefix.with_name(prefix.name + "_checkpoint.json")
    metadata_path = prefix.with_name(prefix.name + "_metadata.json")
    assert "deliberate test failure" in failure_path.read_text(encoding="utf-8")
    assert json.loads(checkpoint_path.read_text(encoding="utf-8"))["status"] == "failed / partial"
    assert json.loads(metadata_path.read_text(encoding="utf-8"))["status"] == "failed / partial"


def test_dependency_manifest_is_self_consistent() -> None:
    manifest = probe.dependency_manifest()
    payload = {
        "schema_version": manifest["schema_version"],
        "files": manifest["files"],
        "protocol_sha256": manifest["protocol_sha256"],
    }
    assert manifest["manifest_sha256"] == probe.payload_sha256(payload)
    assert manifest["protocol_sha256"] == probe.payload_sha256(probe.PROTOCOL_SPEC)
    assert "tools/probe_ctf_row_genealogy.py" in manifest["files"]
    assert "tests/test_probe_ctf_row_genealogy.py" in manifest["files"]
