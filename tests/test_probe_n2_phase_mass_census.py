"""Tests for the N=2 phase/mass census probe."""

from pathlib import Path

from tools.probe_n2_phase_mass_census import (
    antiperiodic_phase,
    phase_defects,
    reconstruct_gap_word,
    run_probe,
)


def test_minimal_phase_reconstructs_known_ell2_word() -> None:
    phase = antiperiodic_phase((1, 0, 1, 1))
    assert phase == (1, 0, 1, 1, 0, 1, 0, 0)
    assert phase_defects(phase) == (2, 6)
    assert reconstruct_gap_word(phase, (1, 1, 1, 1)) == (2, 0, 1, 2, 0, 2, 1, 0)


def test_census_probe_streams_phase_and_mass_layers(tmp_path: Path) -> None:
    phase_csv = tmp_path / "phase.csv"
    mass_csv = tmp_path / "mass.csv"
    summary_md = tmp_path / "summary.md"

    class Args:
        min_m = 2
        max_m = 4
        max_mass_m = 4
        max_profiles_per_phase = None
        max_simplex_size = 0
        heartbeat_seconds = 1000.0
        write_uniform_mass_rows = True
        write_primitive_nonuniform_rows = False
        output_phase_csv = phase_csv
        output_mass_csv = mass_csv
        output_md = summary_md

    run_probe(Args(), None)

    phase_text = phase_csv.read_text()
    mass_text = mass_csv.read_text()
    summary_text = summary_md.read_text()
    assert "phase_defect_count" in phase_text
    assert "mass_defect_l1" in mass_text
    assert "N=2 Phase/Mass Census" in summary_text
