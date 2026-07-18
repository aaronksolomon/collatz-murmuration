"""Promote a direct displacement census to clean tracked tables."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

SUMMARY_FIELDS = (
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
    "theta_shadow_median",
    "theta_ab_first",
    "d_shadow_ab_median",
    "d_shadow_ab_min",
    "F_0_05_numerator",
    "F_0_10_numerator",
    "F_0_15_numerator",
)

LEGACY_TO_CANONICAL = {
    "shadow_first_median": "theta_shadow_median",
    "ab_first": "theta_ab_first",
    "distance_median": "d_shadow_ab_median",
    "distance_min": "d_shadow_ab_min",
    "distance_lt_0_05": "F_0_05_numerator",
    "distance_lt_0_10": "F_0_10_numerator",
    "distance_lt_0_15": "F_0_15_numerator",
}

SELECTED_FIELDS = (
    "panel",
    "start",
    "theta_shadow",
    "theta_ab_first",
    "d_shadow_ab",
    "arc_sigma",
    "low_fluctuation",
)


def read_summary(path: Path) -> list[dict[str, str]]:
    """Read and normalize one direct-census summary."""
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    normalized: list[dict[str, str]] = []
    for row in rows:
        item = dict(row)
        for old, new in LEGACY_TO_CANONICAL.items():
            if new not in item and old in item:
                item[new] = item[old]
        missing = [field for field in SUMMARY_FIELDS if field not in item]
        if missing:
            raise ValueError(f"{path}: missing fields {missing}")
        normalized.append({field: item[field] for field in SUMMARY_FIELDS})
    return normalized


def read_matches(path: Path, *, panel: str) -> list[dict[str, object]]:
    """Read accepted-row events for one panel from a direct checkpoint."""
    matches: list[dict[str, object]] = []
    completed = False
    with path.open() as handle:
        for line in handle:
            event = json.loads(line)
            if event.get("event") == "match" and event.get("panel") == panel:
                matches.append(event)
            if event.get("event") == "panel_complete" and event.get("panel") == panel:
                completed = True
    if not completed:
        raise ValueError(f"{path}: panel {panel} did not complete")
    starts = [int(event["start"]) for event in matches]
    if len(starts) != len(set(starts)):
        raise ValueError(f"{path}: duplicate starts for {panel}")
    return matches


def selected_rows(
    summary: list[dict[str, str]],
    matches: list[dict[str, object]],
    *,
    panel: str,
) -> list[dict[str, object]]:
    """Return canonical per-start rows for the selected exact panel."""
    full = next(row for row in summary if row["panel"] == panel and row["cohort"] == "all")
    length = int(full["length"])
    theta_ab = float(full["theta_ab_first"])
    if len(matches) != int(full["records"]):
        raise ValueError(f"{panel}: checkpoint count does not match summary")
    rows = []
    for event in sorted(matches, key=lambda item: int(item["start"])):
        positions = event["shadow_positions"]
        if not isinstance(positions, list) or not positions:
            raise ValueError(f"{panel}: invalid shadow_positions")
        arc_sigma = float(event["arc_sigma"])
        rows.append(
            {
                "panel": panel,
                "start": int(event["start"]),
                "theta_shadow": f"{int(positions[0]) / length:.17g}",
                "theta_ab_first": f"{theta_ab:.17g}",
                "d_shadow_ab": f"{float(event['distance']):.17g}",
                "arc_sigma": f"{arc_sigma:.17g}",
                "low_fluctuation": int(arc_sigma <= 1.2),
            }
        )
    return rows


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, object]]) -> None:
    """Write one deterministic tracked table."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    """Promote direct-census summary and selected per-start records."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--summary-output", type=Path, required=True)
    parser.add_argument("--selected-output", type=Path, required=True)
    parser.add_argument("--selected-panel", default="row233_147_B24_C32")
    args = parser.parse_args()

    summary = read_summary(args.summary)
    matches = read_matches(args.checkpoint, panel=args.selected_panel)
    selected = selected_rows(summary, matches, panel=args.selected_panel)
    write_csv(args.summary_output, SUMMARY_FIELDS, summary)
    write_csv(args.selected_output, SELECTED_FIELDS, selected)
    print(args.summary_output)
    print(args.selected_output)


if __name__ == "__main__":
    main()
