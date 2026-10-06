#!/usr/bin/env python3
"""Stream the preregistered SZA height-normalized dual-spectrum probe."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections import defaultdict
from collections.abc import Sequence
from datetime import date
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_unit_seam_two_phase_join import snap_residual_fast
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments

DETAIL_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "frequency",
    "selection_labels",
    "height",
    "bridge_count",
    "normalized_frequency",
    "dual_word",
    "dual_support",
    "longest_zero_start",
    "longest_zero_length",
    "dual_seam",
    "additive_order",
    "target_real",
    "target_imag",
    "target_magnitude",
    "normalized_target_magnitude",
    "pairing_checks",
    "pairing_failures",
)
ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "selected_frequencies",
    "height_strata",
    "frequency_height_pairs",
    "distinct_dual_words",
    "distinct_nonzero_seams",
    "maximum_dual_support",
    "maximum_zero_corridor",
    "pairing_checks",
    "pairing_failures",
)


def centered_residue(value: int, denominator: int) -> int:
    residue = value % denominator
    return residue - denominator if residue > denominator // 2 else residue


def dual_data(
    frequency: int, *, weights: Sequence[int], increments: Sequence[int], denominator: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    residuals = tuple(centered_residue(frequency * weight, denominator) for weight in weights)
    dual = []
    size = len(increments)
    for phase in range(size):
        numerator = (1 << (increments[phase - 1] + 1)) * residuals[phase - 1] - 3 * residuals[phase]
        quotient, remainder = divmod(numerator, denominator)
        if remainder:
            raise ArithmeticError("dual residual lost integrality")
        dual.append(quotient)
    return residuals, tuple(dual)


def longest_dual_corridor(
    residuals: Sequence[int], dual: Sequence[int], increments: Sequence[int]
) -> tuple[int | None, int, int | None]:
    """Return the first longest interval with d_(t+1)=0 and its seam."""
    size = len(dual)
    best_start: int | None = None
    best_length = 0
    for start in range(size):
        length = 0
        while length < size and dual[(start + length + 1) % size] == 0:
            length += 1
        if length > best_length:
            best_start, best_length = start, length
    if best_start is None:
        return None, 0, None
    end = (best_start + best_length) % size
    exponent = sum(increments[(best_start + offset) % size] + 1 for offset in range(best_length))
    left, left_rem = divmod(residuals[best_start], 3**best_length)
    right, right_rem = divmod(residuals[end], 1 << exponent)
    if left_rem or right_rem or left != right:
        raise ArithmeticError("dual corridor seam factorization failed")
    return best_start, best_length, left


def selected_frequencies(rows: Sequence[dict[str, str]], count: int = 16) -> dict[int, tuple[str, ...]]:
    nonzero = [row for row in rows if int(row["frequency"]) != 0]
    selectors = {
        "magnitude": sorted(nonzero, key=lambda row: (-float(row["magnitude"]), int(row["frequency"])))[:count],
        "target_positive": sorted(nonzero, key=lambda row: (-float(row["target_real"]), int(row["frequency"])))[:count],
        "target_negative": sorted(nonzero, key=lambda row: (float(row["target_real"]), int(row["frequency"])))[:count],
    }
    labels: dict[int, list[str]] = defaultdict(list)
    for label, selected in selectors.items():
        for row in selected:
            labels[int(row["frequency"])].append(label)
    return {frequency: tuple(value) for frequency, value in sorted(labels.items())}


def _write_checkpoint(path: Path, metadata: dict[str, object]) -> None:
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def run_probe(  # noqa: C901
    *,
    input_prefixes: Sequence[Path],
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    row_filter: tuple[int, int] | None = None,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    detail_path = output_prefix.with_name(output_prefix.name + "_strata.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    event_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (detail_path, row_path, event_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_prefixes": [str(path) for path in input_prefixes],
        "rows_completed": 0,
        "bridges_checked": 0,
        "pairing_checks": 0,
        "pairing_failures": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }
    _write_checkpoint(checkpoint_path, metadata)
    with (
        detail_path.open("x", newline="") as detail_handle,
        row_path.open("x", newline="") as row_handle,
        event_path.open("x") as event_handle,
    ):
        detail_writer = csv.DictWriter(detail_handle, fieldnames=DETAIL_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        detail_writer.writeheader()
        row_writer.writeheader()
        detail_handle.flush()
        row_handle.flush()
        for prefix in input_prefixes:
            with prefix.with_name(prefix.name + "_spectrum.csv").open(newline="") as handle:
                spectrum_rows = list(csv.DictReader(handle))
            if row_filter is not None:
                spectrum_rows = [row for row in spectrum_rows if (int(row["n"]), int(row["u"])) == row_filter]
            if not spectrum_rows:
                raise ValueError(f"no spectrum rows selected from {prefix}")
            first_pair = (int(spectrum_rows[0]["n"]), int(spectrum_rows[0]["u"]))
            if any((int(row["n"]), int(row["u"])) != first_pair for row in spectrum_rows):
                raise ValueError("each invocation must select exactly one row per input prefix")
            selections = selected_frequencies(spectrum_rows)
            first = spectrum_rows[0]
            n, u, denominator = int(first["n"]), int(first["u"]), int(first["denominator"])
            z = n - u
            increments = lower_mechanical_increments(u, z)
            weights = mechanical_weights(u, z)
            target = sum(weights) % denominator
            strata: dict[tuple[int, int], dict[str, object]] = {}
            dual_words: set[tuple[int, ...]] = set()
            seams: set[int] = set()
            max_support = max_corridor = row_checks = row_failures = 0
            last_heartbeat = time.time()
            with prefix.with_name(prefix.name + "_bridges.csv").open(newline="") as handle:
                for bridge_index, row in enumerate(csv.DictReader(handle), start=1):
                    if (int(row["n"]), int(row["u"])) != (n, u):
                        continue
                    bridge = tuple(json.loads(row["bridge"]))[:-1]
                    height = int(row["height"])
                    residue = int(row["obstruction_residue"])
                    q_snap = snap_residual_fast(bridge, increments, denominator)
                    for frequency in selections:
                        normalized = frequency * pow(pow(2, height, denominator), -1, denominator) % denominator
                        key = (frequency, height)
                        if key not in strata:
                            residuals, dual = dual_data(
                                normalized, weights=weights, increments=increments, denominator=denominator
                            )
                            start, length, seam = longest_dual_corridor(residuals, dual, increments)
                            strata[key] = {
                                "normalized": normalized,
                                "residuals": residuals,
                                "dual": dual,
                                "start": start,
                                "length": length,
                                "seam": seam,
                                "count": 0,
                                "real": 0.0,
                                "imag": 0.0,
                                "checks": 0,
                                "failures": 0,
                            }
                            dual_words.add(dual)
                            if seam:
                                seams.add(seam)
                            max_support = max(max_support, sum(value != 0 for value in dual))
                            max_corridor = max(max_corridor, length)
                        item = strata[key]
                        rhs = sum(r * q for r, q in zip(item["residuals"], q_snap, strict=True)) % denominator
                        lhs = frequency * (residue - target) % denominator
                        failed = lhs != rhs
                        item["checks"] += 1
                        item["failures"] += int(failed)
                        item["count"] += 1
                        row_checks += 1
                        row_failures += int(failed)
                        angle = 2 * math.pi * lhs / denominator
                        item["real"] += math.cos(angle)
                        item["imag"] += math.sin(angle)
                        if failed:
                            event_handle.write(
                                json.dumps(
                                    {
                                        "event": "pairing_failure",
                                        "n": n,
                                        "u": u,
                                        "bridge_ordinal": bridge_index,
                                        "frequency": frequency,
                                        "height": height,
                                        "lhs": lhs,
                                        "rhs": rhs,
                                    }
                                )
                                + "\n"
                            )
                            event_handle.flush()
                    metadata["bridges_checked"] = int(metadata["bridges_checked"]) + 1
                    metadata["pairing_checks"] = int(metadata["pairing_checks"]) + len(selections)
                    metadata["pairing_failures"] = (
                        int(metadata["pairing_failures"]) + row_failures - int(metadata.get("row_failures_seen", 0))
                    )
                    metadata["row_failures_seen"] = row_failures
                    if bridge_index % checkpoint_every == 0:
                        metadata["current"] = {"row": [n, u], "bridge": bridge_index}
                        _write_checkpoint(checkpoint_path, metadata)
                        event_handle.write(
                            json.dumps(
                                {
                                    "event": "progress",
                                    "n": n,
                                    "u": u,
                                    "bridges": bridge_index,
                                    "pairing_failures": row_failures,
                                }
                            )
                            + "\n"
                        )
                        event_handle.flush()
                    if out is not None and time.time() - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] row=({n},{u}) bridges={bridge_index} checks={row_checks}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = time.time()
            for (frequency, height), item in sorted(strata.items()):
                magnitude = math.hypot(item["real"], item["imag"])
                detail_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "frequency": frequency,
                        "selection_labels": json.dumps(selections[frequency]),
                        "height": height,
                        "bridge_count": item["count"],
                        "normalized_frequency": item["normalized"],
                        "dual_word": json.dumps(item["dual"], separators=(",", ":")),
                        "dual_support": sum(value != 0 for value in item["dual"]),
                        "longest_zero_start": "" if item["start"] is None else item["start"],
                        "longest_zero_length": item["length"],
                        "dual_seam": "" if item["seam"] is None else item["seam"],
                        "additive_order": denominator // math.gcd(denominator, frequency),
                        "target_real": f"{item['real']:.17g}",
                        "target_imag": f"{item['imag']:.17g}",
                        "target_magnitude": f"{magnitude:.17g}",
                        "normalized_target_magnitude": f"{magnitude / item['count']:.17g}",
                        "pairing_checks": item["checks"],
                        "pairing_failures": item["failures"],
                    }
                )
            detail_handle.flush()
            row_writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "selected_frequencies": len(selections),
                    "height_strata": len({h for _, h in strata}),
                    "frequency_height_pairs": len(strata),
                    "distinct_dual_words": len(dual_words),
                    "distinct_nonzero_seams": len(seams),
                    "maximum_dual_support": max_support,
                    "maximum_zero_corridor": max_corridor,
                    "pairing_checks": row_checks,
                    "pairing_failures": row_failures,
                }
            )
            row_handle.flush()
            metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
            metadata.pop("row_failures_seen", None)
            _write_checkpoint(checkpoint_path, metadata)
            if out is not None:
                print(
                    f"[progress] row=({n},{u}) complete pairs={len(strata)} failures={row_failures}",
                    file=out,
                    flush=True,
                )
    metadata["status"] = "complete"
    metadata["completed_unix"] = time.time()
    _write_checkpoint(checkpoint_path, metadata)
    summary_path.write_text(
        "\n".join(
            [
                "# SZA Height-Stratified Primal--Dual Spectrum",
                "",
                f"Date: {date.today().isoformat()}  ",
                "Status: completed finite probe outcome; no interpretation",
                "",
                f"- input prefixes: `{json.dumps(metadata['input_prefixes'])}`",
                f"- rows completed: `{metadata['rows_completed']}`",
                f"- bridges checked: `{metadata['bridges_checked']}`",
                f"- exact pairing checks: `{metadata['pairing_checks']}`",
                f"- pairing failures: `{metadata['pairing_failures']}`",
                f"- strata: `{detail_path}`",
                f"- row statistics: `{row_path}`",
                f"- events: `{event_path}`",
                f"- checkpoint: `{checkpoint_path}`",
                f"- log: `{log_path}`",
                f"- command: `{command}`",
                f"- detached session: `{session_name}`",
            ]
        )
        + "\n"
    )
    if out is not None:
        print(f"[done] rows={metadata['rows_completed']} checks={metadata['pairing_checks']}", file=out, flush=True)
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-prefix", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--checkpoint-every", type=int, default=250)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--row", help="optional n/u filter for a multi-row input prefix")
    args = parser.parse_args()
    command = " ".join(sys.argv)
    row_filter = tuple(map(int, args.row.split("/"))) if args.row else None
    if row_filter is not None and len(row_filter) != 2:
        parser.error("--row must have form n/u")
    run_probe(
        input_prefixes=args.input_prefix,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        row_filter=row_filter,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
