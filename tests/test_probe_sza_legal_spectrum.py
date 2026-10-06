"""Focused tests for the SZA legal spectrum and toggle-supply probe."""

from __future__ import annotations

import csv
import io
import json
from collections import Counter

import numpy as np

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments
from tools.probe_sza_legal_spectrum import (
    apply_upward_subset,
    is_legal_bridge,
    positive_fourier_spectrum,
    rooted_loss,
    run_probe,
    toggle_phase_metrics,
    top_frequencies,
    twisted_transfer_sum,
    upward_toggle_data,
)


def test_rooted_loss_and_target_population_on_row_7_4() -> None:
    n, u, z = 7, 4, 3
    denominator = 2**n - 3**u
    weights = mechanical_weights(u, z)
    target = sum(weights) % denominator
    residues = [rooted_loss(bridge, weights) % denominator for bridge in iter_legal_bridges(u, z)]
    assert len(residues) == 5
    assert target == 7
    assert target not in residues


def test_every_declared_upward_subset_is_legal_and_additive() -> None:
    n, u, z = 12, 7, 5
    denominator = 2**n - 3**u
    increments = lower_mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    for bridge in iter_legal_bridges(u, z):
        phases, charges = upward_toggle_data(
            bridge,
            increments=increments,
            weights=weights,
            denominator=denominator,
        )
        base = rooted_loss(bridge, weights)
        for subset_mask in range(1 << len(phases)):
            edited = apply_upward_subset(bridge, phases, subset_mask)
            assert is_legal_bridge(edited, increments)
            expected_delta = (
                sum(charge for index, charge in enumerate(charges) if subset_mask & (1 << index)) % denominator
            )
            observed_delta = (rooted_loss(edited, weights) - base) % denominator
            assert observed_delta == expected_delta


def test_positive_fourier_orientation_and_inversion() -> None:
    histogram = np.asarray([2, 0, 1, 0, 0], dtype=np.int64)
    spectrum = positive_fourier_spectrum(histogram)
    target = 2
    frequencies = np.arange(len(histogram), dtype=np.float64)
    target_terms = np.exp(-2j * np.pi * frequencies * target / len(histogram)) * spectrum
    recovered = target_terms.sum() / len(histogram)
    assert abs(recovered - 1) < 1e-12
    for frequency in range(1, len(histogram)):
        assert abs(spectrum[frequency].conjugate() - spectrum[-frequency]) < 1e-12


def test_twisted_transfer_matches_direct_histogram() -> None:
    n, u, z = 12, 7, 5
    denominator = 2**n - 3**u
    weights = mechanical_weights(u, z)
    histogram = np.zeros(denominator, dtype=np.int64)
    for bridge in iter_legal_bridges(u, z):
        histogram[rooted_loss(bridge, weights) % denominator] += 1
    spectrum = positive_fourier_spectrum(histogram)
    for frequency in (0, 1, 17, denominator - 1):
        assert abs(twisted_transfer_sum(n=n, u=u, frequency=frequency) - spectrum[frequency]) < 1e-9


def test_top_frequencies_are_deterministic_under_conjugate_ties() -> None:
    spectrum = np.asarray([10 + 0j, 4 + 0j, 2 + 0j, 2 + 0j, 4 + 0j])
    assert top_frequencies(spectrum, count=4) == (1, 4, 2, 3)


def test_toggle_phase_metrics_use_occurrence_weights() -> None:
    minimum, resonant, energy = toggle_phase_metrics(1, 16, Counter({1: 3, 8: 1}))
    assert minimum == 1 / 16
    assert resonant == 3 / 4
    assert energy == (3 * (1 / 16) ** 2 + (1 / 2) ** 2) / 4


def test_probe_streams_complete_pilot_artifacts(tmp_path) -> None:
    prefix = tmp_path / "pilot"
    metadata = run_probe(
        rows=((7, 4),),
        output_prefix=prefix,
        heartbeat_seconds=60.0,
        checkpoint_every=2,
        session_name="test-session",
        log_path=tmp_path / "pilot.log",
        command="test command",
        out=io.StringIO(),
    )
    assert metadata["status"] == "complete"
    assert metadata["legal_bridges"] == 5
    assert metadata["spectrum_frequencies"] == 47

    with (tmp_path / "pilot_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1
    assert rows[0]["legal_bridges"] == "5"
    assert rows[0]["expected_legal_bridges"] == "5"
    assert rows[0]["target_hits"] == "0"
    assert float(rows[0]["target_inversion_error"]) < 1e-9
    assert float(rows[0]["transfer_max_error"]) < 1e-9

    checkpoint = json.loads((tmp_path / "pilot_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert "finite route-assessment" in (tmp_path / "pilot_summary.md").read_text(encoding="utf-8")
