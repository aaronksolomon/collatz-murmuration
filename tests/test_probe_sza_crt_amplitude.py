from __future__ import annotations

import csv
import io
import math
from pathlib import Path

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments
from tools.probe_sza_crt_amplitude import (
    certified_cap_floor,
    contract_return_arcs,
    generalized_crt,
    minimum_gate,
    progression_in_interval,
    run_probe,
)


def test_generalized_crt_and_progression_are_exact() -> None:
    combined = generalized_crt(2, 6, 5, 9)
    assert combined == (14, 18)
    assert generalized_crt(0, 2, 1, 4) is None
    progression = progression_in_interval(14, 18, 15, 70)
    assert (progression.first, progression.last, progression.step, progression.count) == (32, 68, 18, 3)


def test_certified_cap_floor_brackets_one_integer_floor() -> None:
    certificate = certified_cap_floor(8, 5, 2)
    alpha = 2 ** (1 / 5)
    expected = math.floor(2 / ((alpha - 1) * (alpha**8 - 3)))
    assert certificate.floor == expected
    assert certificate.lower <= certificate.upper
    assert certificate.lower.numerator // certificate.lower.denominator == certificate.floor
    assert certificate.upper.numerator // certificate.upper.denominator == certificate.floor


def test_source_contraction_recovers_row_products_and_positive_sources() -> None:
    increments = lower_mechanical_increments(11, 7)
    bridge = next(
        candidate
        for candidate in iter_legal_bridges(11, 7)
        if max(candidate) > 0 and len(contract_return_arcs(candidate, increments)) >= 3
    )
    arcs = contract_return_arcs(bridge, increments)
    assert math.prod(arc.dyadic for arc in arcs) == 1 << 18
    assert math.prod(arc.ternary for arc in arcs) == 3**11
    assert all(arc.source > 0 for arc in arcs)
    cap = certified_cap_floor(18, 11, max(bridge)).floor
    gates = [minimum_gate(arcs, index, cap) for index in range(len(arcs))]
    assert all("a1" in gate and "a2" in gate for gate in gates)


def test_run_probe_streams_calibration_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "crt_amplitude"
    output = io.StringIO()
    metadata = run_probe(
        rows=[(8, 5)],
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_crt_amplitude",
        log_path=tmp_path / "crt_amplitude.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["completed_rows"] == 1
    assert prefix.with_name("crt_amplitude_bridges.csv").exists()
    assert prefix.with_name("crt_amplitude_caps.csv").exists()
    with prefix.with_name("crt_amplitude_rows.csv").open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert int(row["legal_bridges"]) == 7
    assert "Status: complete" in prefix.with_name("crt_amplitude_summary.md").read_text()
    assert "[complete]" in output.getvalue()
