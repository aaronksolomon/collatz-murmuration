#!/usr/bin/env python3
"""Stream an exact legal rooted-loss spectrum and upward-cube supply atlas.

The probe exhausts normalized coprime legal bridges, evaluates the exact
rooted mechanical loss modulo ``D``, computes its full positive-exponent
Fourier spectrum from the exact residue histogram, and records a proved
upward-addable Boolean-cube supply at every bridge.

This is a finite route-assessment probe.  A zero target count is not promoted
as cycle exclusion, and the top-spectrum records are diagnostic outliers, not
a theorem-level major-arc definition.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections import Counter
from collections.abc import Sequence
from datetime import date
from pathlib import Path
from typing import TextIO

import numpy as np

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

BRIDGE_FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "area",
    "rooted_loss",
    "obstruction_residue",
    "target_residue",
    "target_hit",
    "upward_toggle_dimension",
    "upward_toggle_phases",
    "upward_toggle_charges",
)

SPECTRUM_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "frequency",
    "frequency_gcd",
    "additive_order",
    "z_real",
    "z_imag",
    "magnitude",
    "normalized_magnitude",
    "target_real",
    "target_imag",
    "minimum_toggle_phase_distance",
    "resonant_fraction_1_16",
    "toggle_phase_energy",
    "top16_outlier",
    "outlier_rank",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges",
    "expected_legal_bridges",
    "target_residue",
    "target_hits",
    "occupied_residues",
    "collision_pairs",
    "maximum_fiber_size",
    "mean_upward_toggle_dimension",
    "median_upward_toggle_dimension",
    "minimum_upward_toggle_dimension",
    "maximum_upward_toggle_dimension",
    "zero_toggle_bridges",
    "distinct_toggle_charges",
    "toggle_charge_occurrences",
    "max_nontrivial_normalized_magnitude",
    "rms_nontrivial_normalized_magnitude",
    "target_inversion_real",
    "target_inversion_imag",
    "target_inversion_error",
    "conjugate_symmetry_error",
    "transfer_max_error",
    "magnitude_negative_energy_correlation",
    "top16_frequencies",
)


def parse_row(text: str) -> tuple[int, int]:
    """Parse an ``n/u`` row specification."""
    left, separator, right = text.partition("/")
    if not separator:
        raise argparse.ArgumentTypeError(f"invalid row {text!r}; expected n/u")
    return int(left), int(right)


def validate_row(n: int, u: int) -> tuple[int, int]:
    """Validate and return ``(z, D)`` for a coprime positive row."""
    z = n - u
    if not (0 < z < u) or math.gcd(u, z) != 1:
        raise ValueError(f"row {(n, u)} is not in the coprime binary strip")
    denominator = row_denominator(u, z)
    if denominator <= 1:
        raise ValueError(f"row {(n, u)} does not have D > 1")
    return z, denominator


def rooted_loss(bridge: Sequence[int], weights: Sequence[int]) -> int:
    """Return the exact integral rooted mechanical loss."""
    if len(bridge) != len(weights) + 1:
        raise ValueError("bridge and weight dimensions do not match")
    total = 0
    for height, weight in zip(bridge[:-1], weights, strict=True):
        quotient, remainder = divmod(weight, 1 << height)
        if remainder:
            raise ArithmeticError("legal height does not divide its rooted-loss weight")
        total += weight - quotient
    return total


def is_legal_bridge(bridge: Sequence[int], increments: Sequence[int]) -> bool:
    """Return whether ``bridge`` is an endpoint-zero normalized legal path."""
    return (
        len(bridge) == len(increments) + 1
        and bridge[0] == bridge[-1] == 0
        and all(value >= 0 for value in bridge)
        and all(bridge[phase + 1] <= bridge[phase] + increments[phase] for phase in range(len(increments)))
    )


def upward_toggle_data(
    bridge: Sequence[int],
    *,
    increments: Sequence[int],
    weights: Sequence[int],
    denominator: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return jointly legal upward phases and their additive loss charges."""
    if not is_legal_bridge(bridge, increments):
        raise ValueError("upward-toggle input is not legal")
    gaps = legal_gap_word(tuple(bridge), tuple(increments))
    phases = tuple(phase for phase in range(1, len(increments)) if gaps[phase - 1] > 0)
    charges = []
    for phase in phases:
        charge, remainder = divmod(weights[phase], 1 << (bridge[phase] + 1))
        if remainder:
            raise ArithmeticError("upward toggle has a nonintegral charge")
        charges.append(charge % denominator)
    return phases, tuple(charges)


def apply_upward_subset(bridge: Sequence[int], phases: Sequence[int], subset_mask: int) -> tuple[int, ...]:
    """Apply one subset of declared upward coordinate toggles."""
    result = list(bridge)
    for index, phase in enumerate(phases):
        if subset_mask & (1 << index):
            result[phase] += 1
    return tuple(result)


def positive_fourier_spectrum(histogram: np.ndarray) -> np.ndarray:
    """Return ``sum_r histogram[r] exp(+2*pi*i*k*r/D)`` for every ``k``."""
    return np.fft.ifft(histogram.astype(np.float64)) * len(histogram)


def twisted_transfer_sum(*, n: int, u: int, frequency: int, increments: Sequence[int] | None = None) -> complex:
    """Evaluate the exact legal twisted transfer numerically at one frequency."""
    z, denominator = validate_row(n, u)
    row_increments = tuple(increments) if increments is not None else lower_mechanical_increments(u, z)
    weights = mechanical_weights(u, z)
    inverse_powers = tuple(pow(pow(2, height, denominator), -1, denominator) for height in range(z + 1))
    state = [0j] * (z + 1)
    state[0] = 1 + 0j
    for phase in range(u):
        next_state = [0j] * (z + 1)
        for height, amplitude in enumerate(state):
            if not amplitude:
                continue
            local_loss = weights[phase] * (1 - inverse_powers[height]) % denominator
            angle = 2 * math.pi * frequency * local_loss / denominator
            twisted = amplitude * complex(math.cos(angle), math.sin(angle))
            for next_height in range(min(z, height + row_increments[phase]) + 1):
                next_state[next_height] += twisted
        state = next_state
    return state[0]


def top_frequencies(spectrum: np.ndarray, count: int = 16) -> tuple[int, ...]:
    """Return deterministically ranked nontrivial frequency indices."""
    if len(spectrum) <= 1:
        return ()
    frequencies = np.arange(1, len(spectrum), dtype=np.int64)
    order = np.lexsort((frequencies, -np.abs(spectrum[1:])))
    return tuple(int(frequencies[index]) for index in order[: min(count, len(order))])


def toggle_phase_metrics(frequency: int, denominator: int, charge_counts: Counter[int]) -> tuple[float, float, float]:
    """Return preregistered occurrence-weighted toggle resonance metrics."""
    total = charge_counts.total()
    if not total:
        return 0.5, 0.0, 0.25
    minimum = 0.5
    resonant = 0
    energy_sum = 0.0
    for charge, occurrences in charge_counts.items():
        residue = frequency * charge % denominator
        distance = min(residue, denominator - residue) / denominator
        minimum = min(minimum, distance)
        if distance <= 1 / 16:
            resonant += occurrences
        energy_sum += occurrences * distance * distance
    return minimum, resonant / total, energy_sum / total


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    rows = ", ".join(f"({n},{u})" for n, u in metadata["rows"])
    path.write_text(
        "\n".join(
            [
                "# SZA Exact Legal Spectrum And Toggle Supply",
                "",
                f"Date: {date.today().isoformat()}  ",
                f"Status: {metadata['status']}",
                "",
                f"- rows: `{rows}`",
                f"- completed rows: `{metadata['completed_rows']}`",
                f"- legal bridges streamed: `{metadata['legal_bridges']}`",
                f"- spectrum frequencies streamed: `{metadata['spectrum_frequencies']}`",
                f"- target hits: `{metadata['target_hits']}`",
                f"- bridge records: `{metadata['bridge_path']}`",
                f"- spectrum records: `{metadata['spectrum_path']}`",
                f"- row summaries: `{metadata['row_path']}`",
                f"- events: `{metadata['event_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a finite route-assessment probe under the governing SZA",
                "preregistration. A zero target count is calibration, not positive-cycle",
                "exclusion. Top-sixteen frequencies are diagnostic outliers, not a",
                "major-arc theorem.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def _correlation(left: np.ndarray, right: np.ndarray) -> float:
    if len(left) < 2 or float(np.std(left)) == 0.0 or float(np.std(right)) == 0.0:
        return 0.0
    return float(np.corrcoef(left, right)[0, 1])


def _stream_spectrum(  # noqa: C901, PLR0913
    *,
    n: int,
    u: int,
    denominator: int,
    target: int,
    legal_count: int,
    histogram: np.ndarray,
    charge_counts: Counter[int],
    writer: csv.DictWriter,
    handle: TextIO,
    event_handle: TextIO,
    heartbeat_seconds: float,
    metadata: dict[str, object],
    summary_path: Path,
    checkpoint_path: Path,
    completed_frequency_count: int,
    out: TextIO | None,
) -> dict[str, object]:
    spectrum = positive_fourier_spectrum(histogram)
    top = top_frequencies(spectrum)
    top_set = set(top)
    ranks = {frequency: rank for rank, frequency in enumerate(top, start=1)}
    frequencies = np.arange(denominator, dtype=np.float64)
    target_phase = np.exp(-2j * np.pi * frequencies * target / denominator)
    target_terms = target_phase * spectrum
    inversion = target_terms.sum() / denominator
    conjugate_error = max(
        (abs(spectrum[k].conjugate() - spectrum[denominator - k]) for k in range(1, denominator)),
        default=0.0,
    )
    energies = np.zeros(denominator, dtype=np.float64)
    last_heartbeat = time.time()
    for frequency in range(denominator):
        minimum, resonant_fraction, energy = toggle_phase_metrics(frequency, denominator, charge_counts)
        energies[frequency] = energy
        value = spectrum[frequency]
        target_value = target_terms[frequency]
        divisor = math.gcd(frequency, denominator)
        writer.writerow(
            {
                "n": n,
                "u": u,
                "z": n - u,
                "denominator": denominator,
                "frequency": frequency,
                "frequency_gcd": divisor,
                "additive_order": denominator // divisor,
                "z_real": f"{value.real:.17g}",
                "z_imag": f"{value.imag:.17g}",
                "magnitude": f"{abs(value):.17g}",
                "normalized_magnitude": f"{abs(value) / legal_count:.17g}",
                "target_real": f"{target_value.real:.17g}",
                "target_imag": f"{target_value.imag:.17g}",
                "minimum_toggle_phase_distance": f"{minimum:.17g}",
                "resonant_fraction_1_16": f"{resonant_fraction:.17g}",
                "toggle_phase_energy": f"{energy:.17g}",
                "top16_outlier": int(frequency in top_set),
                "outlier_rank": ranks.get(frequency, ""),
            }
        )
        now = time.time()
        if now - last_heartbeat >= heartbeat_seconds:
            handle.flush()
            metadata["spectrum_frequencies"] = completed_frequency_count + frequency + 1
            metadata["current"] = {
                "row": [n, u],
                "stage": "spectrum",
                "row_count": legal_count,
                "frequency": frequency,
            }
            _checkpoint(metadata, summary_path, checkpoint_path)
            if out is not None:
                print(
                    f"[heartbeat] row=({n},{u}) spectrum={frequency + 1}/{denominator}",
                    file=out,
                    flush=True,
                )
            last_heartbeat = now
    handle.flush()
    metadata["spectrum_frequencies"] = completed_frequency_count + denominator
    _checkpoint(metadata, summary_path, checkpoint_path)

    check_frequencies = tuple(dict.fromkeys((0, 1, denominator - 1, *top[:3])))
    transfer_errors = []
    for frequency in check_frequencies:
        observed = twisted_transfer_sum(n=n, u=u, frequency=frequency)
        error = abs(observed - spectrum[frequency])
        transfer_errors.append(error)
        event_handle.write(
            json.dumps(
                {
                    "event": "transfer_check",
                    "n": n,
                    "u": u,
                    "frequency": frequency,
                    "histogram_real": spectrum[frequency].real,
                    "histogram_imag": spectrum[frequency].imag,
                    "transfer_real": observed.real,
                    "transfer_imag": observed.imag,
                    "absolute_error": error,
                }
            )
            + "\n"
        )
    for rank, frequency in enumerate(top, start=1):
        minimum, resonant_fraction, energy = toggle_phase_metrics(frequency, denominator, charge_counts)
        event_handle.write(
            json.dumps(
                {
                    "event": "top16_outlier",
                    "n": n,
                    "u": u,
                    "rank": rank,
                    "frequency": frequency,
                    "normalized_magnitude": abs(spectrum[frequency]) / legal_count,
                    "minimum_toggle_phase_distance": minimum,
                    "resonant_fraction_1_16": resonant_fraction,
                    "toggle_phase_energy": energy,
                }
            )
            + "\n"
        )
    event_handle.flush()
    magnitudes = np.abs(spectrum[1:]) / legal_count
    return {
        "top": top,
        "max_nontrivial": float(magnitudes.max(initial=0.0)),
        "rms_nontrivial": float(np.sqrt(np.mean(magnitudes**2))) if len(magnitudes) else 0.0,
        "inversion": inversion,
        "conjugate_error": float(conjugate_error),
        "transfer_error": max(transfer_errors, default=0.0),
        "correlation": _correlation(magnitudes, -energies[1:]),
    }


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = sys.stdout,
) -> dict[str, object]:
    """Run the exact legal spectrum and upward-cube supply atlas."""
    if heartbeat_seconds <= 0 or checkpoint_every < 1:
        raise ValueError("heartbeat and checkpoint intervals must be positive")
    for n, u in rows:
        validate_row(n, u)

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    spectrum_path = output_prefix.with_name(output_prefix.name + "_spectrum.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    event_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (bridge_path, spectrum_path, row_path, event_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    metadata: dict[str, object] = {
        "status": "running / partial",
        "rows": [list(row) for row in rows],
        "completed_rows": 0,
        "legal_bridges": 0,
        "spectrum_frequencies": 0,
        "target_hits": 0,
        "bridge_path": str(bridge_path),
        "spectrum_path": str(spectrum_path),
        "row_path": str(row_path),
        "event_path": str(event_path),
        "checkpoint_path": str(checkpoint_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, summary_path, checkpoint_path)

    with (
        bridge_path.open("x", newline="", encoding="utf-8") as bridge_handle,
        spectrum_path.open("x", newline="", encoding="utf-8") as spectrum_handle,
        row_path.open("x", newline="", encoding="utf-8") as row_handle,
        event_path.open("x", encoding="utf-8") as event_handle,
    ):
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        spectrum_writer = csv.DictWriter(spectrum_handle, fieldnames=SPECTRUM_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        bridge_writer.writeheader()
        spectrum_writer.writeheader()
        row_writer.writeheader()
        bridge_handle.flush()
        spectrum_handle.flush()
        row_handle.flush()

        for n, u in rows:
            z, denominator = validate_row(n, u)
            increments = lower_mechanical_increments(u, z)
            weights = mechanical_weights(u, z)
            target = sum(weights) % denominator
            histogram = np.zeros(denominator, dtype=np.int64)
            toggle_dimensions = []
            charge_counts: Counter[int] = Counter()
            target_hits = 0
            row_count = 0
            last_heartbeat = time.time()
            if out is not None:
                print(
                    f"[progress] row=({n},{u}) D={denominator} enumeration=start",
                    file=out,
                    flush=True,
                )
            for bridge in iter_legal_bridges(u, z):
                row_count += 1
                loss = rooted_loss(bridge, weights)
                residue = loss % denominator
                histogram[residue] += 1
                hit = residue == target
                target_hits += int(hit)
                phases, charges = upward_toggle_data(
                    bridge,
                    increments=increments,
                    weights=weights,
                    denominator=denominator,
                )
                toggle_dimensions.append(len(phases))
                charge_counts.update(charges)
                ordinal = int(metadata["legal_bridges"]) + 1
                bridge_writer.writerow(
                    {
                        "ordinal": ordinal,
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "height": max(bridge),
                        "area": sum(bridge),
                        "rooted_loss": loss,
                        "obstruction_residue": residue,
                        "target_residue": target,
                        "target_hit": int(hit),
                        "upward_toggle_dimension": len(phases),
                        "upward_toggle_phases": json.dumps(phases, separators=(",", ":")),
                        "upward_toggle_charges": json.dumps(charges, separators=(",", ":")),
                    }
                )
                metadata["legal_bridges"] = ordinal
                metadata["target_hits"] = int(metadata["target_hits"]) + int(hit)
                now = time.time()
                if row_count % checkpoint_every == 0:
                    bridge_handle.flush()
                    metadata["current"] = {"row": [n, u], "stage": "enumeration", "row_count": row_count}
                    _checkpoint(metadata, summary_path, checkpoint_path)
                if now - last_heartbeat >= heartbeat_seconds:
                    bridge_handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] row=({n},{u}) bridges={row_count}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now
            bridge_handle.flush()

            expected = math.comb(n, u) // n
            if row_count != expected or int(histogram.sum()) != expected:
                raise ArithmeticError("legal population count disagrees with the rational-Catalan count")
            metadata["current"] = {"row": [n, u], "stage": "spectrum", "row_count": row_count}
            _checkpoint(metadata, summary_path, checkpoint_path)
            spectral = _stream_spectrum(
                n=n,
                u=u,
                denominator=denominator,
                target=target,
                legal_count=row_count,
                histogram=histogram,
                charge_counts=charge_counts,
                writer=spectrum_writer,
                handle=spectrum_handle,
                event_handle=event_handle,
                heartbeat_seconds=heartbeat_seconds,
                metadata=metadata,
                summary_path=summary_path,
                checkpoint_path=checkpoint_path,
                completed_frequency_count=int(metadata["spectrum_frequencies"]),
                out=out,
            )
            inversion = spectral["inversion"]
            inversion_error = abs(inversion - target_hits)
            tolerance = 1e-8 * max(1, row_count)
            if inversion_error > tolerance:
                raise ArithmeticError("target Fourier inversion disagrees with the exact histogram")
            if float(spectral["transfer_error"]) > tolerance:
                raise ArithmeticError("twisted transfer disagrees with the exact histogram transform")

            occupied = int(np.count_nonzero(histogram))
            collision_pairs = int(sum(int(count) * (int(count) - 1) // 2 for count in histogram if count > 1))
            dimensions = np.asarray(toggle_dimensions, dtype=np.int64)
            row_writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "legal_bridges": row_count,
                    "expected_legal_bridges": expected,
                    "target_residue": target,
                    "target_hits": target_hits,
                    "occupied_residues": occupied,
                    "collision_pairs": collision_pairs,
                    "maximum_fiber_size": int(histogram.max(initial=0)),
                    "mean_upward_toggle_dimension": f"{float(dimensions.mean()):.17g}",
                    "median_upward_toggle_dimension": f"{float(np.median(dimensions)):.17g}",
                    "minimum_upward_toggle_dimension": int(dimensions.min()),
                    "maximum_upward_toggle_dimension": int(dimensions.max()),
                    "zero_toggle_bridges": int(np.count_nonzero(dimensions == 0)),
                    "distinct_toggle_charges": len(charge_counts),
                    "toggle_charge_occurrences": charge_counts.total(),
                    "max_nontrivial_normalized_magnitude": f"{spectral['max_nontrivial']:.17g}",
                    "rms_nontrivial_normalized_magnitude": f"{spectral['rms_nontrivial']:.17g}",
                    "target_inversion_real": f"{inversion.real:.17g}",
                    "target_inversion_imag": f"{inversion.imag:.17g}",
                    "target_inversion_error": f"{inversion_error:.17g}",
                    "conjugate_symmetry_error": f"{spectral['conjugate_error']:.17g}",
                    "transfer_max_error": f"{spectral['transfer_error']:.17g}",
                    "magnitude_negative_energy_correlation": f"{spectral['correlation']:.17g}",
                    "top16_frequencies": json.dumps(spectral["top"], separators=(",", ":")),
                }
            )
            row_handle.flush()
            metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
            metadata["current"] = {"row": [n, u], "stage": "complete"}
            _checkpoint(metadata, summary_path, checkpoint_path)
            if out is not None:
                print(
                    f"[progress] row=({n},{u}) complete bridges={row_count} "
                    f"occupied={occupied} target_hits={target_hits} "
                    f"max_norm={spectral['max_nontrivial']:.6g}",
                    file=out,
                    flush=True,
                )

    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    _checkpoint(metadata, summary_path, checkpoint_path)
    if out is not None:
        print(
            f"[complete] rows={metadata['completed_rows']} bridges={metadata['legal_bridges']} "
            f"frequencies={metadata['spectrum_frequencies']}",
            file=out,
            flush=True,
        )
    return metadata


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", type=parse_row, required=True, metavar="n/u")
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    args = parser.parse_args(argv)
    run_probe(
        rows=args.rows,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
