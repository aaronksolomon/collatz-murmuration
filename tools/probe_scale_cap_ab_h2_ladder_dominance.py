"""Audit local-ladder dominance for uncovered AB-local Hamming-2 edges."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import comb, log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import cyclic_rotations, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_scale_cap_ab_h2_template_classifier import _h2_alignment_shifts
from tools.probe_scale_cap_ab_local_optimizer import iter_unique_local_candidates
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H2EdgeWitness:
    """One scored Hamming-2 edge witness."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    covered: bool


@dataclass(frozen=True)
class SplitComparator:
    """Lemma-1 split comparator for one uncovered witness."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    covered: bool
    gain_bits: float
    target_window: str
    uncovered_window: str
    comparator_window: str


@dataclass(frozen=True)
class LadderDominanceRow:
    """Covered-vs-uncovered H2 edge dominance in one row."""

    row: tuple[int, int]
    word_count: int
    local_words: int
    h2_count: int
    covered_count: int
    uncovered_count: int
    max_weighted_cost: float
    best_covered: H2EdgeWitness | None
    best_uncovered: H2EdgeWitness | None
    split_comparator: SplitComparator | None


def _candidate_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _h2_sites(
    word: tuple[int, ...],
    target: tuple[int, ...],
) -> tuple[int, int] | None:
    """Return ``(removed_one, inserted_one)`` for an exact H2 alignment."""
    changed = tuple(
        index
        for index, (target_bit, bit) in enumerate(zip(target, word, strict=True))
        if target_bit != bit
    )
    if len(changed) != 2:
        return None
    removed = tuple(index for index in changed if target[index] == 1)
    inserted = tuple(index for index in changed if target[index] == 0)
    if len(removed) != 1 or len(inserted) != 1:
        return None
    return removed[0], inserted[0]


def _cyclic_window(word: tuple[int, ...], *, start: int, length: int) -> str:
    n = len(word)
    return "".join(str(word[(start + offset) % n]) for offset in range(length))


def _is_adjacent_covered(word: tuple[int, ...], ab_word: tuple[int, ...]) -> bool:
    """Return whether any exact H2 AB alignment has adjacent moved sites."""
    rotations = cyclic_rotations(ab_word)
    n = len(word)
    for shift in _h2_alignment_shifts(word, ab_word):
        sites = _h2_sites(word, rotations[shift])
        if sites is None:
            continue
        removed, inserted = sites
        if (removed - inserted) % n == 1:
            return True
    return False


def _mixed_block_split_word(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
) -> tuple[tuple[int, ...], str, str, str] | None:
    """Return the AB Lemma-1 split comparator for an uncovered edge."""
    rotations = cyclic_rotations(ab_word)
    n = len(word)
    for shift in _h2_alignment_shifts(word, ab_word):
        target = rotations[shift]
        sites = _h2_sites(word, target)
        if sites is None:
            continue
        removed, inserted = sites
        if (removed - inserted) % n != 2:
            continue
        start = (inserted - 1) % n
        if _cyclic_window(target, start=start, length=5) != "10110":
            continue
        if _cyclic_window(word, start=start, length=5) != "11100":
            continue
        comparator = list(word)
        comparator[(inserted + 1) % n] = 0
        comparator[removed] = 1
        comparator_word = tuple(comparator)
        return (
            comparator_word,
            _cyclic_window(target, start=start, length=5),
            _cyclic_window(word, start=start, length=5),
            _cyclic_window(comparator_word, start=start, length=5),
        )
    return None


def run_ladder_dominance(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
) -> LadderDominanceRow:
    """Return covered/uncovered H2 dominance diagnostics for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_rotation_ints = frozenset(
        parity_vector_to_int(rotation) for rotation in cyclic_rotations(ab_word)
    )
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    local_words = 0
    h2_items: list[H2EdgeWitness] = []
    by_word: dict[int, H2EdgeWitness] = {}
    for candidate in iter_unique_local_candidates(
        row,
        max_swaps=1,
        max_weighted_cost=max_weighted_cost,
    ):
        local_words += 1
        word_int = parity_vector_to_int(candidate.word)
        if word_int in ab_rotation_ints:
            continue
        if not _h2_alignment_shifts(candidate.word, ab_word):
            continue
        record = score_word(
            candidate.word,
            row=row,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            row_cap_bits=row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=profile_cap_cache,
        )
        witness = H2EdgeWitness(
            word=candidate.word,
            record=record,
            covered=_is_adjacent_covered(candidate.word, ab_word),
        )
        h2_items.append(witness)
        by_word[word_int] = witness
    covered = tuple(item for item in h2_items if item.covered)
    uncovered = tuple(item for item in h2_items if not item.covered)
    best_covered = max(covered, key=lambda item: _candidate_key(item.record), default=None)
    best_uncovered = max(
        uncovered,
        key=lambda item: _candidate_key(item.record),
        default=None,
    )
    split_comparator = None
    if best_uncovered is not None:
        split = _mixed_block_split_word(best_uncovered.word, ab_word)
        if split is not None:
            split_word, target_window, uncovered_window, comparator_window = split
            record = score_word(
                split_word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            )
            split_comparator = SplitComparator(
                word=split_word,
                record=record,
                covered=_is_adjacent_covered(split_word, ab_word),
                gain_bits=record.candidate_min_bits
                - best_uncovered.record.candidate_min_bits,
                target_window=target_window,
                uncovered_window=uncovered_window,
                comparator_window=comparator_window,
            )
    return LadderDominanceRow(
        row=row,
        word_count=comb(*row),
        local_words=local_words,
        h2_count=len(h2_items),
        covered_count=len(covered),
        uncovered_count=len(uncovered),
        max_weighted_cost=max_weighted_cost,
        best_covered=best_covered,
        best_uncovered=best_uncovered,
        split_comparator=split_comparator,
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.6g}"


def print_report(rows: tuple[LadderDominanceRow, ...], output: TextIO) -> None:
    """Print a markdown ladder-dominance report."""
    print("# AB Hamming-2 Ladder Dominance", file=output)
    print(file=output)
    print(
        "This report compares adjacent-covered Hamming-`2` edges against the "
        "best uncovered Hamming-`2` edge and audits the AB-minimax Lemma-1 "
        "split comparator `11100 -> 11010`.",
        file=output,
    )
    print(file=output)
    print(
        "| row | H2 | covered | uncovered | best covered | best uncovered | "
        "covered gap | split gain | split covered | windows |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---|---|", file=output)
    for row in rows:
        covered_bits = (
            None
            if row.best_covered is None
            else row.best_covered.record.candidate_min_bits
        )
        uncovered_bits = (
            None
            if row.best_uncovered is None
            else row.best_uncovered.record.candidate_min_bits
        )
        split_gain = (
            None if row.split_comparator is None else row.split_comparator.gain_bits
        )
        covered_gap = (
            None
            if covered_bits is None or uncovered_bits is None
            else covered_bits - uncovered_bits
        )
        windows = (
            "-"
            if row.split_comparator is None
            else (
                f"{row.split_comparator.target_window} -> "
                f"{row.split_comparator.uncovered_window} -> "
                f"{row.split_comparator.comparator_window}"
            )
        )
        print(
            f"| ({row.row[0]},{row.row[1]}) | "
            f"{row.h2_count:,} | {row.covered_count:,} | {row.uncovered_count:,} | "
            f"{_fmt(covered_bits)} | {_fmt(uncovered_bits)} | "
            f"{_fmt(covered_gap)} | "
            f"{_fmt(split_gain)} | "
            f"{'-' if row.split_comparator is None else row.split_comparator.covered} | "
            f"{windows} |",
            file=output,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(
        run_ladder_dominance(
            parse_row(row),
            gap_bits=tuple(args.gap_bit or (8.0,)),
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
        print_report(rows, output=handle or sys.stdout)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
