"""Audit A/B endpoint classes inside the exact AB Hamming-2 shell."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import Counter
from dataclasses import dataclass
from math import comb
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycle_analysis import upper_mechanical_gap_lengths
from collatz.cycles import (
    ab_block_pattern,
    ab_counts,
    block_pattern_from_gap_lengths,
    canonical_block_pattern,
    predecessor_gap_transfer,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_ladder_dominance import _is_adjacent_covered
from tools.probe_scale_cap_ab_h2_template_classifier import _h2_alignment_shifts
from tools.probe_scale_cap_ab_local_optimizer import iter_unique_local_candidates
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class EndpointClassificationRow:
    """A/B exact-H2 endpoint classification for one row."""

    row: tuple[int, int]
    word_count: int
    local_words: int
    ab_h2_count: int
    adjacent_count: int
    one_transfer_count: int
    unresolved_count: int


def ab_one_transfer_patterns(row: tuple[int, int]) -> frozenset[str]:
    """Return canonical A/B predecessor-gap-transfer endpoint patterns."""
    a_count, b_count = ab_counts(*row)
    if b_count < 1:
        return frozenset()
    base_gaps = upper_mechanical_gap_lengths(a_count, b_count)
    patterns = set()
    for source_index, source_gap in enumerate(base_gaps):
        if source_gap == 0:
            continue
        patterns.add(
            canonical_block_pattern(
                block_pattern_from_gap_lengths(
                    predecessor_gap_transfer(base_gaps, source_index)
                )
            )
        )
    return frozenset(patterns)


def classify_ab_h2_endpoint(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    one_transfer_patterns: frozenset[str],
) -> str | None:
    """Return the endpoint class for an exact-H2 A/B word, or ``None``."""
    if not _h2_alignment_shifts(word, ab_word):
        return None
    try:
        block_pattern = ab_block_pattern(word)
    except ValueError:
        return None
    if _is_adjacent_covered(word, ab_word):
        return "adjacent"
    if block_pattern in one_transfer_patterns:
        return "ab-one-transfer"
    return "unresolved"


def run_endpoint_classification(
    row: tuple[int, int],
    *,
    max_weighted_cost: float,
) -> EndpointClassificationRow:
    """Return endpoint classification counts for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    one_transfer_patterns = ab_one_transfer_patterns(row)
    counts: Counter[str] = Counter()
    local_words = 0
    for candidate in iter_unique_local_candidates(
        row,
        max_swaps=1,
        max_weighted_cost=max_weighted_cost,
    ):
        local_words += 1
        endpoint_class = classify_ab_h2_endpoint(
            candidate.word,
            ab_word=ab_word,
            one_transfer_patterns=one_transfer_patterns,
        )
        if endpoint_class is not None:
            counts[endpoint_class] += 1
            counts["ab_h2"] += 1
    return EndpointClassificationRow(
        row=row,
        word_count=comb(*row),
        local_words=local_words,
        ab_h2_count=counts["ab_h2"],
        adjacent_count=counts["adjacent"],
        one_transfer_count=counts["ab-one-transfer"],
        unresolved_count=counts["unresolved"],
    )


def print_report(rows: tuple[EndpointClassificationRow, ...], output: TextIO) -> None:
    """Print a markdown endpoint-classification report."""
    print("# AB H2 Endpoint Classification", file=output)
    print(file=output)
    print(
        "This report audits exact Hamming-`2` words that already lie in the "
        "`A/B` block class, classifying them as adjacent-covered or as one "
        "predecessor-gap transfer endpoint.",
        file=output,
    )
    print(file=output)
    print(
        "| row | words | local | A/B H2 | adjacent | one-transfer | unresolved |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|", file=output)
    for row in rows:
        print(
            f"| ({row.row[0]},{row.row[1]}) | {row.word_count:,} | "
            f"{row.local_words:,} | {row.ab_h2_count:,} | "
            f"{row.adjacent_count:,} | {row.one_transfer_count:,} | "
            f"{row.unresolved_count:,} |",
            file=output,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--max-weighted-cost", type=float, default=10.0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(
        run_endpoint_classification(
            parse_row(row),
            max_weighted_cost=args.max_weighted_cost,
        )
        for row in args.rows
    )
    handle_context = (
        args.output.open("w", encoding="utf-8")
        if args.output
        else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(rows, handle or sys.stdout)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
