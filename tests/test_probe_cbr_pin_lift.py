import csv
import json

from tools.probe_cbr_pin_lift import (
    composed_residual,
    first_lift_multipliers,
    pin_defects,
    refined_pin_minimum,
    run_probe,
    zero_defect_blocks,
)


def test_defect_blocks_and_first_lift_multipliers() -> None:
    a = (2, 4)
    b = (3, 9)
    pins = (1, 1)
    q = (-1, 31)
    defects = pin_defects(a=a, b=b, q=q, pins=pins)
    blocks = zero_defect_blocks(a=a, b=b, defects=defects)

    assert defects == (0, 1)
    assert blocks == (
        {
            "incoming_edge": 1,
            "outgoing_edge": 1,
            "nodes": [0, 1],
            "zero_edges": 1,
            "tau": [9, 4],
            "lambda": 1,
        },
    )
    assert first_lift_multipliers(a=a, b=b, blocks=blocks) == (108, 72)


def test_composition_and_refined_pin_satisfy_endpoint_congruences() -> None:
    a = (2, 4, 8)
    b = (3, 9, 27)
    q = (1, -1, 1)
    forward_a, forward_b, forward_r = composed_residual(start=1, length=2, a=a, b=b, q=q)
    value, modulus = refined_pin_minimum(index=1, radius=2, a=a, b=b, q=q)
    backward_a, backward_b, backward_r = composed_residual(start=2, length=2, a=a, b=b, q=q)

    assert (forward_a * value - forward_r) % forward_b == 0
    assert (backward_b * value + backward_r) % backward_a == 0
    assert 1 <= value <= modulus


def test_pin_lift_probe_writes_streamed_outputs(tmp_path) -> None:
    structure_prefix = tmp_path / "structure"
    output_prefix = tmp_path / "pin_lift"
    circuit_path = tmp_path / "structure_circuits.jsonl"
    chord_path = tmp_path / "structure_chords.jsonl"
    circuit = {
        "panel": "toy",
        "ordinal": 1,
        "n": 5,
        "u": 3,
        "edges": [
            {
                "s_i": 0,
                "m_i": 1,
                "m_next": 1,
                "alpha_i": 2,
                "source_q": 1,
            }
        ],
    }
    circuit_path.write_text(json.dumps(circuit) + "\n", encoding="utf-8")
    chord_path.write_text(
        json.dumps({"panel": "toy", "ordinal": 1, "chords": [{"layer": 1, "start": 0, "end": 0}]}) + "\n",
        encoding="utf-8",
    )

    metadata = run_probe(
        structure_prefix=structure_prefix,
        output_prefix=output_prefix,
        checkpoint_every=1,
        session_name="test",
        command="test command",
    )

    assert metadata["status"] == "complete exact derived computation"
    assert metadata["bridges"] == 1
    assert (tmp_path / "pin_lift_bridges.csv").exists()
    summary = (tmp_path / "pin_lift_summary.md").read_text(encoding="utf-8")
    assert "\\alpha^u-2" in summary
    assert "\x07" not in summary
    with (tmp_path / "pin_lift_bridges.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1
