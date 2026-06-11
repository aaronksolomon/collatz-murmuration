"""Falsifiable AB-local candidate-deficit claims for high-floor cohorts."""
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
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_scale_cap_ab_local_optimizer import (
    LocalScoredWord,
    iter_unique_local_candidates,
    top_floor_specs_from_floors,
)
from tools.probe_scale_cap_ab_move_certificate import (
    MoveRunSignature,
    move_run_signature,
)
from tools.probe_scale_cap_ab_witness_audit import ab_distance
from tools.probe_scale_cap_exact_frontier import CohortSpec, cohort_specs
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class DeficitClaimResult:
    """One falsifiable candidate/slack claim check for a row cohort."""

    label: str
    count: int
    ab_count: int
    best_ab_candidate: LocalScoredWord | None
    best_non_ab_candidate: LocalScoredWord | None
    best_slack: LocalScoredWord | None
    ab_lead_bits: float | None
    non_ab_signature: MoveRunSignature | None
    slack_signature: MoveRunSignature | None
    candidate_claim_ok: bool
    non_ab_signature_ok: bool
    slack_claim_ok: bool


@dataclass(frozen=True)
class DeficitRowResult:
    """Falsifiable AB-local deficit claim results for one row."""

    row: tuple[int, int]
    word_count: int
    ab_word_int: int
    local_words: int
    max_swaps: int
    max_weighted_cost: float
    min_ab_lead_bits: float
    cost_bin: float
    max_non_ab_candidate_cost_band: float
    max_slack_hamming: int
    max_slack_cost_band: float
    ab_local_minima: int
    ab_max_one_run: int
    ab_max_zero_run: int
    checks: tuple[DeficitClaimResult, ...]


class DeficitClaimAccumulator:
    """Streaming accumulator for one falsifiable deficit claim."""

    def __init__(
        self,
        *,
        spec: CohortSpec,
        ab_word: tuple[int, ...],
        ab_local_minima: int,
        ab_max_one_run: int,
        ab_max_zero_run: int,
        min_ab_lead_bits: float,
        cost_bin: float,
        max_non_ab_candidate_cost_band: float,
        max_slack_hamming: int,
        max_slack_cost_band: float,
    ) -> None:
        self.spec = spec
        self.ab_word = ab_word
        self.ab_local_minima = ab_local_minima
        self.ab_max_one_run = ab_max_one_run
        self.ab_max_zero_run = ab_max_zero_run
        self.min_ab_lead_bits = min_ab_lead_bits
        self.cost_bin = cost_bin
        self.max_non_ab_candidate_cost_band = max_non_ab_candidate_cost_band
        self.max_slack_hamming = max_slack_hamming
        self.max_slack_cost_band = max_slack_cost_band
        self.count = 0
        self.ab_count = 0
        self.best_ab_candidate: LocalScoredWord | None = None
        self.best_non_ab_candidate: LocalScoredWord | None = None
        self.best_slack: LocalScoredWord | None = None

    def update(self, word: tuple[int, ...], record: ScaleCapRecord) -> None:
        """Update this claim accumulator with one scored local word."""
        if not self.spec.predicate(record):
            return
        self.count += 1
        item = LocalScoredWord(
            word=word,
            record=record,
            distance=ab_distance(word, self.ab_word),
        )
        if item.distance.hamming == 0:
            self.ab_count += 1
            if self.best_ab_candidate is None or _candidate_key(record) > _candidate_key(
                self.best_ab_candidate.record
            ):
                self.best_ab_candidate = item
        elif self.best_non_ab_candidate is None or _candidate_key(record) > _candidate_key(
            self.best_non_ab_candidate.record
        ):
            self.best_non_ab_candidate = item
        if self.best_slack is None or _slack_key(record) > _slack_key(
            self.best_slack.record
        ):
            self.best_slack = item

    def result(self) -> DeficitClaimResult:
        """Return the finalized claim result."""
        return _claim_result_from_best(
            label=self.spec.label,
            count=self.count,
            ab_count=self.ab_count,
            best_ab_candidate=self.best_ab_candidate,
            best_non_ab_candidate=self.best_non_ab_candidate,
            best_slack=self.best_slack,
            ab_local_minima=self.ab_local_minima,
            ab_max_one_run=self.ab_max_one_run,
            ab_max_zero_run=self.ab_max_zero_run,
            min_ab_lead_bits=self.min_ab_lead_bits,
            cost_bin=self.cost_bin,
            max_non_ab_candidate_cost_band=self.max_non_ab_candidate_cost_band,
            max_slack_hamming=self.max_slack_hamming,
            max_slack_cost_band=self.max_slack_cost_band,
        )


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


def _best_candidate(items: tuple[LocalScoredWord, ...]) -> LocalScoredWord | None:
    if not items:
        return None
    return max(items, key=lambda item: _candidate_key(item.record))


def _best_slack(items: tuple[LocalScoredWord, ...]) -> LocalScoredWord | None:
    if not items:
        return None
    return max(items, key=lambda item: _slack_key(item.record))


def _signature_ok_for_non_ab_candidate(
    signature: MoveRunSignature | None,
    *,
    max_cost_band: float,
) -> bool:
    if signature is None:
        return True
    return (
        signature.hamming == 2
        and signature.weighted_cost_band <= max_cost_band
        and signature.local_minima_delta == -1
        and signature.max_one_run_delta == 1
        and signature.max_zero_run_delta == 1
    )


def _signature_ok_for_slack(
    signature: MoveRunSignature | None,
    *,
    max_hamming: int,
    max_cost_band: float,
) -> bool:
    if signature is None:
        return False
    return (
        signature.hamming <= max_hamming
        and signature.weighted_cost_band <= max_cost_band
        and signature.local_minima_delta == 0
        and signature.max_one_run_delta == 0
        and signature.max_zero_run_delta == 0
    )


def _claim_result_from_best(
    *,
    label: str,
    count: int,
    ab_count: int,
    best_ab_candidate: LocalScoredWord | None,
    best_non_ab_candidate: LocalScoredWord | None,
    best_slack: LocalScoredWord | None,
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    min_ab_lead_bits: float,
    cost_bin: float,
    max_non_ab_candidate_cost_band: float,
    max_slack_hamming: int,
    max_slack_cost_band: float,
) -> DeficitClaimResult:
    """Build one claim result from already selected best witnesses."""
    ab_lead_bits = (
        None
        if best_ab_candidate is None or best_non_ab_candidate is None
        else (
            best_ab_candidate.record.candidate_min_bits
            - best_non_ab_candidate.record.candidate_min_bits
        )
    )
    non_ab_signature = (
        None
        if best_non_ab_candidate is None
        else move_run_signature(
            best_non_ab_candidate,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
        )
    )
    slack_signature = (
        None
        if best_slack is None
        else move_run_signature(
            best_slack,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
        )
    )
    candidate_claim_ok = best_ab_candidate is not None and (
        best_non_ab_candidate is None
        or (ab_lead_bits is not None and ab_lead_bits >= min_ab_lead_bits)
    )
    return DeficitClaimResult(
        label=label,
        count=count,
        ab_count=ab_count,
        best_ab_candidate=best_ab_candidate,
        best_non_ab_candidate=best_non_ab_candidate,
        best_slack=best_slack,
        ab_lead_bits=ab_lead_bits,
        non_ab_signature=non_ab_signature,
        slack_signature=slack_signature,
        candidate_claim_ok=candidate_claim_ok,
        non_ab_signature_ok=_signature_ok_for_non_ab_candidate(
            non_ab_signature,
            max_cost_band=max_non_ab_candidate_cost_band,
        ),
        slack_claim_ok=_signature_ok_for_slack(
            slack_signature,
            max_hamming=max_slack_hamming,
            max_cost_band=max_slack_cost_band,
        ),
    )


def check_cohort(
    *,
    spec: CohortSpec,
    scored: tuple[LocalScoredWord, ...],
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    min_ab_lead_bits: float,
    cost_bin: float,
    max_non_ab_candidate_cost_band: float,
    max_slack_hamming: int,
    max_slack_cost_band: float,
) -> DeficitClaimResult:
    """Check candidate-edge and slack-separation claims for one cohort."""
    selected = tuple(item for item in scored if spec.predicate(item.record))
    ab_selected = tuple(item for item in selected if item.distance.hamming == 0)
    non_ab_selected = tuple(item for item in selected if item.distance.hamming > 0)
    return _claim_result_from_best(
        label=spec.label,
        count=len(selected),
        ab_count=len(ab_selected),
        best_ab_candidate=_best_candidate(ab_selected),
        best_non_ab_candidate=_best_candidate(non_ab_selected),
        best_slack=_best_slack(selected),
        ab_local_minima=ab_local_minima,
        ab_max_one_run=ab_max_one_run,
        ab_max_zero_run=ab_max_zero_run,
        min_ab_lead_bits=min_ab_lead_bits,
        cost_bin=cost_bin,
        max_non_ab_candidate_cost_band=max_non_ab_candidate_cost_band,
        max_slack_hamming=max_slack_hamming,
        max_slack_cost_band=max_slack_cost_band,
    )


def _local_floor_ratios_and_count(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
) -> tuple[tuple[float, ...], int]:
    floors = []
    count = 0
    for _word, record in _iter_scored_local_records(
        row,
        gap_bits=gap_bits,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
    ):
        count += 1
        floors.append(record.floor_ratio)
    return tuple(floors), count


def _iter_scored_local_records(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
):
    """Yield unique local words with scale/cap records, without exact AB distance."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    for candidate in iter_unique_local_candidates(
        row,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
    ):
        yield (
            candidate.word,
            score_word(
                candidate.word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            ),
        )


def run_deficit_claims(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    top_floor_fractions: tuple[float, ...],
    check_labels: tuple[str, ...],
    gap_bits: tuple[float, ...],
    max_swaps: int,
    max_weighted_cost: float,
    min_ab_lead_bits: float,
    cost_bin: float,
    max_non_ab_candidate_cost_band: float,
    max_slack_hamming: int,
    max_slack_cost_band: float,
) -> DeficitRowResult:
    """Run falsifiable AB-local deficit checks for one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_word_int = parity_vector_to_int(ab_word)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_record = score_word(
        ab_word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=log2(row_min_odd_cap(*row)),
        gap_bits=gap_bits,
        profile_cap_cache={},
    )
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=(),
    )
    local_words = 0
    if top_floor_fractions:
        floors, local_words = _local_floor_ratios_and_count(
            row,
            gap_bits=gap_bits,
            max_swaps=max_swaps,
            max_weighted_cost=max_weighted_cost,
        )
        specs += top_floor_specs_from_floors(floors, top_floor_fractions)
    selected_specs = tuple(spec for spec in specs if spec.label in check_labels)
    missing_labels = set(check_labels) - {spec.label for spec in selected_specs}
    if missing_labels:
        raise ValueError(f"unknown check labels: {', '.join(sorted(missing_labels))}")
    accumulators = tuple(
        DeficitClaimAccumulator(
            spec=spec,
            ab_word=ab_word,
            ab_local_minima=ab_record.local_minima,
            ab_max_one_run=ab_record.max_one_run,
            ab_max_zero_run=ab_record.max_zero_run,
            min_ab_lead_bits=min_ab_lead_bits,
            cost_bin=cost_bin,
            max_non_ab_candidate_cost_band=max_non_ab_candidate_cost_band,
            max_slack_hamming=max_slack_hamming,
            max_slack_cost_band=max_slack_cost_band,
        )
        for spec in selected_specs
    )
    streamed_count = 0
    for word, record in _iter_scored_local_records(
        row,
        gap_bits=gap_bits,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
    ):
        streamed_count += 1
        for accumulator in accumulators:
            accumulator.update(word, record)
    if local_words == 0:
        local_words = streamed_count
    return DeficitRowResult(
        row=row,
        word_count=comb(*row),
        ab_word_int=ab_word_int,
        local_words=local_words,
        max_swaps=max_swaps,
        max_weighted_cost=max_weighted_cost,
        min_ab_lead_bits=min_ab_lead_bits,
        cost_bin=cost_bin,
        max_non_ab_candidate_cost_band=max_non_ab_candidate_cost_band,
        max_slack_hamming=max_slack_hamming,
        max_slack_cost_band=max_slack_cost_band,
        ab_local_minima=ab_record.local_minima,
        ab_max_one_run=ab_record.max_one_run,
        ab_max_zero_run=ab_record.max_zero_run,
        checks=tuple(accumulator.result() for accumulator in accumulators),
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.5g}"


def _ok(value: bool) -> str:
    return "PASS" if value else "FAIL"


def _signature_text(signature: MoveRunSignature | None) -> str:
    if signature is None:
        return "-"
    return (
        f"H={signature.hamming}, W<={signature.weighted_cost_band:.3g}, "
        f"dm={signature.local_minima_delta:+d}, "
        f"d1={signature.max_one_run_delta:+d}, "
        f"d0={signature.max_zero_run_delta:+d}"
    )


def _candidate_value(item: LocalScoredWord | None) -> float | None:
    return None if item is None else item.record.candidate_min_bits


def _slack_value(item: LocalScoredWord | None) -> float | None:
    return None if item is None else item.record.profile_slack_bits


def print_report(results: tuple[DeficitRowResult, ...], output: TextIO) -> None:
    """Print a markdown report for falsifiable AB-local deficit claims."""
    print("# AB-Local Candidate Deficit Claim", file=output)
    print(file=output)
    print("Formal tested claims:", file=output)
    print(file=output)
    print(
        "1. Candidate edge: in each checked cohort, the best AB rotation beats "
        "the best non-AB local word by at least the configured margin.",
        file=output,
    )
    print(
        "2. Nearest non-AB candidate signature: if a non-AB competitor exists, "
        "its coarse signature is H=2, low weighted cost, dm=-1, d1=+1, d0=+1.",
        file=output,
    )
    print(
        "3. Slack separation: the best slack witness in the checked cohort "
        "has no coarse run-state drift and stays within the configured "
        "Hamming/cost envelope.",
        file=output,
    )
    for result in results:
        print(file=output)
        print(f"## Row ({result.row[0]},{result.row[1]})", file=output)
        print(f"words: {result.word_count:,}", file=output)
        print(f"local words: {result.local_words:,}", file=output)
        print(
            f"local ball: swaps <= {result.max_swaps}, "
            f"weighted cost <= {result.max_weighted_cost:g}",
            file=output,
        )
        print(f"AB word: {result.ab_word_int}", file=output)
        print(
            "claim parameters: "
            f"min AB lead={result.min_ab_lead_bits:g}, "
            f"non-AB W band <= {result.max_non_ab_candidate_cost_band:g}, "
            f"slack H <= {result.max_slack_hamming}, "
            f"slack W band <= {result.max_slack_cost_band:g}",
            file=output,
        )
        print(
            "AB run state: "
            f"m={result.ab_local_minima}, "
            f"max1={result.ab_max_one_run}, max0={result.ab_max_zero_run}",
            file=output,
        )
        print(file=output)
        print(
            "| cohort | n | AB n | AB cand | non-AB cand | AB lead | "
            "cand claim | non-AB sig | sig claim | best slack | slack sig | "
            "slack claim |",
            file=output,
        )
        print("|---|---:|---:|---:|---:|---:|---|---|---|---:|---|---|", file=output)
        for check in result.checks:
            print(
                f"| {check.label} | {check.count} | {check.ab_count} | "
                f"{_fmt(_candidate_value(check.best_ab_candidate))} | "
                f"{_fmt(_candidate_value(check.best_non_ab_candidate))} | "
                f"{_fmt(check.ab_lead_bits)} | "
                f"{_ok(check.candidate_claim_ok)} | "
                f"{_signature_text(check.non_ab_signature)} | "
                f"{_ok(check.non_ab_signature_ok)} | "
                f"{_fmt(_slack_value(check.best_slack))} | "
                f"{_signature_text(check.slack_signature)} | "
                f"{_ok(check.slack_claim_ok)} |",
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
    parser.add_argument("--top-floor-frac", type=float, action="append", default=None)
    parser.add_argument("--check-cohort", action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-swaps", type=int, default=3)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--min-ab-lead", type=float, default=0.0)
    parser.add_argument("--cost-bin", type=float, default=0.05)
    parser.add_argument("--max-non-ab-candidate-cost-band", type=float, default=0.2)
    parser.add_argument("--max-slack-hamming", type=int, default=4)
    parser.add_argument("--max-slack-cost-band", type=float, default=0.25)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_combinations <= 0:
        raise SystemExit("--max-combinations must be positive")
    if args.max_swaps < 0:
        raise SystemExit("--max-swaps must be nonnegative")
    if args.max_weighted_cost < 0:
        raise SystemExit("--max-weighted-cost must be nonnegative")
    if args.min_ab_lead < 0:
        raise SystemExit("--min-ab-lead must be nonnegative")
    if args.cost_bin <= 0:
        raise SystemExit("--cost-bin must be positive")
    if args.max_non_ab_candidate_cost_band < 0:
        raise SystemExit("--max-non-ab-candidate-cost-band must be nonnegative")
    if args.max_slack_hamming < 0:
        raise SystemExit("--max-slack-hamming must be nonnegative")
    if args.max_slack_cost_band < 0:
        raise SystemExit("--max-slack-cost-band must be nonnegative")
    rows = (
        tuple(parse_row(row) for row in args.rows)
        if args.rows
        else _default_rows(args.max_combinations)
    )

    output = args.output
    handle_context = output.open("w", encoding="utf-8") if output else contextlib.nullcontext()
    with handle_context as handle:
        results = tuple(
            run_deficit_claims(
                row,
                floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
                top_floor_fractions=tuple(args.top_floor_frac or ()),
                check_labels=tuple(args.check_cohort or ("floor>=0.9", "floor>=0.95")),
                gap_bits=tuple(args.gap_bit or (8.0,)),
                max_swaps=args.max_swaps,
                max_weighted_cost=args.max_weighted_cost,
                min_ab_lead_bits=args.min_ab_lead,
                cost_bin=args.cost_bin,
                max_non_ab_candidate_cost_band=args.max_non_ab_candidate_cost_band,
                max_slack_hamming=args.max_slack_hamming,
                max_slack_cost_band=args.max_slack_cost_band,
            )
            for row in rows
        )
        print_report(results, output=handle or sys.stdout)
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
