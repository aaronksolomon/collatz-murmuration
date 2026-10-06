"""Tests for the N=2 uniform-mass failure audit."""

from pathlib import Path

from tools.probe_n2_phase_mass_census import antiperiodic_phase
from tools.probe_n2_uniform_failure_audit import audit_phase, run_probe


def test_audit_phase_separates_imprimitive_case() -> None:
    phase = antiperiodic_phase((1, 0, 1))
    row = audit_phase(1, 3, phase)
    assert row["failure_reason"] == "imprimitive"
    assert row["is_primitive"] is False


def test_uniform_failure_audit_streams_rows(tmp_path: Path) -> None:
    csv_path = tmp_path / "failures.csv"
    md_path = tmp_path / "failures.md"

    class Args:
        min_m = 2
        max_m = 5
        output_csv = csv_path
        output_md = md_path

    run_probe(Args(), None)

    csv_text = csv_path.read_text()
    md_text = md_path.read_text()
    assert "failure_reason" in csv_text
    assert "imprimitive" in csv_text
    assert "Failure Reasons" in md_text
