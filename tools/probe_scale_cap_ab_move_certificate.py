"""Probe AB-local move/run signatures for scale/cap certificate candidates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import ceil, comb
from pathlib import Path
from typing import Callable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import one_runs_from_word
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_scale_cap_ab_local_optimizer import (
    LocalScoredWord,
    generate_local_candidates,
    score_local_candidates,
    top_floor_specs_from_floors,
)
from tools.probe_scale_cap_exact_frontier import CohortSpec, cohort_specs
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class MoveRunSignature:
    """Coarse AB-local move and run-profile state."""

    hamming: int
    weighted_cost_band: float
    local_minima_delta: int
    max_one_run_delta: int
    max_zero_run_delta: int


@dataclass(frozen=True)
class SignatureSummary:
    """Best local records with one move/run signature."""

    signature: MoveRunSignature
    count: int
    best_candidate: LocalScoredWord
    best_slack: LocalScoredWord


@dataclass(frozen=True)
class CertificateCohortSummary:
    """AB-vs-non-AB dominance diagnostics for one cohort."""

    label: str
    count: int
    ab_count: int
    best_candidate: LocalScoredWord | None
    best_ab_candidate: LocalScoredWord | None
    best_non_ab_candidate: LocalScoredWord | None
    best_slack: LocalScoredWord | None
    top_candidate_signatures: tuple[SignatureSummary, ...]
    top_slack_signatures: tuple[SignatureSummary, ...]


@dataclass(frozen=True)
class CertificateRowSummary:
    """AB-local move certificate summary for one row."""

    row: tuple[int, int]
    word_count: int
    ab_word_int: int
    max_swaps: int
    max_weighted_cost: float
    local_words: int
    cost_bin: float
    gap_bits: tuple[float, ...]
    ab_local_minima: int
    ab_max_one_run: int
    ab_max_zero_run: int
    cohorts: tuple[CertificateCohortSummary, ...]


RecordKey = Callable[[ScaleCapRecord], tuple[float, ...]]


def _candidate_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _slack_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.profile_slack_bits,
        record.candidate_min_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _best(items: tuple[LocalScoredWord, ...], key: RecordKey) -> LocalScoredWord | None:
    if not items:
        return None
    return max(items, key=lambda item: key(item.record))


def weighted_cost_band(weighted_cost: float, cost_bin: float) -> float:
    """Return the upper weighted-cost band containing ``weighted_cost``."""
    if cost_bin <= 0:
        raise ValueError("cost_bin must be positive")
    if weighted_cost <= 0:
        return 0.0
    return ceil(weighted_cost / cost_bin) * cost_bin


def move_run_signature(
    item: LocalScoredWord,
    *,
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    cost_bin: float,
) -> MoveRunSignature:
    """Return the coarse move/run signature for a scored local word."""
    return MoveRunSignature(
        hamming=item.distance.hamming,
        weighted_cost_band=weighted_cost_band(item.distance.weighted_cost, cost_bin),
        local_minima_delta=item.record.local_minima - ab_local_minima,
        max_one_run_delta=item.record.max_one_run - ab_max_one_run,
        max_zero_run_delta=item.record.max_zero_run - ab_max_zero_run,
    )


def summarize_signatures(
    selected: tuple[LocalScoredWord, ...],
    *,
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    cost_bin: float,
    key: RecordKey,
    top_n: int,
) -> tuple[SignatureSummary, ...]:
    """Group selected words by move/run signature and return top signatures."""
    by_signature: dict[MoveRunSignature, list[LocalScoredWord]] = {}
    for item in selected:
        signature = move_run_signature(
            item,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
        )
        by_signature.setdefault(signature, []).append(item)

    summaries = tuple(
        SignatureSummary(
            signature=signature,
            count=len(items),
            best_candidate=max(items, key=lambda item: _candidate_key(item.record)),
            best_slack=max(items, key=lambda item: _slack_key(item.record)),
        )
        for signature, items in by_signature.items()
    )
    return tuple(
        sorted(
            summaries,
            key=lambda summary: (
                key(summary.best_candidate.record)
                if key is _candidate_key
                else key(summary.best_slack.record)
            ),
            reverse=True,
        )[:top_n]
    )


def summarize_cohort(
    *,
    spec: CohortSpec,
    scored: tuple[LocalScoredWord, ...],
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    cost_bin: float,
    top_signatures: int,
) -> CertificateCohortSummary:
    """Return AB dominance and signature diagnostics for one cohort."""
    selected = tuple(item for item in scored if spec.predicate(item.record))
    ab_selected = tuple(item for item in selected if item.distance.hamming == 0)
    non_ab_selected = tuple(item for item in selected if item.distance.hamming > 0)
    return CertificateCohortSummary(
        label=spec.label,
        count=len(selected),
        ab_count=len(ab_selected),
        best_candidate=_best(selected, _candidate_key),
        best_ab_candidate=_best(ab_selected, _candidate_key),
        best_non_ab_candidate=_best(non_ab_selected, _candidate_key),
        best_slack=_best(selected, _slack_key),
        top_candidate_signatures=summarize_signatures(
            selected,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
            key=_candidate_key,
            top_n=top_signatures,
        ),
        top_slack_signatures=summarize_signatures(
            selected,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
            key=_slack_key,
            top_n=top_signatures,
        ),
    )


def run_move_certificate(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_floor_fractions: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    cost_bin: float,
    top_signatures: int,
) -> CertificateRowSummary:
    """Run the AB-local move/run signature probe for one row."""
    if top_signatures <= 0:
        raise ValueError("top_signatures must be positive")
    candidates = generate_local_candidates(
        row,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
    )
    scored = score_local_candidates(row, candidates, gap_bits=gap_bits)
    ab_word = uniform_ab_parity_vector(*row)
    ab_record = next(
        item.record
        for item in scored
        if parity_vector_to_int(item.word) == parity_vector_to_int(ab_word)
    )
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
    ) + top_floor_specs_from_floors(
        tuple(item.record.floor_ratio for item in scored),
        top_floor_fractions,
    )
    return CertificateRowSummary(
        row=row,
        word_count=comb(*row),
        ab_word_int=parity_vector_to_int(ab_word),
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
        local_words=len(scored),
        cost_bin=cost_bin,
        gap_bits=gap_bits,
        ab_local_minima=ab_record.local_minima,
        ab_max_one_run=ab_record.max_one_run,
        ab_max_zero_run=ab_record.max_zero_run,
        cohorts=tuple(
            summarize_cohort(
                spec=spec,
                scored=scored,
                ab_local_minima=ab_record.local_minima,
                ab_max_one_run=ab_record.max_one_run,
                ab_max_zero_run=ab_record.max_zero_run,
                cost_bin=cost_bin,
                top_signatures=top_signatures,
            )
            for spec in specs
        ),
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.5g}"


def _witness_candidate(item: LocalScoredWord | None) -> float | None:
    return None if item is None else item.record.candidate_min_bits


def _witness_slack(item: LocalScoredWord | None) -> float | None:
    return None if item is None else item.record.profile_slack_bits


def _ab_lead(cohort: CertificateCohortSummary) -> float | None:
    if cohort.best_ab_candidate is None or cohort.best_non_ab_candidate is None:
        return None
    return (
        cohort.best_ab_candidate.record.candidate_min_bits
        - cohort.best_non_ab_candidate.record.candidate_min_bits
    )


def _signature_text(signature: MoveRunSignature) -> str:
    return (
        f"H={signature.hamming}, W<={signature.weighted_cost_band:.3g}, "
        f"dm={signature.local_minima_delta:+d}, "
        f"d1={signature.max_one_run_delta:+d}, "
        f"d0={signature.max_zero_run_delta:+d}"
    )


def _one_runs_text(item: LocalScoredWord | None) -> str:
    if item is None:
        return "-"
    return ",".join(str(run) for run in one_runs_from_word(item.word))


def _signature_of_witness(
    item: LocalScoredWord | None,
    *,
    result: CertificateRowSummary,
) -> str:
    if item is None:
        return "-"
    return _signature_text(
        move_run_signature(
            item,
            ab_local_minima=result.ab_local_minima,
            ab_max_one_run=result.ab_max_one_run,
            ab_max_zero_run=result.ab_max_zero_run,
            cost_bin=result.cost_bin,
        )
    )


def print_report(results: tuple[CertificateRowSummary, ...], output: TextIO) -> None:
    """Print a markdown AB-local move certificate report."""
    print("# AB-Local Move/Run Certificate Probe", file=output)
    print(file=output)
    print(
        "This report tests whether high-floor local candidate-minimum optima "
        "are already dominated by the AB necklace, and records the coarse "
        "move/run signatures responsible for slack improvements.",
        file=output,
    )
    for result in results:
        print(file=output)
        print(f"## Row ({result.row[0]},{result.row[1]})", file=output)
        print(f"words: {result.word_count:,}", file=output)
        print(f"AB word: {result.ab_word_int}", file=output)
        print(
            f"local ball: swaps <= {result.max_swaps}, "
            f"weighted cost <= {result.max_weighted_cost:g}",
            file=output,
        )
        print(f"local unique words: {result.local_words:,}", file=output)
        print(
            "AB run state: "
            f"m={result.ab_local_minima}, "
            f"max1={result.ab_max_one_run}, max0={result.ab_max_zero_run}",
            file=output,
        )
        print(f"gap bits: {', '.join(f'{gap:g}' for gap in result.gap_bits)}", file=output)
        print(file=output)
        print(
            "| cohort | n | AB n | best cand | best AB cand | best non-AB cand | "
            "AB lead | best slack | cand sig | slack sig | slack one-runs |",
            file=output,
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|", file=output)
        for cohort in result.cohorts:
            print(
                f"| {cohort.label} | {cohort.count} | {cohort.ab_count} | "
                f"{_fmt(_witness_candidate(cohort.best_candidate))} | "
                f"{_fmt(_witness_candidate(cohort.best_ab_candidate))} | "
                f"{_fmt(_witness_candidate(cohort.best_non_ab_candidate))} | "
                f"{_fmt(_ab_lead(cohort))} | "
                f"{_fmt(_witness_slack(cohort.best_slack))} | "
                f"{_signature_of_witness(cohort.best_candidate, result=result)} | "
                f"{_signature_of_witness(cohort.best_slack, result=result)} | "
                f"`{_one_runs_text(cohort.best_slack)}` |",
                file=output,
            )
        print(file=output)
        print("### Top Signature Classes", file=output)
        print(file=output)
        print(
            "| cohort | role | rank | signature | n | best cand | best slack |",
            file=output,
        )
        print("|---|---|---:|---|---:|---:|---:|", file=output)
        for cohort in result.cohorts:
            for role, summaries in (
                ("candidate", cohort.top_candidate_signatures),
                ("slack", cohort.top_slack_signatures),
            ):
                for rank, summary in enumerate(summaries, start=1):
                    print(
                        f"| {cohort.label} | {role} | {rank} | "
                        f"{_signature_text(summary.signature)} | {summary.count} | "
                        f"{summary.best_candidate.record.candidate_min_bits:.5g} | "
                        f"{summary.best_slack.record.profile_slack_bits:.5g} |",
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
    )
    return tuple(row for row in candidates if comb(*row) <= max_combinations)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", default=None)
    parser.add_argument("--max-combinations", type=int, default=250_000)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--top-floor-frac", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-swaps", type=int, default=3)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--cost-bin", type=float, default=0.05)
    parser.add_argument("--top-signatures", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_combinations <= 0:
        raise SystemExit("--max-combinations must be positive")
    if args.max_swaps < 0:
        raise SystemExit("--max-swaps must be nonnegative")
    if args.max_weighted_cost < 0:
        raise SystemExit("--max-weighted-cost must be nonnegative")
    if args.cost_bin <= 0:
        raise SystemExit("--cost-bin must be positive")
    if args.top_signatures <= 0:
        raise SystemExit("--top-signatures must be positive")
    rows = (
        tuple(parse_row(row) for row in args.rows)
        if args.rows
        else _default_rows(args.max_combinations)
    )

    output = args.output
    handle_context = output.open("w", encoding="utf-8") if output else contextlib.nullcontext()
    with handle_context as handle:
        results = tuple(
            run_move_certificate(
                row,
                floor_thresholds=tuple(args.threshold or (0.8, 0.9, 0.95)),
                max_losses=tuple(args.max_loss or (0.5, 1.0)),
                top_floor_fractions=tuple(args.top_floor_frac or (0.01, 0.05, 0.10)),
                gap_bits=tuple(args.gap_bit or (0.0, 4.0, 8.0)),
                max_swaps=args.max_swaps,
                max_weighted_cost=args.max_weighted_cost,
                cost_bin=args.cost_bin,
                top_signatures=args.top_signatures,
            )
            for row in rows
        )
        print_report(results, output=handle or sys.stdout)
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
