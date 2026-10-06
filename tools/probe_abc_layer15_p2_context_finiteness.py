"""Compact P2 active-context finiteness summary from emitted probe rows."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


DEFAULT_INPUT_ROWS = "working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_20260702_rows.csv"
DEFAULT_OUTPUT_PREFIX = "working_data/abc_layer15_p2/abc_layer15_p2_context_finiteness_20260702"


def jsonish(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def append_csv_rows(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-rows", type=Path, default=Path(DEFAULT_INPUT_ROWS))
    parser.add_argument("--output-prefix", type=Path, default=Path(DEFAULT_OUTPUT_PREFIX))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    with args.input_rows.open(newline="") as handle:
        rows = list(csv.DictReader(handle))

    word_summary: dict[tuple[str, str, str], dict[str, object]] = {}
    fine_summary: dict[tuple[str, str, str, str, str], dict[str, object]] = {}
    for row in rows:
        coarse_key = (row["parent_P"], row["delta"], row["local_word"])
        word_summary.setdefault(
            coarse_key,
            {
                "parent_P": row["parent_P"],
                "parent_J": row["parent_J"],
                "delta": row["delta"],
                "local_word": row["local_word"],
                "row_count": 0,
                "first_k": int(row["k"]),
                "last_k": int(row["k"]),
                "branch_labels": set(),
                "sample_labels": set(),
            },
        )
        coarse = word_summary[coarse_key]
        coarse["row_count"] = int(coarse["row_count"]) + 1
        coarse["first_k"] = min(int(coarse["first_k"]), int(row["k"]))
        coarse["last_k"] = max(int(coarse["last_k"]), int(row["k"]))
        coarse["branch_labels"].add(row["branch_label"])
        coarse["sample_labels"].add(row["active_sample_label"])

        fine_key = (
            row["parent_P"],
            row["delta"],
            row["local_word"],
            row["branch_label"],
            row["active_sample_label"],
        )
        fine_summary.setdefault(
            fine_key,
            {
                "parent_P": row["parent_P"],
                "parent_J": row["parent_J"],
                "delta": row["delta"],
                "local_word": row["local_word"],
                "branch_label": row["branch_label"],
                "active_sample_label": row["active_sample_label"],
                "active_sample_family_set": set(),
                "row_count": 0,
                "first_k": int(row["k"]),
                "last_k": int(row["k"]),
            },
        )
        fine = fine_summary[fine_key]
        fine["row_count"] = int(fine["row_count"]) + 1
        fine["first_k"] = min(int(fine["first_k"]), int(row["k"]))
        fine["last_k"] = max(int(fine["last_k"]), int(row["k"]))
        fine["active_sample_family_set"].add(row["active_sample_family"])

    coarse_rows = []
    for item in word_summary.values():
        coarse_rows.append(
            {
                "parent_P": item["parent_P"],
                "parent_J": item["parent_J"],
                "delta": item["delta"],
                "local_word": item["local_word"],
                "row_count": item["row_count"],
                "first_k": item["first_k"],
                "last_k": item["last_k"],
                "branch_labels": jsonish(sorted(item["branch_labels"])),
                "sample_labels": jsonish(sorted(item["sample_labels"])),
            }
        )
    coarse_rows.sort(key=lambda row: (int(row["parent_P"]), int(row["delta"]), row["local_word"]))

    fine_rows = []
    for item in fine_summary.values():
        fine_rows.append(
            {
                "parent_P": item["parent_P"],
                "parent_J": item["parent_J"],
                "delta": item["delta"],
                "local_word": item["local_word"],
                "branch_label": item["branch_label"],
                "active_sample_label": item["active_sample_label"],
                "active_sample_families": jsonish(sorted(item["active_sample_family_set"])),
                "row_count": item["row_count"],
                "first_k": item["first_k"],
                "last_k": item["last_k"],
            }
        )
    fine_rows.sort(
        key=lambda row: (
            int(row["parent_P"]),
            int(row["delta"]),
            row["local_word"],
            row["branch_label"],
            row["active_sample_label"],
        )
    )

    coarse_path = args.output_prefix.parent / f"{args.output_prefix.name}_coarse.csv"
    fine_path = args.output_prefix.parent / f"{args.output_prefix.name}_fine.csv"
    append_csv_rows(coarse_path, coarse_rows)
    append_csv_rows(fine_path, fine_rows)
    print(f"coarse_written={coarse_path}")
    print(f"fine_written={fine_path}")
    print(f"coarse_rows={len(coarse_rows)}")
    print(f"fine_rows={len(fine_rows)}")


if __name__ == "__main__":
    main()
