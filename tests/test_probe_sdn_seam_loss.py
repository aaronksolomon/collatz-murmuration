import csv
import json
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from tools.probe_sdn_seam_loss import (
    PanelRow,
    audit_bridge,
    launch_metadata,
    run_probe,
)
from tools.probe_sdn_sheet_core import legal_bridges


def test_arbitrary_seam_clearing_reconstructs_the_full_loss_exactly() -> None:
    record = audit_bridge((0, 0, 1, 1, 1, 1, 0), n=10, u=6)

    assert record["seam_heights"] == (0, 1)
    assert record["H"] == 1
    assert record["A"] == (8, 23)
    assert record["Delta"] == 476
    assert record["Theta"] == 952
    assert record["Theta"] == (1 << int(record["H"])) * int(record["Delta"])
    assert record["S_d"] == 59
    assert not record["cofactor_admissible"]
    assert record["identity_ok"]
    assert record["cofactor_equivalence_ok"]


def test_constant_cleared_loss_is_exactly_one_sheet_repetition() -> None:
    record = audit_bridge((0, 0, 1, 0, 0, 1, 0), n=10, u=6)

    assert record["slices"] == ((0, 0, 1), (0, 0, 1))
    assert record["A"] == (4, 4)
    assert record["repeated"]
    assert record["constant_A"]
    assert record["cofactor_admissible"]
    assert record["Delta"] % record["S_d"] == 0
    assert record["one_sheet_repetition_ok"]


def test_nonrepeated_cofactor_hit_exercises_the_sharp_height_case_bound() -> None:
    bridge = (0, 0, 0, 1, 2, 3, 2, 3, 0, 1, 0)
    record = audit_bridge(bridge, n=18, u=10)

    assert record["H"] == 3
    assert record["A"] == (1152, 1907)
    assert record["Delta"] == 157_040
    assert record["S_d"] == 755
    assert record["nonrepeated_admissible"]
    assert record["oscillation"] == record["oscillation_threshold"] == 755
    assert 96 * record["Delta"] > 55 * record["V"] ** record["d"]
    assert record["height_case"] == "H>=3"
    assert record["sharp_bound_ok"]
    assert record["d2_bound_applicable"]
    assert record["d2_bound_lhs"] == 4 * 157_040
    assert record["d2_bound_rhs"] == 3 * 243**2
    assert record["d2_bound_margin"] == 451_013
    assert record["d2_bound_ok"]
    assert record["height_case_bound_ok"]


def test_small_exhaustive_panel_satisfies_all_exact_and_candidate_checks() -> None:
    row = PanelRow(15, 9, 2)
    records = [audit_bridge(bridge, n=row.n, u=row.u) for bridge in legal_bridges(row.n, row.u, height=row.height)]

    assert len(records) == 258
    assert any(record["H"] > 0 for record in records)
    assert any(not record["repeated"] for record in records)
    assert any(record["cofactor_admissible"] for record in records)
    assert all(record["all_checks_ok"] for record in records)
    assert all(record["constant_A"] == record["repeated"] for record in records)
    for record in records:
        if record["nonrepeated_admissible"]:
            assert record["oscillation"] >= record["U"] + record["V"]
            assert 2 * record["Delta"] > record["V"] ** record["d"]
            assert 96 * record["Delta"] > 55 * record["V"] ** record["d"]
            if record["d"] == 2:
                assert 4 * record["Delta"] > 3 * record["V"] ** 2
                assert record["d2_bound_ok"]
            assert record["height_case_bound_ok"]


def test_probe_streams_fresh_artifacts_and_refuses_overwrite(tmp_path) -> None:
    panel = (PanelRow(10, 6, 1),)
    output_prefix = tmp_path / "seam_loss"
    log_path = tmp_path / "seam_loss.log"
    launch = launch_metadata(
        panel=panel,
        output_prefix=output_prefix,
        checkpoint_every=3,
        heartbeat_seconds=0.1,
        session_name="seam-loss-test",
        log_path=log_path,
    )
    metadata = run_probe(
        panel=panel,
        output_prefix=output_prefix,
        checkpoint_every=3,
        heartbeat_seconds=0.1,
        session_name="seam-loss-test",
        command=launch["command"],
        log_path=log_path,
    )

    assert metadata["status"] == "complete exact bounded panel"
    assert metadata["attempted_bridges"] == metadata["audited_bridges"] == 12
    assert metadata["failures"] == 0
    for suffix in ("_rows.csv", "_hits.jsonl", "_worst.jsonl", "_failures.jsonl", "_metadata.json", "_summary.md"):
        assert output_prefix.with_name(output_prefix.name + suffix).exists()

    with output_prefix.with_name(output_prefix.name + "_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1
    assert rows[0]["status"] == "complete"
    assert rows[0]["attempted_bridges"] == "12"

    durable_metadata = json.loads(
        output_prefix.with_name(output_prefix.name + "_metadata.json").read_text(encoding="utf-8")
    )
    assert durable_metadata["event"] == "complete"
    assert durable_metadata["screen_launch_command"].startswith("screen -dmS seam-loss-test")
    summary = output_prefix.with_name(output_prefix.name + "_summary.md").read_text(encoding="utf-8")
    assert "96 Delta > 55 V^d" in summary
    assert "4 Delta > 3 V^2" in summary

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            panel=panel,
            output_prefix=output_prefix,
            checkpoint_every=3,
            heartbeat_seconds=0.1,
            session_name="seam-loss-test",
            command=launch["command"],
            log_path=log_path,
        )


def test_sighup_leaves_streamed_hit_and_usable_partial_metadata(tmp_path) -> None:
    project_root = Path(__file__).resolve().parents[1]
    output_prefix = tmp_path / "seam_loss_interrupted"
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    hits_path = output_prefix.with_name(output_prefix.name + "_hits.jsonl")
    rows_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    command = (
        sys.executable,
        "tools/probe_sdn_seam_loss.py",
        "--output-prefix",
        str(output_prefix),
        "--log-path",
        str(tmp_path / "seam_loss_interrupted.log"),
        "--checkpoint-every",
        "50",
        "--heartbeat-seconds",
        "60",
        "--session-name",
        "seam-loss-sighup-test",
        "--row",
        "18,10,3",
        "--row",
        "40,24,5",
    )
    process = subprocess.Popen(
        command,
        cwd=project_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    output = ""
    try:
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if process.poll() is not None:
                output = process.communicate()[0]
                pytest.fail(f"probe exited before SIGHUP checkpoint:\n{output}")
            if metadata_path.exists():
                try:
                    partial = json.loads(metadata_path.read_text(encoding="utf-8"))
                except json.JSONDecodeError:
                    partial = {}
                if int(partial.get("nonrepeated_admissible", 0)) >= 1:
                    break
            time.sleep(0.01)
        else:
            pytest.fail("probe did not durably stream the declared cofactor hit before timeout")

        process.send_signal(signal.SIGHUP)
        output = process.communicate(timeout=15)[0]
    finally:
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)

    assert process.returncode == 0, output
    stopped = json.loads(metadata_path.read_text(encoding="utf-8"))
    assert stopped["event"] == "stopped"
    assert stopped["stop_signal"] == "SIGHUP"
    assert stopped["status"].startswith("stopped with usable partial output")
    assert stopped["nonrepeated_admissible"] >= 1
    assert hits_path.read_text(encoding="utf-8").strip()
    with rows_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert rows[-1]["status"].startswith("stopped:SIGHUP")
