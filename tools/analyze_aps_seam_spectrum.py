#!/usr/bin/env python3
"""Extract the exact seam-charge spectrum of completed APS lift censuses.

The input CSVs already contain canonical coupled quantizer mismatches.  This
post-processor finds a canonical longest zero corridor, computes its APS-R20
charge and APS-R23 class order, and streams every unit-charge or minimum-rank
adversary.  Histograms, row counters, current extrema, and enough source
metadata to interpret an interrupted scan are checkpointed throughout.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments

REQUIRED_FIELDS = {
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "quantizer_mismatch",
}

CANDIDATE_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "quantizer_mismatch",
    "support_size",
    "norm_infinity",
    "zero_corridor_start",
    "zero_corridor_length",
    "active_span",
    "seam_charge",
    "charge_gcd",
    "class_order",
    "full_order",
    "canonical_active_word",
    "candidate_reasons",
]

ROW_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "lifts_scanned",
    "zero_corridor_lifts",
    "unit_charge_lifts",
    "full_order_lifts",
    "minimum_support",
    "minimum_active_span",
    "minimum_norm_infinity",
    "minimum_abs_charge",
]


@dataclass(frozen=True)
class SeamData:
    """Exact charge and compact-geometry data for one mismatch."""

    support_size: int
    norm_infinity: int
    corridor_start: int
    corridor_length: int
    active_span: int
    charge: int | None
    charge_gcd: int
    class_order: int
    canonical_active_word: tuple[int, ...]


@dataclass
class RowState:
    """Streaming counters and extrema for one source row."""

    source_csv: str
    n: int
    u: int
    z: int
    denominator: int
    lifts: int = 0
    corridors: int = 0
    unit_charge: int = 0
    full_order: int = 0
    minimum_support: int | None = None
    minimum_span: int | None = None
    minimum_norm: int | None = None
    minimum_abs_charge: int | None = None
    histograms: dict[str, Counter[int]] = field(
        default_factory=lambda: {
            "support": Counter(),
            "active_span": Counter(),
            "norm_infinity": Counter(),
            "abs_charge_bucket": Counter(),
            "charge_gcd": Counter(),
        }
    )


def longest_zero_corridor(values: Sequence[int]) -> tuple[int, int]:
    """Return the canonical ``(start, length)`` of a longest cyclic zero run."""
    size = len(values)
    if size == 0:
        raise ValueError("mismatch must be nonempty")
    if all(value == 0 for value in values):
        return 0, size
    candidates: list[tuple[int, int]] = []
    for start, value in enumerate(values):
        if value != 0 or values[(start - 1) % size] == 0:
            continue
        length = 0
        while length < size and values[(start + length) % size] == 0:
            length += 1
        candidates.append((start, length))
    if not candidates:
        return 0, 0
    maximum = max(length for _, length in candidates)
    return min(start for start, length in candidates if length == maximum), maximum


def canonical_active_word(values: Sequence[int], corridor_start: int, corridor_length: int) -> tuple[int, ...]:
    """Return the active complement, canonical up to global sign."""
    size = len(values)
    if corridor_length == size:
        return ()
    seam_start = (corridor_start + corridor_length) % size
    word = tuple(values[(seam_start + offset) % size] for offset in range(size - corridor_length))
    if not word:
        return ()
    negated = tuple(-value for value in word)
    return min(word, negated)


def charge_bucket(value: int | None) -> int:
    """Return a stable dyadic magnitude bucket; ``-1`` means no zero corridor."""
    if value is None:
        return -1
    magnitude = abs(value)
    if magnitude <= 1:
        return magnitude
    return 1 << (magnitude.bit_length() - 1)


def seam_data(values: Sequence[int], increments: Sequence[int], denominator: int) -> SeamData:
    """Compute the APS-R20 charge and APS-R23 class order exactly."""
    if len(values) != len(increments) or not values:
        raise ValueError("mismatch and increments must have equal positive length")
    mismatch = tuple(int(value) for value in values)
    support = sum(value != 0 for value in mismatch)
    norm = max(map(abs, mismatch))
    corridor_start, corridor_length = longest_zero_corridor(mismatch)
    characters = all_transfer_characters(mismatch, increments, denominator)
    charge: int | None = None
    if corridor_length:
        binary_exponent = sum(
            increments[(corridor_start + offset) % len(increments)] + 1 for offset in range(corridor_length)
        )
        charge, remainder = divmod(characters[corridor_start], 1 << binary_exponent)
        if remainder:
            raise ArithmeticError("zero-corridor character is not divisible by its binary contraction")
    representative = characters[corridor_start] if corridor_length else characters[0]
    divisor = math.gcd(denominator, charge if charge is not None else representative)
    return SeamData(
        support_size=support,
        norm_infinity=norm,
        corridor_start=corridor_start,
        corridor_length=corridor_length,
        active_span=len(mismatch) - corridor_length,
        charge=charge,
        charge_gcd=divisor,
        class_order=denominator // divisor,
        canonical_active_word=canonical_active_word(mismatch, corridor_start, corridor_length),
    )


def _minimum(current: int | None, value: int) -> int:
    return value if current is None else min(current, value)


def _update_row(row: RowState, data: SeamData) -> None:
    row.lifts += 1
    row.corridors += int(data.corridor_length > 0)
    row.unit_charge += int(data.charge is not None and abs(data.charge) == 1)
    row.full_order += int(data.class_order == row.denominator)
    row.minimum_support = _minimum(row.minimum_support, data.support_size)
    row.minimum_span = _minimum(row.minimum_span, data.active_span)
    row.minimum_norm = _minimum(row.minimum_norm, data.norm_infinity)
    if data.charge is not None:
        row.minimum_abs_charge = _minimum(row.minimum_abs_charge, abs(data.charge))
    row.histograms["support"][data.support_size] += 1
    row.histograms["active_span"][data.active_span] += 1
    row.histograms["norm_infinity"][data.norm_infinity] += 1
    row.histograms["abs_charge_bucket"][charge_bucket(data.charge)] += 1
    row.histograms["charge_gcd"][data.charge_gcd] += 1


def _row_record(row: RowState) -> dict[str, object]:
    return {
        "source_csv": row.source_csv,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "lifts_scanned": row.lifts,
        "zero_corridor_lifts": row.corridors,
        "unit_charge_lifts": row.unit_charge,
        "full_order_lifts": row.full_order,
        "minimum_support": row.minimum_support,
        "minimum_active_span": row.minimum_span,
        "minimum_norm_infinity": row.minimum_norm,
        "minimum_abs_charge": row.minimum_abs_charge,
    }


def _checkpoint_row(row: RowState | None) -> dict[str, object] | None:
    if row is None:
        return None
    return {**_row_record(row), "histograms": {name: dict(values) for name, values in row.histograms.items()}}


def _write_checkpoint(path: Path, status: str, counters: dict[str, int], row: RowState | None) -> None:
    path.write_text(
        json.dumps({"status": status, "counters": counters, "current_row": _checkpoint_row(row)}, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_summary(path: Path, status: str, counters: dict[str, int], rows: Sequence[dict[str, object]]) -> None:
    lines = [
        "# APS Coupled Seam-Spectrum Analysis",
        "",
        f"Status: {status}",
        "",
        "Exact post-processing of completed canonical coupled-mismatch censuses.",
        "No claim is made outside the input CSV domains.",
        "",
        f"- lifts scanned: `{counters['lifts']}`",
        f"- completed rows: `{counters['rows']}`",
        f"- streamed adversarial candidates: `{counters['candidates']}`",
        "",
        "| $(u,z)$ | lifts | unit charge | full order | min support | min span | min norm | min $|h_I|$ |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| $({row['u']},{row['z']})$ | {row['lifts_scanned']} | {row['unit_charge_lifts']} | "
            f"{row['full_order_lifts']} | {row['minimum_support']} | {row['minimum_active_span']} | "
            f"{row['minimum_norm_infinity']} | {row['minimum_abs_charge']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _candidate_reasons(
    data: SeamData,
    row: RowState,
    rank_threshold: int,
    charge_threshold: int,
) -> tuple[str, ...]:
    reasons = []
    if data.charge is not None and abs(data.charge) <= charge_threshold:
        reasons.append("small_charge")
        if abs(data.charge) == 1:
            reasons.append("unit_charge")
    if data.support_size <= rank_threshold:
        reasons.append("low_support")
    if data.active_span <= rank_threshold + 1:
        reasons.append("short_seam")
    if row.minimum_support is None or data.support_size < row.minimum_support:
        reasons.append("new_minimum_support")
    if row.minimum_span is None or data.active_span < row.minimum_span:
        reasons.append("new_minimum_active_span")
    if row.minimum_norm is None or data.norm_infinity < row.minimum_norm:
        reasons.append("new_minimum_norm")
    if data.charge is not None and (
        row.minimum_abs_charge is None or abs(data.charge) < row.minimum_abs_charge
    ):
        reasons.append("new_minimum_abs_charge")
    return tuple(reasons)


def run_analysis(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, int]:  # noqa: C901
    """Scan input lift CSVs and stream the exact spectrum and adversaries."""
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    candidates_path = Path(f"{prefix}_candidates.csv")
    rows_path = Path(f"{prefix}_rows.csv")
    histogram_path = Path(f"{prefix}_histograms.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters = {"input_files": len(args.inputs), "lifts": 0, "rows": 0, "candidates": 0}
    completed: list[dict[str, object]] = []
    _write_checkpoint(checkpoint_path, "starting", counters, None)
    _write_summary(summary_path, "running", counters, completed)
    started = last_progress = time.monotonic()

    with (
        candidates_path.open("w", newline="", encoding="utf-8") as candidate_handle,
        rows_path.open("w", newline="", encoding="utf-8") as row_handle,
        histogram_path.open("w", newline="", encoding="utf-8") as histogram_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        candidate_writer = csv.DictWriter(candidate_handle, fieldnames=CANDIDATE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        histogram_writer = csv.DictWriter(
            histogram_handle, fieldnames=("source_csv", "u", "z", "metric", "value", "count")
        )
        candidate_writer.writeheader()
        row_writer.writeheader()
        histogram_writer.writeheader()
        candidate_handle.flush()
        row_handle.flush()
        histogram_handle.flush()
        event_handle.write(json.dumps({"event": "start", "date": date.today().isoformat()}) + "\n")
        event_handle.flush()
        current: RowState | None = None
        increments_cache: dict[tuple[int, int], tuple[int, ...]] = {}

        def finish_row() -> None:
            nonlocal current
            if current is None:
                return
            record = _row_record(current)
            row_writer.writerow(record)
            row_handle.flush()
            for metric, histogram in current.histograms.items():
                for value, count in sorted(histogram.items()):
                    histogram_writer.writerow(
                        {
                            "source_csv": current.source_csv,
                            "u": current.u,
                            "z": current.z,
                            "metric": metric,
                            "value": value,
                            "count": count,
                        }
                    )
            histogram_handle.flush()
            completed.append(record)
            counters["rows"] += 1
            event_handle.write(json.dumps({"event": "row_complete", **record}) + "\n")
            event_handle.flush()
            _write_checkpoint(checkpoint_path, "running", counters, None)
            _write_summary(summary_path, "running", counters, completed)
            if out is not None:
                print(
                    f"[row] u={current.u} z={current.z} lifts={current.lifts} "
                    f"unit_charge={current.unit_charge} full_order={current.full_order}",
                    file=out,
                    flush=True,
                )
            current = None

        for input_path in args.inputs:
            source = str(input_path)
            with Path(input_path).open(newline="", encoding="utf-8") as source_handle:
                reader = csv.DictReader(source_handle)
                missing = REQUIRED_FIELDS.difference(reader.fieldnames or ())
                if missing:
                    raise ValueError(f"{input_path}: missing fields {sorted(missing)}")
                for raw in reader:
                    u, z = int(raw["u"]), int(raw["z"])
                    denominator = int(raw["denominator"])
                    row_key = (source, u, z)
                    if current is None or (current.source_csv, current.u, current.z) != row_key:
                        finish_row()
                        current = RowState(source, int(raw["n"]), u, z, denominator)
                    mismatch = tuple(json.loads(raw["quantizer_mismatch"]))
                    data = seam_data(
                        mismatch,
                        increments_cache.setdefault((u, z), lower_mechanical_increments(u, z)),
                        denominator,
                    )
                    reasons = _candidate_reasons(
                        data,
                        current,
                        args.rank_threshold,
                        args.charge_threshold,
                    )
                    _update_row(current, data)
                    counters["lifts"] += 1
                    if reasons:
                        record = {
                            "source_csv": source,
                            "n": raw["n"],
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "lift_index": raw["lift_index"],
                            "parent_bridge": raw["parent_bridge"],
                            "child_bridge": raw["child_bridge"],
                            "top_set": raw["top_set"],
                            "quantizer_mismatch": raw["quantizer_mismatch"],
                            "support_size": data.support_size,
                            "norm_infinity": data.norm_infinity,
                            "zero_corridor_start": data.corridor_start,
                            "zero_corridor_length": data.corridor_length,
                            "active_span": data.active_span,
                            "seam_charge": "" if data.charge is None else data.charge,
                            "charge_gcd": data.charge_gcd,
                            "class_order": data.class_order,
                            "full_order": int(data.class_order == denominator),
                            "canonical_active_word": json.dumps(data.canonical_active_word),
                            "candidate_reasons": json.dumps(reasons),
                        }
                        candidate_writer.writerow(record)
                        candidate_handle.flush()
                        counters["candidates"] += 1
                        if data.charge is not None and abs(data.charge) == 1:
                            event_handle.write(json.dumps({"event": "unit_charge", **record}) + "\n")
                            event_handle.flush()
                    now = time.monotonic()
                    if (
                        counters["lifts"] % args.checkpoint_interval == 0
                        or now - last_progress >= args.heartbeat_seconds
                    ):
                        _write_checkpoint(checkpoint_path, "running", counters, current)
                        if out is not None:
                            print(
                                f"[heartbeat] lifts={counters['lifts']} candidates={counters['candidates']} "
                                f"elapsed={now - started:.1f}s",
                                file=out,
                                flush=True,
                            )
                        last_progress = now
        finish_row()

    _write_checkpoint(checkpoint_path, "completed", counters, None)
    _write_summary(summary_path, "completed", counters, completed)
    if out is not None:
        print(f"[done] counters={counters} elapsed={time.monotonic() - started:.1f}s", file=out, flush=True)
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", dest="inputs", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--rank-threshold", type=int, default=4)
    parser.add_argument("--charge-threshold", type=int, default=1)
    parser.add_argument("--checkpoint-interval", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if (
        args.rank_threshold < 0
        or args.charge_threshold < 0
        or args.checkpoint_interval <= 0
        or args.heartbeat_seconds <= 0
    ):
        raise SystemExit("thresholds and progress intervals must be positive")
    run_analysis(args)


if __name__ == "__main__":
    main()
