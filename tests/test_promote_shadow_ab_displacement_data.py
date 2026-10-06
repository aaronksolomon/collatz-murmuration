import csv
import json

from tools.promote_shadow_ab_displacement_data import (
    SELECTED_FIELDS,
    SUMMARY_FIELDS,
    read_matches,
    read_summary,
    selected_rows,
    write_csv,
)


def test_promoter_normalizes_summary_and_builds_selected_rows(tmp_path) -> None:
    summary_path = tmp_path / "summary.csv"
    checkpoint_path = tmp_path / "checkpoint.jsonl"
    summary_output = tmp_path / "canonical_summary.csv"
    selected_output = tmp_path / "selected.csv"
    legacy_fields = [
        "panel",
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "min_arc_length",
        "cohort",
        "arc_sigma_gate",
        "records",
        "shadow_first_median",
        "ab_first",
        "distance_median",
        "distance_min",
        "distance_lt_0_05",
        "distance_lt_0_10",
        "distance_lt_0_15",
    ]
    with summary_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=legacy_fields)
        writer.writeheader()
        writer.writerow(
            {
                "panel": "row4_2_B2_C1",
                "length": 4,
                "odd_steps": 2,
                "cap_bits": 2,
                "suffix_start": 2,
                "suffix_stop": 3,
                "min_arc_length": 1,
                "cohort": "all",
                "arc_sigma_gate": "",
                "records": 1,
                "shadow_first_median": 0.5,
                "ab_first": 0.25,
                "distance_median": 0.25,
                "distance_min": 0.25,
                "distance_lt_0_05": 0,
                "distance_lt_0_10": 0,
                "distance_lt_0_15": 0,
            }
        )
    events = [
        {
            "event": "match",
            "panel": "row4_2_B2_C1",
            "start": 3,
            "shadow_positions": [2],
            "distance": 0.25,
            "arc_sigma": 1.0,
        },
        {"event": "panel_complete", "panel": "row4_2_B2_C1"},
    ]
    checkpoint_path.write_text("".join(json.dumps(event) + "\n" for event in events))

    summary = read_summary(summary_path)
    matches = read_matches(checkpoint_path, panel="row4_2_B2_C1")
    selected = selected_rows(summary, matches, panel="row4_2_B2_C1")
    write_csv(summary_output, SUMMARY_FIELDS, summary)
    write_csv(selected_output, SELECTED_FIELDS, selected)

    assert summary[0]["d_shadow_ab_median"] == "0.25"
    assert selected[0]["theta_shadow"] == "0.5"
    assert selected[0]["low_fluctuation"] == 1
    assert summary_output.exists()
    assert selected_output.exists()
