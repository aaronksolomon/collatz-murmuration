#!/usr/bin/env python3
"""Audit exact prefix and binary-geometry confounders of the EIS v2 arc signal."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_critical_types import critical_type, row_parameters
from tools.probe_eis_valuation_topology import (
    PAIR_LABELS,
    file_identity,
    label_symmetry_distribution,
    upper_tail,
)

TRIPLE_SHA256 = "dd6f923e97466995c5904bd36c37e93934d150e06943d246d4425cfa880cb629"
TRIPLE_RECORDS = 54
PAIR_SHA256 = "18b9997f5a874c16e7f6bb0052901fb020edfbe3092c62689073719955db9e5c"
PAIR_RECORDS = 3_622
PAIR_OCCURRENCES = 162
RAW_OBSERVED = 35
RAW_TAIL = (381087957056293315220121, 58149737003040059690390169)
SCHEMA_VERSION = 1


@dataclass(frozen=True)
class OutputPaths:
    """Durable output paths for one confounder audit."""

    triples: Path
    controls: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return self.triples, self.controls, self.rows, self.events, self.checkpoint, self.summary


def output_paths(prefix: Path) -> OutputPaths:
    """Return all paths derived from ``prefix``."""
    return OutputPaths(
        triples=prefix.with_name(prefix.name + "-triples.jsonl"),
        controls=prefix.with_name(prefix.name + "-controls.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def critical_type_from_word(word: str, n: int, threshold: int) -> tuple[int, int, int]:
    """Return the independently reconstructed first critical type of ``word``."""
    positions = tuple(index for index, bit in enumerate(word) if bit == "1")
    if any(bit not in {"0", "1"} for bit in word) or len(word) != n:
        raise ValueError("word is not a length-n binary word")
    return critical_type(positions, n, threshold)


def metric_winners(values: dict[str, int], direction: str) -> tuple[str, ...]:
    """Return all minimizing or maximizing pair labels."""
    if direction == "max":
        target = max(values.values())
    elif direction == "min":
        target = min(values.values())
    else:
        raise ValueError("direction must be min or max")
    return tuple(label for label in PAIR_LABELS if values[label] == target)


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def checkpoint(
    path: Path,
    *,
    status: str,
    processed: int,
    pair_occurrences: int,
    command: str,
    session_name: str,
) -> None:
    """Write an atomic progress checkpoint."""
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "processed_triples": processed,
            "pair_occurrences": pair_occurrences,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _load_pairs(path: Path) -> dict[int, dict[str, object]]:
    pairs: dict[int, dict[str, object]] = {}
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            pair_id = int(record["pair_id"])
            if pair_id in pairs:
                raise ArithmeticError("duplicate pair identifier")
            pairs[pair_id] = record
    return pairs


def _pair_metrics(
    triple: dict[str, object], pairs: dict[int, dict[str, object]], critical_k: int
) -> dict[str, dict[str, object]]:
    """Collect and validate the complete pair metrics for one triple."""
    root_ids = set(str(value) for value in triple["root_ids"])
    result: dict[str, dict[str, object]] = {}
    for label in PAIR_LABELS:
        pair = pairs[int(triple["pair_ids"][label])]
        endpoints = {str(pair["left_id"]), str(pair["right_id"])}
        if not endpoints.issubset(root_ids) or len(endpoints) != 2:
            raise ArithmeticError("pair endpoints do not reconcile with triple")
        if tuple(int(pair[key]) for key in ("n", "u", "D", "residue")) != tuple(
            int(triple[key]) for key in ("n", "u", "D", "residue")
        ):
            raise ArithmeticError("pair context does not reconcile with triple")
        lcp = int(pair["lcp"])
        lcs = int(pair["lcs"])
        common_arc = int(pair["longest_common_cyclic_arc"])
        capped_prefix = min(lcp, critical_k)
        if min(int(triple["v2"][label]), critical_k) != capped_prefix:
            raise ArithmeticError("capped dyadic-prefix identity failed")
        prefix_equal = str(pair["left_word"])[:critical_k] == str(pair["right_word"])[:critical_k]
        if bool(pair["critical_prefix_equal"]) != prefix_equal:
            raise ArithmeticError("stored critical-prefix equality failed")
        prefix_residual = common_arc - capped_prefix
        edge_residual = common_arc - max(lcp, lcs)
        if prefix_residual < 0 or edge_residual < 0:
            raise ArithmeticError("cyclic common arc is shorter than rooted agreement")
        result[label] = {
            "pair_id": int(pair["pair_id"]),
            "lcp": lcp,
            "lcs": lcs,
            "capped_prefix": capped_prefix,
            "common_arc": common_arc,
            "prefix_residual": prefix_residual,
            "edge_residual": edge_residual,
            "hamming_support": int(pair["hamming_support"]),
            "support_runs": int(pair["support_runs"]),
            "difference_period": int(pair["difference_period"]),
            "critical_prefix_equal": bool(pair["critical_prefix_equal"]),
            "critical_suffix_equal": bool(pair["critical_suffix_equal"]),
        }
    return result


def _root_words(triple: dict[str, object], pairs: dict[int, dict[str, object]]) -> dict[str, str]:
    """Recover and reconcile all three root words from pair records."""
    root_ids = set(str(value) for value in triple["root_ids"])
    words: dict[str, str] = {}
    for pair_id in triple["pair_ids"].values():
        pair = pairs[int(pair_id)]
        for side in ("left", "right"):
            identity, word = str(pair[f"{side}_id"]), str(pair[f"{side}_word"])
            if identity not in root_ids:
                raise ArithmeticError("pair root is absent from triple")
            previous = words.setdefault(identity, word)
            if previous != word:
                raise ArithmeticError("root word is inconsistent across pair records")
    if set(words) != root_ids:
        raise ArithmeticError("triple words are incomplete")
    return words


def analyze_triple(triple: dict[str, object], pairs: dict[int, dict[str, object]]) -> dict[str, object]:
    """Return one fully reconciled confounder record."""
    n, u = int(triple["n"]), int(triple["u"])
    _, determinant, threshold = row_parameters(n, u)
    if determinant != int(triple["D"]):
        raise ArithmeticError("row determinant mismatch")
    words = _root_words(triple, pairs)
    critical_types = {critical_type_from_word(word, n, threshold) for word in words.values()}
    if len(critical_types) != 1:
        raise ArithmeticError("triple does not have one reconstructed critical type")
    sigma, critical_k, critical_weight = next(iter(critical_types))
    metrics = _pair_metrics(triple, pairs, critical_k)
    capped = {label: int(metrics[label]["capped_prefix"]) for label in PAIR_LABELS}
    close_label = str(triple["v2_signature"])
    if metric_winners(capped, "max") != (close_label,):
        raise ArithmeticError("dyadic close pair is not the unique capped-prefix maximizer")

    definitions = {
        "raw_common_max": ("common_arc", "max"),
        "prefix_residual_max": ("prefix_residual", "max"),
        "edge_residual_max": ("edge_residual", "max"),
        "hamming_min": ("hamming_support", "min"),
        "support_runs_min": ("support_runs", "min"),
        "period_min": ("difference_period", "min"),
    }
    winners = {
        name: metric_winners({label: int(metrics[label][field]) for label in PAIR_LABELS}, direction)
        for name, (field, direction) in definitions.items()
    }
    return {
        "schema_version": SCHEMA_VERSION,
        "triple_id": int(triple["triple_id"]),
        "n": n,
        "u": u,
        "D": determinant,
        "residue": int(triple["residue"]),
        "root_ids": sorted(words),
        "critical_sigma": sigma,
        "critical_k": critical_k,
        "critical_weight": critical_weight,
        "v2_close_pair": close_label,
        "pair_metrics": metrics,
        "winners": {name: list(labels) for name, labels in winners.items()},
        "success": {name: close_label in labels for name, labels in winners.items()},
    }


def _control_rows(records: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    roles = {
        "raw_common_max": "benchmark",
        "prefix_residual_max": "residual",
        "edge_residual_max": "residual",
        "hamming_min": "explanatory",
        "support_runs_min": "explanatory",
        "period_min": "explanatory",
    }
    rows = []
    for name, role in roles.items():
        observed = sum(bool(record["success"][name]) for record in records)
        favorable = [len(record["winners"][name]) for record in records]
        distribution = label_symmetry_distribution(favorable)
        numerator, denominator = upper_tail(distribution, observed)
        rows.append(
            {
                "schema_version": SCHEMA_VERSION,
                "coordinate": name,
                "role": role,
                "observed": observed,
                "population": len(records),
                "tie_triples": sum(value > 1 for value in favorable),
                "tail_numerator": numerator,
                "tail_denominator": denominator,
                "tail_probability": numerator / denominator,
                "flagged": role == "residual" and 40 * numerator < denominator,
                "universal": observed == len(records),
            }
        )
    raw = rows[0]
    if int(raw["observed"]) != RAW_OBSERVED or (int(raw["tail_numerator"]), int(raw["tail_denominator"])) != RAW_TAIL:
        raise ArithmeticError("raw cyclic-arc benchmark did not reproduce")
    return rows


def _write_tables(
    paths: OutputPaths,
    records: Sequence[dict[str, object]],
    controls: Sequence[dict[str, object]],
) -> None:
    with paths.controls.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(controls[0]))
        writer.writeheader()
        writer.writerows(controls)
    by_row: dict[tuple[int, int, int], list[dict[str, object]]] = defaultdict(list)
    for record in records:
        by_row[(int(record["n"]), int(record["u"]), int(record["D"]))].append(record)
    fields = (
        "schema_version",
        "n",
        "u",
        "D",
        "triples",
        "raw_common_max",
        "prefix_residual_max",
        "edge_residual_max",
        "hamming_min",
        "support_runs_min",
        "period_min",
    )
    with paths.rows.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for (n, u, determinant), row_records in sorted(by_row.items()):
            writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": n,
                    "u": u,
                    "D": determinant,
                    "triples": len(row_records),
                    **{name: sum(bool(record["success"][name]) for record in row_records) for name in fields[5:]},
                }
            )


def _summary_text(
    *,
    status: str,
    triple_path: Path,
    pair_path: Path,
    records: Sequence[dict[str, object]],
    controls: Sequence[dict[str, object]],
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    residual_flags = [str(row["coordinate"]) for row in controls if row["flagged"]]
    classification = "residual_survives" if residual_flags else "absorbed_on_pinned_control"
    return f"""# EIS Dyadic–Arc Confounder Audit 01 — Operational Manifest

Status: {status}

## Inputs

- `{triple_path}` — SHA-256 `{TRIPLE_SHA256}`, {TRIPLE_RECORDS} records
- `{pair_path}` — SHA-256 `{PAIR_SHA256}`, {PAIR_RECORDS} records

## Exact Domain And Counters

- accepted triples: {len(records)}
- pair occurrences: {3 * len(records)}
- preregistered residual classification: `{classification}`
- flagged residuals: {", ".join(residual_flags) if residual_flags else "none"}

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- triple witnesses: `{paths.triples}`
- exact controls: `{paths.controls}`
- row table: `{paths.rows}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This is an exact finite nonzero-fiber confounder audit. It supplies no zero
triple, positive orbit-state conclusion, asymptotic law, or cycle exclusion.
"""


def run_probe(
    *,
    triple_path: Path,
    pair_path: Path,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the pinned dyadic--arc confounder audit."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    if file_identity(triple_path) != (TRIPLE_SHA256, TRIPLE_RECORDS):
        raise ArithmeticError("triple input identity mismatch")
    if file_identity(pair_path) != (PAIR_SHA256, PAIR_RECORDS):
        raise ArithmeticError("pair input identity mismatch")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    pairs = _load_pairs(pair_path)
    records: list[dict[str, object]] = []
    processed = 0
    status = "running"
    print(f"[start] triples={TRIPLE_RECORDS} pair_records={PAIR_RECORDS}", file=out, flush=True)
    with (
        paths.triples.open("x", encoding="utf-8") as triple_out,
        paths.events.open("x", encoding="utf-8") as event_out,
    ):
        try:
            _write_json_line(event_out, {"event": "start", "time": time.time(), "command": command})
            event_out.flush()
            with triple_path.open(encoding="utf-8") as handle:
                for line in handle:
                    record = analyze_triple(json.loads(line), pairs)
                    records.append(record)
                    processed += 1
                    _write_json_line(triple_out, record)
                    triple_out.flush()
                    checkpoint(
                        paths.checkpoint,
                        status="running",
                        processed=processed,
                        pair_occurrences=3 * processed,
                        command=command,
                        session_name=session_name,
                    )
                    if processed % 10 == 0:
                        print(f"[progress] triples={processed}/{TRIPLE_RECORDS}", file=out, flush=True)
            if processed != TRIPLE_RECORDS or 3 * processed != PAIR_OCCURRENCES:
                raise ArithmeticError("population counters did not reconcile")
            controls = _control_rows(records)
            _write_tables(paths, records, controls)
            status = "complete"
            _write_json_line(
                event_out,
                {
                    "event": "complete",
                    "time": time.time(),
                    "triples": processed,
                    "flagged_residuals": [row["coordinate"] for row in controls if row["flagged"]],
                },
            )
            event_out.flush()
            checkpoint(
                paths.checkpoint,
                status=status,
                processed=processed,
                pair_occurrences=3 * processed,
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            status = "failed"
            _write_json_line(event_out, {"event": "failure", "time": time.time(), "error": repr(error)})
            event_out.flush()
            checkpoint(
                paths.checkpoint,
                status=status,
                processed=processed,
                pair_occurrences=3 * processed,
                command=command,
                session_name=session_name,
            )
            raise
    paths.summary.write_text(
        _summary_text(
            status=status,
            triple_path=triple_path,
            pair_path=pair_path,
            records=records,
            controls=controls,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    flags = [row["coordinate"] for row in controls if row["flagged"]]
    print(f"[complete] triples={processed} residual_flags={flags}", file=out, flush=True)
    return {"status": status, "triples": processed, "flagged_residuals": flags}


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--triples", type=Path, required=True)
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_v2arc_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    args = build_parser().parse_args(argv)
    run_probe(
        triple_path=args.triples,
        pair_path=args.pairs,
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
