#!/usr/bin/env python3
"""Optimize full-space two-step-gap witnesses for EIS-R16."""

from __future__ import annotations

import argparse
import csv
import json
import math
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence, TextIO

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_two_step_gap import (
    P_STAR,
    affine_permutation,
    conjugate_permutation,
    family_label,
    heartbeat,
    parse_ints,
)

SCHEMA_VERSION = 1
DEFAULT_MODULI = (5, 7, 17, 31, 65, 127, 257, 511, 1025, 2047, 4097, 8191, 16385, 32767, 65537, 131071)
DEFAULT_NULL_SEEDS = (0, 1)
TRIGGER_MODULUS = 1024
TRIGGER_GAP = 1e-3

ROW_FIELDS = (
    "schema_version",
    "modulus",
    "family",
    "exponent",
    "gamma_upper",
    "sigma_witness",
    "rayleigh",
    "eigen_residual",
    "mean_residual",
    "dense_gamma",
    "dense_difference",
    "falsification_trigger",
    "iterations_limit",
    "solver_tolerance",
)
NULL_FIELDS = (
    "schema_version",
    "modulus",
    "null_seed",
    "gamma_upper",
    "sigma_witness",
    "rayleigh",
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
class FullGapWitness:
    modulus: int
    gamma_upper: float
    sigma_witness: float
    rayleigh: float
    eigen_residual: float
    mean_residual: float


def output_paths(prefix: Path) -> OutputPaths:
    """Return all durable outputs for a full-gap prefix."""
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        nulls=prefix.with_name(prefix.name + "-nulls.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def apply_permutation(vector: np.ndarray, permutation: np.ndarray) -> np.ndarray:
    """Apply the point-mass permutation operator to a vector."""
    result = np.empty_like(vector)
    result[permutation] = vector
    return result


def apply_permutation_adjoint(vector: np.ndarray, permutation: np.ndarray) -> np.ndarray:
    """Apply the adjoint of the point-mass permutation operator."""
    return vector[permutation]


def project_mean_zero(vector: np.ndarray) -> np.ndarray:
    """Orthogonally project a real vector away from the constants."""
    return vector - np.mean(vector)


def apply_two_step(
    vector: np.ndarray,
    first: np.ndarray,
    second: np.ndarray,
    *,
    p: float,
) -> np.ndarray:
    """Apply ``((1-p)I+p*second)((1-p)I+p*first)``."""
    after_first = (1.0 - p) * vector + p * apply_permutation(vector, first)
    return (1.0 - p) * after_first + p * apply_permutation(after_first, second)


def apply_two_step_adjoint(
    vector: np.ndarray,
    first: np.ndarray,
    second: np.ndarray,
    *,
    p: float,
) -> np.ndarray:
    """Apply the adjoint of :func:`apply_two_step`."""
    after_second = (1.0 - p) * vector + p * apply_permutation_adjoint(vector, second)
    return (1.0 - p) * after_second + p * apply_permutation_adjoint(after_second, first)


def dense_gap(modulus: int, comparison_permutation: np.ndarray, *, p: float = P_STAR) -> float:
    """Return the dense mean-zero two-step singular gap for a small modulus."""
    first = affine_permutation(modulus, 1)
    identity = np.eye(modulus)
    matrices = []
    for permutation in (first, comparison_permutation):
        matrix = np.zeros((modulus, modulus))
        matrix[permutation, np.arange(modulus)] = 1.0
        matrices.append((1.0 - p) * identity + p * matrix)
    constant = np.ones((modulus, 1)) / math.sqrt(modulus)
    projection = identity - constant @ constant.T
    singular_values = np.linalg.svd(
        projection @ matrices[1] @ matrices[0] @ projection,
        compute_uv=False,
    )
    return 1.0 - float(singular_values[0])


def full_gap_witness(
    modulus: int,
    comparison_permutation: np.ndarray,
    *,
    p: float = P_STAR,
    solver_tolerance: float = 1e-11,
    max_iterations: int = 5000,
    start_seed: int,
) -> FullGapWitness:
    """Optimize a two-step witness over the complete mean-zero space."""
    if len(comparison_permutation) != modulus:
        raise ValueError("comparison permutation has the wrong modulus")
    first = affine_permutation(modulus, 1)

    def normal_matvec(vector: np.ndarray) -> np.ndarray:
        mean_zero = project_mean_zero(vector)
        image = apply_two_step(mean_zero, first, comparison_permutation, p=p)
        adjoint = apply_two_step_adjoint(image, first, comparison_permutation, p=p)
        return project_mean_zero(adjoint)

    operator = LinearOperator(
        shape=(modulus, modulus),
        matvec=normal_matvec,
        rmatvec=normal_matvec,
        dtype=np.dtype(np.float64),
    )
    rng = np.random.Generator(np.random.PCG64(start_seed))
    start = project_mean_zero(rng.standard_normal(modulus))
    start /= np.linalg.norm(start)
    eigenvalues, eigenvectors = eigsh(
        operator,
        k=1,
        which="LA",
        v0=start,
        tol=solver_tolerance,
        maxiter=max_iterations,
        return_eigenvectors=True,
    )
    vector = project_mean_zero(eigenvectors[:, 0])
    vector /= np.linalg.norm(vector)
    image = apply_two_step(vector, first, comparison_permutation, p=p)
    rayleigh = float(image @ image)
    sigma = math.sqrt(max(0.0, min(1.0, rayleigh)))
    gamma_upper = 1.0 - sigma
    residual = float(np.linalg.norm(normal_matvec(vector) - rayleigh * vector))
    mean_residual = abs(float(np.mean(vector)))
    if residual > 1e-8 or mean_residual > 1e-8:
        raise ArithmeticError("full-space eigensolve failed its residual gate")
    if not 0.0 <= gamma_upper < 1.0:
        raise ArithmeticError("full-space gap witness is outside [0, 1)")
    return FullGapWitness(
        modulus=modulus,
        gamma_upper=gamma_upper,
        sigma_witness=sigma,
        rayleigh=rayleigh,
        eigen_residual=residual,
        mean_residual=mean_residual,
    )


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    handle.write(json.dumps({"event": event, "time": time.time(), **payload}, sort_keys=True) + "\n")
    handle.flush()


def _csv_row(payload: dict[str, object]) -> dict[str, object]:
    return {key: f"{value:.17g}" if isinstance(value, float) else value for key, value in payload.items()}


def _summary_text(
    rows: Sequence[dict[str, object]],
    nulls: Sequence[dict[str, object]],
    *,
    command: str,
    session_name: str,
) -> str:
    triggered = [row for row in rows if bool(row["falsification_trigger"])]
    lines = [
        "# EIS Full-Space Gap Manifest",
        "",
        "Status: complete finite probe outcome; supporting evidence only",
        "",
        f"- session: `{session_name}`",
        f"- command: `{command}`",
        f"- completed moduli: {len(rows)}",
        f"- completed nulls: {len(nulls)}",
        f"- falsification-trigger count: {len(triggered)}",
        "- exact domain: pinned `2^k-1` and `2^k+1` panel from 5 through 131071",
        "",
        "| threshold | count at M >= 1024 |",
        "|---:|---:|",
    ]
    for threshold in (1e-2, 1e-3, 1e-4, 1e-6):
        count = sum(int(row["modulus"]) >= TRIGGER_MODULUS and float(row["gamma_upper"]) < threshold for row in rows)
        lines.append(f"| {threshold:.0e} | {count} |")
    lines.extend(
        [
            "",
            "| family | initial gamma upper | terminal gamma upper | terminal / initial |",
            "|---|---:|---:|---:|",
        ]
    )
    for family in ("minus", "plus"):
        selected = sorted((row for row in rows if row["family"] == family), key=lambda row: int(row["modulus"]))
        initial = float(selected[0]["gamma_upper"])
        terminal = float(selected[-1]["gamma_upper"])
        lines.append(f"| {family} | {initial:.12g} | {terminal:.12g} | {terminal / initial:.6g} |")
    lines.extend(
        [
            "",
            "Each value is an explicit full-space witness upper bound. Finite values do not",
            "prove an asymptotic law or a fixed-weight coefficient estimate.",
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
    solver_tolerance: float,
    max_iterations: int,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the full-space panel with durable streaming outputs."""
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
    accepted_nulls: list[dict[str, object]] = []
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
                family, exponent = family_label(modulus)
                second = affine_permutation(modulus, 2)
                checkpoint.update(status="running", current_task=f"actual:{modulus}")
                _write_json_atomic(paths.checkpoint, checkpoint)
                _event(events_handle, "solve_start", kind="actual", modulus=modulus)
                print(f"[solve] kind=actual modulus={modulus}", file=out, flush=True)
                with heartbeat(f"actual:{modulus}", out=out, seconds=heartbeat_seconds):
                    actual = full_gap_witness(
                        modulus,
                        second,
                        solver_tolerance=solver_tolerance,
                        max_iterations=max_iterations,
                        start_seed=1_000_000 + modulus,
                    )
                dense_value = dense_gap(modulus, second) if modulus <= 31 else math.nan
                dense_difference = abs(actual.gamma_upper - dense_value) if modulus <= 31 else math.nan
                if modulus <= 31 and dense_difference > 1e-10:
                    raise ArithmeticError("matrix-free witness disagrees with dense SVD")
                trigger = modulus >= TRIGGER_MODULUS and actual.gamma_upper < TRIGGER_GAP
                row: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "modulus": modulus,
                    "family": family,
                    "exponent": exponent,
                    "gamma_upper": actual.gamma_upper,
                    "sigma_witness": actual.sigma_witness,
                    "rayleigh": actual.rayleigh,
                    "eigen_residual": actual.eigen_residual,
                    "mean_residual": actual.mean_residual,
                    "dense_gamma": dense_value,
                    "dense_difference": dense_difference,
                    "falsification_trigger": trigger,
                    "iterations_limit": max_iterations,
                    "solver_tolerance": solver_tolerance,
                }
                rows_writer.writerow(_csv_row(row))
                rows_handle.flush()
                accepted_rows.append(row)
                checkpoint.update(
                    completed_moduli=len(accepted_rows),
                    current_task=None,
                    last_modulus=modulus,
                    last_gamma_upper=actual.gamma_upper,
                )
                _write_json_atomic(paths.checkpoint, checkpoint)
                _event(events_handle, "solve_complete", kind="actual", **asdict(actual))
                print(
                    f"[accepted] kind=actual modulus={modulus} gamma_upper={actual.gamma_upper:.10g} "
                    f"residual={actual.eigen_residual:.3g} trigger={trigger}",
                    file=out,
                    flush=True,
                )
                for null_seed in null_seeds:
                    checkpoint.update(current_task=f"null:{modulus}:{null_seed}")
                    _write_json_atomic(paths.checkpoint, checkpoint)
                    _event(events_handle, "solve_start", kind="null", modulus=modulus, null_seed=null_seed)
                    print(f"[solve] kind=null modulus={modulus} seed={null_seed}", file=out, flush=True)
                    null_permutation = conjugate_permutation(second, 10_000 * modulus + null_seed)
                    with heartbeat(f"null:{modulus}:{null_seed}", out=out, seconds=heartbeat_seconds):
                        null = full_gap_witness(
                            modulus,
                            null_permutation,
                            solver_tolerance=solver_tolerance,
                            max_iterations=max_iterations,
                            start_seed=2_000_000 + 10 * modulus + null_seed,
                        )
                    null_row: dict[str, object] = {
                        "schema_version": SCHEMA_VERSION,
                        "modulus": modulus,
                        "null_seed": null_seed,
                        "gamma_upper": null.gamma_upper,
                        "sigma_witness": null.sigma_witness,
                        "rayleigh": null.rayleigh,
                        "eigen_residual": null.eigen_residual,
                        "mean_residual": null.mean_residual,
                    }
                    nulls_writer.writerow(_csv_row(null_row))
                    nulls_handle.flush()
                    accepted_nulls.append(null_row)
                    checkpoint.update(completed_nulls=len(accepted_nulls), current_task=None)
                    _write_json_atomic(paths.checkpoint, checkpoint)
                    _event(events_handle, "solve_complete", kind="null", null_seed=null_seed, **asdict(null))
                    print(
                        f"[accepted] kind=null modulus={modulus} seed={null_seed} gamma_upper={null.gamma_upper:.10g}",
                        file=out,
                        flush=True,
                    )
            paths.summary.write_text(
                _summary_text(accepted_rows, accepted_nulls, command=command, session_name=session_name),
                encoding="utf-8",
            )
            checkpoint.update(status="complete", current_task=None)
            _write_json_atomic(paths.checkpoint, checkpoint)
            _event(events_handle, "complete", **checkpoint)
            print(
                f"[complete] moduli={len(accepted_rows)} nulls={len(accepted_nulls)}",
                file=out,
                flush=True,
            )
            return checkpoint
    except BaseException as error:
        checkpoint.update(status="failed", error=repr(error))
        _write_json_atomic(paths.checkpoint, checkpoint)
        if paths.events.exists():
            with paths.events.open("a", encoding="utf-8") as events_handle:
                _event(events_handle, "failed", error=repr(error), current_task=checkpoint.get("current_task"))
        print(f"[failed] {error!r}", file=out, flush=True)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--moduli", type=parse_ints, default=DEFAULT_MODULI)
    parser.add_argument("--null-seeds", type=parse_ints, default=DEFAULT_NULL_SEEDS)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--solver-tolerance", type=float, default=1e-11)
    parser.add_argument("--max-iterations", type=int, default=5000)
    parser.add_argument("--session-name", default="eis_gap_02")
    parser.add_argument("--command", default="")
    args = parser.parse_args()

    def stop(signum: int, _frame: object) -> None:
        raise RuntimeError(f"received {signal.Signals(signum).name}")

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGHUP, stop)
    run_probe(
        moduli=args.moduli,
        null_seeds=args.null_seeds,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        solver_tolerance=args.solver_tolerance,
        max_iterations=args.max_iterations,
        session_name=args.session_name,
        command=args.command,
    )


if __name__ == "__main__":
    main()
