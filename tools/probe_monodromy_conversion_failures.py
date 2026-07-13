#!/usr/bin/env python3
"""Audit why terminal-full census rows do not become monodromy comparison rows."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402

CSV_FIELDS = [
    "source",
    "stage",
    "classification",
    "count",
    "sample_g",
    "sample_notes",
]


def _word_from_row(row: dict[str, str]) -> tuple[int, ...] | None:
    raw = row.get("candidate_g") or row.get("g") or row.get("canonical_g")
    if not raw or raw == "[]":
        return None
    try:
        value = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if not isinstance(value, list) or not all(isinstance(item, int) and item >= 0 for item in value):
        return None
    return tuple(value)


def _stage(row: dict[str, str]) -> str:
    return row.get("stage") or row.get("source_stage") or "missing_stage"


def _classify(row: dict[str, str]) -> tuple[str, tuple[int, ...] | None]:
    word = _word_from_row(row)
    stage = _stage(row)
    if word is None:
        if row.get("integer_solution_exists") == "False":
            return "no_integer_solution_or_shift", None
        if row.get("nonnegative_solution_exists") == "False":
            return "no_nonnegative_solution", None
        return "no_complete_gap_word", None

    record = build_record(source="conversion_audit", mode="single", ordinal=1, attempts=1, g=word)
    if record is None:
        if row.get("candidate_positive_multiplier") == "False":
            return "nonpositive_multiplier", word
        if row.get("candidate_primitive") == "False" or stage == "valid_imprimitive":
            return "imprimitive_or_quotient", word
        return "build_record_rejected", word
    if not record.terminal_full_all_active:
        return "not_terminal_full_all_active", word
    if row.get("audit_matches_orientation") == "False":
        return "orientation_mismatch_in_source_row", word
    return "accepted_terminal_full_all_active", word


def _write_summary(
    *,
    output_md: Path,
    output_csv: Path,
    elapsed: float,
    scanned: int,
    grouped: dict[tuple[str, str, str], dict[str, object]],
) -> None:
    by_class = Counter()
    by_source = Counter()
    for (source, _stage, classification), data in grouped.items():
        count = int(data["count"])
        by_class[classification] += count
        by_source[source] += count
    lines = [
        "# Monodromy Conversion Failure Audit",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- scanned rows: `{scanned}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Classification Counts",
        "",
        "```text",
    ]
    for key, value in by_class.most_common():
        lines.append(f"{key}: {value}")
    lines.extend(
        [
            "```",
            "",
            "## Source Counts",
            "",
            "```text",
        ]
    )
    for key, value in by_source.most_common():
        lines.append(f"{key}: {value}")
    lines.extend(
        [
            "```",
            "",
            "## Grouped Rows",
            "",
            "| source | stage | classification | count | sample g |",
            "|---|---|---|---:|---|",
        ]
    )
    for (source, stage, classification), data in sorted(grouped.items()):
        lines.append(
            f"| `{source}` | `{stage}` | `{classification}` | {data['count']} | "
            f"`{data['sample_g']}` |"
        )
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    grouped: dict[tuple[str, str, str], dict[str, object]] = defaultdict(
        lambda: {"count": 0, "sample_g": "", "sample_notes": ""}
    )
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for path in args.input_csv:
            with path.open(newline="") as input_handle:
                reader = csv.DictReader(input_handle)
                for row in reader:
                    scanned += 1
                    classification, word = _classify(row)
                    key = (path.name, _stage(row), classification)
                    data = grouped[key]
                    data["count"] = int(data["count"]) + 1
                    if not data["sample_g"] and word is not None:
                        data["sample_g"] = json.dumps(word)
                    if scanned % args.flush_interval == 0:
                        handle.seek(0)
                        handle.truncate()
                        writer.writeheader()
                        for (source, stage, item_class), item in sorted(grouped.items()):
                            writer.writerow(
                                {
                                    "source": source,
                                    "stage": stage,
                                    "classification": item_class,
                                    "count": item["count"],
                                    "sample_g": item["sample_g"],
                                    "sample_notes": item["sample_notes"],
                                }
                            )
                        handle.flush()
                        print(f"PROGRESS scanned={scanned} groups={len(grouped)}", flush=True)
        handle.seek(0)
        handle.truncate()
        writer.writeheader()
        for (source, stage, item_class), item in sorted(grouped.items()):
            writer.writerow(
                {
                    "source": source,
                    "stage": stage,
                    "classification": item_class,
                    "count": item["count"],
                    "sample_g": item["sample_g"],
                    "sample_notes": item["sample_notes"],
                }
            )
        handle.flush()
    elapsed = time.monotonic() - start
    _write_summary(
        output_md=args.output_md,
        output_csv=args.output_csv,
        elapsed=elapsed,
        scanned=scanned,
        grouped=grouped,
    )
    print("=" * 72, flush=True)
    print(f"Scanned rows: {scanned}", flush=True)
    print(f"Wrote CSV: {args.output_csv}", flush=True)
    print(f"Wrote markdown: {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, action="append", required=True)
    parser.add_argument("--flush-interval", type=int, default=500)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/monodromy_conversion_failures_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/monodromy_conversion_failures_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print("Monodromy conversion failure audit", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run(args)


if __name__ == "__main__":
    main()
