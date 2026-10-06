"""Exact small reverse-tree scale-drift panel."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import log2
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.backward_tree_row_supply import ReverseState, reverse_children


@dataclass(frozen=True)
class ReverseRowSummary:
    """Exact reverse states in one `(depth, odd_steps)` row."""

    depth: int
    odd_steps: int
    count: int
    scale_drift_range: tuple[float, float, float]
    return_bits_range: tuple[float, float, float]
    min_bits_range: tuple[float, float, float]


def range_summary(values: Iterable[float]) -> tuple[float, float, float]:
    """Return min/median/max."""
    ordered = sorted(values)
    if not ordered:
        raise ValueError("cannot summarize empty values")
    return ordered[0], float(median(ordered)), ordered[-1]


def exact_reverse_states(
    terminals: tuple[int, ...],
    *,
    max_depth: int,
    floor: int,
) -> tuple[ReverseState, ...]:
    """Enumerate reverse states exactly up to ``max_depth``."""
    if max_depth < 0:
        raise ValueError("max_depth must be non-negative")
    if floor <= 0:
        raise ValueError("floor must be positive")
    states = tuple(
        ReverseState(
            current=terminal,
            terminal=terminal,
            depth=0,
            odd_steps=0,
            min_value=terminal,
            reverse_bits=(),
        )
        for terminal in terminals
        if terminal >= floor
    )
    all_states = list(states)
    frontier = states
    for _ in range(max_depth):
        children = []
        for state in frontier:
            for child in reverse_children(state):
                if child.min_value >= floor:
                    children.append(child)
        frontier = tuple(children)
        all_states.extend(frontier)
    return tuple(all_states)


def summarize_states(states: tuple[ReverseState, ...]) -> tuple[ReverseRowSummary, ...]:
    """Summarize exact reverse states by row."""
    by_row: dict[tuple[int, int], list[ReverseState]] = {}
    for state in states:
        by_row.setdefault((state.depth, state.odd_steps), []).append(state)
    summaries = []
    for (depth, odd_steps), row_states in sorted(by_row.items()):
        summaries.append(
            ReverseRowSummary(
                depth=depth,
                odd_steps=odd_steps,
                count=len(row_states),
                scale_drift_range=range_summary(state.scale_drift_bits for state in row_states),
                return_bits_range=range_summary(state.return_bits for state in row_states),
                min_bits_range=range_summary(log2(state.min_value) for state in row_states),
            )
        )
    return tuple(summaries)


def format_range(values: tuple[float, float, float]) -> str:
    """Format min/median/max."""
    low, center, high = values
    return f"{low:.3f}/{center:.3f}/{high:.3f}"


def print_summaries(summaries: tuple[ReverseRowSummary, ...], *, min_depth: int) -> None:
    """Print exact reverse-row summaries."""
    print("# Exact Reverse-Tree Scale Panel")
    print()
    print("| row | states | scale drift min/med/max | Q bits min/med/max | min bits min/med/max |")
    print("|---:|---:|---:|---:|---:|")
    for summary in summaries:
        if summary.depth < min_depth:
            continue
        print(
            f"| ({summary.depth},{summary.odd_steps}) | {summary.count} | "
            f"{format_range(summary.scale_drift_range)} | "
            f"{format_range(summary.return_bits_range)} | "
            f"{format_range(summary.min_bits_range)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--terminal", action="append", type=int, required=True)
    parser.add_argument("--max-depth", type=int, default=20)
    parser.add_argument("--floor", type=int, default=1)
    parser.add_argument("--min-depth", type=int, default=1)
    args = parser.parse_args()

    print_summaries(
        summarize_states(
            exact_reverse_states(tuple(args.terminal), max_depth=args.max_depth, floor=args.floor)
        ),
        min_depth=args.min_depth,
    )


if __name__ == "__main__":
    main()
