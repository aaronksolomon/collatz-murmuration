"""Catalog cap-aware Pareto witnesses and compare integer near-return windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import centered_log_walk_range, minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, cycle_denominator, uniform_ab_parity_vector
from tools.probe_cycle_candidate_frontier import pressure_score
from tools.probe_floor_cokernel import FloorCokernelRecord, as_word, parse_row
from tools.rescore_integer_near_cycle_frontiers import RescoredWindow, rescore_paths
from tools.search_cycle_frontier import (
    ab_shell_words,
    beam_search,
    random_words,
    run_word_stream,
)


@dataclass(frozen=True)
class CatalogEntry:
    """One comparable word-performance witness."""

    family: str
    source: str
    row: tuple[int, int]
    floor_ratio: float
    absorbed_gcd: int
    absorbed_bits: float
    pressure: float
    block_count: int
    extra_zeros: int
    log_range_bits: float
    word: tuple[int, ...]
    relative_gap: float | None = None
    seed: int | None = None


def word_shape(word: tuple[int, ...]) -> tuple[int, int, float]:
    """Return block count, extra zeros, and centered log-walk range."""
    pairs = boundary_run_pairs(word)
    extra_zeros = (len(word) - sum(word)) - len(pairs)
    return len(pairs), extra_zeros, centered_log_walk_range(word)


def entry_from_record(
    *,
    family: str,
    source: str,
    row: tuple[int, int],
    record: FloorCokernelRecord,
    denominator_bits: float,
) -> CatalogEntry:
    """Build a catalog entry from a rational-cycle word record."""
    block_count, extra_zeros, log_range = word_shape(record.word)
    return CatalogEntry(
        family=family,
        source=source,
        row=row,
        floor_ratio=record.floor_ratio,
        absorbed_gcd=record.absorbed_gcd,
        absorbed_bits=record.absorbed_bits,
        pressure=pressure_score(record, denominator_bits=denominator_bits),
        block_count=block_count,
        extra_zeros=extra_zeros,
        log_range_bits=log_range,
        word=record.word,
    )


def entry_from_window(window: RescoredWindow) -> CatalogEntry:
    """Build a catalog entry from an integer near-return window."""
    block_count, extra_zeros, log_range = word_shape(window.word)
    return CatalogEntry(
        family="integer_near_return",
        source=window.saved.source.name,
        row=window.row,
        floor_ratio=window.floor_ratio,
        absorbed_gcd=window.absorbed_gcd,
        absorbed_bits=window.absorbed_bits,
        pressure=window.pressure,
        block_count=block_count,
        extra_zeros=extra_zeros,
        log_range_bits=log_range,
        word=window.word,
        relative_gap=window.relative_gap,
        seed=window.saved.seed,
    )


def dedupe_entries(entries: list[CatalogEntry]) -> list[CatalogEntry]:
    """Deduplicate entries by row, family, source, and word."""
    by_key: dict[tuple[tuple[int, int], str, str, tuple[int, ...]], CatalogEntry] = {}
    for entry in entries:
        by_key.setdefault((entry.row, entry.family, entry.source, entry.word), entry)
    return list(by_key.values())


def searched_entries(
    *,
    rows: tuple[tuple[int, int], ...],
    random_samples: int,
    ab_shell_samples: int,
    ab_shell_swaps: int,
    beam_rounds: int,
    beam_children: int,
    beam_swaps: int,
    beam_width: int,
    beam_seed_random: int,
    pareto_limit: int,
    floor_caps: tuple[float, ...],
    rng: random.Random,
) -> list[CatalogEntry]:
    """Return cap-aware Pareto search entries for rows."""
    entries: list[CatalogEntry] = []
    for row in rows:
        length, odd_steps = row
        signed_denominator = cycle_denominator((1,) * odd_steps + (0,) * (length - odd_steps))
        if signed_denominator <= 0:
            continue
        denominator = abs(signed_denominator)
        denominator_bits = log2(denominator)
        ab_word = uniform_ab_parity_vector(length, odd_steps)
        ab_weight = minimum_reciprocal_prefix_weight(ab_word)
        stream_results = []
        if random_samples:
            stream_results.append(
                run_word_stream(
                    "random",
                    random_words(
                        length=length,
                        odd_steps=odd_steps,
                        samples=random_samples,
                        rng=rng,
                    ),
                    denominator=denominator,
                    ab_weight=ab_weight,
                    denominator_bits=denominator_bits,
                    pareto_limit=pareto_limit,
                    unique=False,
                    floor_caps=floor_caps,
                )
            )
        if ab_shell_samples:
            stream_results.append(
                run_word_stream(
                    f"ab-shell-{ab_shell_swaps}",
                    ab_shell_words(
                        ab_word=ab_word,
                        samples=ab_shell_samples,
                        swaps=ab_shell_swaps,
                        rng=rng,
                        canonical=False,
                    ),
                    denominator=denominator,
                    ab_weight=ab_weight,
                    denominator_bits=denominator_bits,
                    pareto_limit=pareto_limit,
                    unique=False,
                    floor_caps=floor_caps,
                )
            )
        if beam_rounds:
            seed_words = [ab_word]
            if beam_seed_random:
                seed_words.extend(
                    random_words(
                        length=length,
                        odd_steps=odd_steps,
                        samples=beam_seed_random,
                        rng=rng,
                    )
                )
            stream_results.append(
                beam_search(
                    seeds=tuple(seed_words),
                    denominator=denominator,
                    ab_weight=ab_weight,
                    denominator_bits=denominator_bits,
                    rounds=beam_rounds,
                    children=beam_children,
                    swaps=beam_swaps,
                    width=beam_width,
                    pareto_limit=pareto_limit,
                    floor_caps=floor_caps,
                    rng=rng,
                    unique=False,
                )
            )
        for result in stream_results:
            records = list(result.pareto)
            records.extend(summary.best_absorption for summary in result.floor_caps)
            for record in records:
                if record is None:
                    continue
                entries.append(
                    entry_from_record(
                        family="searched_pareto",
                        source=f"{result.label}",
                        row=row,
                        record=record,
                        denominator_bits=denominator_bits,
                    )
                )
    return dedupe_entries(entries)


def integer_entries(
    paths: tuple[Path, ...],
    *,
    baseline_pool_size: int,
    baseline_samples: int,
    seed: int,
) -> list[CatalogEntry]:
    """Return catalog entries from saved integer near-return reports."""
    summaries = rescore_paths(
        paths,
        baseline_pool_size=baseline_pool_size,
        baseline_samples=baseline_samples,
        seed=seed,
    )
    entries = []
    for summary in summaries:
        for window in summary.windows:
            entries.append(entry_from_window(window))
    return dedupe_entries(entries)


def word_display(word: tuple[int, ...], *, limit: int = 48) -> str:
    """Return compact word text."""
    text = as_word(word)
    return text if len(text) <= limit else text[:limit] + "..."


def print_catalog(entries: list[CatalogEntry], *, top: int) -> None:
    """Print catalog entries sorted by row and pressure."""
    print("# Pareto Witness Catalog")
    print()
    print(
        "| family | source | row | floor | gcd | abs bits | pressure | blocks | +0 | "
        "range | rel gap | seed | word |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    ranked = sorted(
        entries,
        key=lambda entry: (entry.row, -entry.pressure, -entry.floor_ratio, -entry.absorbed_bits),
    )
    row_counts: dict[tuple[int, int], int] = {}
    for entry in ranked:
        row_counts[entry.row] = row_counts.get(entry.row, 0) + 1
        if row_counts[entry.row] > top:
            continue
        gap = "-" if entry.relative_gap is None else f"{entry.relative_gap:.4g}"
        seed = "-" if entry.seed is None else str(entry.seed)
        print(
            f"| {entry.family} | `{entry.source}` | ({entry.row[0]},{entry.row[1]}) | "
            f"{entry.floor_ratio:.3f} | {entry.absorbed_gcd} | "
            f"{entry.absorbed_bits:.2f} | {entry.pressure:.2f} | "
            f"{entry.block_count} | {entry.extra_zeros} | {entry.log_range_bits:.2f} | "
            f"{gap} | {seed} | `{word_display(entry.word)}` |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid arguments."""
    if args.random_samples < 0 or args.ab_shell_samples < 0:
        raise SystemExit("sample counts must be non-negative")
    if args.beam_rounds < 0 or args.beam_seed_random < 0:
        raise SystemExit("beam counts must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--integer-path", action="append", type=Path)
    parser.add_argument("--random-samples", type=int, default=8_000)
    parser.add_argument("--ab-shell-samples", type=int, default=8_000)
    parser.add_argument("--ab-shell-swaps", type=int, default=8)
    parser.add_argument("--beam-rounds", type=int, default=4)
    parser.add_argument("--beam-children", type=int, default=8)
    parser.add_argument("--beam-swaps", type=int, default=4)
    parser.add_argument("--beam-width", type=int, default=50)
    parser.add_argument("--beam-seed-random", type=int, default=20)
    parser.add_argument("--pareto-limit", type=int, default=8)
    parser.add_argument("--floor-cap-bits", action="append", type=float)
    parser.add_argument("--baseline-pool-size", type=int, default=2000)
    parser.add_argument("--baseline-samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260524)
    parser.add_argument("--top", type=int, default=20)
    args = parser.parse_args()
    validate_args(args)

    rng = random.Random(args.seed)
    rows = tuple(args.row or ((233, 147), (317, 200)))
    floor_caps = tuple(args.floor_cap_bits or (1.0, 2.0, 4.0, 8.0))
    entries = searched_entries(
        rows=rows,
        random_samples=args.random_samples,
        ab_shell_samples=args.ab_shell_samples,
        ab_shell_swaps=args.ab_shell_swaps,
        beam_rounds=args.beam_rounds,
        beam_children=args.beam_children,
        beam_swaps=args.beam_swaps,
        beam_width=args.beam_width,
        beam_seed_random=args.beam_seed_random,
        pareto_limit=args.pareto_limit,
        floor_caps=floor_caps,
        rng=rng,
    )
    if args.integer_path:
        entries.extend(
            integer_entries(
                tuple(args.integer_path),
                baseline_pool_size=args.baseline_pool_size,
                baseline_samples=args.baseline_samples,
                seed=args.seed,
            )
        )
    print_catalog(dedupe_entries(entries), top=args.top)


if __name__ == "__main__":
    main()
