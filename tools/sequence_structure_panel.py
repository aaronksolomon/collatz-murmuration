"""Build a first cross-family panel of Collatz sequence summaries."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import centered_log_walk_range, minimum_reciprocal_prefix_weight
from collatz.cycles import (
    all_words_with_u,
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_coordinate_vector,
    cycle_denominator,
    cyclic_denominator_from_counts,
    one_count,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.probe_cycle_obstructions import factor_string, primitive_period
from tools.probe_generalized_cycle_rows import scan_row
from tools.probe_weighted_recovery_profiles import markdown_table_seeds, survivor_case
from tools.survey_integer_near_cycles import summarize_seed


@dataclass(frozen=True)
class SequenceCandidate:
    """One parity word with family and provenance metadata."""

    family: str
    source: str
    word: tuple[int, ...]
    multiplier: int = 3
    offset: int = 1
    return_score: float | None = None
    relative_gap: float | None = None


@dataclass(frozen=True)
class SequenceSummary:
    """Panel columns for one sequence candidate."""

    family: str
    source: str
    word: str
    multiplier: int
    offset: int
    length: int
    odd_steps: int
    denominator: int
    denominator_factors: str
    local_minima: int
    extra_zeros: int
    block_alphabet: tuple[tuple[int, int], ...]
    run_pairs: tuple[tuple[int, int], ...]
    min_coordinate: Fraction
    weighted_loss_bits: float | None
    ab_floor_ratio: float | None
    log_range_bits: float | None
    residue_gcd: int
    missing_denominator: int
    integral: bool
    return_score: float | None
    relative_gap: float | None


@dataclass(frozen=True)
class CohortSummary:
    """Grouped sequence metrics for one map, row, and family."""

    family: str
    multiplier: int
    offset: int
    length: int
    odd_steps: int
    count: int
    local_minima: tuple[float, float, float]
    extra_zeros: tuple[float, float, float]
    ab_floor_ratio: tuple[float, float, float] | None
    weighted_loss_bits: tuple[float, float, float] | None
    log_range_bits: tuple[float, float, float] | None
    absorbed_bits: tuple[float, float, float]
    missing_denominator_bits: tuple[float, float, float]
    return_score: tuple[float, float, float] | None


def parse_row(text: str) -> tuple[int, int]:
    """Parse one row written as ``N,U``."""
    try:
        length_text, odd_text = text.split(",", maxsplit=1)
        row = int(length_text), int(odd_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form N,U") from exc
    length, odd_steps = row
    if length <= 0 or not 0 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("rows require N > 0 and 0 <= U <= N")
    return row


def parse_generalized_row(text: str) -> tuple[int, int, int]:
    """Parse one generalized row written as ``M:N,U``."""
    try:
        multiplier_text, row_text = text.split(":", maxsplit=1)
        length, odd_steps = parse_row(row_text)
        multiplier = int(multiplier_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("generalized rows must have form M:N,U") from exc
    if multiplier <= 1 or multiplier % 2 == 0:
        raise argparse.ArgumentTypeError("M must be an odd integer greater than 1")
    return multiplier, length, odd_steps


def as_word(word: Iterable[int]) -> str:
    """Return a compact parity word."""
    return "".join(str(int(bit)) for bit in word)


def factor_display(value: int) -> str:
    """Return factors for modest denominators and a size label otherwise."""
    absolute = abs(value)
    if absolute.bit_length() > 52:
        return f"{absolute.bit_length()} bits"
    return factor_string(absolute)


def ab_reference(word: tuple[int, ...]) -> tuple[float | None, float | None]:
    """Return AB floor ratio and AB-relative weighted loss where defined."""
    if cycle_denominator(word) <= 0:
        return None, None
    try:
        ab_word = uniform_ab_parity_vector(len(word), one_count(word))
    except ValueError:
        return None, None

    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    candidate_weight = minimum_reciprocal_prefix_weight(word)
    ratio = candidate_weight / ab_weight
    return ratio, log2(ab_weight / candidate_weight)


def residue_gcd(word: tuple[int, ...], *, multiplier: int, offset: int) -> tuple[int, int, bool]:
    """Return absorbed denominator gcd, missing denominator, and integrality."""
    denominator = abs(cycle_denominator(word, multiplier=multiplier))
    rhos = rho_vector(word, multiplier=multiplier, offset=offset)
    absorbed = gcd(denominator, *(abs(rho) for rho in rhos))
    return absorbed, denominator // absorbed, absorbed == denominator


def summarize_candidate(candidate: SequenceCandidate) -> SequenceSummary:
    """Summarize one candidate for the shared sequence panel."""
    word = tuple(candidate.word)
    denominator = cycle_denominator(word, multiplier=candidate.multiplier)
    run_pairs = boundary_run_pairs(word)
    zero_steps = len(word) - one_count(word)
    ab_ratio = None
    weighted_loss = None
    log_range = None
    if candidate.multiplier == 3 and candidate.offset == 1:
        ab_ratio, weighted_loss = ab_reference(word)
        log_range = centered_log_walk_range(word)
    absorbed, missing, integral = residue_gcd(
        word,
        multiplier=candidate.multiplier,
        offset=candidate.offset,
    )
    return SequenceSummary(
        family=candidate.family,
        source=candidate.source,
        word=as_word(word),
        multiplier=candidate.multiplier,
        offset=candidate.offset,
        length=len(word),
        odd_steps=one_count(word),
        denominator=denominator,
        denominator_factors=factor_display(denominator),
        local_minima=len(run_pairs),
        extra_zeros=zero_steps - len(run_pairs),
        block_alphabet=tuple(sorted(set(run_pairs))),
        run_pairs=run_pairs,
        min_coordinate=min(
            cycle_coordinate_vector(
                word,
                multiplier=candidate.multiplier,
                offset=candidate.offset,
            )
        ),
        weighted_loss_bits=weighted_loss,
        ab_floor_ratio=ab_ratio,
        log_range_bits=log_range,
        residue_gcd=absorbed,
        missing_denominator=missing,
        integral=integral,
        return_score=candidate.return_score,
        relative_gap=candidate.relative_gap,
    )


def primitive_necklaces(length: int, odd_steps: int) -> tuple[tuple[int, ...], ...]:
    """Return canonical primitive necklaces in one row."""
    seen: set[tuple[int, ...]] = set()
    words = []
    for word in all_words_with_u(length, odd_steps):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_period(canonical) == length:
            words.append(canonical)
    return tuple(words)


def ab_control_candidates(rows: Iterable[tuple[int, int]]) -> list[SequenceCandidate]:
    """Build AB controls for rows that support them."""
    candidates = []
    for length, odd_steps in rows:
        try:
            word = uniform_ab_parity_vector(length, odd_steps)
        except ValueError:
            continue
        candidates.append(
            SequenceCandidate(
                family="ab_control",
                source=f"upper mechanical AB row ({length},{odd_steps})",
                word=word,
            )
        )
    return candidates


def promoted_control_candidates() -> list[SequenceCandidate]:
    """Return small tested rational and generalized bridge controls."""
    return [
        SequenceCandidate(
            family="rational_control",
            source="trivial positive cycle",
            word=(1, 0),
        ),
        SequenceCandidate(
            family="rational_control",
            source="tested nonintegral word",
            word=(1, 0, 0),
        ),
        SequenceCandidate(
            family="rational_control",
            source="ordinary rational bridge word",
            word=(1, 1, 0, 1, 0),
        ),
        SequenceCandidate(
            family="generalized_bridge",
            source="3x+5 integral bridge word",
            word=(1, 1, 0, 1, 0),
            offset=5,
        ),
    ]


def sample_fixed_row_candidates(
    rows: Iterable[tuple[int, int]],
    *,
    samples: int,
    rng: random.Random,
) -> list[SequenceCandidate]:
    """Sample random fixed-row Collatz parity words."""
    candidates = []
    for length, odd_steps in rows:
        for sample in range(samples):
            one_positions = set(rng.sample(range(length), odd_steps))
            word = tuple(int(position in one_positions) for position in range(length))
            candidates.append(
                SequenceCandidate(
                    family="fixed_row_sample",
                    source=f"random row ({length},{odd_steps}) sample {sample + 1}",
                    word=word,
                )
            )
    return candidates


def exact_row_candidates(rows: Iterable[tuple[int, int]]) -> list[SequenceCandidate]:
    """Enumerate primitive exact-row controls."""
    candidates = []
    for length, odd_steps in rows:
        for index, word in enumerate(primitive_necklaces(length, odd_steps), start=1):
            candidates.append(
                SequenceCandidate(
                    family="exact_small_row",
                    source=f"primitive necklace ({length},{odd_steps}) #{index}",
                    word=word,
                )
            )
    return candidates


def generalized_hit_candidates(
    rows: Iterable[tuple[int, int, int]],
    *,
    max_offset: int,
    top: int,
) -> list[SequenceCandidate]:
    """Load low-offset generalized hit candidates from row-guided scans."""
    candidates = []
    for multiplier, length, odd_steps in rows:
        _, _, _, heap = scan_row(
            multiplier=multiplier,
            length=length,
            odd_steps=odd_steps,
            max_offset=max_offset,
            sign="positive",
            top=top,
        )
        for _, _, _, _, hit in sorted(heap, reverse=True):
            candidates.append(
                SequenceCandidate(
                    family="generalized_hit",
                    source=f"m={multiplier} row ({length},{odd_steps}) d_min={hit.offset}",
                    word=tuple(int(bit) for bit in hit.word),
                    multiplier=multiplier,
                    offset=hit.offset,
                )
            )
    return candidates


def near_return_candidates(
    cases: Iterable[tuple[tuple[int, int], int | None, Path]],
    *,
    top: int,
) -> list[SequenceCandidate]:
    """Reconstruct integer near-return words from retained survey report seeds."""
    candidates = []
    for row, floor_bits, path in cases:
        for seed in markdown_table_seeds(path)[:top]:
            summary, _ = summarize_seed(
                seed,
                max_steps=2_000,
                min_separation=32,
                positive_denominator_only=True,
                target_rows=(row,),
                rank_by="ab",
                floor_bits=floor_bits,
            )
            if summary is None:
                raise RuntimeError(f"could not reconstruct near-return seed {seed} from {path}")
            candidates.append(
                SequenceCandidate(
                    family="integer_near_return",
                    source=f"{path.name} seed {seed}",
                    word=summary.word,
                    return_score=summary.near_return.length_weighted_return_bits,
                    relative_gap=summary.near_return.relative_distance,
                )
            )
    return candidates


def format_float(value: float | None, digits: int = 3) -> str:
    """Return a compact float or panel missing-value marker."""
    return "-" if value is None else f"{value:.{digits}f}"


def format_pairs(pairs: tuple[tuple[int, int], ...], *, limit: int = 5) -> str:
    """Return a compact run-pair list."""
    if not pairs:
        return "-"
    text = ",".join(f"{one}:{zero}" for one, zero in pairs[:limit])
    return text + (",..." if len(pairs) > limit else "")


def range_summary(values: Iterable[float | int | None]) -> tuple[float, float, float] | None:
    """Return min/median/max for present numeric values."""
    present = sorted(float(value) for value in values if value is not None)
    if not present:
        return None
    return present[0], float(median(present)), present[-1]


def summarize_cohorts(summaries: Iterable[SequenceSummary]) -> list[CohortSummary]:
    """Group panel rows by map, fixed row, and family."""
    groups: dict[tuple[int, int, int, int, str], list[SequenceSummary]] = {}
    for summary in summaries:
        key = (
            summary.multiplier,
            summary.offset,
            summary.length,
            summary.odd_steps,
            summary.family,
        )
        groups.setdefault(key, []).append(summary)

    cohorts = []
    for (multiplier, offset, length, odd_steps, family), group in sorted(groups.items()):
        local_minima = range_summary(summary.local_minima for summary in group)
        extra_zeros = range_summary(summary.extra_zeros for summary in group)
        absorbed_bits = range_summary(
            log2(summary.residue_gcd) if summary.residue_gcd > 0 else 0 for summary in group
        )
        missing_bits = range_summary(summary.missing_denominator.bit_length() for summary in group)
        if (
            local_minima is None
            or extra_zeros is None
            or absorbed_bits is None
            or missing_bits is None
        ):
            raise RuntimeError("cohort with no numeric summaries")
        cohorts.append(
            CohortSummary(
                family=family,
                multiplier=multiplier,
                offset=offset,
                length=length,
                odd_steps=odd_steps,
                count=len(group),
                local_minima=local_minima,
                extra_zeros=extra_zeros,
                ab_floor_ratio=range_summary(summary.ab_floor_ratio for summary in group),
                weighted_loss_bits=range_summary(summary.weighted_loss_bits for summary in group),
                log_range_bits=range_summary(summary.log_range_bits for summary in group),
                absorbed_bits=absorbed_bits,
                missing_denominator_bits=missing_bits,
                return_score=range_summary(summary.return_score for summary in group),
            )
        )
    return cohorts


def format_range(values: tuple[float, float, float] | None, digits: int = 2) -> str:
    """Return compact min/median/max display."""
    if values is None:
        return "-"
    low, center, high = values
    return f"{low:.{digits}f}/{center:.{digits}f}/{high:.{digits}f}"


def print_cohort_panel(summaries: list[SequenceSummary]) -> None:
    """Print grouped cohort summaries before the word-level drill-down."""
    cohorts = summarize_cohorts(summaries)
    print("## Cohort Summary")
    print()
    print(
        "| family | map | row | count | blocks min/med/max | +0 min/med/max | "
        "AB floor min/med/max | loss bits min/med/max | range bits min/med/max | "
        "absorbed bits min/med/max | missing bits min/med/max | return min/med/max |"
    )
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for cohort in cohorts:
        print(
            f"| {cohort.family} | {cohort.multiplier}x+{cohort.offset} | "
            f"({cohort.length},{cohort.odd_steps}) | {cohort.count} | "
            f"{format_range(cohort.local_minima)} | {format_range(cohort.extra_zeros)} | "
            f"{format_range(cohort.ab_floor_ratio, digits=3)} | "
            f"{format_range(cohort.weighted_loss_bits, digits=3)} | "
            f"{format_range(cohort.log_range_bits, digits=3)} | "
            f"{format_range(cohort.absorbed_bits)} | "
            f"{format_range(cohort.missing_denominator_bits)} | "
            f"{format_range(cohort.return_score, digits=3)} |"
        )
    print()


def print_markdown_panel(
    summaries: list[SequenceSummary],
    *,
    cohort_only: bool,
) -> None:
    """Print a compact markdown comparison table."""
    print("# Cross-Family Sequence Structure Panel")
    print()
    print_cohort_panel(summaries)
    if cohort_only:
        return

    print("## Word-Level Drill-Down")
    print()
    print(
        "| family | source | map | row | D factors | blocks | alphabet | "
        "AB floor | loss bits | gcd/missing | min x | return | word |"
    )
    print("|---|---|---|---|---|---:|---|---:|---:|---|---:|---|---|")
    for summary in summaries:
        return_text = "-"
        if summary.return_score is not None and summary.relative_gap is not None:
            return_text = f"Q={summary.return_score:.3f}; r={summary.relative_gap:.3g}"
        word = summary.word if len(summary.word) <= 40 else summary.word[:40] + "..."
        print(
            f"| {summary.family} | {summary.source} | "
            f"{summary.multiplier}x+{summary.offset} | "
            f"({summary.length},{summary.odd_steps}) | "
            f"{summary.denominator_factors} | "
            f"{summary.local_minima}; +0={summary.extra_zeros} | "
            f"{format_pairs(summary.block_alphabet)} | "
            f"{format_float(summary.ab_floor_ratio)} | "
            f"{format_float(summary.weighted_loss_bits)} | "
            f"{summary.residue_gcd}/{summary.missing_denominator} | "
            f"{float(summary.min_coordinate):.3g} | {return_text} | `{word}` |"
        )

    print()
    print("Notes:")
    print("- `blocks` is local-minimum count with extra zeros after one zero per descent block.")
    print("- `gcd/missing` is absorbed denominator gcd versus remaining denominator.")
    print("- AB floor and weighted loss are shown only for ordinary positive-denominator")
    print("  `3x+1` rows.")


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid panel arguments."""
    if args.samples_per_row < 0:
        raise SystemExit("--samples-per-row must be non-negative")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be a positive odd integer")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ab-row", action="append", type=parse_row)
    parser.add_argument("--sample-row", action="append", type=parse_row)
    parser.add_argument("--exact-row", action="append", type=parse_row)
    parser.add_argument("--generalized-row", action="append", type=parse_generalized_row)
    parser.add_argument(
        "--near-return-case",
        action="append",
        type=survivor_case,
        help="Reconstruct N,U[@FLOOR_BITS]=PATH near-return report cases.",
    )
    parser.add_argument("--samples-per-row", type=int, default=3)
    parser.add_argument("--seed", type=int, default=20260522)
    parser.add_argument("--max-offset", type=int, default=101)
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--cohort-only", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    rng = random.Random(args.seed)
    ab_rows = args.ab_row or [(65, 41)]
    sample_rows = args.sample_row or [(65, 41)]
    exact_rows = args.exact_row or [(8, 5)]
    generalized_rows = args.generalized_row or [(5, 7, 3)]

    candidates = [
        *promoted_control_candidates(),
        *ab_control_candidates(ab_rows),
        *sample_fixed_row_candidates(sample_rows, samples=args.samples_per_row, rng=rng),
        *exact_row_candidates(exact_rows),
        *generalized_hit_candidates(
            generalized_rows,
            max_offset=args.max_offset,
            top=args.top,
        ),
        *near_return_candidates(args.near_return_case or (), top=args.top),
    ]
    summaries = [summarize_candidate(candidate) for candidate in candidates]
    print_markdown_panel(summaries, cohort_only=args.cohort_only)
    print()
    print("Panel size", len(summaries))
    print(
        "Rows",
        sorted({(summary.multiplier, summary.length, summary.odd_steps) for summary in summaries}),
    )
    ordinary_rows = {
        (summary.length, summary.odd_steps) for summary in summaries if summary.multiplier == 3
    }
    print(
        "Ordinary row denominators",
        {row: cyclic_denominator_from_counts(*row) for row in sorted(ordinary_rows)},
    )


if __name__ == "__main__":
    main()
