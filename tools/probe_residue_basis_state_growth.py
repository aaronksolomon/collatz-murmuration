"""Measure a parity-word residue-basis DP for low-entry counting.

This is the word-side counterpart to the start trie.  It builds parity words
from right to left.  A suffix word of length ``m`` determines the start residue
modulo ``2^m`` for that suffix.  Prepending a bit updates this residue by an
explicit affine inverse step.

For floor value ``1`` and cap ``2^B``, a length-``n`` word has first visible
entry at most ``2^B`` exactly when its parity-cylinder residue satisfies
``1 <= r <= 2^B``.  The cap can only be applied safely after the whole residue
has been constructed; suffix residues above the cap can still become small
after more bits are prepended.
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
class ResidueLayerStats:
    """State and prune counts after one suffix length."""

    length: int
    states: int
    transitions: int
    row_prunes: int
    cap_prunes: int


@dataclass(frozen=True)
class ResidueBasisResult:
    """One cap result for the residue-basis DP."""

    row: tuple[int, int]
    cap_bits: int
    count: int
    states_peak: int
    transitions: int
    row_prunes: int
    cap_prunes: int
    exact_word_count: int | None
    layers: tuple[ResidueLayerStats, ...]


def prepend_residue(*, suffix_residue: int, suffix_length: int, bit: int) -> int:
    """Return residue after prepending one parity bit to a suffix."""
    if bit not in {0, 1}:
        raise ValueError("bit must be 0 or 1")
    new_modulus = 1 << (suffix_length + 1)
    if bit == 0:
        return (2 * suffix_residue) % new_modulus
    inverse_three = pow(3, -1, new_modulus)
    return ((2 * suffix_residue - 1) * inverse_three) % new_modulus


def count_residue_basis(
    *,
    row: tuple[int, int],
    cap_bits: int,
    max_states: int | None = None,
) -> tuple[int, tuple[ResidueLayerStats, ...]]:
    """Count fixed-row words with parity-cylinder residue in ``[1, 2^cap_bits]``."""
    length, odd_steps = row
    cap = 1 << cap_bits
    states: dict[int, int] = {0: 0}
    layers: list[ResidueLayerStats] = [
        ResidueLayerStats(length=0, states=1, transitions=0, row_prunes=0, cap_prunes=0)
    ]
    for suffix_length in range(length):
        new_length = suffix_length + 1
        remaining_after = length - new_length
        next_states: dict[int, int] = {}
        transitions = 0
        row_prunes = 0
        cap_prunes = 0
        for residue, ones in states.items():
            for bit in (0, 1):
                transitions += 1
                new_ones = ones + bit
                if new_ones > odd_steps or new_ones + remaining_after < odd_steps:
                    row_prunes += 1
                    continue
                new_residue = prepend_residue(
                    suffix_residue=residue,
                    suffix_length=suffix_length,
                    bit=bit,
                )
                previous = next_states.get(new_residue)
                if previous is not None and previous != new_ones:
                    raise RuntimeError("residue collision with different row count")
                next_states[new_residue] = new_ones
        states = next_states
        if max_states is not None and len(states) > max_states:
            raise RuntimeError(
                f"state cap exceeded at length {new_length}: {len(states)} > {max_states}"
            )
        layers.append(
            ResidueLayerStats(
                length=new_length,
                states=len(states),
                transitions=transitions,
                row_prunes=row_prunes,
                cap_prunes=cap_prunes,
            )
        )
    count = sum(
        1 for residue, ones in states.items() if ones == odd_steps and 1 <= residue <= cap
    )
    return count, tuple(layers)


def exact_entry_word_count(row: tuple[int, int], *, cap_bits: int) -> int:
    """Return exact fixed-row entry count from the word-side counter."""
    cap = 1 << cap_bits
    return sum(1 for record in score_row(row=row, floor_value=1) if record.floor_entry <= cap)


def build_result(
    *,
    row: tuple[int, int],
    cap_bits: int,
    exact_limit: int,
    max_states: int | None,
) -> ResidueBasisResult:
    """Build one residue-basis result."""
    count, layers = count_residue_basis(row=row, cap_bits=cap_bits, max_states=max_states)
    exact_words = comb(*row)
    exact_count = (
        exact_entry_word_count(row, cap_bits=cap_bits)
        if exact_words <= exact_limit
        else None
    )
    return ResidueBasisResult(
        row=row,
        cap_bits=cap_bits,
        count=count,
        states_peak=max(layer.states for layer in layers),
        transitions=sum(layer.transitions for layer in layers),
        row_prunes=sum(layer.row_prunes for layer in layers),
        cap_prunes=sum(layer.cap_prunes for layer in layers),
        exact_word_count=exact_count,
        layers=layers,
    )


def selected_layers(
    layers: tuple[ResidueLayerStats, ...],
    *,
    every: int,
) -> tuple[ResidueLayerStats, ...]:
    """Return compact layer sample for report display."""
    if every <= 0:
        return layers
    selected = [
        layer
        for layer in layers
        if layer.length == 0 or layer.length == layers[-1].length or layer.length % every == 0
    ]
    return tuple(selected)


def print_report(results: tuple[ResidueBasisResult, ...], *, layer_every: int) -> None:
    """Print markdown report."""
    print("# Residue-Basis State Growth")
    print()
    if not results:
        print("No results.")
        return
    print(f"row: `{results[0].row}`")
    print()
    print(
        "| cap bits | count | exact word count | match? | peak states | transitions | "
        "row prunes | cap prunes |"
    )
    print("|---:|---:|---:|---|---:|---:|---:|---:|")
    for result in results:
        exact_text = "-" if result.exact_word_count is None else str(result.exact_word_count)
        match_text = (
            "-"
            if result.exact_word_count is None
            else str(result.exact_word_count == result.count)
        )
        print(
            f"| {result.cap_bits} | {result.count} | {exact_text} | {match_text} | "
            f"{result.states_peak} | {result.transitions} | {result.row_prunes} | "
            f"{result.cap_prunes} |"
        )
    print()
    for result in results:
        print(f"## Layers For Cap Bits {result.cap_bits}")
        print()
        print("| length | states | transitions | row prunes | cap prunes |")
        print("|---:|---:|---:|---:|---:|")
        for layer in selected_layers(result.layers, every=layer_every):
            print(
                f"| {layer.length} | {layer.states} | {layer.transitions} | "
                f"{layer.row_prunes} | {layer.cap_prunes} |"
            )
        print()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(20, 12))
    parser.add_argument("--cap-bits", type=int, action="append")
    parser.add_argument("--exact-limit", type=int, default=200_000)
    parser.add_argument("--max-states", type=int)
    parser.add_argument("--layer-every", type=int, default=4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    cap_bits_values = tuple(sorted(set(args.cap_bits or [8, 12, 16])))
    if any(cap_bits < 0 for cap_bits in cap_bits_values):
        raise SystemExit("--cap-bits must be nonnegative")
    if args.exact_limit < 0:
        raise SystemExit("--exact-limit must be nonnegative")
    if args.max_states is not None and args.max_states <= 0:
        raise SystemExit("--max-states must be positive")

    results = tuple(
        build_result(
            row=args.row,
            cap_bits=cap_bits,
            exact_limit=args.exact_limit,
            max_states=args.max_states,
        )
        for cap_bits in cap_bits_values
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(results, layer_every=args.layer_every)
        print(f"wrote report: {args.output}")
    else:
        print_report(results, layer_every=args.layer_every)


if __name__ == "__main__":
    main()
