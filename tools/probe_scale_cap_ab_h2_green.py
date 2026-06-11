"""Green-kernel diagnostics for best AB-local Hamming-2 deficit witnesses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import comb, log, log1p, log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import candidate_cycle_numerators
from collatz.cycles import (
    cycle_denominator,
    cyclic_rotations,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_deficit_scaling import (
    H2CohortScaling,
    run_h2_scaling,
)
from tools.probe_scale_cap_ab_local_optimizer import LocalScoredWord
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class ArcStats:
    """Transfer-product stats for one cyclic arc."""

    start: int
    end: int
    length: int
    one_count: int
    log2_transfer: float


@dataclass(frozen=True)
class GreenDiagnostic:
    """Green-kernel decomposition for one best Hamming-2 witness."""

    row: tuple[int, int]
    cohort: str
    word_count: int
    local_words: int
    max_weighted_cost: float
    lead_bits: float
    lead_times_n: float
    relative_deficit: float
    relative_deficit_times_n: float
    removed_one: int
    inserted_one: int
    minimizer: int
    ab_minimizer: int
    ab_well_slack: float
    ab_well_slack_times_n: float
    negative_term: float
    positive_term: float
    net_delta: float
    direct_net_delta: float
    recurrence_valid: bool
    remove_arc: ArcStats
    insert_arc: ArcStats


def cyclic_arc_stats(
    word: tuple[int, ...],
    *,
    start: int,
    end: int,
) -> ArcStats:
    """Return transfer-product statistics from ``start`` to ``end``."""
    length = len(word)
    if length == 0:
        raise ValueError("word must not be empty")
    current = start % length
    target = end % length
    arc_length = 0
    ones = 0
    while current != target:
        ones += word[current]
        arc_length += 1
        current = (current + 1) % length
    return ArcStats(
        start=start % length,
        end=end % length,
        length=arc_length,
        one_count=ones,
        log2_transfer=ones * log2(3.0) - arc_length,
    )


def two_impulse_recurrence_valid(
    *,
    ab_word: tuple[int, ...],
    h2_word: tuple[int, ...],
) -> bool:
    """Return whether the exact two-impulse recurrence matches direct deltas."""
    denominator = cycle_denominator(ab_word)
    ab_rhos = candidate_cycle_numerators(ab_word)
    h2_rhos = candidate_cycle_numerators(h2_word)
    deltas = tuple(h2 - ab for ab, h2 in zip(ab_rhos, h2_rhos, strict=True))
    for index, (ab_bit, h2_bit) in enumerate(zip(ab_word, h2_word, strict=True)):
        coefficient = 1 + 2 * h2_bit
        sigma = h2_bit - ab_bit
        rhs_numerator = (
            coefficient * deltas[index]
            + sigma * (2 * ab_rhos[index] + denominator)
        )
        if rhs_numerator != 2 * deltas[(index + 1) % len(ab_word)]:
            return False
    return True


def _log2_one_minus_pow2(exponent: float) -> float:
    """Return ``log2(1 - 2**exponent)`` for exponent < 0."""
    if exponent >= 0:
        raise ValueError("exponent must be negative")
    return log1p(-(2.0**exponent)) / log(2.0)


def _aligned_ab_word(
    ab_word: tuple[int, ...],
    h2_item: LocalScoredWord,
) -> tuple[int, ...]:
    return cyclic_rotations(ab_word)[h2_item.distance.hamming_shift]


def green_diagnostic_for_witness(
    *,
    row: tuple[int, int],
    cohort: H2CohortScaling,
    local_words: int,
    max_weighted_cost: float,
    h2_item: LocalScoredWord,
) -> GreenDiagnostic:
    """Return Green-kernel cancellation diagnostics for one Hamming-2 witness."""
    ab_word = _aligned_ab_word(uniform_ab_parity_vector(*row), h2_item)
    h2_word = h2_item.word
    changed = tuple(
        index
        for index, (ab_bit, h2_bit) in enumerate(zip(ab_word, h2_word, strict=True))
        if ab_bit != h2_bit
    )
    if len(changed) != 2:
        raise ValueError("expected exact Hamming-2 witness")
    removed = next(index for index in changed if ab_word[index] == 1)
    inserted = next(index for index in changed if ab_word[index] == 0)

    denominator = cycle_denominator(ab_word)
    n, u = row
    mu_log2 = u * log2(3.0) - n
    one_minus_mu_log2 = _log2_one_minus_pow2(mu_log2)
    ab_rhos = candidate_cycle_numerators(ab_word)
    h2_rhos = candidate_cycle_numerators(h2_word)
    ab_min = min(ab_rhos)
    h2_min = min(h2_rhos)
    minimizer = min(range(n), key=lambda index: (h2_rhos[index], index))
    ab_minimizer = min(range(n), key=lambda index: (ab_rhos[index], index))
    remove_arc = cyclic_arc_stats(h2_word, start=removed + 1, end=minimizer)
    insert_arc = cyclic_arc_stats(h2_word, start=inserted + 1, end=minimizer)
    negative_term = -(
        2.0
        ** (
            remove_arc.log2_transfer
            + log2(2 * ab_rhos[removed] + denominator)
            - 1.0
            - one_minus_mu_log2
            - log2(ab_min)
        )
    )
    positive_term = 2.0 ** (
        insert_arc.log2_transfer
        + log2(2 * ab_rhos[inserted] + denominator)
        - 1.0
        - one_minus_mu_log2
        - log2(ab_min)
    )
    direct_net_delta = (h2_rhos[minimizer] - ab_rhos[minimizer]) / ab_min
    ab_well_slack = (ab_rhos[minimizer] - ab_min) / ab_min
    relative_deficit = 1.0 - h2_min / ab_min
    lead_bits = cohort.lead_bits or (log2(ab_min) - log2(h2_min))
    return GreenDiagnostic(
        row=row,
        cohort=cohort.label,
        word_count=comb(*row),
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        lead_bits=lead_bits,
        lead_times_n=lead_bits * n,
        relative_deficit=relative_deficit,
        relative_deficit_times_n=relative_deficit * n,
        removed_one=removed,
        inserted_one=inserted,
        minimizer=minimizer,
        ab_minimizer=ab_minimizer,
        ab_well_slack=ab_well_slack,
        ab_well_slack_times_n=ab_well_slack * n,
        negative_term=negative_term,
        positive_term=positive_term,
        net_delta=negative_term + positive_term,
        direct_net_delta=direct_net_delta,
        recurrence_valid=two_impulse_recurrence_valid(
            ab_word=ab_word,
            h2_word=h2_word,
        ),
        remove_arc=remove_arc,
        insert_arc=insert_arc,
    )


def run_green_diagnostics(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> tuple[GreenDiagnostic, ...]:
    """Return Green diagnostics for best Hamming-2 witnesses in each cohort."""
    result = run_h2_scaling(
        row,
        floor_thresholds=floor_thresholds,
        gap_bits=gap_bits,
        max_weighted_cost=max_weighted_cost,
        progress_every=progress_every,
        output=output,
    )
    diagnostics = []
    for cohort in result.cohorts:
        if cohort.best_h2_candidate is None:
            continue
        diagnostics.append(
            green_diagnostic_for_witness(
                row=row,
                cohort=cohort,
                local_words=result.local_words,
                max_weighted_cost=max_weighted_cost,
                h2_item=cohort.best_h2_candidate,
            )
        )
    return tuple(diagnostics)


def _fmt(value: float) -> str:
    return f"{value:.6g}"


def _arc_text(arc: ArcStats) -> str:
    return (
        f"{arc.start}->{arc.end}; L={arc.length}, "
        f"ones={arc.one_count}, logK={arc.log2_transfer:.6g}"
    )


def print_report(diagnostics: tuple[GreenDiagnostic, ...], output: TextIO) -> None:
    """Print a markdown Green-kernel diagnostic report."""
    print("# AB Hamming-2 Green-Kernel Diagnostics", file=output)
    print(file=output)
    print(
        "This report decomposes the best high-floor Hamming-`2` competitor "
        "as a two-impulse perturbation of the cyclic AB numerator vector.",
        file=output,
    )
    print(file=output)
    print(
        "| row | cohort | lead | lead*n | rel def*n | slack*n | "
        "neg | pos | net | direct net | valid | sites | arcs |",
        file=output,
    )
    print(
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
        file=output,
    )
    for diagnostic in diagnostics:
        print(
            f"| ({diagnostic.row[0]},{diagnostic.row[1]}) | "
            f"{diagnostic.cohort} | "
            f"{_fmt(diagnostic.lead_bits)} | "
            f"{_fmt(diagnostic.lead_times_n)} | "
            f"{_fmt(diagnostic.relative_deficit_times_n)} | "
            f"{_fmt(diagnostic.ab_well_slack_times_n)} | "
            f"{_fmt(diagnostic.negative_term)} | "
            f"{_fmt(diagnostic.positive_term)} | "
            f"{_fmt(diagnostic.net_delta)} | "
            f"{_fmt(diagnostic.direct_net_delta)} | "
            f"{'yes' if diagnostic.recurrence_valid else 'no'} | "
            f"remove {diagnostic.removed_one}, insert {diagnostic.inserted_one}, "
            f"min {diagnostic.minimizer}, ABmin {diagnostic.ab_minimizer} | "
            f"remove {_arc_text(diagnostic.remove_arc)}; "
            f"insert {_arc_text(diagnostic.insert_arc)} |",
            file=output,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(parse_row(row) for row in args.rows)
    handle_context = (
        args.output.open("w", encoding="utf-8")
        if args.output
        else contextlib.nullcontext()
    )
    with handle_context as handle:
        output = handle or None
        diagnostics = tuple(
            diagnostic
            for row in rows
            for diagnostic in run_green_diagnostics(
                row,
                floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
                gap_bits=tuple(args.gap_bit or (8.0,)),
                max_weighted_cost=args.max_weighted_cost,
                progress_every=args.progress_every,
                output=None if args.output else None,
            )
        )
        print_report(diagnostics, output=output or sys.stdout)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
