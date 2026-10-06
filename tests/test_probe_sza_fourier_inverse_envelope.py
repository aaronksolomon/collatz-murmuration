import csv
from pathlib import Path

import numpy as np

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments
from tools.probe_sza_fourier_inverse_envelope import (
    THRESHOLDS,
    certificate_frontier,
    has_certificate,
    maximal_zero_corridors,
    run_probe,
    select_calibration_threshold,
)
from tools.probe_sza_height_dual_spectrum import dual_data, longest_dual_corridor
from tools.probe_sza_legal_spectrum import rooted_loss


def test_all_maximal_corridors_include_the_existing_longest_certificate() -> None:
    n, u, z = 21, 13, 8
    denominator = (1 << n) - 3**u
    increments = lower_mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    for frequency in (1, 2, 7, 23_570, denominator // 2):
        residuals, dual = dual_data(
            frequency,
            weights=weights,
            increments=increments,
            denominator=denominator,
        )
        corridors = maximal_zero_corridors(residuals, dual, increments)
        start, length, seam = longest_dual_corridor(residuals, dual, increments)
        if length:
            assert (start, length, seam) in corridors
        else:
            assert corridors == ()


def test_certificate_frontier_removes_only_dominated_pairs() -> None:
    corridors = (
        (0, 7, 9),
        (1, 6, 4),
        (2, 5, 3),
        (3, 4, 8),
        (4, 3, 2),
    )
    frontier = certificate_frontier(corridors, odd_steps=10)
    assert frontier == ((3, 9), (4, 4), (5, 3), (7, 2))
    assert has_certificate(frontier, 4, 4)
    assert not has_certificate(frontier, 3, 8)


def test_calibration_selection_uses_frozen_lexicographic_order() -> None:
    rows = []
    for n, u in ((12, 7), (13, 8)):
        for s_max, h_max in THRESHOLDS:
            rows.append(
                {
                    "n": n,
                    "u": u,
                    "s_max": s_max,
                    "h_max": h_max,
                    "qualifies": s_max >= 2 and h_max >= 4,
                }
            )
    assert select_calibration_threshold(rows) == (2, 4)


def _write_small_input(prefix: Path) -> None:
    n, u, z = 5, 3, 2
    denominator = (1 << n) - 3**u
    weights = mechanical_weights(u, z)
    target = sum(weights) % denominator
    bridges = tuple(iter_legal_bridges(u, z))
    bridge_path = prefix.with_name(prefix.name + "_bridges.csv")
    fields = (
        "ordinal",
        "n",
        "u",
        "z",
        "denominator",
        "bridge",
        "height",
        "obstruction_residue",
        "target_residue",
    )
    histogram = np.zeros(denominator, dtype=np.int64)
    with bridge_path.open("x", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for ordinal, bridge in enumerate(bridges, start=1):
            residue = rooted_loss(bridge, weights) % denominator
            histogram[residue] += 1
            writer.writerow(
                {
                    "ordinal": ordinal,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "bridge": str(list(bridge)),
                    "height": max(bridge),
                    "obstruction_residue": residue,
                    "target_residue": target,
                }
            )
    spectrum = np.fft.ifft(histogram.astype(np.float64)) * denominator
    with prefix.with_name(prefix.name + "_spectrum.csv").open("x", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=("n", "u", "frequency", "magnitude"))
        writer.writeheader()
        for frequency, value in enumerate(spectrum):
            writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "frequency": frequency,
                    "magnitude": f"{abs(value):.17g}",
                }
            )


def test_small_probe_streams_all_outputs(tmp_path: Path) -> None:
    input_prefix = tmp_path / "input"
    output_prefix = tmp_path / "output"
    _write_small_input(input_prefix)
    metadata = run_probe(
        panel="calibration",
        input_prefixes=(input_prefix,),
        output_prefix=output_prefix,
        heartbeat_seconds=60,
        checkpoint_every=1,
        session_name="test",
        log_path=tmp_path / "test.log",
        command="test command",
        out=None,
    )
    assert metadata["status"] == "complete"
    assert metadata["rows_completed"] == 1
    assert metadata["frontiers_written"] == 2
    assert metadata["frequencies_processed"] == 8
    for suffix in (
        "_frontiers.csv",
        "_envelopes.csv",
        "_rows.csv",
        "_events.jsonl",
        "_checkpoint.json",
        "_selection.json",
        "_summary.md",
    ):
        assert output_prefix.with_name(output_prefix.name + suffix).exists()
    with output_prefix.with_name(output_prefix.name + "_rows.csv").open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == len(THRESHOLDS)
    assert max(float(row["conjugacy_error"]) for row in rows) < 1e-12
    assert max(float(row["existing_spectrum_max_error"]) for row in rows) < 1e-12
