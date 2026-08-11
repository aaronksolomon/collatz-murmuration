#!/usr/bin/env python3
"""Compute the preregistered full SZA Fourier inverse envelope."""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

import numpy as np

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments
from tools.probe_sza_height_dual_spectrum import dual_data

S_GRID = (1, 2, 3, 4)
K_GRID = (1, 2, 4, 8, 16, 32)
THRESHOLDS = tuple((s_max, h_max) for s_max in S_GRID for h_max in K_GRID)

FRONTIER_FIELDS = (
    "panel",
    "n",
    "u",
    "z",
    "denominator",
    "normalized_frequency",
    "dual_support",
    "zero_corridor_count",
    "certificate_frontier",
)
ENVELOPE_FIELDS = (
    "panel",
    "n",
    "u",
    "z",
    "denominator",
    "height",
    "bridge_count",
    "s_max",
    "h_max",
    "nonzero_frequencies",
    "total_l1_mass",
    "baseline_maximum",
    "surviving_frequencies",
    "surviving_l1_mass",
    "mass_ratio",
    "surviving_maximum",
    "envelope_ratio",
    "witness_frequency",
    "witness_normalized_frequency",
    "witness_frontier",
)
ROW_FIELDS = (
    "panel",
    "n",
    "u",
    "z",
    "denominator",
    "s_max",
    "h_max",
    "row_envelope_ratio",
    "row_mass_ratio",
    "qualifies",
    "conjugacy_error",
    "existing_spectrum_max_error",
)


@dataclass(frozen=True)
class RowInput:
    n: int
    u: int
    z: int
    denominator: int
    target: int
    heights: tuple[int, ...]
    height_counts: dict[int, int]
    histograms: dict[int, np.ndarray]
    existing_magnitudes: dict[int, float]


@dataclass
class Accumulator:
    count: int = 0
    mass: float = 0.0
    maximum: float = 0.0
    witness_frequency: int = 0
    witness_normalized: int = 0
    witness_frontier: tuple[tuple[int, int], ...] = ()


def _atomic_json(path: Path, value: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def maximal_zero_corridors(
    residuals: Sequence[int],
    dual: Sequence[int],
    increments: Sequence[int],
) -> tuple[tuple[int, int, int], ...]:
    """Return ``(start, length, seam)`` for every maximal dual-zero corridor."""
    size = len(dual)
    if len(residuals) != size or len(increments) != size:
        raise ValueError("dual corridor inputs must have one common size")
    zero_cells = tuple(dual[(phase + 1) % size] == 0 for phase in range(size))
    if all(zero_cells):
        raise ArithmeticError("a nonzero dual frequency produced an all-zero word")
    corridors = []
    for start in range(size):
        if not zero_cells[start] or zero_cells[start - 1]:
            continue
        length = 1
        while length < size and zero_cells[(start + length) % size]:
            length += 1
        end = (start + length) % size
        physical = sum(increments[(start + offset) % size] + 1 for offset in range(length))
        seam_left, left_remainder = divmod(residuals[start], 3**length)
        seam_right, right_remainder = divmod(residuals[end], 1 << physical)
        if left_remainder or right_remainder or seam_left != seam_right or seam_left == 0:
            raise ArithmeticError("maximal dual corridor failed exact seam factorization")
        corridors.append((start, length, seam_left))
    return tuple(corridors)


def certificate_frontier(corridors: Sequence[tuple[int, int, int]], *, odd_steps: int) -> tuple[tuple[int, int], ...]:
    """Return the coordinatewise-minimal ``(complement, abs(seam))`` pairs."""
    candidates = sorted({(odd_steps - length, abs(seam)) for _, length, seam in corridors})
    frontier = []
    best_seam: int | None = None
    for complement, seam in candidates:
        if best_seam is None or seam < best_seam:
            frontier.append((complement, seam))
            best_seam = seam
    return tuple(frontier)


def has_certificate(frontier: Sequence[tuple[int, int]], s_max: int, h_max: int) -> bool:
    return any(complement <= s_max and seam <= h_max for complement, seam in frontier)


def select_calibration_threshold(rows: Sequence[dict[str, object]]) -> tuple[int, int] | None:
    """Return the frozen lexicographically least threshold qualifying on all rows."""
    row_keys = {(int(row["n"]), int(row["u"])) for row in rows}
    qualifying = {
        (int(row["s_max"]), int(row["h_max"]), int(row["n"]), int(row["u"])) for row in rows if bool(row["qualifies"])
    }
    for threshold in THRESHOLDS:
        if all((*threshold, *row_key) in qualifying for row_key in row_keys):
            return threshold
    return None


def _load_rows(input_prefixes: Sequence[Path]) -> tuple[RowInput, ...]:
    grouped: dict[tuple[int, int], list[dict[str, str]]] = defaultdict(list)
    spectra: dict[tuple[int, int], dict[int, float]] = defaultdict(dict)
    for prefix in input_prefixes:
        with prefix.with_name(prefix.name + "_bridges.csv").open(newline="") as handle:
            for row in csv.DictReader(handle):
                grouped[(int(row["n"]), int(row["u"]))].append(row)
        spectrum_path = prefix.with_name(prefix.name + "_spectrum.csv")
        with spectrum_path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                spectra[(int(row["n"]), int(row["u"]))][int(row["frequency"])] = float(row["magnitude"])
    output = []
    for (n, u), rows in sorted(grouped.items()):
        z = n - u
        denominator = int(rows[0]["denominator"])
        target = int(rows[0]["target_residue"])
        if any(int(row["denominator"]) != denominator or int(row["target_residue"]) != target for row in rows):
            raise ValueError(f"inconsistent row metadata on {(n, u)}")
        heights = tuple(sorted({int(row["height"]) for row in rows}))
        histograms = {height: np.zeros(denominator, dtype=np.int64) for height in heights}
        height_counts = {height: 0 for height in heights}
        for row in rows:
            height = int(row["height"])
            centered = (int(row["obstruction_residue"]) - target) % denominator
            histograms[height][centered] += 1
            height_counts[height] += 1
        output.append(
            RowInput(
                n=n,
                u=u,
                z=z,
                denominator=denominator,
                target=target,
                heights=heights,
                height_counts=height_counts,
                histograms=histograms,
                existing_magnitudes=spectra[(n, u)],
            )
        )
    return tuple(output)


def _checkpoint_accumulators(accumulators: dict[tuple[int, int], Accumulator]) -> dict[str, object]:
    return {
        f"{s_max}/{h_max}": {
            "count": value.count,
            "mass": value.mass,
            "maximum": value.maximum,
            "witness_frequency": value.witness_frequency,
            "witness_normalized": value.witness_normalized,
            "witness_frontier": value.witness_frontier,
        }
        for (s_max, h_max), value in accumulators.items()
    }


def run_probe(  # noqa: C901, PLR0913
    *,
    panel: str,
    input_prefixes: Sequence[Path],
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    calibration_selection_path: Path | None = None,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    if panel not in {"calibration", "heldout"}:
        raise ValueError("panel must be calibration or heldout")
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    calibration_selection = None
    if panel == "heldout":
        if calibration_selection_path is None:
            raise ValueError("heldout panel requires a calibration selection")
        calibration_selection = json.loads(calibration_selection_path.read_text())
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    frontier_path = output_prefix.with_name(output_prefix.name + "_frontiers.csv")
    envelope_path = output_prefix.with_name(output_prefix.name + "_envelopes.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    event_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    selection_path = output_prefix.with_name(output_prefix.name + "_selection.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    output_paths = [frontier_path, envelope_path, row_path, event_path, checkpoint_path, summary_path]
    if panel == "calibration":
        output_paths.append(selection_path)
    for path in output_paths:
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running / partial",
        "panel": panel,
        "input_prefixes": [str(path) for path in input_prefixes],
        "thresholds": THRESHOLDS,
        "rows_completed": 0,
        "frontiers_written": 0,
        "frequencies_processed": 0,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "calibration_selection": calibration_selection,
        "started_unix": time.time(),
    }
    _atomic_json(checkpoint_path, metadata)
    rows = _load_rows(input_prefixes)
    row_summaries: list[dict[str, object]] = []
    with (
        frontier_path.open("x", newline="") as frontier_handle,
        envelope_path.open("x", newline="") as envelope_handle,
        row_path.open("x", newline="") as row_handle,
        event_path.open("x") as event_handle,
    ):
        frontier_writer = csv.DictWriter(frontier_handle, fieldnames=FRONTIER_FIELDS)
        envelope_writer = csv.DictWriter(envelope_handle, fieldnames=ENVELOPE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        frontier_writer.writeheader()
        envelope_writer.writeheader()
        row_writer.writeheader()
        frontier_handle.flush()
        envelope_handle.flush()
        row_handle.flush()
        for row_input in rows:
            n, u, z, denominator = (
                row_input.n,
                row_input.u,
                row_input.z,
                row_input.denominator,
            )
            half = denominator // 2
            increments = lower_mechanical_increments(u, z)
            weights = mechanical_weights(u, z)
            frontiers: list[tuple[tuple[int, int], ...]] = [()] * (half + 1)
            last_heartbeat = time.time()
            for normalized in range(1, half + 1):
                residuals, dual = dual_data(
                    normalized,
                    weights=weights,
                    increments=increments,
                    denominator=denominator,
                )
                corridors = maximal_zero_corridors(residuals, dual, increments)
                frontier = certificate_frontier(corridors, odd_steps=u)
                frontiers[normalized] = frontier
                frontier_writer.writerow(
                    {
                        "panel": panel,
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "normalized_frequency": normalized,
                        "dual_support": sum(value != 0 for value in dual),
                        "zero_corridor_count": len(corridors),
                        "certificate_frontier": json.dumps(frontier, separators=(",", ":")),
                    }
                )
                metadata["frontiers_written"] = int(metadata["frontiers_written"]) + 1
                if normalized % checkpoint_every == 0:
                    frontier_handle.flush()
                    metadata["current"] = {
                        "stage": "frontiers",
                        "row": [n, u],
                        "normalized_frequency": normalized,
                    }
                    _atomic_json(checkpoint_path, metadata)
                    event_handle.write(
                        json.dumps(
                            {
                                "event": "frontier_progress",
                                "row": [n, u],
                                "normalized_frequency": normalized,
                                "of": half,
                            }
                        )
                        + "\n"
                    )
                    event_handle.flush()
                if out is not None and time.time() - last_heartbeat >= heartbeat_seconds:
                    print(
                        f"[heartbeat] panel={panel} row=({n},{u}) frontiers={normalized}/{half}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = time.time()
            frontier_handle.flush()
            height_results: dict[int, dict[tuple[int, int], Accumulator]] = {}
            height_baselines: dict[int, tuple[float, float]] = {}
            conjugacy_error = 0.0
            total_spectrum = np.zeros(denominator, dtype=np.complex128)
            for height in row_input.heights:
                spectrum = np.fft.ifft(row_input.histograms[height].astype(np.float64)) * denominator
                total_spectrum += spectrum
                magnitudes = np.abs(spectrum)
                conjugacy_error = max(
                    conjugacy_error,
                    float(np.max(np.abs(magnitudes[1 : half + 1] - magnitudes[-1 : -half - 1 : -1]))),
                )
                baseline_max = float(np.max(magnitudes[1:]))
                total_mass = float(np.sum(magnitudes[1:]))
                height_baselines[height] = (baseline_max, total_mass)
                accumulators = {threshold: Accumulator() for threshold in THRESHOLDS}
                inverse_height = pow(pow(2, height, denominator), -1, denominator)
                for frequency in range(1, half + 1):
                    normalized = frequency * inverse_height % denominator
                    canonical = min(normalized, denominator - normalized)
                    frontier = frontiers[canonical]
                    magnitude = float(magnitudes[frequency])
                    for threshold, accumulator in accumulators.items():
                        if has_certificate(frontier, *threshold):
                            continue
                        accumulator.count += 2
                        accumulator.mass += 2 * magnitude
                        if magnitude > accumulator.maximum:
                            accumulator.maximum = magnitude
                            accumulator.witness_frequency = frequency
                            accumulator.witness_normalized = normalized
                            accumulator.witness_frontier = frontier
                    metadata["frequencies_processed"] = int(metadata["frequencies_processed"]) + 2
                    if frequency % checkpoint_every == 0:
                        metadata["current"] = {
                            "stage": "envelope",
                            "row": [n, u],
                            "height": height,
                            "frequency": frequency,
                            "of": half,
                        }
                        metadata["partial_accumulators"] = _checkpoint_accumulators(accumulators)
                        _atomic_json(checkpoint_path, metadata)
                    if out is not None and time.time() - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] panel={panel} row=({n},{u}) H={height} k={frequency}/{half}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = time.time()
                height_results[height] = accumulators
                for (s_max, h_max), accumulator in accumulators.items():
                    mass_ratio = accumulator.mass / total_mass if total_mass else 0.0
                    envelope_ratio = accumulator.maximum / baseline_max if baseline_max else 0.0
                    envelope_writer.writerow(
                        {
                            "panel": panel,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "height": height,
                            "bridge_count": row_input.height_counts[height],
                            "s_max": s_max,
                            "h_max": h_max,
                            "nonzero_frequencies": denominator - 1,
                            "total_l1_mass": f"{total_mass:.17g}",
                            "baseline_maximum": f"{baseline_max:.17g}",
                            "surviving_frequencies": accumulator.count,
                            "surviving_l1_mass": f"{accumulator.mass:.17g}",
                            "mass_ratio": f"{mass_ratio:.17g}",
                            "surviving_maximum": f"{accumulator.maximum:.17g}",
                            "envelope_ratio": f"{envelope_ratio:.17g}",
                            "witness_frequency": accumulator.witness_frequency,
                            "witness_normalized_frequency": accumulator.witness_normalized,
                            "witness_frontier": json.dumps(accumulator.witness_frontier, separators=(",", ":")),
                        }
                    )
                envelope_handle.flush()
                event_handle.write(
                    json.dumps(
                        {
                            "event": "height_complete",
                            "row": [n, u],
                            "height": height,
                            "baseline_maximum": baseline_max,
                            "total_l1_mass": total_mass,
                            "worst_cases": _checkpoint_accumulators(accumulators),
                        }
                    )
                    + "\n"
                )
                event_handle.flush()
                metadata.pop("partial_accumulators", None)
                _atomic_json(checkpoint_path, metadata)
                if out is not None:
                    print(
                        f"[progress] panel={panel} row=({n},{u}) H={height} complete",
                        file=out,
                        flush=True,
                    )
            existing_error = 0.0
            total_magnitudes = np.abs(total_spectrum)
            for frequency, existing in row_input.existing_magnitudes.items():
                existing_error = max(existing_error, abs(float(total_magnitudes[frequency]) - existing))
            for s_max, h_max in THRESHOLDS:
                row_envelope = max(
                    (
                        height_results[height][(s_max, h_max)].maximum / height_baselines[height][0]
                        if height_baselines[height][0]
                        else 0.0
                    )
                    for height in row_input.heights
                )
                total_mass = sum(value[1] for value in height_baselines.values())
                surviving_mass = sum(height_results[height][(s_max, h_max)].mass for height in row_input.heights)
                row_mass = surviving_mass / total_mass if total_mass else 0.0
                summary = {
                    "panel": panel,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "s_max": s_max,
                    "h_max": h_max,
                    "row_envelope_ratio": row_envelope,
                    "row_mass_ratio": row_mass,
                    "qualifies": row_envelope <= 0.5 and row_mass <= 0.1,
                    "conjugacy_error": conjugacy_error,
                    "existing_spectrum_max_error": existing_error,
                }
                row_summaries.append(summary)
                row_writer.writerow(
                    {
                        **summary,
                        "row_envelope_ratio": f"{row_envelope:.17g}",
                        "row_mass_ratio": f"{row_mass:.17g}",
                        "qualifies": int(bool(summary["qualifies"])),
                        "conjugacy_error": f"{conjugacy_error:.17g}",
                        "existing_spectrum_max_error": f"{existing_error:.17g}",
                    }
                )
            row_handle.flush()
            metadata["rows_completed"] = int(metadata["rows_completed"]) + 1
            metadata["current"] = {"stage": "row_complete", "row": [n, u]}
            _atomic_json(checkpoint_path, metadata)
            if out is not None:
                print(f"[progress] panel={panel} row=({n},{u}) complete", file=out, flush=True)
    if panel == "calibration":
        threshold = select_calibration_threshold(row_summaries)
        selection = {
            "status": "selected" if threshold is not None else "no_calibration_threshold",
            "s_max": threshold[0] if threshold is not None else None,
            "h_max": threshold[1] if threshold is not None else None,
            "calibration_rows": sorted({(int(row["n"]), int(row["u"])) for row in row_summaries}),
            "selection_rule": "lexicographically least threshold qualifying on every calibration row",
        }
        _atomic_json(selection_path, selection)
        metadata["selection"] = selection
    metadata["status"] = "complete"
    metadata["completed_unix"] = time.time()
    metadata.pop("current", None)
    _atomic_json(checkpoint_path, metadata)
    summary_lines = [
        "# SZA Full Fourier Inverse Envelope",
        "",
        f"Date: {date.today().isoformat()}  ",
        "Status: completed finite probe outcome; no interpretation",
        "",
        f"- panel: `{panel}`",
        f"- rows completed: `{metadata['rows_completed']}`",
        f"- frontiers written: `{metadata['frontiers_written']}`",
        f"- nonzero frequency evaluations: `{metadata['frequencies_processed']}`",
        f"- threshold grid: `{json.dumps(THRESHOLDS)}`",
        f"- frontiers: `{frontier_path}`",
        f"- envelopes: `{envelope_path}`",
        f"- row statistics: `{row_path}`",
        f"- events: `{event_path}`",
        f"- checkpoint: `{checkpoint_path}`",
    ]
    if panel == "calibration":
        summary_lines.append(f"- frozen selection: `{selection_path}`")
    else:
        summary_lines.append(f"- imported calibration selection: `{calibration_selection_path}`")
    summary_lines.extend(
        [
            f"- log: `{log_path}`",
            f"- command: `{command}`",
            f"- detached session: `{session_name}`",
        ]
    )
    summary_path.write_text("\n".join(summary_lines) + "\n")
    if out is not None:
        print(
            f"[done] panel={panel} rows={metadata['rows_completed']} evaluations={metadata['frequencies_processed']}",
            file=out,
            flush=True,
        )
    return metadata


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--panel", choices=("calibration", "heldout"), required=True)
    parser.add_argument("--input-prefix", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--calibration-selection", type=Path)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    args = parser.parse_args()
    run_probe(
        panel=args.panel,
        input_prefixes=args.input_prefix,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
        calibration_selection_path=args.calibration_selection,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
