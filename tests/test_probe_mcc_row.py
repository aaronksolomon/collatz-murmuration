"""Probe durability, complete-domain accounting, and interrupted-run semantics."""

import csv
import json
from pathlib import Path

import pytest

from collatz.mcc_probe import ProbeConfig, launch_probe, prepare_probe, run_probe


def rows(path: Path) -> list[dict[str, str]]:
    with path.open() as handle:
        return list(csv.DictReader(handle))


def test_complete_probe_has_exact_scope_and_witnesses(tmp_path: Path) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(), name="test-complete")
    output = config.parent
    assert not (output / "checkpoint.json").exists()
    state = run_probe(config)
    assert state["status"] == "complete"
    assert state["ideals"] == state["parents_complete"] == 7
    assert state["comparisons"] == 49
    assert state["full_zero_parents"] == state["mcc_violations"] == 0
    assert state["claim_counts"]["MCC"]["applicable"] == 0
    assert len(rows(output / "ideals.csv")) == 7
    assert len(rows(output / "removals.csv")) == state["removals"]
    assert len(rows(output / "parents.csv")) == 7
    assert any(r["claim"] == "Exposure alone" and r["status"] == "counterexample" for r in rows(output / "claims.csv"))
    assert "complete" in (output / "manifest.md").read_text()
    with pytest.raises(FileExistsError):
        run_probe(config)


def test_interruption_preserves_rows_and_completed_parent_count(tmp_path: Path) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(), name="test-partial")

    def stop(index: int) -> None:
        if index == 3:
            raise KeyboardInterrupt("controlled stop")

    with pytest.raises(KeyboardInterrupt):
        run_probe(config, after_parent=stop)
    state = json.loads((config.parent / "checkpoint.json").read_text())
    assert state["status"] == "partial"
    assert state["ideals"] == 7
    assert state["parents_complete"] == 4
    assert len(rows(config.parent / "ideals.csv")) == 7
    assert (config.parent / "manifest.md").exists()


def test_changed_preregistration_is_rejected(tmp_path: Path) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(), name="test-hash")
    package = json.loads(config.read_text())
    Path(package["preregistration"]).write_text("changed")
    with pytest.raises(ValueError, match="changed after preparation"):
        run_probe(config)


def test_preflight_rejects_incomplete_budget_without_creating_run(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="comparison"):
        prepare_probe(tmp_path, ProbeConfig(max_comparisons=48))
    assert not list(tmp_path.iterdir())


def test_custom_claims_are_pinned_and_executed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    module = tmp_path / "custom_mcc_claim.py"
    module.write_text(
        "from collatz.mcc import Claim\n"
        'CLAIMS = (Claim("Test impossible rule", lambda I: I.exposed, lambda F: False),)\n'
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    config = prepare_probe(tmp_path, ProbeConfig(claims_module="custom_mcc_claim"), name="test-custom")
    state = run_probe(config)
    assert state["claim_counts"]["Test impossible rule"]["counterexamples"] > 0
    assert str(module) in json.loads(config.read_text())["code_sha256"]


def test_timeout_is_partial_not_a_completed_check(tmp_path: Path) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(seconds=1e-12), name="test-timeout")
    with pytest.raises(TimeoutError):
        run_probe(config)
    state = json.loads((config.parent / "checkpoint.json").read_text())
    assert state["status"] == "partial"
    assert state["parents_complete"] == 0


def test_config_edit_requires_new_preregistration(tmp_path: Path) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(), name="test-config")
    package = json.loads(config.read_text())
    package["config"]["corner_limit"] = 3
    config.write_text(json.dumps(package))
    with pytest.raises(ValueError, match="changed after preparation"):
        run_probe(config)


def test_launch_uses_detached_screen(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    config = prepare_probe(tmp_path, ProbeConfig(), name="test-launch")
    commands = []
    monkeypatch.setattr("collatz.mcc_probe.subprocess.run", lambda command, **kwargs: commands.append(command))
    assert launch_probe(config) == "test-launch"
    assert commands == [["screen", "-dmS", "test-launch", "/bin/zsh", str(config.parent / "launch.zsh")]]
