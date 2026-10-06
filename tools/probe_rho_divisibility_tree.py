"""Place denominator absorption inside small fixed-row rho-ascent graphs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import Counter, deque
from dataclasses import dataclass
from math import log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_denominator,
    min_rho,
    uniform_ab_parity_vector,
)
from collatz.hercher_analysis import run_pair_offset_terms
from tools.probe_floor_cokernel import as_word, cokernel_gcd, exact_necklaces, parse_row


@dataclass(frozen=True)
class TreeRecord:
    """One fixed-row necklace inside the rho-ascent graph."""

    word: tuple[int, ...]
    min_rho: int
    rank: int
    rank_percentile: float
    floor_ratio: float
    absorbed_gcd: int
    absorbed_bits: float
    exact: bool
    monotone_depth_to_top: int | None
    undirected_distance_to_top: int | None
    discrepancy: int
    local_minima: int
    max_one_run: int
    max_zero_run: int
    largest_term_share: float


def adjacent_swap_neighbors(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Return canonical fixed-row neighbors from cyclic adjacent unequal swaps."""
    neighbors = set()
    length = len(word)
    for index, bit in enumerate(word):
        next_index = (index + 1) % length
        if bit == word[next_index]:
            continue
        moved = list(word)
        moved[index], moved[next_index] = moved[next_index], moved[index]
        neighbors.add(canonical_parity_vector(tuple(moved)))
    neighbors.discard(word)
    return tuple(sorted(neighbors))


def cyclic_interval_discrepancy(word: tuple[int, ...]) -> int:
    """Return max spread of one-counts over equal-length cyclic intervals."""
    length = len(word)
    worst = 0
    doubled = word + word
    prefix = [0]
    for bit in doubled:
        prefix.append(prefix[-1] + bit)
    for width in range(1, length):
        counts = [prefix[start + width] - prefix[start] for start in range(length)]
        worst = max(worst, max(counts) - min(counts))
    return worst


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return max cyclic run length for one bit."""
    if not word:
        return 0
    if all(value == bit for value in word):
        return len(word)
    doubled = word + word
    best = 0
    current = 0
    for value in doubled:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def largest_term_share(word: tuple[int, ...]) -> float:
    """Return largest run-block contribution as a share of cyclic numerator."""
    terms = run_pair_offset_terms(boundary_run_pairs(word))
    total = sum(terms)
    if total == 0:
        return 0.0
    return max(terms) / total


def shortest_distances(
    words: tuple[tuple[int, ...], ...],
    starts: tuple[tuple[int, ...], ...],
    adjacency: dict[tuple[int, ...], tuple[tuple[int, ...], ...]],
) -> dict[tuple[int, ...], int]:
    """Return unweighted graph distances from any start."""
    distances = {start: 0 for start in starts}
    queue = deque(starts)
    while queue:
        word = queue.popleft()
        for neighbor in adjacency[word]:
            if neighbor in distances:
                continue
            distances[neighbor] = distances[word] + 1
            queue.append(neighbor)
    return {word: distances[word] for word in words if word in distances}


def ascent_distances_to_top(
    words: tuple[tuple[int, ...], ...],
    maxima: tuple[tuple[int, ...], ...],
    values: dict[tuple[int, ...], int],
    adjacency: dict[tuple[int, ...], tuple[tuple[int, ...], ...]],
) -> dict[tuple[int, ...], int]:
    """Return shortest distance to top following strictly increasing rho_min."""
    reverse_edges: dict[tuple[int, ...], list[tuple[int, ...]]] = {word: [] for word in words}
    for word in words:
        for neighbor in adjacency[word]:
            if values[neighbor] > values[word]:
                reverse_edges[neighbor].append(word)
    distances = {word: 0 for word in maxima}
    queue = deque(maxima)
    while queue:
        word = queue.popleft()
        for lower in reverse_edges[word]:
            if lower in distances:
                continue
            distances[lower] = distances[word] + 1
            queue.append(lower)
    return distances


def range_summary(values: Iterable[float | int]) -> tuple[float, float, float]:
    """Return min/median/max for non-empty values."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def format_range(values: tuple[float, float, float], digits: int = 3) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def records_for_row(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
) -> tuple[TreeRecord, ...]:
    """Return exact fixed-row rho/divisibility tree records."""
    words = exact_necklaces(length, odd_steps, primitive_only=primitive_only)
    if not words:
        return ()
    denominator = cycle_denominator(words[0])
    if denominator <= 0:
        return ()
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    values = {word: min_rho(word) for word in words}
    adjacency = {
        word: tuple(neighbor for neighbor in adjacent_swap_neighbors(word) if neighbor in values)
        for word in words
    }
    max_value = max(values.values())
    maxima = tuple(word for word, value in values.items() if value == max_value)
    monotone_distances = ascent_distances_to_top(words, maxima, values, adjacency)
    undirected_distances = shortest_distances(words, maxima, adjacency)
    ranked = sorted(words, key=lambda word: (values[word], as_word(word)), reverse=True)
    total = len(ranked)
    records = []
    for index, word in enumerate(ranked, start=1):
        absorbed = cokernel_gcd(denominator, word)
        run_pairs = boundary_run_pairs(word)
        records.append(
            TreeRecord(
                word=word,
                min_rho=values[word],
                rank=index,
                rank_percentile=1 - (index - 1) / max(total - 1, 1),
                floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
                absorbed_gcd=absorbed,
                absorbed_bits=log2(absorbed),
                exact=absorbed == denominator,
                monotone_depth_to_top=monotone_distances.get(word),
                undirected_distance_to_top=undirected_distances.get(word),
                discrepancy=cyclic_interval_discrepancy(word),
                local_minima=len(run_pairs),
                max_one_run=max_run(word, 1),
                max_zero_run=max_run(word, 0),
                largest_term_share=largest_term_share(word),
            )
        )
    return tuple(records)


def summarize_records(label: str, records: tuple[TreeRecord, ...]) -> str:
    """Return one markdown summary row."""
    if not records:
        return f"| {label} | 0 | - | - | - | - | - | - | - | - |"
    monotone = [
        record.monotone_depth_to_top
        for record in records
        if record.monotone_depth_to_top is not None
    ]
    undirected = [
        record.undirected_distance_to_top
        for record in records
        if record.undirected_distance_to_top is not None
    ]
    return (
        f"| {label} | {len(records)} | "
        f"{format_range(range_summary(record.rank_percentile for record in records))} | "
        f"{format_range(range_summary(record.floor_ratio for record in records))} | "
        f"{format_range(range_summary(record.absorbed_bits for record in records), 2)} | "
        f"{format_range(range_summary(monotone), 1) if monotone else '-'} | "
        f"{format_range(range_summary(undirected), 1) if undirected else '-'} | "
        f"{format_range(range_summary(record.discrepancy for record in records), 1)} | "
        f"{format_range(range_summary(record.max_one_run for record in records), 1)} | "
        f"{format_range(range_summary(record.largest_term_share for record in records))} |"
    )


def print_row_report(
    length: int,
    odd_steps: int,
    *,
    primitive_only: bool,
    top: int,
) -> None:
    """Print one row report."""
    records = records_for_row(length, odd_steps, primitive_only=primitive_only)
    if not records:
        print(f"## row ({length},{odd_steps}): no records")
        return
    denominator = cycle_denominator(records[0].word)
    nontrivial = tuple(record for record in records if record.absorbed_gcd > 1)
    exact = tuple(record for record in records if record.exact)
    top_floor = tuple(records[:top])
    bottom_floor = tuple(records[-top:])
    by_discrepancy = Counter(record.discrepancy for record in records)
    print(f"## row ({length},{odd_steps}) D bits={denominator.bit_length()} records={len(records)}")
    print()
    print(f"discrepancy counts: {dict(sorted(by_discrepancy.items()))}")
    print()
    print(
        "| cohort | count | rank pct | floor | absorbed bits | monotone depth | "
        "graph dist | discrepancy | max one-run | term share |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    print(summarize_records("all", records))
    print(summarize_records("gcd>1", nontrivial))
    print(summarize_records("exact", exact))
    print(summarize_records(f"top {len(top_floor)}", top_floor))
    print(summarize_records(f"bottom {len(bottom_floor)}", bottom_floor))
    if nontrivial:
        print()
        print("| hit | gcd | rank | floor | depth | discrepancy | max runs | term share | word |")
        print("|---:|---:|---:|---:|---:|---:|---|---:|---|")
        for record in sorted(nontrivial, key=lambda item: (-item.absorbed_gcd, item.rank))[:top]:
            depth = "-" if record.monotone_depth_to_top is None else record.monotone_depth_to_top
            print(
                f"| {'exact' if record.exact else 'partial'} | {record.absorbed_gcd} | "
                f"{record.rank} | {record.floor_ratio:.3f} | {depth} | "
                f"{record.discrepancy} | {record.max_one_run}/{record.max_zero_run} | "
                f"{record.largest_term_share:.3f} | `{as_word(record.word)}` |"
            )
    print()


def main() -> None:
    """Run fixed-row rho/divisibility tree placement reports."""
    parser = argparse.ArgumentParser()
    parser.add_argument("rows", nargs="+", type=parse_row)
    parser.add_argument("--include-imprimitive", action="store_true")
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    if args.top <= 0:
        raise SystemExit("--top must be positive")
    for length, odd_steps in args.rows:
        print_row_report(
            length,
            odd_steps,
            primitive_only=not args.include_imprimitive,
            top=args.top,
        )


if __name__ == "__main__":
    main()
