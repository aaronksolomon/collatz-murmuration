"""Probe Lorenz frontiers for candidate correction concentration."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from dataclasses import dataclass
from math import comb
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.correction_budget import (
    candidate_cycle_effective_support,
    candidate_cycle_lorenz_prefixes,
    low_candidate_coordinate_count,
)
from collatz.cycles import (
    all_words_with_u,
    boundary_run_pairs,
    cycle_denominator,
    cyclic_rotations,
    parity_vector_to_int,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.survey_integer_near_cycles import parse_row

RESIDUAL_TOLERANCE = 1e-12


@dataclass(frozen=True)
class LorenzRecord:
    """One word scored by floor and candidate-correction Lorenz prefixes."""

    word: tuple[int, ...]
    word_int: int
    floor_ratio: float
    effective_support: float
    lorenz_prefixes: tuple[float, ...]
    local_minima: int
    max_one_run: int
    max_zero_run: int
    ab_hamming_distance: int
    low_count_1_1: int
    low_count_1_5: int
    low_count_2: int


@dataclass(frozen=True)
class ResidualRecord:
    """One residual against the AB Lorenz curve."""

    prefix_size: int
    residual: float
    word_int: int
    floor_ratio: float
    lorenz: float
    effective_support: float
    ab_hamming_distance: int
    runs: tuple[int, int, int]
    run_delta: tuple[int, int, int]
    low_counts: tuple[int, int, int]
    low_count_delta: tuple[int, int, int]
    low_rho_positions: tuple[int, ...]


@dataclass(frozen=True)
class FrontierRecord:
    """Best concentration record for one threshold and prefix size."""

    threshold: float
    prefix_size: int
    count: int
    max_lorenz: float
    max_lorenz_word_int: int
    max_lorenz_floor: float
    max_lorenz_effective_support: float
    max_lorenz_ab_hamming: int
    max_lorenz_runs: tuple[int, int, int]
    max_lorenz_low_counts: tuple[int, int, int]
    max_floor_lorenz: float
    max_floor_lorenz_word_int: int
    max_floor_lorenz_floor: float
    max_floor_lorenz_effective_support: float
    max_floor_lorenz_ab_hamming: int
    max_floor_lorenz_runs: tuple[int, int, int]
    max_floor_lorenz_low_counts: tuple[int, int, int]
    ab_lorenz: float
    ab_floor_lorenz: float


def cyclic_hamming_distance(word: tuple[int, ...], target: tuple[int, ...]) -> int:
    """Return minimum Hamming distance over cyclic rotations of target."""
    if len(word) != len(target):
        raise ValueError("words must have the same length")
    return min(
        sum(left != right for left, right in zip(word, rotation, strict=True))
        for rotation in cyclic_rotations(target)
    )


def run_stats(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return local-minimum count, max one-run, and max zero-run."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return (0, 0, 0)
    return (
        len(pairs),
        max(one_run for one_run, _zero_run in pairs),
        max(zero_run for _one_run, zero_run in pairs),
    )


def score_word(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_weight: float,
) -> LorenzRecord:
    """Return Lorenz concentration metrics for a positive-denominator word."""
    local_minima, max_one_run, max_zero_run = run_stats(word)
    return LorenzRecord(
        word=word,
        word_int=parity_vector_to_int(word),
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        effective_support=candidate_cycle_effective_support(word),
        lorenz_prefixes=candidate_cycle_lorenz_prefixes(word),
        local_minima=local_minima,
        max_one_run=max_one_run,
        max_zero_run=max_zero_run,
        ab_hamming_distance=cyclic_hamming_distance(word, ab_word),
        low_count_1_1=low_candidate_coordinate_count(word, 1.1),
        low_count_1_5=low_candidate_coordinate_count(word, 1.5),
        low_count_2=low_candidate_coordinate_count(word, 2.0),
    )


def candidate_words(
    row: tuple[int, int],
    *,
    samples: int,
    exact_limit: int,
    rng: random.Random,
) -> Iterable[tuple[int, ...]]:
    """Yield exact words when small enough, otherwise random fixed-row samples."""
    length, odd_steps = row
    exact_count = comb(length, odd_steps)
    if exact_count <= exact_limit:
        yield from all_words_with_u(length, odd_steps)
        return
    for _ in range(samples):
        yield random_fixed_row_word(row, rng)


def selected_lorenz(record: LorenzRecord, prefix_size: int) -> float:
    """Return cumulative top-k share, saturating at one."""
    if not record.lorenz_prefixes:
        return 0.0
    index = min(prefix_size, len(record.lorenz_prefixes)) - 1
    return record.lorenz_prefixes[index]


def record_runs(record: LorenzRecord) -> tuple[int, int, int]:
    """Return compact run stats for display."""
    return (record.local_minima, record.max_one_run, record.max_zero_run)


def record_low_counts(record: LorenzRecord) -> tuple[int, int, int]:
    """Return compact low-coordinate counts for display."""
    return (record.low_count_1_1, record.low_count_1_5, record.low_count_2)


def tuple_delta(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    """Return componentwise tuple difference."""
    return tuple(a - b for a, b in zip(left, right, strict=True))


def low_rho_positions(word: tuple[int, ...], count: int) -> tuple[int, ...]:
    """Return positions of the lowest rho coordinates relative to the minimum root."""
    if count <= 0:
        raise ValueError("count must be positive")
    rhos = rho_vector(word)
    minimum_index = min(range(len(rhos)), key=lambda index: (rhos[index], index))
    ordered = sorted(range(len(rhos)), key=lambda index: (rhos[index], index))[:count]
    return tuple((index - minimum_index) % len(word) for index in ordered)


def frontier_records(
    records: tuple[LorenzRecord, ...],
    *,
    ab_record: LorenzRecord,
    thresholds: tuple[float, ...],
    prefix_sizes: tuple[int, ...],
) -> tuple[FrontierRecord, ...]:
    """Return concentration frontiers by floor threshold and top-k prefix."""
    frontiers = []
    for threshold in thresholds:
        selected = tuple(record for record in records if record.floor_ratio >= threshold)
        for prefix_size in prefix_sizes:
            ab_lorenz = selected_lorenz(ab_record, prefix_size)
            if not selected:
                frontiers.append(
                    FrontierRecord(
                        threshold=threshold,
                        prefix_size=prefix_size,
                        count=0,
                        max_lorenz=0.0,
                        max_lorenz_word_int=0,
                        max_lorenz_floor=0.0,
                        max_lorenz_effective_support=0.0,
                        max_lorenz_ab_hamming=0,
                        max_lorenz_runs=(0, 0, 0),
                        max_lorenz_low_counts=(0, 0, 0),
                        max_floor_lorenz=0.0,
                        max_floor_lorenz_word_int=0,
                        max_floor_lorenz_floor=0.0,
                        max_floor_lorenz_effective_support=0.0,
                        max_floor_lorenz_ab_hamming=0,
                        max_floor_lorenz_runs=(0, 0, 0),
                        max_floor_lorenz_low_counts=(0, 0, 0),
                        ab_lorenz=ab_lorenz,
                        ab_floor_lorenz=ab_lorenz,
                    )
                )
                continue
            max_lorenz = max(selected, key=lambda record: selected_lorenz(record, prefix_size))
            max_floor_lorenz = max(
                selected,
                key=lambda record: record.floor_ratio * selected_lorenz(record, prefix_size),
            )
            frontiers.append(
                FrontierRecord(
                    threshold=threshold,
                    prefix_size=prefix_size,
                    count=len(selected),
                    max_lorenz=selected_lorenz(max_lorenz, prefix_size),
                    max_lorenz_word_int=max_lorenz.word_int,
                    max_lorenz_floor=max_lorenz.floor_ratio,
                    max_lorenz_effective_support=max_lorenz.effective_support,
                    max_lorenz_ab_hamming=max_lorenz.ab_hamming_distance,
                    max_lorenz_runs=record_runs(max_lorenz),
                    max_lorenz_low_counts=record_low_counts(max_lorenz),
                    max_floor_lorenz=max_floor_lorenz.floor_ratio
                    * selected_lorenz(max_floor_lorenz, prefix_size),
                    max_floor_lorenz_word_int=max_floor_lorenz.word_int,
                    max_floor_lorenz_floor=max_floor_lorenz.floor_ratio,
                    max_floor_lorenz_effective_support=max_floor_lorenz.effective_support,
                    max_floor_lorenz_ab_hamming=max_floor_lorenz.ab_hamming_distance,
                    max_floor_lorenz_runs=record_runs(max_floor_lorenz),
                    max_floor_lorenz_low_counts=record_low_counts(max_floor_lorenz),
                    ab_lorenz=ab_lorenz,
                    ab_floor_lorenz=ab_record.floor_ratio * ab_lorenz,
                )
            )
    return tuple(frontiers)


def residual_records(
    records: tuple[LorenzRecord, ...],
    *,
    ab_record: LorenzRecord,
    prefix_sizes: tuple[int, ...],
    top: int,
    high_floor_threshold: float,
) -> tuple[tuple[str, tuple[ResidualRecord, ...]], ...]:
    """Return positive and high-floor negative residual witness groups."""
    if top <= 0:
        raise ValueError("top must be positive")
    ab_runs = record_runs(ab_record)
    ab_low_counts = record_low_counts(ab_record)
    groups: list[tuple[str, tuple[ResidualRecord, ...]]] = []
    for prefix_size in prefix_sizes:
        ab_lorenz = selected_lorenz(ab_record, prefix_size)
        residuals = tuple(
            ResidualRecord(
                prefix_size=prefix_size,
                residual=record.floor_ratio * selected_lorenz(record, prefix_size) - ab_lorenz,
                word_int=record.word_int,
                floor_ratio=record.floor_ratio,
                lorenz=selected_lorenz(record, prefix_size),
                effective_support=record.effective_support,
                ab_hamming_distance=record.ab_hamming_distance,
                runs=record_runs(record),
                run_delta=tuple_delta(record_runs(record), ab_runs),
                low_counts=record_low_counts(record),
                low_count_delta=tuple_delta(record_low_counts(record), ab_low_counts),
                low_rho_positions=low_rho_positions(
                    record.word,
                    min(prefix_size, len(record.word)),
                ),
            )
            for record in records
        )
        positive = tuple(
            sorted(
                (record for record in residuals if record.residual > RESIDUAL_TOLERANCE),
                key=lambda record: record.residual,
                reverse=True,
            )[:top]
        )
        negative_high_floor = tuple(
            sorted(
                (
                    record
                    for record in residuals
                    if record.floor_ratio >= high_floor_threshold
                    and record.residual <= RESIDUAL_TOLERANCE
                ),
                key=lambda record: record.residual,
            )[:top]
        )
        groups.append((f"k={prefix_size} positive residual", positive))
        groups.append(
            (
                f"k={prefix_size} negative residual floor>={high_floor_threshold:g}",
                negative_high_floor,
            )
        )
    return tuple(groups)


def print_report(
    *,
    row: tuple[int, int],
    exact: bool,
    records: tuple[LorenzRecord, ...],
    ab_record: LorenzRecord,
    frontiers: tuple[FrontierRecord, ...],
    residual_groups: tuple[tuple[str, tuple[ResidualRecord, ...]], ...],
) -> None:
    """Print markdown report."""
    mode = "exact" if exact else "sampled"
    print("# Candidate Correction Lorenz Frontier")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(f"mode: {mode}")
    print(f"records: {len(records)}")
    print(f"AB word int: {ab_record.word_int}")
    print(f"AB effective support: {ab_record.effective_support:.6g}")
    print()
    print(
        "| floor threshold | k | count | max L_k | floor at max | "
        "max word | max eff | max ham | max runs | max low counts | "
        "max floor*L_k | floor at product | product word | product eff | product ham | "
        "product runs | product low counts | AB L_k | AB floor*L_k |"
    )
    print(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for record in frontiers:
        print(
            f"| {record.threshold:.3g} | {record.prefix_size} | {record.count} | "
            f"{record.max_lorenz:.6g} | {record.max_lorenz_floor:.6g} | "
            f"{record.max_lorenz_word_int} | {record.max_lorenz_effective_support:.4g} | "
            f"{record.max_lorenz_ab_hamming} | {record.max_lorenz_runs} | "
            f"{record.max_lorenz_low_counts} | {record.max_floor_lorenz:.6g} | "
            f"{record.max_floor_lorenz_floor:.6g} | {record.max_floor_lorenz_word_int} | "
            f"{record.max_floor_lorenz_effective_support:.4g} | "
            f"{record.max_floor_lorenz_ab_hamming} | {record.max_floor_lorenz_runs} | "
            f"{record.max_floor_lorenz_low_counts} | "
            f"{record.ab_lorenz:.6g} | {record.ab_floor_lorenz:.6g} |"
        )
    print()
    print("## Residual Witnesses")
    print()
    print("Residual is `floor_ratio * L_k - L_k(AB)`.")
    for label, records in residual_groups:
        print()
        print(f"### {label}")
        print()
        if not records:
            print("No records.")
            continue
        print(
            "| rank | residual | word int | floor | L_k | eff | AB ham | runs | run delta | "
            "low counts | low-count delta | low-rho positions |"
        )
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(records, start=1):
            print(
                f"| {rank} | {record.residual:.6g} | {record.word_int} | "
                f"{record.floor_ratio:.6g} | {record.lorenz:.6g} | "
                f"{record.effective_support:.4g} | {record.ab_hamming_distance} | "
                f"{record.runs} | {record.run_delta} | {record.low_counts} | "
                f"{record.low_count_delta} | {record.low_rho_positions} |"
            )


def run_probe(
    *,
    row: tuple[int, int],
    samples: int,
    exact_limit: int,
    thresholds: tuple[float, ...],
    prefix_sizes: tuple[int, ...],
    seed: int,
    output: Path | None,
    residual_top: int,
    residual_floor_threshold: float,
) -> tuple[FrontierRecord, ...]:
    """Run the Lorenz frontier probe."""
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    exact = comb(*row) <= exact_limit
    records = tuple(
        score_word(word, ab_word=ab_word, ab_weight=ab_weight)
        for word in candidate_words(row, samples=samples, exact_limit=exact_limit, rng=rng)
        if cycle_denominator(word) > 0
    )
    ab_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    frontiers = frontier_records(
        records,
        ab_record=ab_record,
        thresholds=thresholds,
        prefix_sizes=prefix_sizes,
    )
    residual_groups = residual_records(
        records,
        ab_record=ab_record,
        prefix_sizes=prefix_sizes,
        top=residual_top,
        high_floor_threshold=residual_floor_threshold,
    )
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                row=row,
                exact=exact,
                records=records,
                ab_record=ab_record,
                frontiers=frontiers,
                residual_groups=residual_groups,
            )
    else:
        print_report(
            row=row,
            exact=exact,
            records=records,
            ab_record=ab_record,
            frontiers=frontiers,
            residual_groups=residual_groups,
        )
    return frontiers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--samples", type=int, default=5000)
    parser.add_argument("--exact-limit", type=int, default=150_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--prefix-size", type=int, action="append", default=None)
    parser.add_argument("--residual-top", type=int, default=8)
    parser.add_argument("--residual-floor-threshold", type=float, default=0.75)
    parser.add_argument("--seed", type=int, default=20260606)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.exact_limit <= 0:
        raise SystemExit("--exact-limit must be positive")
    prefix_sizes = tuple(args.prefix_size or (1, 2, 3, 5, 8, 13))
    if any(prefix_size <= 0 for prefix_size in prefix_sizes):
        raise SystemExit("--prefix-size values must be positive")
    if args.residual_top <= 0:
        raise SystemExit("--residual-top must be positive")
    run_probe(
        row=args.row,
        samples=args.samples,
        exact_limit=args.exact_limit,
        thresholds=tuple(args.threshold or (0.0, 0.2, 0.35, 0.5, 0.75, 0.9)),
        prefix_sizes=prefix_sizes,
        seed=args.seed,
        output=args.output,
        residual_top=args.residual_top,
        residual_floor_threshold=args.residual_floor_threshold,
    )
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
