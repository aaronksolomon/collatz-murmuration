#!/usr/bin/env python3
"""Normalize every stored rank-three omitted-edge defect via SZA-R11."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_sza_adaptive_windows import compose_block, parse_arcs

FIELDS = (
    "input_ordinal",
    "n",
    "u",
    "central_arc",
    "omitted_arc",
    "central_amplitude",
    "backward_amplitude",
    "forward_amplitude",
    "closure_defect",
    "window_dyadic",
    "normalized_holonomy",
    "rooted_holonomy",
    "identity_valid",
    "unit_gcd_denominator",
    "holonomy_gcd_denominator",
    "holonomy_additive_order",
)


def normalize_candidate(candidate: dict[str, str], source: dict[str, str]) -> dict[str, int]:
    arcs = parse_arcs(source["arcs"])
    if len(arcs) != 3:
        raise ValueError("normalization requires a rank-three circuit")
    central = int(candidate["central_arc"])
    incoming = arcs[(central - 1) % 3]
    outgoing = arcs[central]
    defect = int(candidate["closure_defect"])
    window_dyadic = incoming.dyadic * outgoing.dyadic
    normalized = window_dyadic * defect
    full = compose_block(arcs, central - 1, 3, index=central - 1)
    denominator = int(source["denominator"])
    rooted = denominator * int(candidate["backward_amplitude"]) - full.source
    divisor = math.gcd(denominator, rooted)
    return {
        "window_dyadic": window_dyadic,
        "normalized_holonomy": normalized,
        "rooted_holonomy": rooted,
        "identity_valid": int(normalized == rooted),
        "unit_gcd_denominator": math.gcd(window_dyadic, denominator),
        "holonomy_gcd_denominator": divisor,
        "holonomy_additive_order": denominator // divisor,
    }


def run_probe(
    *,
    bridge_paths: list[Path],
    candidate_paths: list[Path],
    output_prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    output_path = output_prefix.with_name(output_prefix.name + "_candidates.csv")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (output_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    sources = {}
    for path in bridge_paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if int(row["top_rank"]) == 3:
                    sources[(int(row["n"]), int(row["u"]), int(row["ordinal"]))] = row
    metadata: dict[str, object] = {
        "status": "running / partial",
        "candidates": 0,
        "identity_failures": 0,
        "zero_holonomies": 0,
        "gcd_histogram": {},
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    gcds: Counter[int] = Counter()
    with output_path.open("x", newline="") as output_handle:
        writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
        writer.writeheader()
        output_handle.flush()
        for candidate_path in candidate_paths:
            with candidate_path.open(newline="") as handle:
                for row in csv.DictReader(handle):
                    key = (int(row["n"]), int(row["u"]), int(row["input_ordinal"]))
                    normalized = normalize_candidate(row, sources[key])
                    writer.writerow({**{field: row[field] for field in FIELDS if field in row}, **normalized})
                    metadata["candidates"] = int(metadata["candidates"]) + 1
                    metadata["identity_failures"] = int(metadata["identity_failures"]) + (
                        1 - normalized["identity_valid"]
                    )
                    metadata["zero_holonomies"] = int(metadata["zero_holonomies"]) + int(
                        normalized["rooted_holonomy"] == 0
                    )
                    gcds[normalized["holonomy_gcd_denominator"]] += 1
                    if int(metadata["candidates"]) % 500 == 0:
                        output_handle.flush()
                        metadata["gcd_histogram"] = dict(sorted(gcds.items()))
                        checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
                        print(f"[progress] candidates={metadata['candidates']}", flush=True)
    metadata["status"] = "complete"
    metadata["gcd_histogram"] = dict(sorted(gcds.items()))
    metadata["completed_unix"] = time.time()
    checkpoint_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    summary_path.write_text(
        "\n".join(
            [
                "# SZA Rank-Three Normalized Holonomy",
                "",
                "Date: 2026-08-09  ",
                "Status: completed finite probe outcome; no interpretation",
                "",
                f"- candidates: `{metadata['candidates']}`",
                f"- identity failures: `{metadata['identity_failures']}`",
                f"- zero holonomies: `{metadata['zero_holonomies']}`",
                f"- gcd histogram: `{json.dumps(metadata['gcd_histogram'])}`",
                f"- records: `{output_path}`",
                f"- checkpoint: `{checkpoint_path}`",
                f"- log: `{log_path}`",
                f"- command: `{command}`",
                f"- detached session: `{session_name}`",
            ]
        )
        + "\n"
    )
    print(f"[done] candidates={metadata['candidates']} failures={metadata['identity_failures']}", flush=True)
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bridges", action="append", type=Path, required=True)
    parser.add_argument("--candidates", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        bridge_paths=args.bridges,
        candidate_paths=args.candidates,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
