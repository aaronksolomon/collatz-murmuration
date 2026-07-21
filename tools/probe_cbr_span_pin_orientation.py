#!/usr/bin/env python3
"""Refine failed rearranged CBR span-pin gaps using actual Knight positions."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_cbr_span_pin import (  # noqa: E402
    actual_orientation_gap_polynomial,
    certify_polynomial_sign,
    reconstruct_heights,
)

CASE_FIELDS = (
    "panel",
    "ordinal",
    "n",
    "u",
    "M_height",
    "K",
    "rearranged_gap_sign",
    "rearranged_normalized_gap",
    "actual_gap_sign",
    "actual_gap_lower",
    "actual_gap_upper",
    "actual_gap_midpoint",
    "actual_normalized_gap",
    "orientation_gain",
    "orientation_rescues_rearrangement",
)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(metadata: dict[str, object]) -> str:
    signs = dict(metadata.get("actual_gap_sign_counts", {}))
    return rf"""# CBR Actual-Orientation Span–Pin Refinement

Date: 2026-07-20  
Status: {metadata["status"]}

- rearrangement failures tested: `{metadata["cases"]}`
- actual-orientation positive: `{signs.get("positive", 0)}`
- actual-orientation zero: `{signs.get("zero", 0)}`
- actual-orientation negative: `{signs.get("negative", 0)}`
- actual-orientation uncertain: `{signs.get("uncertain", 0)}`
- rescued by actual orientation: `{metadata["rescued"]}`
- verification failures: `{metadata["failures"]}`
- cases: [`{Path(str(metadata["case_path"])).name}`]({Path(str(metadata["case_path"])).name})
- witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
- status check: `screen -ls | rg {metadata["session_name"]}`

Every sign uses exact reduction modulo $\alpha^u-2$ and certified
directed-rounding evaluation at the exact positive root.
"""


def run_probe(  # noqa: C901
    *,
    span_pin_prefix: Path,
    structure_prefix: Path,
    output_prefix: Path,
    session_name: str,
    command: str,
) -> dict[str, object]:
    """Evaluate actual-orientation gaps on every rearrangement failure."""
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    case_path = output_prefix.with_name(output_prefix.name + "_cases.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (case_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    bridge_path = span_pin_prefix.with_name(span_pin_prefix.name + "_bridges.csv")
    edge_path = span_pin_prefix.with_name(span_pin_prefix.name + "_edges.csv")
    chord_path = structure_prefix.with_name(structure_prefix.name + "_chords.jsonl")
    selected: dict[tuple[str, str], dict[str, str]] = {}
    with bridge_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["target_gap_sign"] != "positive":
                selected[(row["panel"], row["ordinal"])] = row
    edge_rows: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    with edge_path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            key = (row["panel"], row["ordinal"])
            if key in selected:
                edge_rows[key].append(row)

    metadata: dict[str, object] = {
        "status": "running",
        "span_pin_prefix": str(span_pin_prefix),
        "structure_prefix": str(structure_prefix),
        "cases": 0,
        "rescued": 0,
        "failures": 0,
        "case_path": str(case_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    signs: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["actual_gap_sign_counts"] = dict(signs)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    with (
        case_path.open("w", newline="", encoding="utf-8") as case_handle,
        witness_path.open("w", encoding="utf-8") as witness_handle,
        chord_path.open(encoding="utf-8") as chord_handle,
    ):
        writer = csv.DictWriter(case_handle, fieldnames=CASE_FIELDS)
        writer.writeheader()
        checkpoint()
        try:
            for line in chord_handle:
                chord_record = json.loads(line)
                key = (str(chord_record["panel"]), str(chord_record["ordinal"]))
                bridge = selected.get(key)
                if bridge is None:
                    continue
                edges = edge_rows[key]
                n = int(bridge["n"])
                u = int(bridge["u"])
                M = int(bridge["M_height"])
                pins = tuple(int(row["mu_i"]) for row in edges)
                spans = tuple(int(row["m_i"]) for row in edges)
                sigmas = tuple(int(row["sigma_i"]) for row in edges)
                heights = reconstruct_heights(chord_record["chords"], u=u)
                coefficients = actual_orientation_gap_polynomial(
                    pins=pins,
                    spans=spans,
                    sigmas=sigmas,
                    heights=heights,
                    n=n,
                    u=u,
                    M=M,
                )
                sign, lower, upper = certify_polynomial_sign(coefficients, u=u)
                with localcontext() as context:
                    context.prec = 70
                    midpoint = (lower + upper) / 2
                    rhs = Decimal(bridge["target_rhs"])
                    normalized = midpoint / rhs
                    rearranged = Decimal(bridge["target_gap_midpoint"])
                    gain = (midpoint - rearranged) / rhs
                rescued = bridge["target_gap_sign"] in {"negative", "zero"} and sign == "positive"
                checks_ok = sign != "uncertain"
                row = {
                    "panel": key[0],
                    "ordinal": key[1],
                    "n": n,
                    "u": u,
                    "M_height": M,
                    "K": bridge["K"],
                    "rearranged_gap_sign": bridge["target_gap_sign"],
                    "rearranged_normalized_gap": bridge["normalized_target_gap"],
                    "actual_gap_sign": sign,
                    "actual_gap_lower": str(lower),
                    "actual_gap_upper": str(upper),
                    "actual_gap_midpoint": str(midpoint),
                    "actual_normalized_gap": str(normalized),
                    "orientation_gain": str(gain),
                    "orientation_rescues_rearrangement": int(rescued),
                }
                writer.writerow(row)
                case_handle.flush()
                if sign != "positive":
                    witness_handle.write(json.dumps(row, separators=(",", ":")) + "\n")
                    witness_handle.flush()
                metadata["cases"] = int(metadata["cases"]) + 1
                metadata["rescued"] = int(metadata["rescued"]) + int(rescued)
                signs[sign] += 1
                if not checks_ok:
                    metadata["failures"] = int(metadata["failures"]) + 1
                checkpoint()
                print(
                    f"[progress] cases={metadata['cases']} signs={dict(signs)} "
                    f"rescued={metadata['rescued']} failures={metadata['failures']}",
                    flush=True,
                )
        except BaseException:
            metadata["status"] = "partial interrupted"
            metadata["finished_unix"] = time.time()
            checkpoint()
            raise

    metadata["status"] = "complete exact derived computation"
    metadata["finished_unix"] = time.time()
    metadata["elapsed_seconds"] = float(metadata["finished_unix"]) - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[summary] cases={metadata['cases']} signs={dict(signs)} rescued={metadata['rescued']} "
        f"failures={metadata['failures']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def main() -> None:
    """Run the actual-orientation refinement."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span-pin-prefix", required=True, type=Path)
    parser.add_argument("--structure-prefix", required=True, type=Path)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--session-name", default="direct")
    args = parser.parse_args()
    command = (
        "tools/probe_cbr_span_pin_orientation.py "
        f"--span-pin-prefix {args.span_pin_prefix} "
        f"--structure-prefix {args.structure_prefix} "
        f"--output-prefix {args.output_prefix} "
        f"--session-name {args.session_name}"
    )
    run_probe(
        span_pin_prefix=args.span_pin_prefix,
        structure_prefix=args.structure_prefix,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=command,
    )


if __name__ == "__main__":
    main()
