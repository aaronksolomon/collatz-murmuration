"""Profile same-row neighborhoods around generalized low-offset witnesses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from math import log2
from time import perf_counter
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import canonical_parity_vector
from tools.probe_cycle_obstructions import primitive_period
from tools.profile_generalized_factor_absorption import (
    FactorAbsorptionRecord,
    as_word,
    factor_absorption_record,
    parse_row,
    prime_power_factors,
    row_records,
)


@dataclass(frozen=True)
class RecordSetSummary:
    """Summary for a generalized absorption record set."""

    label: str
    count: int
    low_offset_count: int
    hit_count: int
    missing_counts: tuple[tuple[int, int], ...]
    factor_counts: tuple[tuple[int, int], ...]
    median_missing_bits: float


@dataclass(frozen=True)
class FocusAdjacencySummary:
    """One-swap adjacency counts from a focus set."""

    focus_count: int
    internal_directed_edges: int
    internal_undirected_edges: int
    external_directed_edges: int


def one_swap_neighbors(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Return all fixed-weight one-swap neighbors."""
    ones = [index for index, bit in enumerate(word) if bit]
    zeros = [index for index, bit in enumerate(word) if not bit]
    neighbors = []
    for one_index in ones:
        for zero_index in zeros:
            bits = list(word)
            bits[one_index] = 0
            bits[zero_index] = 1
            neighbors.append(tuple(bits))
    return tuple(neighbors)


def primitive_canonical_words(words: Iterable[tuple[int, ...]]) -> tuple[tuple[int, ...], ...]:
    """Canonicalize and retain primitive necklaces."""
    retained = []
    seen: set[tuple[int, ...]] = set()
    for word in words:
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_period(canonical) == len(canonical):
            retained.append(canonical)
    return tuple(retained)


def neighborhood_words(
    records: Iterable[FactorAbsorptionRecord],
    *,
    exclude_words: Iterable[tuple[int, ...]] = (),
) -> tuple[tuple[int, ...], ...]:
    """Return primitive canonical one-swap neighbors around records."""
    excluded = {canonical_parity_vector(word) for word in exclude_words}
    neighbors = primitive_canonical_words(
        neighbor for record in records for neighbor in one_swap_neighbors(record.word)
    )
    return tuple(word for word in neighbors if word not in excluded)


def focus_adjacency_summary(
    focus: tuple[FactorAbsorptionRecord, ...],
    records: tuple[FactorAbsorptionRecord, ...],
) -> FocusAdjacencySummary:
    """Count one-swap focus-to-focus and focus-to-nonfocus adjacencies."""
    focus_words = {record.word for record in focus}
    row_words = {record.word for record in records}
    internal_directed = 0
    external_directed = 0
    internal_pairs: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    for record in focus:
        for neighbor in primitive_canonical_words(one_swap_neighbors(record.word)):
            if neighbor == record.word:
                continue
            if neighbor in focus_words:
                internal_directed += 1
                internal_pairs.add(tuple(sorted((record.word, neighbor))))
            elif neighbor in row_words:
                external_directed += 1
    return FocusAdjacencySummary(
        focus_count=len(focus),
        internal_directed_edges=internal_directed,
        internal_undirected_edges=len(internal_pairs),
        external_directed_edges=external_directed,
    )


def records_for_words(
    words: Iterable[tuple[int, ...]],
    *,
    denominator: int,
    multiplier: int,
    max_offset: int,
    sign: str,
) -> tuple[FactorAbsorptionRecord, ...]:
    """Score an iterable of primitive words with generalized absorption metrics."""
    return tuple(
        factor_absorption_record(
            word,
            denominator=denominator,
            multiplier=multiplier,
            max_offset=max_offset,
            sign=sign,
        )
        for word in words
    )


def median(values: Iterable[float]) -> float:
    """Return the median of a non-empty iterable."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def summarize_records(
    label: str,
    records: tuple[FactorAbsorptionRecord, ...],
    *,
    denominator: int,
    max_offset: int,
) -> RecordSetSummary:
    """Summarize missing offsets and absorbed factors for one record set."""
    if not records:
        raise ValueError("cannot summarize empty record set")
    missing_counts = Counter(record.missing_offset for record in records)
    factor_counts = Counter(
        factor
        for factor in prime_power_factors(denominator)
        for record in records
        if record.absorbed_gcd % factor == 0
    )
    return RecordSetSummary(
        label=label,
        count=len(records),
        low_offset_count=sum(record.missing_offset <= max_offset for record in records),
        hit_count=sum(record.hit is not None for record in records),
        missing_counts=tuple(sorted(missing_counts.items())),
        factor_counts=tuple(sorted(factor_counts.items())),
        median_missing_bits=median(log2(record.missing_offset) for record in records),
    )


def format_counts(counts: tuple[tuple[int, int], ...], *, limit: int = 8) -> str:
    """Return compact count display."""
    text = ", ".join(f"{value}:{count}" for value, count in counts[:limit])
    return text + (", ..." if len(counts) > limit else "")


def print_summary(summary: RecordSetSummary) -> None:
    """Print one summary row."""
    print(
        f"| {summary.label} | {summary.count} | "
        f"{summary.low_offset_count} ({summary.low_offset_count / summary.count:.3f}) | "
        f"{summary.hit_count} ({summary.hit_count / summary.count:.3f}) | "
        f"{summary.median_missing_bits:.2f} | {format_counts(summary.factor_counts)} | "
        f"{format_counts(summary.missing_counts)} |"
    )


def print_neighborhood_profile(
    *,
    multiplier: int,
    length: int,
    odd_steps: int,
    denominator: int,
    records: tuple[FactorAbsorptionRecord, ...],
    max_offset: int,
    sign: str,
    elapsed_seconds: float,
) -> None:
    """Print a markdown profile for low-offset neighborhoods."""
    focus = tuple(record for record in records if record.missing_offset <= max_offset)
    if not focus:
        raise SystemExit("no low-offset records found; increase --max-offset")

    focus_words = tuple(record.word for record in focus)
    neighbor_words = neighborhood_words(focus, exclude_words=focus_words)
    neighbor_records = records_for_words(
        neighbor_words,
        denominator=denominator,
        multiplier=multiplier,
        max_offset=max_offset,
        sign=sign,
    )
    nonfocus_records = tuple(record for record in records if record.word not in set(focus_words))
    adjacency = focus_adjacency_summary(focus, records)

    print(f"# Generalized Factor Neighborhood Profile: m={multiplier}, row=({length},{odd_steps})")
    print()
    print(
        f"D={denominator}; focus d_min <= {max_offset}; "
        f"focus={len(focus)}; one-swap neighbors={len(neighbor_records)}; "
        f"elapsed={elapsed_seconds:.3f}s"
    )
    print(
        "focus one-swap adjacency: "
        f"internal directed={adjacency.internal_directed_edges}, "
        f"internal undirected={adjacency.internal_undirected_edges}, "
        f"external directed={adjacency.external_directed_edges}"
    )
    print()
    print(
        "| set | count | d_min<=cap | verified hits | median log2 d_min | factors | d_min buckets |"
    )
    print("|---|---:|---:|---:|---:|---|---|")
    for summary in (
        summarize_records("full row", records, denominator=denominator, max_offset=max_offset),
        summarize_records(
            "low-offset focus", focus, denominator=denominator, max_offset=max_offset
        ),
        summarize_records(
            "one-swap neighborhood",
            neighbor_records,
            denominator=denominator,
            max_offset=max_offset,
        ),
        summarize_records(
            "row excluding focus",
            nonfocus_records,
            denominator=denominator,
            max_offset=max_offset,
        ),
    ):
        print_summary(summary)
    print()

    print("## Focus Words")
    print()
    print("| d_min | gcd | hit | word |")
    print("|---:|---:|---|---|")
    for record in sorted(focus, key=lambda item: (item.missing_offset, as_word(item.word))):
        hit_text = "-" if record.hit is None else f"{record.hit.sign}; d={record.hit.offset}"
        print(
            f"| {record.missing_offset} | {record.absorbed_gcd} | "
            f"{hit_text} | `{as_word(record.word)}` |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--multiplier", type=int, default=5)
    parser.add_argument("--row", type=parse_row, default=(14, 6))
    parser.add_argument("--max-offset", type=int, default=101)
    parser.add_argument(
        "--sign",
        choices=["positive", "negative", "zero", "mixed", "any"],
        default="positive",
    )
    args = parser.parse_args()

    if args.multiplier <= 1 or args.multiplier % 2 == 0:
        raise SystemExit("--multiplier must be an odd integer greater than 1")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be a positive odd integer")

    length, odd_steps = args.row
    start = perf_counter()
    denominator, records = row_records(
        multiplier=args.multiplier,
        length=length,
        odd_steps=odd_steps,
        max_offset=args.max_offset,
        sign=args.sign,
    )
    print_neighborhood_profile(
        multiplier=args.multiplier,
        length=length,
        odd_steps=odd_steps,
        denominator=denominator,
        records=records,
        max_offset=args.max_offset,
        sign=args.sign,
        elapsed_seconds=perf_counter() - start,
    )


if __name__ == "__main__":
    main()
