from __future__ import annotations

import csv
import io
from pathlib import Path

import numpy as np

from tools.probe_sza_target_budget import (
    CAPTURE_LEVELS,
    FIXED_THRESHOLDS,
    QUANTILES,
    budget_records,
    family_record,
    run_probe,
    spectrum_row,
)

FIELDS = (
    "n",
    "u",
    "denominator",
    "frequency",
    "magnitude",
    "normalized_magnitude",
    "target_real",
    "target_imag",
    "toggle_phase_energy",
)


def _records() -> list[dict[str, str]]:
    energies = (0.0, 0.01, 0.02, 0.08, 0.09)
    magnitudes = (4.0, 3.0, 2.0, 1.0, 2.0)
    return [
        {
            "n": "5",
            "u": "3",
            "denominator": "5",
            "frequency": str(frequency),
            "magnitude": str(magnitudes[frequency]),
            "normalized_magnitude": str(magnitudes[frequency] / 4),
            "target_real": str(float(frequency)),
            "target_imag": str(float(-frequency)),
            "toggle_phase_energy": str(energies[frequency]),
        }
        for frequency in range(5)
    ]


def _write_spectrum(path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(_records())


def test_spectrum_row_discards_trivial_frequency_and_scales_target_terms() -> None:
    row = spectrum_row(_records())
    assert (row.n, row.u, row.denominator, row.legal_count) == (5, 3, 5, 4)
    assert row.frequencies.tolist() == [1, 2, 3, 4]
    assert np.allclose(row.target_terms, np.array([1 - 1j, 2 - 2j, 3 - 3j, 4 - 4j]) / 5)


def test_family_record_reports_mass_and_target_budget() -> None:
    row = spectrum_row(_records())
    record = family_record(
        row,
        mask=np.array([True, True, False, False]),
        record_type="family",
        family_kind="test",
        parameter=0.5,
        energy_cutoff=0.02,
    )
    assert int(record["selected_count"]) == 2
    assert np.isclose(float(record["selected_density"]), 0.5)
    assert np.isclose(float(record["l1_share"]), 5 / 8)
    assert np.isclose(float(record["l2_share"]), 13 / 18)
    assert np.isclose(float(record["target_real"]), 3 / 5)
    assert np.isclose(float(record["complement_triangle_budget"]), 3 / 5)


def test_budget_records_cover_all_preregistered_families() -> None:
    records = budget_records(spectrum_row(_records()))
    assert len(records) == len(QUANTILES) + len(FIXED_THRESHOLDS) + 2 * len(CAPTURE_LEVELS)
    assert {record["family_kind"] for record in records} == {
        "energy_quantile",
        "fixed_energy",
        "l1_capture",
        "l2_capture",
    }


def test_run_probe_streams_durable_artifacts(tmp_path: Path) -> None:
    input_path = tmp_path / "spectrum.csv"
    _write_spectrum(input_path)
    prefix = tmp_path / "budget"
    output = io.StringIO()
    metadata = run_probe(
        input_paths=[input_path],
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        session_name="test_budget",
        log_path=tmp_path / "budget.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["completed_rows"] == 1
    assert prefix.with_name("budget_budget.csv").exists()
    assert prefix.with_name("budget_checkpoint.json").exists()
    assert "Status: complete" in prefix.with_name("budget_summary.md").read_text()
    assert "[complete]" in output.getvalue()
