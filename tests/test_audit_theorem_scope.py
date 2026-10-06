import csv
import subprocess
from pathlib import Path


def test_theorem_scope_audit_cli_writes_expected_files(tmp_path) -> None:
    root = Path(__file__).resolve().parents[1]
    cmd = [
        str(root / ".venv/bin/python"),
        str(root / "tools/audit_theorem_scope.py"),
        "--row",
        "5,3",
        "--row",
        "8,5",
        "--row",
        "27,17",
        "--row",
        "46,29",
        "--max-n",
        "100",
        "--state-bits",
        "12",
        "--certificate-bound",
        "12",
        "--progress-every",
        "1",
    ]
    subprocess.run(cmd, cwd=tmp_path, check=True)

    rows_path = tmp_path / "working_data/floor_phase_theorem_scope_audit_n100.csv"
    summary_path = tmp_path / "working_data/floor_phase_theorem_scope_audit_summary_n100.csv"
    failures_path = tmp_path / "working_data/floor_phase_theorem_scope_audit_failures_n100.csv"

    for path in (rows_path, summary_path, failures_path):
        assert path.exists()

    with rows_path.open(newline="") as handle:
        row_reader = csv.DictReader(handle)
        row_fields = row_reader.fieldnames or []
        row_rows = list(row_reader)
    with summary_path.open(newline="") as handle:
        summary_rows = list(csv.DictReader(handle))

    for field in (
        "row_id",
        "positive_D_ok",
        "small_window_ok",
        "lemma_A_identity_ok",
        "lemma_F_certificate_applies",
        "row_pass",
        "failure_reasons",
    ):
        assert field in row_fields

    assert row_rows
    assert summary_rows
    assert int(summary_rows[0]["theorem_scope_rows"]) > 0
    assert summary_rows[0]["row_source"] == "explicit_cli_rows"
    assert summary_rows[0]["state_bits"] == "12"
    assert summary_rows[0]["terminal_radius"] == "auto-active-plus-12"
    assert "forced_branch_identity_ok" not in row_fields
    assert "difference_cocycle_ok" not in row_fields
