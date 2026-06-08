"""Run adversarial traced-window floor scans across rows and filters."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import TraceFloorCandidate, candidate_for_window, candidate_key
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


def parse_m_band(text: str) -> tuple[int, int]:
    """Parse a local-minimum band as MIN:MAX, inclusive."""
    try:
        left, right = text.split(":", 1)
        minimum = int(left)
        maximum = int(right)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("m bands must look like MIN:MAX") from exc
    if minimum < 0 or maximum < minimum:
        raise argparse.ArgumentTypeError("m band must satisfy 0 <= MIN <= MAX")
    return minimum, maximum


@dataclass(frozen=True)
class GridJob:
    """One row adversarial scan job."""

    row: tuple[int, int]
    seeds: range | tuple[int, ...]
    max_steps: int
    floor_bits: int | None


@dataclass(frozen=True)
class GridSummary:
    """Compact summary of one row/filter scan."""

    row: tuple[int, int]
    min_local_minima: int | None
    max_local_minima: int | None
    min_return_bits: float | None
    seen: int
    eligible: int
    matched: int
    floor_q0: float | None
    floor_q50: float | None
    floor_q90: float | None
    floor_top: float | None
    top_m: int | None
    top_return_bits: float | None
    top_height_bits: float | None
    top_green_share: float | None
    top_black_share: float | None
    top_white_share: float | None
    avg_m: float | None
    avg_return_bits: float | None
    avg_floor: float | None
    avg_green_share: float | None
    avg_black_share: float | None
    avg_white_share: float | None

    @property
    def label(self) -> str:
        """Return compact filter label."""
        parts = []
        if self.min_local_minima is not None and self.max_local_minima is not None:
            parts.append(f"m={self.min_local_minima}-{self.max_local_minima}")
        elif self.min_local_minima is not None:
            parts.append(f"m>={self.min_local_minima}")
        elif self.max_local_minima is not None:
            parts.append(f"m<={self.max_local_minima}")
        if self.min_return_bits is not None:
            parts.append(f"Q>={self.min_return_bits:g}")
        return ",".join(parts) if parts else "unfiltered"


def quantile(values: tuple[float, ...], fraction: float) -> float | None:
    """Return nearest-rank quantile for a tuple of floats."""
    if not values:
        return None
    ordered = sorted(values)
    index = round(fraction * (len(ordered) - 1))
    return ordered[index]


@dataclass(frozen=True)
class TracePool:
    """All traced row windows collected for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    candidates: tuple[TraceFloorCandidate, ...]


def chunked(values: range | list[int], size: int) -> Iterable[range | tuple[int, ...]]:
    """Yield bounded chunks without materializing exhaustive seed ranges."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    if isinstance(values, range):
        for start_index in range(0, len(values), size):
            end_index = min(start_index + size, len(values))
            yield values[start_index:end_index]
        return

    for start_index in range(0, len(values), size):
        yield tuple(values[start_index : start_index + size])


def merge_pool(existing: TracePool | None, update: TracePool) -> TracePool:
    """Merge one completed chunk into a row pool."""
    if existing is None:
        return update
    if existing.row != update.row:
        raise ValueError("cannot merge pools for different rows")
    return TracePool(
        row=existing.row,
        seen=existing.seen + update.seen,
        eligible=existing.eligible + update.eligible,
        candidates=(*existing.candidates, *update.candidates),
    )


def summarize_pool(
    pool: TracePool,
    *,
    min_local_minima: int | None,
    max_local_minima: int | None,
    min_return_bits: float | None,
) -> GridSummary:
    """Return compact row/filter summary."""
    candidates = tuple(
        candidate
        for candidate in pool.candidates
        if (min_local_minima is None or candidate.local_minima >= min_local_minima)
        and (max_local_minima is None or candidate.local_minima <= max_local_minima)
        and (min_return_bits is None or candidate.return_bits >= min_return_bits)
    )
    floor_profile = tuple(candidate.ab_floor_ratio for candidate in candidates)
    top = max(candidates, key=candidate_key) if candidates else None

    def average(values: tuple[float, ...]) -> float | None:
        if not values:
            return None
        return sum(values) / len(values)

    return GridSummary(
        row=pool.row,
        min_local_minima=min_local_minima,
        max_local_minima=max_local_minima,
        min_return_bits=min_return_bits,
        seen=pool.seen,
        eligible=pool.eligible,
        matched=len(candidates),
        floor_q0=quantile(floor_profile, 0.0),
        floor_q50=quantile(floor_profile, 0.5),
        floor_q90=quantile(floor_profile, 0.9),
        floor_top=quantile(floor_profile, 1.0),
        top_m=top.local_minima if top is not None else None,
        top_return_bits=top.return_bits if top is not None else None,
        top_height_bits=top.height_bits if top is not None else None,
        top_green_share=top.modular.green_share if top is not None else None,
        top_black_share=top.modular.black_share if top is not None else None,
        top_white_share=top.modular.white_share if top is not None else None,
        avg_m=average(tuple(float(candidate.local_minima) for candidate in candidates)),
        avg_return_bits=average(tuple(candidate.return_bits for candidate in candidates)),
        avg_floor=average(floor_profile),
        avg_green_share=average(tuple(candidate.modular.green_share for candidate in candidates)),
        avg_black_share=average(tuple(candidate.modular.black_share for candidate in candidates)),
        avg_white_share=average(tuple(candidate.modular.white_share for candidate in candidates)),
    )


def run_job(job: GridJob) -> TracePool:
    """Run one row/seed-chunk pool job."""
    ab_word = uniform_ab_parity_vector(*job.row)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    stop_below = (1 << job.floor_bits) if job.floor_bits is not None else None
    seen = 0
    eligible = 0
    candidates: list[TraceFloorCandidate] = []
    for seed in job.seeds:
        seen += 1
        values, _returned = accelerated_integer_excursion(
            seed,
            max_steps=job.max_steps,
            stop_below=stop_below,
        )
        length, _odd_steps = job.row
        if len(values) <= length:
            continue
        eligible += 1
        for left_index in range(len(values) - length):
            candidate = candidate_for_window(
                seed=seed,
                values=values,
                left_index=left_index,
                row=job.row,
                ab_word=ab_word,
                ab_weight=ab_weight,
            )
            if candidate is not None:
                candidates.append(candidate)
    return TracePool(
        row=job.row,
        seen=seen,
        eligible=eligible,
        candidates=tuple(candidates),
    )


def optional_float(value: float | None) -> str:
    """Return CSV-friendly optional float."""
    return "" if value is None else f"{value:.12g}"


def write_csv(path: Path, summaries: tuple[GridSummary, ...]) -> None:
    """Write grid summaries to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "length",
                "odd_steps",
                "filter",
                "min_m",
                "max_m",
                "min_return_bits",
                "seen",
                "eligible",
                "matched",
                "floor_q0",
                "floor_q50",
                "floor_q90",
                "floor_top",
                "top_m",
                "top_return_bits",
                "top_height_bits",
                "top_green_share",
                "top_black_share",
                "top_white_share",
                "avg_m",
                "avg_return_bits",
                "avg_floor",
                "avg_green_share",
                "avg_black_share",
                "avg_white_share",
            )
        )
        for summary in summaries:
            writer.writerow(
                (
                    summary.row[0],
                    summary.row[1],
                    summary.label,
                    summary.min_local_minima if summary.min_local_minima is not None else "",
                    summary.max_local_minima if summary.max_local_minima is not None else "",
                    optional_float(summary.min_return_bits),
                    summary.seen,
                    summary.eligible,
                    summary.matched,
                    optional_float(summary.floor_q0),
                    optional_float(summary.floor_q50),
                    optional_float(summary.floor_q90),
                    optional_float(summary.floor_top),
                    summary.top_m if summary.top_m is not None else "",
                    optional_float(summary.top_return_bits),
                    optional_float(summary.top_height_bits),
                    optional_float(summary.top_green_share),
                    optional_float(summary.top_black_share),
                    optional_float(summary.top_white_share),
                    optional_float(summary.avg_m),
                    optional_float(summary.avg_return_bits),
                    optional_float(summary.avg_floor),
                    optional_float(summary.avg_green_share),
                    optional_float(summary.avg_black_share),
                    optional_float(summary.avg_white_share),
                )
            )
        handle.flush()


def summaries_for_pools(
    pools: Iterable[TracePool],
    filters: Iterable[tuple[int | None, int | None]],
    *,
    min_return_bits: float | None,
) -> tuple[GridSummary, ...]:
    """Return summaries for the current row pools and filters."""
    return tuple(
        summarize_pool(
            pool,
            min_local_minima=min_m,
            max_local_minima=max_m,
            min_return_bits=min_return_bits,
        )
        for pool in pools
        for min_m, max_m in filters
    )


def plot_grid(path: Path, summaries: tuple[GridSummary, ...]) -> None:
    """Write a compact trend plot."""
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise SystemExit("plot output requires optional dependency matplotlib") from exc

    path.parent.mkdir(parents=True, exist_ok=True)
    labels = sorted({summary.label for summary in summaries})
    fig, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
    for label in labels:
        selected = sorted(
            (summary for summary in summaries if summary.label == label),
            key=lambda summary: summary.row[0],
        )
        lengths = [summary.row[0] for summary in selected]
        top_values = [
            summary.floor_top if summary.floor_top is not None else float("nan")
            for summary in selected
        ]
        q90_values = [
            summary.floor_q90 if summary.floor_q90 is not None else float("nan")
            for summary in selected
        ]
        matched_values = [summary.matched for summary in selected]
        axes[0].plot(lengths, top_values, marker="o", label=f"{label} top")
        axes[0].plot(lengths, q90_values, marker=".", linestyle="--", label=f"{label} q90")
        axes[1].plot(lengths, matched_values, marker="o", label=label)

    axes[0].set_ylabel("AB-floor ratio")
    axes[0].set_ylim(0, 1)
    axes[0].grid(True, alpha=0.3)
    axes[0].legend(fontsize=8)
    axes[1].set_xlabel("row length n")
    axes[1].set_ylabel("matched traced windows")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def format_optional(value: float | int | None, *, digits: int = 3) -> str:
    """Return display text for optional values."""
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.{digits}f}"


def print_report(summaries: tuple[GridSummary, ...]) -> None:
    """Print markdown grid summary."""
    print("# Adversarial Trace Grid")
    print()
    print(
        "| row | filter | matched | q50 | q90 | top | top m | top Q bits | "
        "green | black | white | avg floor | avg m | avg green | avg black | avg white |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in sorted(summaries, key=lambda item: (item.row, item.label)):
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | {summary.label} | "
            f"{summary.matched} | {format_optional(summary.floor_q50)} | "
            f"{format_optional(summary.floor_q90)} | {format_optional(summary.floor_top)} | "
            f"{format_optional(summary.top_m)} | {format_optional(summary.top_return_bits)} | "
            f"{format_optional(summary.top_green_share)} | "
            f"{format_optional(summary.top_black_share)} | "
            f"{format_optional(summary.top_white_share)} | "
            f"{format_optional(summary.avg_floor)} | "
            f"{format_optional(summary.avg_m)} | "
            f"{format_optional(summary.avg_green_share)} | "
            f"{format_optional(summary.avg_black_share)} | "
            f"{format_optional(summary.avg_white_share)} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid arguments."""
    if args.workers <= 0:
        raise SystemExit("--workers must be positive")
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.chunk_size <= 0:
        raise SystemExit("--chunk-size must be positive")
    for value in args.min_m:
        if value < 0:
            raise SystemExit("--min-m values must be non-negative")


def build_jobs(
    *,
    rows: tuple[tuple[int, int], ...],
    scans: tuple[BitScan, ...],
    max_steps: int,
    floor_bits: int | None,
    odd_only: bool,
    seed: int,
    chunk_size: int,
) -> tuple[GridJob, ...]:
    """Build row/seed-chunk jobs with deterministic sampled seed supply."""
    jobs: list[GridJob] = []
    for row_index, row in enumerate(rows):
        rng = random.Random(seed + row_index * 10_000)
        for scan in scans:
            seed_values = seeds_for_scan(scan, odd_only=odd_only, rng=rng)
            for seed_chunk in chunked(seed_values, chunk_size):
                jobs.append(
                    GridJob(
                        row=row,
                        seeds=seed_chunk,
                        max_steps=max_steps,
                        floor_bits=floor_bits,
                    )
                )
    return tuple(jobs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--min-m", action="append", type=int, default=[])
    parser.add_argument("--m-band", action="append", type=parse_m_band, default=[])
    parser.add_argument("--no-unfiltered", action="store_true")
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--max-steps", type=int, default=2_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--chunk-size", type=int, default=50_000)
    parser.add_argument("--include-even", action="store_true")
    parser.add_argument("--seed", type=int, default=20260603)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()
    validate_args(args)

    rows = tuple(args.row or ((65, 41),))
    scans = tuple(args.scan or (BitScan(20, 24, samples=5_000),))
    filters: list[tuple[int | None, int | None]] = []
    if not args.no_unfiltered:
        filters.append((None, None))
    filters.extend((min_m, None) for min_m in args.min_m)
    filters.extend(args.m_band)
    jobs = build_jobs(
        rows=rows,
        scans=scans,
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        odd_only=not args.include_even,
        seed=args.seed,
        chunk_size=args.chunk_size,
    )

    pools_by_row: dict[tuple[int, int], TracePool] = {}
    if args.workers == 1:
        for index, job in enumerate(jobs, start=1):
            pool = run_job(job)
            pools_by_row[pool.row] = merge_pool(pools_by_row.get(pool.row), pool)
            if args.csv:
                write_csv(
                    args.csv,
                    summaries_for_pools(
                        pools_by_row.values(),
                        filters,
                        min_return_bits=args.min_return_bits,
                    ),
                )
            print(f"PROGRESS {index}/{len(jobs)}", flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            for index, pool in enumerate(executor.map(run_job, jobs), start=1):
                pools_by_row[pool.row] = merge_pool(pools_by_row.get(pool.row), pool)
                if args.csv:
                    write_csv(
                        args.csv,
                        summaries_for_pools(
                            pools_by_row.values(),
                            filters,
                            min_return_bits=args.min_return_bits,
                        ),
                    )
                print(f"PROGRESS {index}/{len(jobs)}", flush=True)
    pools = tuple(pools_by_row[row] for row in rows if row in pools_by_row)

    summaries = summaries_for_pools(
        pools,
        filters,
        min_return_bits=args.min_return_bits,
    )

    print_report(summaries)
    if args.csv:
        write_csv(args.csv, summaries)
        print(f"\nwrote CSV: {args.csv}")
    if args.plot:
        plot_grid(args.plot, summaries)
        print(f"wrote plot: {args.plot}")


if __name__ == "__main__":
    main()
