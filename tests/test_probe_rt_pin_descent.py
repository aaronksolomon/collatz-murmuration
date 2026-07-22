import json

from tools.probe_rt_pin_descent import crt_descent, run_probe


def test_crt_descent_accepts_zero_and_rejects_cap_overflow() -> None:
    accepted = crt_descent(a=(2,), b=(3,), q=(0,), caps=(5,))
    rejected = crt_descent(a=(2,), b=(3,), q=(1,), caps=(0,))

    assert accepted["accepted"]
    assert accepted["reason"] == "zero_residual_source"
    assert not rejected["accepted"]
    assert rejected["reason"] == "nonzero_terminal_source"


def test_probe_streams_trace_and_summary(tmp_path) -> None:
    structure_prefix = tmp_path / "structure"
    pin_prefix = tmp_path / "pin"
    output_prefix = tmp_path / "result"
    circuit = {
        "panel": "toy",
        "ordinal": 1,
        "n": 5,
        "u": 3,
        "edges": [
            {
                "alpha_i": 2,
                "m_i": 1,
                "m_next": 1,
                "source_q": 1,
                "factor_denominator": 9,
            }
        ],
    }
    pin = {
        "panel": "toy",
        "ordinal": 1,
        "n": 5,
        "u": 3,
        "pins": [1],
        "defects": [0],
        "lift_multipliers": [0],
        "survives_first_lift": False,
        "radius_refinements": {},
    }
    (tmp_path / "structure_circuits.jsonl").write_text(json.dumps(circuit) + "\n", encoding="utf-8")
    (tmp_path / "pin_records.jsonl").write_text(json.dumps(pin) + "\n", encoding="utf-8")

    metadata = run_probe(
        structure_prefix=structure_prefix,
        pin_prefix=pin_prefix,
        output_prefix=output_prefix,
        checkpoint_every=1,
        session_name="test",
        command="test command",
    )

    assert metadata["status"] == "complete exact derived computation"
    assert metadata["records"] == 1
    assert (tmp_path / "result_traces.jsonl").exists()
    assert (tmp_path / "result_summary.md").exists()
