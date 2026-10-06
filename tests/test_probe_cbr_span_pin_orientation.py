import csv
import json

from tools.probe_cbr_span_pin_orientation import run_probe


def test_orientation_probe_writes_certified_case(tmp_path) -> None:
    span_prefix = tmp_path / "span"
    structure_prefix = tmp_path / "structure"
    output_prefix = tmp_path / "orientation"
    bridge_path = tmp_path / "span_bridges.csv"
    edge_path = tmp_path / "span_edges.csv"
    chord_path = tmp_path / "structure_chords.jsonl"

    with bridge_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "panel",
                "ordinal",
                "n",
                "u",
                "M_height",
                "K",
                "target_gap_sign",
                "normalized_target_gap",
                "target_gap_midpoint",
                "target_rhs",
            ),
        )
        writer.writeheader()
        writer.writerow(
            {
                "panel": "toy",
                "ordinal": 1,
                "n": 5,
                "u": 3,
                "M_height": 1,
                "K": 1,
                "target_gap_sign": "negative",
                "normalized_target_gap": -1,
                "target_gap_midpoint": -1,
                "target_rhs": 1,
            }
        )
    with edge_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("panel", "ordinal", "mu_i", "m_i", "sigma_i"))
        writer.writeheader()
        writer.writerow({"panel": "toy", "ordinal": 1, "mu_i": 1, "m_i": 1, "sigma_i": 2})
    chord_path.write_text(
        json.dumps(
            {
                "panel": "toy",
                "ordinal": 1,
                "chords": [{"layer": 1, "start": 1, "end": 1}],
            }
        )
        + "\n",
        encoding="utf-8",
    )

    metadata = run_probe(
        span_pin_prefix=span_prefix,
        structure_prefix=structure_prefix,
        output_prefix=output_prefix,
        session_name="test",
        command="test command",
    )

    assert metadata["status"] == "complete exact derived computation"
    assert metadata["cases"] == 1
    assert (tmp_path / "orientation_cases.csv").exists()
