"""Screen Mahler measures for the R51 two-Knight-interval polynomials.

For ``B = 1 + max(J)`` and

``J = [c1, d1) union [c2, B)``, ``1 <= c1 < d1 < c2 < B``, R51 gives

``Q_J(X) = X^B - X^(B-c1) + X^(B-d1) - X^(B-c2) + 1``.

This probe evaluates the logarithmic Mahler measure by periodic quadrature on
the unit circle.  It exhausts all endpoint triples through a requested degree
and samples declared larger degrees.  Every evaluated polynomial is streamed
to CSV; progress, current extrema, arguments, and counters are checkpointed
after every batch.  The highest coarse candidates receive doubled-grid checks
at normal completion.

The calculation is an empirical screen, not a proof of a Mahler bound.
"""

from __future__ import annotations

import argparse
import csv
import heapq
import itertools
import json
import math
import random
import time
from collections.abc import Iterable, Iterator
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

SUB_TWO_N_TARGET = 1.5776716048667756
R44_TARGET = 1.4949859615611805


@dataclass(frozen=True)
class Candidate:
    degree: int
    c1: int
    d1: int
    c2: int

    @property
    def exponents(self) -> tuple[int, int, int, int, int]:
        return (
            self.degree,
            self.degree - self.c1,
            self.degree - self.d1,
            self.degree - self.c2,
            0,
        )


def validate_candidate(candidate: Candidate) -> None:
    """Validate the two nonempty, separated half-open intervals."""
    if not 1 <= candidate.c1 < candidate.d1 < candidate.c2 < candidate.degree:
        raise ValueError("endpoints must satisfy 1 <= c1 < d1 < c2 < degree")


def polynomial_coefficients(candidate: Candidate) -> np.ndarray:
    """Return descending coefficients of the corresponding R51 polynomial."""
    validate_candidate(candidate)
    coefficients = np.zeros(candidate.degree + 1, dtype=np.float64)
    for exponent, sign in zip(candidate.exponents, (1.0, -1.0, 1.0, -1.0, 1.0), strict=True):
        coefficients[candidate.degree - exponent] += sign
    return coefficients


def exact_log_mahler_from_roots(candidate: Candidate) -> float:
    """Compute a low-degree cross-check from all numerical roots."""
    roots = np.roots(polynomial_coefficients(candidate))
    return float(np.log(np.maximum(1.0, np.abs(roots))).sum())


def phase_table(max_degree: int, grid_size: int, *, offset: float = 0.371) -> np.ndarray:
    """Precompute powers on a shifted uniform unit-circle grid."""
    if max_degree < 1:
        raise ValueError("max_degree must be positive")
    if grid_size < 32:
        raise ValueError("grid_size must be at least 32")
    angles = 2.0 * np.pi * (np.arange(grid_size, dtype=np.float64) + offset) / grid_size
    exponents = np.arange(max_degree + 1, dtype=np.float64)
    return np.exp(1j * np.outer(exponents, angles))


def log_mahler_batch(candidates: list[Candidate], phases: np.ndarray) -> np.ndarray:
    """Evaluate shifted trapezoidal estimates for a candidate batch."""
    if not candidates:
        return np.empty(0, dtype=np.float64)
    exponents = np.asarray([candidate.exponents for candidate in candidates], dtype=np.int64)
    if int(exponents.max()) >= phases.shape[0]:
        raise ValueError("phase table does not cover candidate degree")
    values = (
        phases[exponents[:, 0]]
        - phases[exponents[:, 1]]
        + phases[exponents[:, 2]]
        - phases[exponents[:, 3]]
        + phases[exponents[:, 4]]
    )
    magnitudes = np.maximum(np.abs(values), np.finfo(np.float64).tiny)
    return np.log(magnitudes).mean(axis=1)


def exhaustive_candidates(max_degree: int) -> Iterator[Candidate]:
    """Yield every two-interval polynomial through ``max_degree``."""
    for degree in range(4, max_degree + 1):
        for c1, d1, c2 in itertools.combinations(range(1, degree), 3):
            yield Candidate(degree, c1, d1, c2)


def sampled_candidates(degree: int, count: int, rng: random.Random) -> Iterator[Candidate]:
    """Yield distinct uniformly sampled endpoint triples for one degree."""
    population = math.comb(degree - 1, 3)
    if count >= population:
        for c1, d1, c2 in itertools.combinations(range(1, degree), 3):
            yield Candidate(degree, c1, d1, c2)
        return
    seen: set[tuple[int, int, int]] = set()
    while len(seen) < count:
        endpoints = tuple(sorted(rng.sample(range(1, degree), 3)))
        if endpoints in seen:
            continue
        seen.add(endpoints)
        yield Candidate(degree, *endpoints)


def _batched(candidates: Iterable[Candidate], batch_size: int) -> Iterator[list[Candidate]]:
    batch: list[Candidate] = []
    for candidate in candidates:
        batch.append(candidate)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


def run_screen(  # noqa: C901 - streamed orchestration keeps checkpoint state together
    output_prefix: Path,
    *,
    exhaustive_max_degree: int,
    sample_degrees: tuple[int, ...],
    samples_per_degree: int,
    grid_size: int,
    batch_size: int,
    refine_top: int,
    seed: int,
    progress_seconds: float = 2.0,
) -> dict[str, object]:
    """Run the streamed finite screen and return final metadata."""
    if exhaustive_max_degree < 4:
        raise ValueError("exhaustive_max_degree must be at least four")
    if any(degree <= exhaustive_max_degree for degree in sample_degrees):
        raise ValueError("sample degrees must exceed exhaustive_max_degree")
    if any(degree < 4 for degree in sample_degrees):
        raise ValueError("sample degrees must be at least four")
    if samples_per_degree < 0:
        raise ValueError("samples_per_degree must be nonnegative")
    if batch_size < 1 or refine_top < 1 or progress_seconds <= 0:
        raise ValueError("batch_size, refine_top, and progress_seconds must be positive")

    candidates_path = output_prefix.with_name(output_prefix.name + "_candidates.csv")
    refinements_path = output_prefix.with_name(output_prefix.name + "_refinements.csv")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    for path in (candidates_path, refinements_path, metadata_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    maximum_degree = max((exhaustive_max_degree, *sample_degrees))
    phases = phase_table(maximum_degree, grid_size)
    rng = random.Random(seed)
    started = time.time()
    last_progress = started
    status = "running"
    evaluated = 0
    above_two_n = 0
    above_r44 = 0
    degree_counts: dict[int, int] = {}
    top_heap: list[tuple[float, int, Candidate]] = []
    serial = 0

    arguments = {
        "exhaustive_max_degree": exhaustive_max_degree,
        "sample_degrees": list(sample_degrees),
        "samples_per_degree": samples_per_degree,
        "grid_size": grid_size,
        "batch_size": batch_size,
        "refine_top": refine_top,
        "seed": seed,
        "sub_two_n_target": SUB_TWO_N_TARGET,
        "r44_target": R44_TARGET,
    }

    def ordered_top() -> list[dict[str, float | int]]:
        return [
            {**asdict(candidate), "log_mahler": value, "mahler": math.exp(value)}
            for value, _, candidate in sorted(top_heap, reverse=True)
        ]

    def checkpoint() -> dict[str, object]:
        payload: dict[str, object] = {
            "status": status,
            "arguments": arguments,
            "candidates_path": str(candidates_path),
            "refinements_path": str(refinements_path),
            "evaluated": evaluated,
            "above_sub_two_n_target": above_two_n,
            "above_r44_target": above_r44,
            "degree_counts": {str(key): value for key, value in sorted(degree_counts.items())},
            "top_candidates": ordered_top(),
            "elapsed_seconds": time.time() - started,
        }
        temporary = metadata_path.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        temporary.replace(metadata_path)
        return payload

    def all_candidates() -> Iterator[Candidate]:
        yield from exhaustive_candidates(exhaustive_max_degree)
        for degree in sample_degrees:
            yield from sampled_candidates(degree, samples_per_degree, rng)

    checkpoint()
    try:
        with candidates_path.open("x", newline="", encoding="utf-8") as handle:
            fieldnames = [
                "degree",
                "c1",
                "d1",
                "c2",
                "log_mahler_grid",
                "mahler_grid",
                "above_sub_two_n_target",
                "above_r44_target",
            ]
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            handle.flush()
            for batch in _batched(all_candidates(), batch_size):
                estimates = log_mahler_batch(batch, phases)
                for candidate, log_measure in zip(batch, estimates, strict=True):
                    measure = math.exp(float(log_measure))
                    two_n_failure = measure >= SUB_TWO_N_TARGET
                    r44_failure = measure >= R44_TARGET
                    writer.writerow(
                        {
                            **asdict(candidate),
                            "log_mahler_grid": f"{float(log_measure):.17g}",
                            "mahler_grid": f"{measure:.17g}",
                            "above_sub_two_n_target": int(two_n_failure),
                            "above_r44_target": int(r44_failure),
                        }
                    )
                    evaluated += 1
                    degree_counts[candidate.degree] = degree_counts.get(candidate.degree, 0) + 1
                    above_two_n += int(two_n_failure)
                    above_r44 += int(r44_failure)
                    serial += 1
                    item = (float(log_measure), serial, candidate)
                    if len(top_heap) < refine_top:
                        heapq.heappush(top_heap, item)
                    elif item[0] > top_heap[0][0]:
                        heapq.heapreplace(top_heap, item)
                handle.flush()
                checkpoint()
                now = time.time()
                if now - last_progress >= progress_seconds:
                    best = ordered_top()[0]
                    print(
                        f"[progress] evaluated={evaluated} degree={batch[-1].degree} "
                        f"above_r44={above_r44} above_sub_two_n={above_two_n} "
                        f"best={best['mahler']:.9f} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_progress = now

        refinement_grids = (grid_size, 2 * grid_size, 4 * grid_size)
        with refinements_path.open("x", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=[
                    "degree",
                    "c1",
                    "d1",
                    "c2",
                    "grid_size",
                    "log_mahler_grid",
                    "mahler_grid",
                    "root_log_mahler",
                    "grid_minus_root",
                ],
            )
            writer.writeheader()
            for _, _, candidate in sorted(top_heap, reverse=True):
                root_value = exact_log_mahler_from_roots(candidate) if candidate.degree <= 128 else None
                for refinement_grid in refinement_grids:
                    refinement_phases = phase_table(candidate.degree, refinement_grid)
                    value = float(log_mahler_batch([candidate], refinement_phases)[0])
                    writer.writerow(
                        {
                            **asdict(candidate),
                            "grid_size": refinement_grid,
                            "log_mahler_grid": f"{value:.17g}",
                            "mahler_grid": f"{math.exp(value):.17g}",
                            "root_log_mahler": "" if root_value is None else f"{root_value:.17g}",
                            "grid_minus_root": "" if root_value is None else f"{value - root_value:.17g}",
                        }
                    )
                    handle.flush()
        status = "complete"
    except BaseException:
        status = "interrupted"
        raise
    finally:
        payload = checkpoint()
        print(
            f"[summary] status={status} evaluated={evaluated} above_r44={above_r44} above_sub_two_n={above_two_n}",
            flush=True,
        )
    return payload


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--exhaustive-max-degree", type=int, default=32)
    parser.add_argument("--sample-degrees", default="64,128,256,512,1024")
    parser.add_argument("--samples-per-degree", type=int, default=20_000)
    parser.add_argument("--grid-size", type=int, default=4096)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--refine-top", type=int, default=40)
    parser.add_argument("--seed", type=int, default=20260717)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    sample_degrees = tuple(int(value) for value in args.sample_degrees.split(",") if value)
    run_screen(
        args.output_prefix,
        exhaustive_max_degree=args.exhaustive_max_degree,
        sample_degrees=sample_degrees,
        samples_per_degree=args.samples_per_degree,
        grid_size=args.grid_size,
        batch_size=args.batch_size,
        refine_top=args.refine_top,
        seed=args.seed,
        progress_seconds=args.progress_seconds,
    )


if __name__ == "__main__":
    main()
