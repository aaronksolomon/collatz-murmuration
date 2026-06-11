"""Classify high-floor AB-local Hamming-2 witnesses by proof-friendly template."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import defaultdict
from dataclasses import dataclass, replace
from math import comb, log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import (
    cyclic_rotations,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_deficit_scaling import (
    H2CohortScaling,
    _candidate_key,
)
from tools.probe_scale_cap_ab_h2_green import GreenDiagnostic, green_diagnostic_for_witness
from tools.probe_scale_cap_ab_local_optimizer import (
    LocalScoredWord,
    iter_unique_local_candidates,
)
from tools.probe_scale_cap_ab_witness_audit import ab_distance
from tools.probe_scale_cap_exact_frontier import CohortSpec, cohort_specs
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class TemplateWitness:
    """One classified high-floor Hamming-2 witness."""

    cohort: str
    rank: int
    item: LocalScoredWord
    best_ab: LocalScoredWord
    diagnostic: GreenDiagnostic
    template: str

    @property
    def lead_bits(self) -> float:
        return (
            self.best_ab.record.candidate_min_bits
            - self.item.record.candidate_min_bits
        )


@dataclass(frozen=True)
class TemplateCohort:
    """Classified high-floor Hamming-2 records for one cohort."""

    label: str
    count: int
    ab_count: int
    h2_count: int
    best_ab: LocalScoredWord
    witnesses: tuple[TemplateWitness, ...]
    template_counts: tuple[tuple[str, int, float], ...]


@dataclass(frozen=True)
class TemplateRow:
    """Template classification summary for one row."""

    row: tuple[int, int]
    word_count: int
    local_words: int
    max_weighted_cost: float
    cohorts: tuple[TemplateCohort, ...]


class CohortAccumulator:
    """Collect high-floor records for template classification."""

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
        self.ab_items: list[LocalScoredWord] = []
        self.h2_items: list[LocalScoredWord] = []

    def update(self, word: tuple[int, ...], record: ScaleCapRecord) -> None:
        """Update selected AB/H2 records for this cohort."""
        if not self.spec.predicate(record):
            return
        self.count += 1
        distance = ab_distance(word, self.ab_word)
        item = LocalScoredWord(word=word, record=record, distance=distance)
        if parity_vector_to_int(word) in self.ab_rotation_ints:
            self.ab_items.append(item)
        elif distance.hamming == 2:
            self.h2_items.append(item)

    def result(
        self,
        *,
        row: tuple[int, int],
        local_words: int,
        max_weighted_cost: float,
        top: int,
    ) -> TemplateCohort:
        """Return the classified cohort summary."""
        if not self.ab_items:
            raise ValueError(f"cohort {self.spec.label} has no AB records")
        best_ab = max(self.ab_items, key=lambda item: _candidate_key(item.record))
        sorted_h2 = tuple(
            sorted(
                self.h2_items,
                key=lambda item: _candidate_key(item.record),
                reverse=True,
            )
        )
        witnesses = tuple(
            _template_witness(
                row=row,
                cohort_label=self.spec.label,
                rank=rank,
                item=item,
                best_ab=best_ab,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
            )
            for rank, item in enumerate(sorted_h2[:top], start=1)
        )
        template_counts = _template_counts(
            row=row,
            cohort_label=self.spec.label,
            items=sorted_h2,
            best_ab=best_ab,
            local_words=local_words,
            max_weighted_cost=max_weighted_cost,
        )
        return TemplateCohort(
            label=self.spec.label,
            count=self.count,
            ab_count=len(self.ab_items),
            h2_count=len(self.h2_items),
            best_ab=best_ab,
            witnesses=witnesses,
            template_counts=template_counts,
        )


def _template_witness(
    *,
    row: tuple[int, int],
    cohort_label: str,
    rank: int,
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    local_words: int,
    max_weighted_cost: float,
) -> TemplateWitness:
    lead = best_ab.record.candidate_min_bits - item.record.candidate_min_bits
    diagnostic, template = _best_proof_alignment(
        row=row,
        cohort=H2CohortScaling(
            label=cohort_label,
            count=0,
            ab_count=0,
            h2_count=0,
            best_ab_candidate=best_ab,
            best_h2_candidate=item,
            lead_bits=lead,
        ),
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        item=item,
    )
    return TemplateWitness(
        cohort=cohort_label,
        rank=rank,
        item=item,
        best_ab=best_ab,
        diagnostic=diagnostic,
        template=template,
    )


_TEMPLATE_PROOF_PRIORITY = {
    "adjacent-zero-local": 0,
    "adjacent-zero-slack": 1,
    "zero-slack-other": 2,
    "two-step-nonzero-slack": 3,
    "nonzero-slack-other": 4,
}


def _hamming_at_most_two(
    word: tuple[int, ...],
    target: tuple[int, ...],
) -> int | None:
    """Return the Hamming distance if it is at most two, else ``None``."""
    distance = 0
    for bit, target_bit in zip(word, target, strict=True):
        if bit == target_bit:
            continue
        distance += 1
        if distance > 2:
            return None
    return distance


def _h2_alignment_shifts(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
) -> tuple[int, ...]:
    """Return every AB rotation shift where ``word`` is exactly Hamming-2."""
    return tuple(
        shift
        for shift, target in enumerate(cyclic_rotations(ab_word))
        if _hamming_at_most_two(word, target) == 2
    )


def _best_proof_alignment(
    *,
    row: tuple[int, int],
    cohort: H2CohortScaling,
    local_words: int,
    max_weighted_cost: float,
    item: LocalScoredWord,
) -> tuple[GreenDiagnostic, str]:
    """Return the most proof-friendly exact H2 alignment for a witness."""
    ab_word = uniform_ab_parity_vector(*row)
    shifts = _h2_alignment_shifts(item.word, ab_word)
    if not shifts:
        raise ValueError("expected at least one exact Hamming-2 AB alignment")
    diagnostics: list[tuple[int, int, GreenDiagnostic, str]] = []
    for shift in shifts:
        shifted_item = LocalScoredWord(
            word=item.word,
            record=item.record,
            distance=replace(item.distance, hamming=2, hamming_shift=shift),
        )
        diagnostic = green_diagnostic_for_witness(
            row=row,
            cohort=cohort,
            local_words=local_words,
            max_weighted_cost=max_weighted_cost,
            h2_item=shifted_item,
        )
        template = classify_template(diagnostic)
        diagnostics.append(
            (
                _TEMPLATE_PROOF_PRIORITY[template],
                shift,
                diagnostic,
                template,
            )
        )
    _priority, _shift, diagnostic, template = min(diagnostics)
    return diagnostic, template


def _template_counts(
    *,
    row: tuple[int, int],
    cohort_label: str,
    items: tuple[LocalScoredWord, ...],
    best_ab: LocalScoredWord,
    local_words: int,
    max_weighted_cost: float,
) -> tuple[tuple[str, int, float], ...]:
    counts: dict[str, int] = defaultdict(int)
    best_lead: dict[str, float] = {}
    for item in items:
        witness = _template_witness(
            row=row,
            cohort_label=cohort_label,
            rank=0,
            item=item,
            best_ab=best_ab,
            local_words=local_words,
            max_weighted_cost=max_weighted_cost,
        )
        counts[witness.template] += 1
        best_lead[witness.template] = min(
            best_lead.get(witness.template, float("inf")),
            witness.lead_bits,
        )
    return tuple(
        sorted(
            (
                (template, count, best_lead[template])
                for template, count in counts.items()
            ),
            key=lambda item: (item[2], item[0]),
        )
    )


def classify_template(diagnostic: GreenDiagnostic) -> str:
    """Return a coarse proof-template label for one Green diagnostic."""
    n = diagnostic.row[0]
    left_distance = (diagnostic.removed_one - diagnostic.inserted_one) % n
    rel_min = (diagnostic.minimizer - diagnostic.removed_one) % n
    slack = diagnostic.ab_well_slack_times_n
    remove_arc = diagnostic.remove_arc
    insert_arc = diagnostic.insert_arc
    if (
        left_distance == 1
        and rel_min == 2
        and slack <= 1e-9
        and remove_arc.length == 1
        and insert_arc.length == 2
        and remove_arc.one_count == 0
        and insert_arc.one_count == 0
    ):
        return "adjacent-zero-local"
    if left_distance == 1 and slack <= 1e-9:
        return "adjacent-zero-slack"
    if slack <= 1e-9:
        return "zero-slack-other"
    if left_distance == 2:
        return "two-step-nonzero-slack"
    return "nonzero-slack-other"


def run_template_classification(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
    top: int,
) -> TemplateRow:
    """Classify high-floor Hamming-2 candidates in one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_rotation_ints = frozenset(
        parity_vector_to_int(rotation) for rotation in cyclic_rotations(ab_word)
    )
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    specs = tuple(
        spec
        for spec in cohort_specs(floor_thresholds=floor_thresholds, max_losses=())
        if spec.label != "all"
    )
    accumulators = tuple(
        CohortAccumulator(
            spec=spec,
            ab_word=ab_word,
            ab_rotation_ints=ab_rotation_ints,
        )
        for spec in specs
    )
    local_words = 0
    for candidate in iter_unique_local_candidates(
        row,
        max_swaps=1,
        max_weighted_cost=max_weighted_cost,
    ):
        local_words += 1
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
            accumulator.update(candidate.word, record)
    return TemplateRow(
        row=row,
        word_count=comb(*row),
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        cohorts=tuple(
            accumulator.result(
                row=row,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
                top=top,
            )
            for accumulator in accumulators
        ),
    )


def _fmt(value: float) -> str:
    return f"{value:.6g}"


def print_report(rows: tuple[TemplateRow, ...], output: TextIO) -> None:
    """Print a markdown template classification report."""
    print("# AB Hamming-2 Template Classifier", file=output)
    print(file=output)
    print(
        "This report classifies high-floor AB-local Hamming-`2` candidates "
        "by the best proof template among their exact Hamming-`2` AB alignments.",
        file=output,
    )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(f"words: {row.word_count:,}", file=output)
        print(f"H<=2 local words: {row.local_words:,}", file=output)
        print(f"weighted cost <= {row.max_weighted_cost:g}", file=output)
        for cohort in row.cohorts:
            print(file=output)
            print(f"### {cohort.label}", file=output)
            print(
                f"selected: {cohort.count:,}; AB: {cohort.ab_count:,}; "
                f"H2: {cohort.h2_count:,}",
                file=output,
            )
            print(file=output)
            print("| template | count | best lead | best lead*n |", file=output)
            print("|---|---:|---:|---:|", file=output)
            for template, count, best_lead in cohort.template_counts:
                print(
                    f"| {template} | {count} | {_fmt(best_lead)} | "
                    f"{_fmt(best_lead * row.row[0])} |",
                    file=output,
                )
            print(file=output)
            print(
                "| rank | template | cand | lead | lead*n | floor/loss | "
                "rel def*n | slack*n | net | sites | arcs |",
                file=output,
            )
            print(
                "|---:|---|---:|---:|---:|---|---:|---:|---:|---|---|",
                file=output,
            )
            for witness in cohort.witnesses:
                diagnostic = witness.diagnostic
                record = witness.item.record
                print(
                    f"| {witness.rank} | {witness.template} | "
                    f"{_fmt(record.candidate_min_bits)} | "
                    f"{_fmt(witness.lead_bits)} | "
                    f"{_fmt(witness.lead_bits * row.row[0])} | "
                    f"{record.floor_ratio:.5g}/{record.weighted_loss_bits:.5g} | "
                    f"{_fmt(diagnostic.relative_deficit_times_n)} | "
                    f"{_fmt(diagnostic.ab_well_slack_times_n)} | "
                    f"{_fmt(diagnostic.net_delta)} | "
                    f"remove {diagnostic.removed_one}, insert {diagnostic.inserted_one}, "
                    f"min {diagnostic.minimizer}, ABmin {diagnostic.ab_minimizer} | "
                    f"R L={diagnostic.remove_arc.length},1s={diagnostic.remove_arc.one_count}; "
                    f"I L={diagnostic.insert_arc.length},1s={diagnostic.insert_arc.one_count} |",
                    file=output,
                )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.top <= 0:
        raise SystemExit("--top must be positive")
    rows = tuple(
        run_template_classification(
            parse_row(row),
            floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
            gap_bits=tuple(args.gap_bit or (8.0,)),
            max_weighted_cost=args.max_weighted_cost,
            top=args.top,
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
