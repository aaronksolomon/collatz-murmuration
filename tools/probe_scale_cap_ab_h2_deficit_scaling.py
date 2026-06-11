"""Hamming-2 AB-local candidate-deficit scaling probe for high-floor cohorts."""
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
from tools.probe_scale_cap_ab_local_optimizer import (
    LocalCandidate,
    LocalScoredWord,
    iter_unique_local_candidates,
)
from tools.probe_scale_cap_ab_move_certificate import (
    move_run_signature,
)
from tools.probe_scale_cap_ab_witness_audit import ab_distance
from tools.probe_scale_cap_exact_frontier import CohortSpec, cohort_specs
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H2CohortScaling:
    """Candidate deficit scaling for one high-floor cohort."""

    label: str
    count: int
    ab_count: int
    h2_count: int
    best_ab_candidate: LocalScoredWord | None
    best_h2_candidate: LocalScoredWord | None
    lead_bits: float | None


@dataclass(frozen=True)
class H2RowScaling:
    """Hamming-2 deficit scaling summary for one row."""

    row: tuple[int, int]
    word_count: int
    local_words: int
    ab_word_int: int
    max_weighted_cost: float
    ab_local_minima: int
    ab_max_one_run: int
    ab_max_zero_run: int
    cohorts: tuple[H2CohortScaling, ...]


class H2CohortAccumulator:
    """Streaming best-candidate accumulator for one cohort."""

    def __init__(
        self,
        *,
        spec: CohortSpec,
        ab_word: tuple[int, ...],
        ab_rotation_ints: frozenset[int],
    ) -> None:
        self.spec = spec
        self.ab_word = ab_word
        self.ab_rotation_ints = ab_rotation_ints
        self.count = 0
        self.ab_count = 0
        self.h2_count = 0
        self.best_ab_candidate: LocalScoredWord | None = None
        self.best_h2_candidate: LocalScoredWord | None = None

    def update(self, candidate: LocalCandidate, record: ScaleCapRecord) -> None:
        """Update cohort bests with one scored local candidate."""
        if not self.spec.predicate(record):
            return
        is_ab_rotation = parity_vector_to_int(candidate.word) in self.ab_rotation_ints
        self.count += 1
        item = LocalScoredWord(
            word=candidate.word,
            record=record,
            distance=candidate.distance,
        )
        if is_ab_rotation:
            self.ab_count += 1
            if self.best_ab_candidate is None or _candidate_key(record) > _candidate_key(
                self.best_ab_candidate.record
            ):
                self.best_ab_candidate = item
        else:
            self.h2_count += 1
            if self.best_h2_candidate is None or _candidate_key(record) > _candidate_key(
                self.best_h2_candidate.record
            ):
                self.best_h2_candidate = item

    def result(self) -> H2CohortScaling:
        """Return the finalized cohort summary."""
        best_h2_candidate = _with_exact_distance(self.best_h2_candidate, self.ab_word)
        best_ab_candidate = _with_exact_distance(self.best_ab_candidate, self.ab_word)
        lead_bits = (
            None
            if best_ab_candidate is None or best_h2_candidate is None
            else (
                best_ab_candidate.record.candidate_min_bits
                - best_h2_candidate.record.candidate_min_bits
            )
        )
        return H2CohortScaling(
            label=self.spec.label,
            count=self.count,
            ab_count=self.ab_count,
            h2_count=self.h2_count,
            best_ab_candidate=best_ab_candidate,
            best_h2_candidate=best_h2_candidate,
            lead_bits=lead_bits,
        )


def _candidate_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _with_exact_distance(
    item: LocalScoredWord | None,
    ab_word: tuple[int, ...],
) -> LocalScoredWord | None:
    if item is None:
        return None
    return LocalScoredWord(
        word=item.word,
        record=item.record,
        distance=ab_distance(item.word, ab_word),
    )


def run_h2_scaling(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> H2RowScaling:
    """Run exhaustive Hamming-2 AB-local scaling for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_word_int = parity_vector_to_int(ab_word)
    ab_rotation_ints = frozenset(
        parity_vector_to_int(rotation) for rotation in cyclic_rotations(ab_word)
    )
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    specs = cohort_specs(floor_thresholds=floor_thresholds, max_losses=())
    accumulators = tuple(
        H2CohortAccumulator(
            spec=spec,
            ab_word=ab_word,
            ab_rotation_ints=ab_rotation_ints,
        )
        for spec in specs
        if spec.label != "all"
    )
    count = 0
    n, u = row
    for candidate in iter_unique_local_candidates(
        row,
        max_swaps=1,
        max_weighted_cost=max_weighted_cost,
    ):
        count += 1
        record = score_word(
            candidate.word,
            row=row,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            row_cap_bits=row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=profile_cap_cache,
        )
        for accumulator in accumulators:
            accumulator.update(candidate, record)
        if output is not None and progress_every > 0 and count % progress_every == 0:
            print(
                f"PROGRESS row={n},{u} h2_local={count} "
                f"profiles={len(profile_cap_cache)}",
                file=output,
                flush=True,
            )
    ab_record = score_word(
        ab_word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
    )
    return H2RowScaling(
        row=row,
        word_count=comb(*row),
        local_words=count,
        ab_word_int=ab_word_int,
        max_weighted_cost=max_weighted_cost,
        ab_local_minima=ab_record.local_minima,
        ab_max_one_run=ab_record.max_one_run,
        ab_max_zero_run=ab_record.max_zero_run,
        cohorts=tuple(accumulator.result() for accumulator in accumulators),
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.6g}"


def _candidate_bits(item: LocalScoredWord | None) -> float | None:
    return None if item is None else item.record.candidate_min_bits


def _floor_loss(item: LocalScoredWord | None) -> str:
    if item is None:
        return "-"
    return f"{item.record.floor_ratio:.5g}/{item.record.weighted_loss_bits:.5g}"


def _signature_text(result: H2RowScaling, item: LocalScoredWord | None) -> str:
    if item is None:
        return "-"
    signature = move_run_signature(
        item,
        ab_local_minima=result.ab_local_minima,
        ab_max_one_run=result.ab_max_one_run,
        ab_max_zero_run=result.ab_max_zero_run,
        cost_bin=0.05,
    )
    return (
        f"H={signature.hamming}, W<={signature.weighted_cost_band:.3g}, "
        f"dm={signature.local_minima_delta:+d}, "
        f"d1={signature.max_one_run_delta:+d}, "
        f"d0={signature.max_zero_run_delta:+d}"
    )


def print_report_header(output: TextIO) -> None:
    """Print the markdown report header."""
    print("# AB Hamming-2 Candidate Deficit Scaling", file=output)
    print(file=output)
    print(
        "This report exhausts unique AB-local words with one balanced swap "
        "(`H=2`) under the weighted-cost cap and compares their best "
        "candidate-minimum scale against the AB necklace.",
        file=output,
    )


def print_row_report(result: H2RowScaling, output: TextIO) -> None:
    """Print one row section of the markdown report."""
    print(file=output)
    print(f"## Row ({result.row[0]},{result.row[1]})", file=output)
    print(f"words: {result.word_count:,}", file=output)
    print(f"AB word: {result.ab_word_int}", file=output)
    print(f"H<=2 local words: {result.local_words:,}", file=output)
    print(f"weighted cost <= {result.max_weighted_cost:g}", file=output)
    print(
        "AB run state: "
        f"m={result.ab_local_minima}, "
        f"max1={result.ab_max_one_run}, max0={result.ab_max_zero_run}",
        file=output,
    )
    print(file=output)
    print(
        "| cohort | n | AB n | H2 n | AB cand | H2 cand | lead | "
        "lead*n | lead*u | lead*m | H2 floor/loss | H2 sig |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|", file=output)
    for cohort in result.cohorts:
        lead = cohort.lead_bits
        print(
            f"| {cohort.label} | {cohort.count} | {cohort.ab_count} | "
            f"{cohort.h2_count} | "
            f"{_fmt(_candidate_bits(cohort.best_ab_candidate))} | "
            f"{_fmt(_candidate_bits(cohort.best_h2_candidate))} | "
            f"{_fmt(lead)} | "
            f"{_fmt(None if lead is None else lead * result.row[0])} | "
            f"{_fmt(None if lead is None else lead * result.row[1])} | "
            f"{_fmt(None if lead is None else lead * result.ab_local_minima)} | "
            f"{_floor_loss(cohort.best_h2_candidate)} | "
            f"{_signature_text(result, cohort.best_h2_candidate)} |",
            file=output,
        )


def print_report(results: tuple[H2RowScaling, ...], output: TextIO) -> None:
    """Print a markdown Hamming-2 scaling report."""
    print_report_header(output)
    for result in results:
        print_row_report(result, output)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_weighted_cost < 0:
        raise SystemExit("--max-weighted-cost must be nonnegative")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    rows = tuple(parse_row(row) for row in args.rows)

    output = args.output
    handle_context = output.open("w", encoding="utf-8") if output else contextlib.nullcontext()
    with handle_context as handle:
        report_output = handle or sys.stdout
        print_report_header(report_output)
        report_output.flush()
        for row in rows:
            result = run_h2_scaling(
                row,
                floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
                gap_bits=tuple(args.gap_bit or (8.0,)),
                max_weighted_cost=args.max_weighted_cost,
                progress_every=args.progress_every,
                output=sys.stdout,
            )
            print_row_report(result, report_output)
            report_output.flush()
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
