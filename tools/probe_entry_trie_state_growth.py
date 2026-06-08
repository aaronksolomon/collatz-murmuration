"""Measure state growth for a start-prefix entry-scale trie.

The exact entry counter shows that low-entry words can be counted as starts
``1 <= x <= 2^B`` whose length-``n`` parity word has the target row.  This
spike asks whether a direct low-bit trie over those starts has enough state
merging to be viable before adding cylinder or Haar-loss filters.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
from dataclasses import dataclass
from math import comb
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_entry_scale_counter import score_row
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class TrieStats:
    """Instrumentation for one memoized start-trie count."""

    calls: int
    memo_hits: int
    states: int
    prunes: int
    leaves: int


@dataclass(frozen=True)
class TrieCountResult:
    """One row/cap count and state-growth summary."""

    row: tuple[int, int]
    cap_bits: int
    count: int
    density: float
    stats: TrieStats
    naive_starts: int
    compression: float
    exact_word_count: int | None = None


def deterministic_one_count(value: int, steps: int) -> int:
    """Return odd-step count for a concrete start over ``steps`` accelerated steps."""
    if value < 0:
        raise ValueError("value must be nonnegative")
    count = 0
    for _ in range(steps):
        bit = value & 1
        count += bit
        value = (3 * value + 1) // 2 if bit else value // 2
    return count


def count_row_starts_exclusive(
    *,
    length: int,
    odd_steps: int,
    cap_bits: int,
) -> tuple[int, TrieStats]:
    """Count starts ``0 <= x < 2^cap_bits`` with target row."""
    memo: dict[tuple[int, int, int, int, int], int] = {}
    calls = 0
    memo_hits = 0
    states = 0
    prunes = 0
    leaves = 0

    def solve(steps: int, start_bits: int, multiplier: int, offset: int, ones: int) -> int:
        nonlocal calls, memo_hits, states, prunes, leaves
        calls += 1
        if ones < 0 or ones > steps:
            prunes += 1
            return 0
        if steps == 0:
            leaves += 1
            return (1 << start_bits) if ones == 0 else 0
        modulus = 1 << steps
        key = (
            steps,
            start_bits,
            multiplier % modulus,
            offset % modulus,
            ones,
        )
        cached = memo.get(key)
        if cached is not None:
            memo_hits += 1
            return cached
        states += 1
        if start_bits == 0:
            count = 1 if deterministic_one_count(offset % modulus, steps) == ones else 0
            leaves += 1
            memo[key] = count
            return count

        total = 0
        child_modulus = 1 << (steps - 1) if steps > 1 else 1
        for low_bit in (0, 1):
            base = multiplier * low_bit + offset
            parity = base & 1
            if parity:
                child_multiplier = (3 * multiplier) % child_modulus
                child_offset = ((3 * base + 1) // 2) % child_modulus
            else:
                child_multiplier = multiplier % child_modulus
                child_offset = (base // 2) % child_modulus
            total += solve(
                steps - 1,
                start_bits - 1,
                child_multiplier,
                child_offset,
                ones - parity,
            )
        memo[key] = total
        return total

    count = solve(length, cap_bits, 1, 0, odd_steps)
    return count, TrieStats(
        calls=calls,
        memo_hits=memo_hits,
        states=states,
        prunes=prunes,
        leaves=leaves,
    )


def count_row_starts_inclusive(
    *,
    row: tuple[int, int],
    cap_bits: int,
) -> tuple[int, TrieStats]:
    """Count starts ``1 <= x <= 2^cap_bits`` with target row."""
    length, odd_steps = row
    exclusive_count, stats = count_row_starts_exclusive(
        length=length,
        odd_steps=odd_steps,
        cap_bits=cap_bits,
    )
    zero_match = deterministic_one_count(0, length) == odd_steps
    cap_match = deterministic_one_count(1 << cap_bits, length) == odd_steps
    return exclusive_count - int(zero_match) + int(cap_match), stats


def exact_entry_word_count(row: tuple[int, int], *, cap_bits: int) -> int:
    """Return exact fixed-row entry count from the word-side counter."""
    records = score_row(row=row, floor_value=1)
    cap = 1 << cap_bits
    return sum(1 for record in records if record.floor_entry <= cap)


def build_results(
    *,
    row: tuple[int, int],
    cap_bits_values: tuple[int, ...],
    exact_limit: int,
) -> tuple[TrieCountResult, ...]:
    """Build state-growth results for all cap values."""
    exact_words = comb(*row)
    exact_counts = None
    if exact_words <= exact_limit:
        records = score_row(row=row, floor_value=1)
        exact_counts = {
            cap_bits: sum(1 for record in records if record.floor_entry <= (1 << cap_bits))
            for cap_bits in cap_bits_values
        }
    results = []
    for cap_bits in cap_bits_values:
        count, stats = count_row_starts_inclusive(row=row, cap_bits=cap_bits)
        naive_starts = 1 << cap_bits
        results.append(
            TrieCountResult(
                row=row,
                cap_bits=cap_bits,
                count=count,
                density=count / naive_starts if naive_starts else 0.0,
                stats=stats,
                naive_starts=naive_starts,
                compression=naive_starts / stats.states if stats.states else float("inf"),
                exact_word_count=exact_counts[cap_bits] if exact_counts is not None else None,
            )
        )
    return tuple(results)


def print_report(results: tuple[TrieCountResult, ...], *, exact_words: int) -> None:
    """Print markdown state-growth report."""
    if not results:
        print("# Entry Trie State Growth")
        print()
        print("No cap bits supplied.")
        return
    row = results[0].row
    print("# Entry Trie State Growth")
    print()
    print(f"row: `{row}`")
    print(f"exact fixed-row words: `{exact_words}`")
    print()
    print(
        "| cap bits | row starts | density | exact word count | match? | states | "
        "calls | memo hits | prunes | leaves | naive starts | naive/states |"
    )
    print("|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        exact_text = "-" if result.exact_word_count is None else str(result.exact_word_count)
        match_text = (
            "-"
            if result.exact_word_count is None
            else str(result.exact_word_count == result.count)
        )
        print(
            f"| {result.cap_bits} | {result.count} | {result.density:.6g} | "
            f"{exact_text} | {match_text} | {result.stats.states} | "
            f"{result.stats.calls} | {result.stats.memo_hits} | {result.stats.prunes} | "
            f"{result.stats.leaves} | {result.naive_starts} | {result.compression:.3g} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(20, 12))
    parser.add_argument("--cap-bits", type=int, action="append")
    parser.add_argument("--exact-limit", type=int, default=200_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cap_bits_values = tuple(sorted(set(args.cap_bits or [8, 12, 16, 20])))
    if any(cap_bits < 0 for cap_bits in cap_bits_values):
        raise SystemExit("--cap-bits must be nonnegative")
    if args.exact_limit < 0:
        raise SystemExit("--exact-limit must be nonnegative")

    exact_words = comb(*args.row)
    results = build_results(
        row=args.row,
        cap_bits_values=cap_bits_values,
        exact_limit=args.exact_limit,
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(results, exact_words=exact_words)
        print(f"wrote report: {args.output}")
    else:
        print_report(results, exact_words=exact_words)


if __name__ == "__main__":
    main()
