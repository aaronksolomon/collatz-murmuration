"""Exact small-row scale/cap frontier for fixed-row parity words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import itertools
import sys
from dataclasses import dataclass
from math import ceil, comb, log2
from pathlib import Path
from typing import Callable, Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row

CohortPredicate = Callable[[ScaleCapRecord], bool]


@dataclass(frozen=True)
class CohortSpec:
    """Named predicate defining one scale/cap cohort."""

    label: str
    predicate: CohortPredicate


@dataclass(frozen=True)
class ExactCohortFrontier:
    """Exact frontier summary for one cohort."""

    label: str
    count: int
    best_candidate_min: ScaleCapRecord | None
    best_profile_slack: ScaleCapRecord | None
    best_gap_bounds: tuple[ScaleCapRecord | None, ...]
    pareto_count: int
    pareto_records: tuple[ScaleCapRecord, ...]


@dataclass(frozen=True)
class ExactRowFrontier:
    """Exact scale/cap frontier for one fixed row."""

    row: tuple[int, int]
    word_count: int
    row_cap_bits: float
    gap_bits: tuple[float, ...]
    cohorts: tuple[ExactCohortFrontier, ...]


def _enum_words(n: int, u: int) -> Iterable[tuple[int, ...]]:
    """Yield every fixed-row parity word."""
    for combo in itertools.combinations(range(n), u):
        bits = [0] * n
        for pos in combo:
            bits[pos] = 1
        yield tuple(bits)


def _best_record(
    records: tuple[ScaleCapRecord, ...],
    key: Callable[[ScaleCapRecord], tuple[float, ...]],
) -> ScaleCapRecord | None:
    """Return the record maximizing ``key``, or ``None`` for an empty cohort."""
    if not records:
        return None
    return max(records, key=key)


def pareto_frontier(
    records: tuple[ScaleCapRecord, ...],
    *,
    epsilon: float = 1e-12,
) -> tuple[ScaleCapRecord, ...]:
    """Return records not dominated in candidate-min/profile-slack coordinates."""
    ordered = sorted(
        records,
        key=lambda record: (
            -record.candidate_min_bits,
            -record.profile_slack_bits,
            -record.floor_ratio,
            record.weighted_loss_bits,
        ),
    )
    frontier: list[ScaleCapRecord] = []
    best_slack = float("-inf")
    for record in ordered:
        if record.profile_slack_bits > best_slack + epsilon:
            frontier.append(record)
            best_slack = record.profile_slack_bits
    return tuple(frontier)


def cohort_frontier(
    spec: CohortSpec,
    records: tuple[ScaleCapRecord, ...],
    *,
    gap_count: int,
    top_pareto: int,
) -> ExactCohortFrontier:
    """Build the exact frontier summary for one cohort."""
    selected = tuple(record for record in records if spec.predicate(record))
    frontier = pareto_frontier(selected)
    return ExactCohortFrontier(
        label=spec.label,
        count=len(selected),
        best_candidate_min=_best_record(
            selected,
            lambda record: (
                record.candidate_min_bits,
                record.profile_slack_bits,
                record.floor_ratio,
                -record.weighted_loss_bits,
            ),
        ),
        best_profile_slack=_best_record(
            selected,
            lambda record: (
                record.profile_slack_bits,
                record.candidate_min_bits,
                record.floor_ratio,
                -record.weighted_loss_bits,
            ),
        ),
        best_gap_bounds=tuple(
            _best_record(
                selected,
                lambda record, index=index: (
                    record.profile_bound_by_gap[index],
                    record.profile_slack_bits,
                    record.candidate_min_bits,
                ),
            )
            for index in range(gap_count)
        ),
        pareto_count=len(frontier),
        pareto_records=frontier[:top_pareto],
    )


def cohort_specs(
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
) -> tuple[CohortSpec, ...]:
    """Return standard all/floor/loss/intersection cohorts."""
    specs = [CohortSpec("all", lambda _record: True)]
    for threshold in floor_thresholds:
        specs.append(
            CohortSpec(
                f"floor>={threshold:g}",
                lambda record, threshold=threshold: record.floor_ratio >= threshold,
            )
        )
    for max_loss in max_losses:
        specs.append(
            CohortSpec(
                f"loss<={max_loss:g}",
                lambda record, max_loss=max_loss: record.weighted_loss_bits <= max_loss,
            )
        )
    for threshold in floor_thresholds:
        for max_loss in max_losses:
            specs.append(
                CohortSpec(
                    f"floor>={threshold:g} & loss<={max_loss:g}",
                    lambda record, threshold=threshold, max_loss=max_loss: (
                        record.floor_ratio >= threshold
                        and record.weighted_loss_bits <= max_loss
                    ),
                )
            )
    return tuple(specs)


def top_floor_cohort_specs(
    records: tuple[ScaleCapRecord, ...],
    fractions: tuple[float, ...],
) -> tuple[CohortSpec, ...]:
    """Return row-relative top-floor cohort specs."""
    if not records:
        return ()
    ordered_floors = sorted((record.floor_ratio for record in records), reverse=True)
    specs: list[CohortSpec] = []
    for fraction in fractions:
        if not 0 < fraction <= 1:
            raise ValueError("top-floor fractions must be in (0, 1]")
        index = min(len(ordered_floors) - 1, max(0, ceil(fraction * len(records)) - 1))
        cutoff = ordered_floors[index]
        specs.append(
            CohortSpec(
                f"top floor {fraction:g}",
                lambda record, cutoff=cutoff: record.floor_ratio >= cutoff,
            )
        )
    return tuple(specs)


def run_exact_frontier(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    gap_bits: tuple[float, ...],
    top_floor_fractions: tuple[float, ...] = (),
    top_pareto: int,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> ExactRowFrontier:
    """Enumerate one fixed row and return exact scale/cap frontiers."""
    n, u = row
    word_count = comb(n, u)
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    records: list[ScaleCapRecord] = []
    for index, word in enumerate(_enum_words(n, u), start=1):
        records.append(
            score_word(
                word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            )
        )
        if output is not None and progress_every > 0 and index % progress_every == 0:
            print(
                f"PROGRESS row={n},{u} {index}/{word_count} "
                f"profiles={len(profile_cap_cache)}",
                file=output,
                flush=True,
            )
    record_tuple = tuple(records)
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
    ) + top_floor_cohort_specs(record_tuple, top_floor_fractions)
    return ExactRowFrontier(
        row=row,
        word_count=word_count,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        cohorts=tuple(
            cohort_frontier(
                spec,
                record_tuple,
                gap_count=len(gap_bits),
                top_pareto=top_pareto,
            )
            for spec in specs
        ),
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.5g}"


def _record_word(record: ScaleCapRecord | None) -> str:
    if record is None:
        return "-"
    return str(record.word_int)


def _record_candidate_min(record: ScaleCapRecord | None) -> str:
    return _fmt(None if record is None else record.candidate_min_bits)


def _record_profile_slack(record: ScaleCapRecord | None) -> str:
    return _fmt(None if record is None else record.profile_slack_bits)


def _record_floor_loss(record: ScaleCapRecord | None) -> str:
    if record is None:
        return "-"
    return f"{record.floor_ratio:.4g}/{record.weighted_loss_bits:.4g}"


def print_report(frontiers: tuple[ExactRowFrontier, ...], output: TextIO) -> None:
    """Print a markdown exact frontier report."""
    print("# Exact Scale/Cap Frontier", file=output)
    print(file=output)
    print(
        "This report exhaustively enumerates small fixed rows and records exact "
        "frontiers for candidate minimum scale and profile slack.",
        file=output,
    )
    for frontier in frontiers:
        print(file=output)
        print(
            f"## Row ({frontier.row[0]},{frontier.row[1]})",
            file=output,
        )
        print(f"words: {frontier.word_count:,}", file=output)
        print(f"row cap bits: {frontier.row_cap_bits:.6g}", file=output)
        print(
            f"gap bits: {', '.join(f'{gap:g}' for gap in frontier.gap_bits)}",
            file=output,
        )
        print(file=output)
        gap_headers = " | ".join(
            f"max cap @ +{gap:g}b" for gap in frontier.gap_bits
        )
        print(
            "| cohort | count | max cand-min bits | word | max profile slack | word | "
            f"{gap_headers} | floor/loss at max slack | pareto n |",
            file=output,
        )
        print(
            "|---|---:|---:|---:|---:|---:|"
            + "---:|" * len(frontier.gap_bits)
            + "---:|---:|",
            file=output,
        )
        for cohort in frontier.cohorts:
            gap_text = " | ".join(
                _fmt(None if record is None else record.profile_bound_by_gap[index])
                for index, record in enumerate(cohort.best_gap_bounds)
            )
            print(
                f"| {cohort.label} | {cohort.count} | "
                f"{_record_candidate_min(cohort.best_candidate_min)} | "
                f"{_record_word(cohort.best_candidate_min)} | "
                f"{_record_profile_slack(cohort.best_profile_slack)} | "
                f"{_record_word(cohort.best_profile_slack)} | "
                f"{gap_text} | "
                f"{_record_floor_loss(cohort.best_profile_slack)} | "
                f"{cohort.pareto_count} |",
                file=output,
            )
        print(file=output)
        print("### Pareto Records", file=output)
        print(
            "| cohort | rank | word | cand-min bits | profile slack bits | "
            "floor | loss | top5 | low<=2x | m | max 1-run |",
            file=output,
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|", file=output)
        for cohort in frontier.cohorts:
            for rank, record in enumerate(cohort.pareto_records, start=1):
                print(
                    f"| {cohort.label} | {rank} | {record.word_int} | "
                    f"{record.candidate_min_bits:.5g} | "
                    f"{record.profile_slack_bits:.5g} | "
                    f"{record.floor_ratio:.4g} | "
                    f"{record.weighted_loss_bits:.4g} | "
                    f"{record.candidate_top5_share:.4g} | "
                    f"{record.low_count_2} | "
                    f"{record.local_minima} | "
                    f"{record.max_one_run} |",
                    file=output,
                )


def _default_rows(max_combinations: int) -> tuple[tuple[int, int], ...]:
    candidates = (
        (8, 5),
        (11, 6),
        (13, 8),
        (16, 9),
        (16, 10),
        (20, 12),
        (23, 14),
        (24, 15),
    )
    return tuple((n, u) for n, u in candidates if comb(n, u) <= max_combinations)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", default=None)
    parser.add_argument("--max-combinations", type=int, default=250_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--top-floor-frac", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--top-pareto", type=int, default=8)
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_combinations <= 0:
        raise SystemExit("--max-combinations must be positive")
    if args.top_pareto <= 0:
        raise SystemExit("--top-pareto must be positive")
    rows = (
        tuple(parse_row(row) for row in args.rows)
        if args.rows
        else _default_rows(args.max_combinations)
    )
    too_large = [row for row in rows if comb(*row) > args.max_combinations]
    if too_large:
        raise SystemExit(
            "rows exceed --max-combinations: "
            + ", ".join(f"{n},{u}" for n, u in too_large)
        )

    output = args.output
    handle_context = output.open("w", encoding="utf-8") if output else contextlib.nullcontext()
    with handle_context as handle:
        frontiers = []
        for row in rows:
            frontiers.append(
                run_exact_frontier(
                    row,
                    floor_thresholds=tuple(args.threshold or (0.15, 0.20, 0.25)),
                    max_losses=tuple(args.max_loss or (2.5, 3.0)),
                    top_floor_fractions=tuple(args.top_floor_frac or ()),
                    gap_bits=tuple(args.gap_bit or (0.0, 4.0, 8.0)),
                    top_pareto=args.top_pareto,
                    progress_every=args.progress_every,
                    output=sys.stdout,
                )
            )
        print_report(tuple(frontiers), output=handle or sys.stdout)
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
