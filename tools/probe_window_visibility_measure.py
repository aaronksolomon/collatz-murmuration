"""Probe exact finite-window visibility for parity words.

This is an intermediate null model between uniform fixed-row words and actual
forward trajectory-window scans.  For a word ``b`` it counts starts
``x = r_b mod 2^n`` in a fixed scale interval whose entire length-``n`` window
stays above a chosen floor.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from dataclasses import dataclass
from math import comb, log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import all_words_with_u, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class VisibilityRecord:
    """One fixed-row word with exact visibility and placement metrics."""

    word_int: int
    visibility_count: int
    visibility_bits: float
    lower_bound_bits: float
    floor_ratio: float
    weighted_loss_bits: float


@dataclass(frozen=True)
class VisibilitySummary:
    """Compact summary for a cohort of visibility records."""

    label: str
    count: int
    visible: int
    visibility_bits: tuple[float, float, float]
    lower_bound_bits: tuple[float, float, float]
    floor: tuple[float, float, float]
    loss: tuple[float, float, float]


def ceil_div(numerator: int, denominator: int) -> int:
    """Return ``ceil(numerator / denominator)`` for positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def count_residue_lifts(
    *,
    residue: int,
    modulus: int,
    lower: int,
    upper: int,
) -> int:
    """Count integers ``x`` in ``[lower, upper)`` with ``x == residue mod modulus``."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if upper <= lower:
        return 0
    first_index = ceil_div(lower - residue, modulus)
    first = residue + first_index * modulus
    if first >= upper:
        return 0
    return ((upper - 1 - first) // modulus) + 1


def visibility_lower_bound(word: tuple[int, ...], *, floor_value: int) -> int:
    """Return the smallest start whose whole fixed word stays above ``floor_value``.

    For each prefix, ``x_j = (a_j*x + c_j) / 2^j``.  Since ``a_j > 0``, the
    prefix floor constraints reduce to one lower bound on ``x``.
    """
    if floor_value <= 0:
        raise ValueError("floor_value must be positive")
    lower = floor_value
    coefficient = 1
    additive = 0
    denominator = 1
    for bit in word:
        if bit:
            coefficient *= 3
            additive = 3 * additive + denominator
        denominator *= 2
        lower = max(lower, ceil_div(floor_value * denominator - additive, coefficient))
    return max(1, lower)


def visibility_count(
    word: tuple[int, ...],
    *,
    start_min: int,
    start_max: int,
    floor_value: int,
) -> tuple[int, int]:
    """Return ``(count, lower_bound)`` for visible starts realizing ``word``."""
    if start_min <= 0 or start_max <= 0:
        raise ValueError("start bounds must be positive")
    if start_max <= start_min:
        raise ValueError("start_max must exceed start_min")
    lower_bound = visibility_lower_bound(word, floor_value=floor_value)
    residue = parity_cylinder_residue(word)
    modulus = 1 << len(word)
    count = count_residue_lifts(
        residue=residue,
        modulus=modulus,
        lower=max(start_min, lower_bound),
        upper=start_max,
    )
    return count, lower_bound


def bits_range(text: str) -> tuple[int, int]:
    """Parse ``low:high`` bit bounds."""
    try:
        low_text, high_text = text.split(":", 1)
        low, high = int(low_text), int(high_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("bit range must be LOW:HIGH") from exc
    if low < 0 or high <= low:
        raise argparse.ArgumentTypeError("bit range must satisfy 0 <= LOW < HIGH")
    return low, high


def candidate_words(
    row: tuple[int, int],
    *,
    samples: int,
    exact_limit: int,
    rng: random.Random,
) -> tuple[tuple[int, ...], ...]:
    """Return exact fixed-row words when feasible, otherwise random samples."""
    length, odd_steps = row
    exact_count = comb(length, odd_steps)
    if exact_count <= exact_limit:
        return tuple(all_words_with_u(length, odd_steps))
    return tuple(random_fixed_row_word(row, rng) for _ in range(samples))


def score_records(
    words: Iterable[tuple[int, ...]],
    *,
    row: tuple[int, int],
    start_min: int,
    start_max: int,
    floor_value: int,
) -> tuple[VisibilityRecord, ...]:
    """Score fixed-row words by exact visibility and placement metrics."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    records = []
    for word in words:
        count, lower_bound = visibility_count(
            word,
            start_min=start_min,
            start_max=start_max,
            floor_value=floor_value,
        )
        profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
        records.append(
            VisibilityRecord(
                word_int=parity_vector_to_int(word),
                visibility_count=count,
                visibility_bits=log2(count) if count else float("-inf"),
                lower_bound_bits=log2(lower_bound),
                floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
                weighted_loss_bits=profile.weighted_loss_bits,
            )
        )
    return tuple(records)


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return 0.0
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: Iterable[float]) -> tuple[float, float, float]:
    """Return q50/q90/top triple."""
    collected = tuple(values)
    return (
        quantile(collected, 0.5),
        quantile(collected, 0.9),
        quantile(collected, 1.0),
    )


def top_fraction(
    records: tuple[VisibilityRecord, ...],
    fraction: float,
) -> tuple[VisibilityRecord, ...]:
    """Return top records by visibility count, keeping at least one record."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: record.visibility_count, reverse=True)
    return tuple(ordered[: max(1, round(len(ordered) * fraction))])


def smallest_lower_bound_fraction(
    records: tuple[VisibilityRecord, ...],
    fraction: float,
) -> tuple[VisibilityRecord, ...]:
    """Return records with the smallest visibility lower-bound scales."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: record.lower_bound_bits)
    return tuple(ordered[: max(1, round(len(ordered) * fraction))])


def summarize(label: str, records: tuple[VisibilityRecord, ...]) -> VisibilitySummary:
    """Return a cohort summary."""
    return VisibilitySummary(
        label=label,
        count=len(records),
        visible=sum(record.visibility_count > 0 for record in records),
        visibility_bits=triple(record.visibility_bits for record in records),
        lower_bound_bits=triple(record.lower_bound_bits for record in records),
        floor=triple(record.floor_ratio for record in records),
        loss=triple(record.weighted_loss_bits for record in records),
    )


def build_summaries(
    records: tuple[VisibilityRecord, ...],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_fractions: tuple[float, ...],
) -> tuple[VisibilitySummary, ...]:
    """Build standard visibility cohort summaries."""
    summaries = [summarize("all", records)]
    summaries.append(
        summarize("visible", tuple(record for record in records if record.visibility_count))
    )
    for fraction in top_fractions:
        summaries.append(summarize(f"top visibility {fraction:g}", top_fraction(records, fraction)))
        summaries.append(
            summarize(
                f"smallest lower bound {fraction:g}",
                smallest_lower_bound_fraction(records, fraction),
            )
        )
    for threshold in floor_thresholds:
        summaries.append(
            summarize(
                f"floor>={threshold:g}",
                tuple(record for record in records if record.floor_ratio >= threshold),
            )
        )
    for threshold in max_losses:
        summaries.append(
            summarize(
                f"loss<={threshold:g}",
                tuple(record for record in records if record.weighted_loss_bits <= threshold),
            )
        )
    return tuple(summaries)


def format_float(value: float) -> str:
    """Return compact float text."""
    if value == float("-inf"):
        return "-inf"
    return f"{value:.4g}"


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top text."""
    return "/".join(format_float(value) for value in values)


def print_report(
    *,
    row: tuple[int, int],
    mode: str,
    records: tuple[VisibilityRecord, ...],
    summaries: tuple[VisibilitySummary, ...],
    start_bits: tuple[int, int],
    floor_bits: int,
    top_records: int,
) -> None:
    """Print a Markdown visibility report."""
    print("# Window Visibility Measure Probe")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(f"mode: {mode}")
    print(f"records: {len(records)}")
    print(f"start bits: {start_bits[0]}:{start_bits[1]}")
    print(f"floor bits: {floor_bits}")
    print()
    print(
        "| cohort | count | visible | visibility bits q50/q90/top | "
        "lower-bound bits q50/q90/top | floor q50/q90/top | loss q50/q90/top |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| {summary.label} | {summary.count} | {summary.visible} | "
            f"{format_triple(summary.visibility_bits)} | "
            f"{format_triple(summary.lower_bound_bits)} | "
            f"{format_triple(summary.floor)} | "
            f"{format_triple(summary.loss)} |"
        )
    print()
    print("## Top Visible Records")
    print()
    print("| rank | word int | visible starts | visible bits | lower bits | floor | loss |")
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for index, record in enumerate(
        sorted(records, key=lambda item: item.visibility_count, reverse=True)[:top_records],
        start=1,
    ):
        print(
            f"| {index} | {record.word_int} | {record.visibility_count} | "
            f"{format_float(record.visibility_bits)} | "
            f"{format_float(record.lower_bound_bits)} | "
            f"{record.floor_ratio:.4g} | {record.weighted_loss_bits:.4g} |"
        )
    print()
    print("## Smallest Lower-Bound Records")
    print()
    print("| rank | word int | visible starts | visible bits | lower bits | floor | loss |")
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for index, record in enumerate(
        sorted(records, key=lambda item: item.lower_bound_bits)[:top_records],
        start=1,
    ):
        print(
            f"| {index} | {record.word_int} | {record.visibility_count} | "
            f"{format_float(record.visibility_bits)} | "
            f"{format_float(record.lower_bound_bits)} | "
            f"{record.floor_ratio:.4g} | {record.weighted_loss_bits:.4g} |"
        )


def run_probe(
    *,
    row: tuple[int, int],
    samples: int,
    exact_limit: int,
    start_bits: tuple[int, int],
    floor_bits: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_fractions: tuple[float, ...],
    seed: int,
) -> tuple[str, tuple[VisibilityRecord, ...], tuple[VisibilitySummary, ...]]:
    """Run the visibility probe and return records plus summaries."""
    rng = random.Random(seed)
    exact_count = comb(*row)
    mode = "exact" if exact_count <= exact_limit else "sampled"
    words = candidate_words(row, samples=samples, exact_limit=exact_limit, rng=rng)
    records = score_records(
        words,
        row=row,
        start_min=1 << start_bits[0],
        start_max=1 << start_bits[1],
        floor_value=1 << floor_bits,
    )
    summaries = build_summaries(
        records,
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
        top_fractions=top_fractions,
    )
    return mode, records, summaries


def main() -> None:
    """Run the visibility probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--samples", type=int, default=5000)
    parser.add_argument("--exact-limit", type=int, default=200_000)
    parser.add_argument("--start-bits", type=bits_range, default=(20, 40))
    parser.add_argument("--floor-bits", type=int, default=12)
    parser.add_argument("--floor-threshold", action="append", type=float, default=[])
    parser.add_argument("--max-loss", action="append", type=float, default=[])
    parser.add_argument("--top-fraction", action="append", type=float, default=[0.01, 0.05, 0.1])
    parser.add_argument("--top-records", type=int, default=10)
    parser.add_argument("--seed", type=int, default=20260606)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.exact_limit <= 0:
        raise SystemExit("--exact-limit must be positive")
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be nonnegative")
    if args.top_records <= 0:
        raise SystemExit("--top-records must be positive")
    if any(fraction <= 0 or fraction > 1 for fraction in args.top_fraction):
        raise SystemExit("--top-fraction values must be in (0,1]")

    mode, records, summaries = run_probe(
        row=args.row,
        samples=args.samples,
        exact_limit=args.exact_limit,
        start_bits=args.start_bits,
        floor_bits=args.floor_bits,
        floor_thresholds=tuple(args.floor_threshold),
        max_losses=tuple(args.max_loss),
        top_fractions=tuple(args.top_fraction),
        seed=args.seed,
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                row=args.row,
                mode=mode,
                records=records,
                summaries=summaries,
                start_bits=args.start_bits,
                floor_bits=args.floor_bits,
                top_records=args.top_records,
            )
        print(f"wrote report: {args.output}")
    else:
        print_report(
            row=args.row,
            mode=mode,
            records=records,
            summaries=summaries,
            start_bits=args.start_bits,
            floor_bits=args.floor_bits,
            top_records=args.top_records,
        )


if __name__ == "__main__":
    main()
