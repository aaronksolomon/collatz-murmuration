#!/usr/bin/env python3
"""Stream a finite two-step-gap falsification panel for EIS-R16."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import threading
import time
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import median
from typing import Iterator, Sequence, TextIO

import numpy as np

ROW_N = 217_976_794_617
ROW_U = 137_528_045_312
P_STAR = ROW_U / ROW_N
DEFAULT_MODULI = (5, 7, 17, 31, 65, 127, 257, 511, 1025, 2047, 4097, 8191)
DEFAULT_NULL_SEEDS = (0, 1, 2, 3)
TRIGGER_MODULUS = 1024
TRIGGER_GAP = 1e-3
SCHEMA_VERSION = 1

ROW_FIELDS = (
    "schema_version",
    "modulus",
    "family",
    "exponent",
    "orbit_count",
    "lambda_witness",
    "gamma_upper",
    "eigen_residual",
    "mean_residual",
    "null_min",
    "null_median",
    "null_max",
    "falsification_trigger",
)
NULL_FIELDS = (
    "schema_version",
    "modulus",
    "null_seed",
    "orbit_count",
    "lambda_witness",
    "gamma_upper",
    "eigen_residual",
    "mean_residual",
)


@dataclass(frozen=True)
class OutputPaths:
    rows: Path
    nulls: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.rows, self.nulls, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class GapWitness:
    modulus: int
    orbit_count: int
    lambda_witness: float
    gamma_upper: float
    eigen_residual: float
    mean_residual: float


def output_paths(prefix: Path) -> OutputPaths:
    """Return every durable output path for ``prefix``."""
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        nulls=prefix.with_name(prefix.name + "-nulls.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def affine_permutation(modulus: int, offset: int) -> np.ndarray:
    """Return the permutation ``x -> 3*x + offset (mod modulus)``."""
    if modulus <= 1 or math.gcd(modulus, 6) != 1:
        raise ValueError("modulus must exceed one and be coprime to six")
    permutation = (3 * np.arange(modulus, dtype=np.int64) + offset) % modulus
    if np.unique(permutation).size != modulus:
        raise ArithmeticError("affine map is not a permutation")
    return permutation


def conjugate_permutation(permutation: np.ndarray, seed: int) -> np.ndarray:
    """Randomly relabel a permutation while preserving its cycle type."""
    modulus = len(permutation)
    rng = np.random.Generator(np.random.PCG64(seed))
    relabel = rng.permutation(modulus)
    inverse = np.empty(modulus, dtype=np.int64)
    inverse[relabel] = np.arange(modulus, dtype=np.int64)
    conjugate = inverse[permutation[relabel]]
    if np.unique(conjugate).size != modulus:
        raise ArithmeticError("null conjugate is not a permutation")
    return conjugate


def orbit_partition(permutation: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return orbit identifiers and sizes for a finite permutation."""
    modulus = len(permutation)
    orbit_ids = np.full(modulus, -1, dtype=np.int64)
    sizes: list[int] = []
    for start in range(modulus):
        if orbit_ids[start] >= 0:
            continue
        orbit_id = len(sizes)
        current = start
        size = 0
        while orbit_ids[current] < 0:
            orbit_ids[current] = orbit_id
            size += 1
            current = int(permutation[current])
        if current != start:
            raise ArithmeticError("permutation traversal merged distinct orbits")
        sizes.append(size)
    size_array = np.asarray(sizes, dtype=np.int64)
    if np.any(orbit_ids < 0) or int(size_array.sum()) != modulus:
        raise ArithmeticError("orbit partition does not cover the residue set")
    return orbit_ids, size_array


def normalized_quotient_laplacian(
    orbit_ids: np.ndarray,
    orbit_sizes: np.ndarray,
    permutation: np.ndarray,
    *,
    max_orbits: int,
) -> np.ndarray:
    """Return the normalized W1-edge Laplacian on W0-orbit constants."""
    orbit_count = len(orbit_sizes)
    if orbit_count > max_orbits:
        raise ArithmeticError(f"orbit count {orbit_count} exceeds cap {max_orbits}")
    left = orbit_ids
    right = orbit_ids[permutation]
    laplacian = np.zeros((orbit_count, orbit_count), dtype=np.float64)
    np.add.at(laplacian, (left, left), 1.0)
    np.add.at(laplacian, (right, right), 1.0)
    np.add.at(laplacian, (left, right), -1.0)
    np.add.at(laplacian, (right, left), -1.0)
    if not np.allclose(laplacian, laplacian.T, atol=1e-12, rtol=0.0):
        raise ArithmeticError("quotient Laplacian is not symmetric")
    if not np.allclose(laplacian.sum(axis=1), 0.0, atol=1e-10, rtol=0.0):
        raise ArithmeticError("quotient Laplacian has nonzero row sum")
    inverse_sqrt = 1.0 / np.sqrt(orbit_sizes.astype(np.float64))
    return inverse_sqrt[:, None] * laplacian * inverse_sqrt[None, :]


def gap_witness(
    modulus: int,
    comparison_permutation: np.ndarray,
    *,
    p: float = P_STAR,
    max_orbits: int = 4096,
) -> GapWitness:
    """Return the best W0-fixed witness bound found by dense quotient solve."""
    if not 0.0 < p < 1.0:
        raise ValueError("p must lie strictly between zero and one")
    w0 = affine_permutation(modulus, 1)
    if len(comparison_permutation) != modulus:
        raise ValueError("comparison permutation has the wrong modulus")
    orbit_ids, orbit_sizes = orbit_partition(w0)
    normalized = normalized_quotient_laplacian(
        orbit_ids,
        orbit_sizes,
        comparison_permutation,
        max_orbits=max_orbits,
    )
    constant = np.sqrt(orbit_sizes.astype(np.float64) / modulus)
    constant_residual = float(np.linalg.norm(normalized @ constant))
    if constant_residual > 1e-10:
        raise ArithmeticError("constant quotient vector is not in the kernel")
    householder_vector = constant.copy()
    householder_vector[0] -= 1.0
    householder_norm = float(householder_vector @ householder_vector)
    if householder_norm <= 0.0:
        raise ArithmeticError("quotient has no mean-zero dimension")
    complement = np.eye(len(constant), dtype=np.float64)[:, 1:]
    complement -= 2.0 * householder_vector[:, None] * householder_vector[1:][None, :] / householder_norm
    reduced = complement.T @ normalized @ complement
    eigenvalues, eigenvectors = np.linalg.eigh(reduced)
    vector = complement @ eigenvectors[:, 0]
    mean_residual = abs(float(constant @ vector))
    rayleigh = float(vector @ (normalized @ vector))
    rayleigh = max(0.0, rayleigh)
    eigen_residual = float(np.linalg.norm(normalized @ vector - rayleigh * vector))
    if mean_residual > 1e-9 or eigen_residual > 1e-8:
        raise ArithmeticError("quotient eigensolve failed its residual gate")
    radicand = 1.0 - p * (1.0 - p) * rayleigh
    if not -1e-12 <= radicand <= 1.0 + 1e-12:
        raise ArithmeticError("witness norm is outside its valid range")
    gamma_upper = 1.0 - math.sqrt(min(1.0, max(0.0, radicand)))
    if not 0.0 <= gamma_upper < 1.0:
        raise ArithmeticError("gap witness is outside [0, 1)")
    return GapWitness(
        modulus=modulus,
        orbit_count=len(orbit_sizes),
        lambda_witness=rayleigh,
        gamma_upper=gamma_upper,
        eigen_residual=eigen_residual,
        mean_residual=mean_residual,
    )


def family_label(modulus: int) -> tuple[str, int]:
    """Identify the pinned power-of-two family for a modulus."""
    for exponent in range(2, 64):
        if modulus == 2**exponent - 1:
            return "minus", exponent
        if modulus == 2**exponent + 1:
            return "plus", exponent
    return "custom", 0


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    record = {"event": event, "time": time.time(), **payload}
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    handle.flush()


@contextmanager
def heartbeat(label: str, *, out: TextIO, seconds: float) -> Iterator[None]:
    """Print a heartbeat while a dense quotient solve is active."""
    stopped = threading.Event()

    def emit() -> None:
        started = time.monotonic()
        while not stopped.wait(seconds):
            print(f"[heartbeat] task={label} elapsed={time.monotonic() - started:.1f}s", file=out, flush=True)

    thread = threading.Thread(target=emit, daemon=True)
    thread.start()
    try:
        yield
    finally:
        stopped.set()
        thread.join()


def _summary_text(rows: Sequence[dict[str, object]], *, command: str, session_name: str) -> str:
    triggered = [row for row in rows if bool(row["falsification_trigger"])]
    lines = [
        "# EIS Two-Step-Gap Pilot Manifest",
        "",
        "Status: complete finite probe outcome; supporting evidence only",
        "",
        f"- session: `{session_name}`",
        f"- command: `{command}`",
        f"- completed moduli: {len(rows)}",
        f"- falsification-trigger count: {len(triggered)}",
        "- exact domain: pinned `2^k-1` and `2^k+1` panel from 5 through 8191",
        "- null model: four seeded random conjugates of `W1` per modulus",
        "",
        "| family | initial gamma upper | terminal gamma upper | terminal / initial |",
        "|---|---:|---:|---:|",
    ]
    for family in ("minus", "plus"):
        selected = sorted((row for row in rows if row["family"] == family), key=lambda row: int(row["modulus"]))
        if not selected:
            continue
        initial = float(selected[0]["gamma_upper"])
        terminal = float(selected[-1]["gamma_upper"])
        ratio = terminal / initial if initial else 0.0
        lines.append(f"| {family} | {initial:.12g} | {terminal:.12g} | {ratio:.6g} |")
    lines.extend(
        [
            "",
            "The trigger is finite-panel evidence only. It does not prove asymptotic decay,",
            "control fixed-weight coefficient extraction, or establish a full-D endpoint bound.",
            "",
        ]
    )
    return "\n".join(lines)


def run_probe(
    *,
    moduli: Sequence[int],
    null_seeds: Sequence[int],
    output_prefix: Path,
    heartbeat_seconds: float,
    max_orbits: int,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the pinned panel with durable streaming outputs."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output: {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    checkpoint: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "starting",
        "session_name": session_name,
        "command": command,
        "moduli": list(moduli),
        "null_seeds": list(null_seeds),
        "completed_moduli": 0,
        "completed_nulls": 0,
        "current_task": None,
    }
    _write_json_atomic(paths.checkpoint, checkpoint)
    accepted_rows: list[dict[str, object]] = []
    try:
        with (
            paths.rows.open("x", newline="", encoding="utf-8") as rows_handle,
            paths.nulls.open("x", newline="", encoding="utf-8") as nulls_handle,
            paths.events.open("x", encoding="utf-8") as events_handle,
        ):
            rows_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
            nulls_writer = csv.DictWriter(nulls_handle, fieldnames=NULL_FIELDS)
            rows_writer.writeheader()
            nulls_writer.writeheader()
            rows_handle.flush()
            nulls_handle.flush()
            _event(events_handle, "start", moduli=list(moduli), null_seeds=list(null_seeds))
            for modulus in moduli:
                if modulus <= 1 or math.gcd(modulus, 6) != 1:
                    raise ValueError(f"invalid modulus {modulus}")
                family, exponent = family_label(modulus)
                checkpoint.update(status="running", current_task=f"actual:{modulus}")
                _write_json_atomic(paths.checkpoint, checkpoint)
                _event(events_handle, "solve_start", modulus=modulus, kind="actual")
                print(f"[solve] kind=actual modulus={modulus}", file=out, flush=True)
                with heartbeat(f"actual:{modulus}", out=out, seconds=heartbeat_seconds):
                    actual = gap_witness(
                        modulus,
                        affine_permutation(modulus, 2),
                        max_orbits=max_orbits,
                    )
                _event(events_handle, "solve_complete", kind="actual", **asdict(actual))
                null_values: list[float] = []
                for null_seed in null_seeds:
                    checkpoint.update(current_task=f"null:{modulus}:{null_seed}")
                    _write_json_atomic(paths.checkpoint, checkpoint)
                    _event(events_handle, "solve_start", modulus=modulus, kind="null", null_seed=null_seed)
                    print(f"[solve] kind=null modulus={modulus} seed={null_seed}", file=out, flush=True)
                    w1 = affine_permutation(modulus, 2)
                    null_permutation = conjugate_permutation(w1, 10_000 * modulus + null_seed)
                    with heartbeat(f"null:{modulus}:{null_seed}", out=out, seconds=heartbeat_seconds):
                        null = gap_witness(modulus, null_permutation, max_orbits=max_orbits)
                    null_row = {
                        "schema_version": SCHEMA_VERSION,
                        "modulus": modulus,
                        "null_seed": null_seed,
                        "orbit_count": null.orbit_count,
                        "lambda_witness": f"{null.lambda_witness:.17g}",
                        "gamma_upper": f"{null.gamma_upper:.17g}",
                        "eigen_residual": f"{null.eigen_residual:.17g}",
                        "mean_residual": f"{null.mean_residual:.17g}",
                    }
                    nulls_writer.writerow(null_row)
                    nulls_handle.flush()
                    null_values.append(null.gamma_upper)
                    checkpoint["completed_nulls"] = int(checkpoint["completed_nulls"]) + 1
                    _write_json_atomic(paths.checkpoint, checkpoint)
                    _event(events_handle, "solve_complete", kind="null", null_seed=null_seed, **asdict(null))
                trigger = modulus >= TRIGGER_MODULUS and actual.gamma_upper < TRIGGER_GAP
                row: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "modulus": modulus,
                    "family": family,
                    "exponent": exponent,
                    "orbit_count": actual.orbit_count,
                    "lambda_witness": actual.lambda_witness,
                    "gamma_upper": actual.gamma_upper,
                    "eigen_residual": actual.eigen_residual,
                    "mean_residual": actual.mean_residual,
                    "null_min": min(null_values),
                    "null_median": median(null_values),
                    "null_max": max(null_values),
                    "falsification_trigger": trigger,
                }
                rows_writer.writerow(
                    {key: f"{value:.17g}" if isinstance(value, float) else value for key, value in row.items()}
                )
                rows_handle.flush()
                accepted_rows.append(row)
                checkpoint.update(
                    completed_moduli=len(accepted_rows),
                    current_task=None,
                    last_modulus=modulus,
                    last_gamma_upper=actual.gamma_upper,
                )
                _write_json_atomic(paths.checkpoint, checkpoint)
                print(
                    f"[accepted] modulus={modulus} orbits={actual.orbit_count} "
                    f"gamma_upper={actual.gamma_upper:.8g} null_median={median(null_values):.8g} "
                    f"trigger={trigger}",
                    file=out,
                    flush=True,
                )
            paths.summary.write_text(
                _summary_text(accepted_rows, command=command, session_name=session_name),
                encoding="utf-8",
            )
            checkpoint.update(status="complete", current_task=None)
            _write_json_atomic(paths.checkpoint, checkpoint)
            _event(events_handle, "complete", **checkpoint)
            print(f"[complete] moduli={len(accepted_rows)}", file=out, flush=True)
            return checkpoint
    except BaseException as error:
        checkpoint.update(status="failed", error=repr(error))
        _write_json_atomic(paths.checkpoint, checkpoint)
        if paths.events.exists():
            with paths.events.open("a", encoding="utf-8") as events_handle:
                _event(events_handle, "failed", error=repr(error), current_task=checkpoint.get("current_task"))
        print(f"[failed] {error!r}", file=out, flush=True)
        raise


def parse_ints(value: str) -> tuple[int, ...]:
    """Parse a comma-separated integer list."""
    parsed = tuple(int(item.strip()) for item in value.split(",") if item.strip())
    if not parsed:
        raise argparse.ArgumentTypeError("list must contain at least one integer")
    return parsed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--moduli", type=parse_ints, default=DEFAULT_MODULI)
    parser.add_argument("--null-seeds", type=parse_ints, default=DEFAULT_NULL_SEEDS)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--max-orbits", type=int, default=4096)
    parser.add_argument("--session-name", default="eis_gap_01")
    parser.add_argument("--command", default="")
    args = parser.parse_args()
    run_probe(
        moduli=args.moduli,
        null_seeds=args.null_seeds,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        max_orbits=args.max_orbits,
        session_name=args.session_name,
        command=args.command,
    )


if __name__ == "__main__":
    main()
