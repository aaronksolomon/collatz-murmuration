from __future__ import annotations

import csv
import io
from pathlib import Path

from tools.probe_sza_adaptive_windows import (
    adaptive_gate,
    compose_block,
    full_circuit_amplitudes,
    run_probe,
    select_window,
)
from tools.probe_sza_crt_amplitude import ReturnArc
from tools.probe_sza_crt_amplitude import run_probe as run_first_stage


def _four_arcs() -> tuple[ReturnArc, ...]:
    return (
        ReturnArc(0, 0, 1, (0,), 4, 3, 1),
        ReturnArc(1, 1, 2, (1,), 8, 3, 5),
        ReturnArc(2, 2, 3, (2,), 4, 9, 1),
        ReturnArc(3, 3, 0, (3,), 2, 3, 1),
    )


def test_selected_window_is_one_maximal_modulus_proper_window() -> None:
    arcs = _four_arcs()
    selected = select_window(arcs, 0)
    assert selected.backward_radius + selected.forward_radius < len(arcs)
    moduli = []
    for backward in range(1, len(arcs) - 1):
        for forward in range(1, len(arcs) - backward):
            left = compose_block(arcs, -backward, backward, index=-backward)
            right = compose_block(arcs, 0, forward, index=0)
            moduli.append(left.ternary * right.dyadic)
    assert selected.modulus == max(moduli)
    gates = adaptive_gate(arcs, cap=10_000)
    assert len(gates) == 4
    assert all(gate["proper"] for gate in gates)


def test_full_circuit_amplitudes_satisfy_rotated_equations() -> None:
    arcs = _four_arcs()
    denominator = 4 * 8 * 4 * 2 - 3 * 3 * 9 * 3
    amplitudes = full_circuit_amplitudes(arcs, denominator)
    assert len(amplitudes) == 4
    for index, arc in enumerate(arcs):
        assert arc.dyadic * amplitudes[(index + 1) % 4] == (arc.ternary * amplitudes[index] + arc.source)


def test_two_panel_probe_streams_from_first_stage(tmp_path: Path) -> None:
    first_prefix = tmp_path / "first"
    run_first_stage(
        rows=[(13, 8)],
        output_prefix=first_prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_first",
        log_path=tmp_path / "first.log",
        command="test first",
        out=io.StringIO(),
    )
    second_prefix = tmp_path / "second"
    output = io.StringIO()
    metadata = run_probe(
        input_path=first_prefix.with_name("first_bridges.csv"),
        output_prefix=second_prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_second",
        log_path=tmp_path / "second.log",
        command="test second",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["triangle_bridges"] == 1
    with second_prefix.with_name("second_rows.csv").open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert int(row["rank_three_bridges"]) == 1
    assert int(row["rank_three_zero_defects"]) == 0
    assert "[complete]" in output.getvalue()
