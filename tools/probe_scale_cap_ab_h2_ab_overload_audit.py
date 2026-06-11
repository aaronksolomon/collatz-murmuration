"""Audit A/B one-transfer H2 competitors by first ceiling overload length."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import comb, log, log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycle_analysis import (
    ceiling_arc_rotation_indices,
    gap_ceiling_profile,
    gap_predecessor_arc_sums,
    upper_mechanical_gap_lengths,
)
from collatz.cycles import (
    ab_counts,
    ab_pattern_to_parity,
    block_pattern_from_gap_lengths,
    canonical_block_pattern,
    cyclic_rotations,
    parity_vector_to_int,
    predecessor_gap_transfer,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_exact_frontier import CohortSpec, cohort_specs
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row

_LOG2_THREE = log2(3.0)
_LOG_2 = log(2.0)


@dataclass(frozen=True)
class CeilingRootAudit:
    """Ceiling-root overload data for one rooted A/B gap vector."""

    root: int
    first_strict_ell: int | None
    max_excess: int


@dataclass(frozen=True)
class AbOverloadWitness:
    """One non-AB one-transfer A/B Hamming-2 competitor."""

    source_index: int
    block_pattern: str
    gaps: tuple[int, ...]
    record: ScaleCapRecord
    lead_bits: float
    root_audits: tuple[CeilingRootAudit, ...]
    exact_h2_shifts: tuple[int, ...]

    @property
    def lead_times_n(self) -> float:
        return self.lead_bits * len(ab_pattern_to_parity(self.block_pattern))

    @property
    def first_strict_ell(self) -> int | None:
        strict = tuple(
            audit.first_strict_ell
            for audit in self.root_audits
            if audit.first_strict_ell is not None
        )
        return min(strict, default=None)


@dataclass(frozen=True)
class AbOverloadCohort:
    """One filtered A/B overload cohort."""

    label: str
    count: int
    best_candidate: AbOverloadWitness | None
    longest_overload: AbOverloadWitness | None
    short_overload_count: int


@dataclass(frozen=True)
class AbOverloadRow:
    """A/B one-transfer overload audit for one row."""

    row: tuple[int, int]
    word_count: int
    ab_counts: tuple[int, int]
    lambda_bits: float
    base_gaps: tuple[int, ...]
    witnesses: tuple[AbOverloadWitness, ...]
    cohorts: tuple[AbOverloadCohort, ...]
    short_ell: int


def _candidate_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _h2_alignment_shifts(
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
) -> tuple[int, ...]:
    """Return AB rotation shifts where ``word`` is exactly Hamming-2."""
    shifts = []
    for shift, target in enumerate(cyclic_rotations(ab_word)):
        hamming = sum(bit != target_bit for bit, target_bit in zip(word, target, strict=True))
        if hamming == 2:
            shifts.append(shift)
    return tuple(shifts)


def ceiling_root_audits(gaps: tuple[int, ...]) -> tuple[CeilingRootAudit, ...]:
    """Return first strict ceiling overload length for every ceiling root."""
    profile = gap_ceiling_profile(sum(gaps), len(gaps))
    audits = []
    for root in ceiling_arc_rotation_indices(gaps):
        arc_sums = gap_predecessor_arc_sums(gaps, root)
        differences = tuple(
            observed - required
            for observed, required in zip(arc_sums, profile, strict=True)
        )
        audits.append(
            CeilingRootAudit(
                root=root,
                first_strict_ell=next(
                    (
                        index
                        for index, difference in enumerate(differences, start=1)
                        if difference > 0
                    ),
                    None,
                ),
                max_excess=max(differences, default=0),
            )
        )
    return tuple(audits)


def _cohort_result(
    spec: CohortSpec,
    witnesses: tuple[AbOverloadWitness, ...],
    *,
    short_ell: int,
) -> AbOverloadCohort:
    selected = tuple(
        witness for witness in witnesses if spec.predicate(witness.record)
    )
    return AbOverloadCohort(
        label=spec.label,
        count=len(selected),
        best_candidate=max(
            selected,
            key=lambda witness: _candidate_key(witness.record),
            default=None,
        ),
        longest_overload=max(
            selected,
            key=lambda witness: (
                -1
                if witness.first_strict_ell is None
                else witness.first_strict_ell,
                _candidate_key(witness.record),
            ),
            default=None,
        ),
        short_overload_count=sum(
            witness.first_strict_ell is not None
            and witness.first_strict_ell <= short_ell
            for witness in selected
        ),
    )


def run_ab_overload_audit(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_weighted_loss: float,
    gap_bits: tuple[float, ...],
    short_ell: int,
) -> AbOverloadRow:
    """Return A/B one-transfer overload diagnostics for one row."""
    if short_ell <= 0:
        raise ValueError("short_ell must be positive")
    a_count, b_count = ab_counts(*row)
    if b_count < 1:
        raise ValueError("A/B overload audit requires at least one B block")
    base_gaps = upper_mechanical_gap_lengths(a_count, b_count)
    ab_word = uniform_ab_parity_vector(*row)
    ab_rotation_ints = frozenset(
        parity_vector_to_int(rotation) for rotation in cyclic_rotations(ab_word)
    )
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    ab_record = score_word(
        ab_word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
    )
    seen_patterns: set[str] = set()
    witnesses = []
    for source_index, source_gap in enumerate(base_gaps):
        if source_gap == 0:
            continue
        gaps = predecessor_gap_transfer(base_gaps, source_index)
        block_pattern = block_pattern_from_gap_lengths(gaps)
        canonical_pattern = canonical_block_pattern(block_pattern)
        if canonical_pattern in seen_patterns:
            continue
        seen_patterns.add(canonical_pattern)
        word = ab_pattern_to_parity(canonical_pattern)
        if parity_vector_to_int(word) in ab_rotation_ints:
            continue
        h2_shifts = _h2_alignment_shifts(word, ab_word)
        if not h2_shifts:
            continue
        record = score_word(
            word,
            row=row,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            row_cap_bits=row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=profile_cap_cache,
        )
        witnesses.append(
            AbOverloadWitness(
                source_index=source_index,
                block_pattern=canonical_pattern,
                gaps=gaps,
                record=record,
                lead_bits=ab_record.candidate_min_bits - record.candidate_min_bits,
                root_audits=ceiling_root_audits(gaps),
                exact_h2_shifts=h2_shifts,
            )
        )
    witness_tuple = tuple(
        sorted(
            witnesses,
            key=lambda witness: _candidate_key(witness.record),
            reverse=True,
        )
    )
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=(max_weighted_loss,),
    )
    return AbOverloadRow(
        row=row,
        word_count=comb(*row),
        ab_counts=(a_count, b_count),
        lambda_bits=row[0] - row[1] * _LOG2_THREE,
        base_gaps=base_gaps,
        witnesses=witness_tuple,
        cohorts=tuple(
            _cohort_result(spec, witness_tuple, short_ell=short_ell)
            for spec in specs
        ),
        short_ell=short_ell,
    )


def family_row_from_b_count(b_count: int) -> tuple[int, int]:
    """Return the long-corridor row with A/B counts ``(b+1,b)``."""
    if b_count <= 0:
        raise ValueError("b_count must be positive")
    return 5 * b_count + 2, 3 * b_count + 1


def lambda_bound_lead_times_n(lambda_bits: float) -> float:
    """Return the proved A/B one-transfer bound for ``n * lead_bits``."""
    return 2.0 ** (-lambda_bits) / (8.0 * _LOG_2)


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def _gap_text(gaps: tuple[int, ...], *, head: int = 4, tail: int = 8) -> str:
    if len(gaps) <= head + tail:
        return str(gaps)
    prefix = ", ".join(str(value) for value in gaps[:head])
    suffix = ", ".join(str(value) for value in gaps[-tail:])
    return f"({prefix}, ..., {suffix})"


def _root_text(witness: AbOverloadWitness | None) -> str:
    if witness is None:
        return "-"
    return ", ".join(
        f"{audit.root}:{_fmt(audit.first_strict_ell)}"
        for audit in witness.root_audits
    )


def _witness_summary(witness: AbOverloadWitness | None, n: int) -> str:
    if witness is None:
        return "| - | - | - | - | - | - | - |"
    return (
        f"| {witness.source_index} | {_fmt(witness.first_strict_ell)} | "
        f"{_fmt(witness.lead_bits)} | {_fmt(witness.lead_bits * n)} | "
        f"{witness.record.floor_ratio:.6g}/{witness.record.weighted_loss_bits:.6g} | "
        f"{_root_text(witness)} | {_gap_text(witness.gaps)} |"
    )


def print_report(rows: tuple[AbOverloadRow, ...], output: TextIO, *, top: int) -> None:
    """Print a markdown A/B overload audit report."""
    print("# AB Hamming-2 A/B Overload Audit", file=output)
    print(file=output)
    print(
        "This report tests the short-overload hypothesis for one-transfer "
        "$A/B$ Hamming-`2` competitors.  For each A/B gap vector, `first ell` "
        "is the smallest predecessor interval length at a ceiling root whose "
        "A-count is strictly above the upper mechanical ceiling profile.",
        file=output,
    )
    print(file=output)
    print(
        "| row | $\\Lambda$ | A/B counts | transfers | cohort | count | "
        "short | best lead*n | $\\Lambda$ bound*n | best first ell | "
        "longest ell | longest lead*n |",
        file=output,
    )
    print("|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|", file=output)
    for row in rows:
        lambda_bound = lambda_bound_lead_times_n(row.lambda_bits)
        for cohort in row.cohorts:
            best = cohort.best_candidate
            longest = cohort.longest_overload
            print(
                f"| ({row.row[0]},{row.row[1]}) | {_fmt(row.lambda_bits)} | "
                f"({row.ab_counts[0]},{row.ab_counts[1]}) | "
                f"{len(row.witnesses)} | {cohort.label} | {cohort.count} | "
                f"{cohort.short_overload_count} | "
                f"{_fmt(None if best is None else best.lead_bits * row.row[0])} | "
                f"{_fmt(lambda_bound)} | "
                f"{_fmt(None if best is None else best.first_strict_ell)} | "
                f"{_fmt(None if longest is None else longest.first_strict_ell)} | "
                f"{_fmt(None if longest is None else longest.lead_bits * row.row[0])} |",
                file=output,
            )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(f"AB counts: A={row.ab_counts[0]}, B={row.ab_counts[1]}", file=output)
        print(f"base gaps: {_gap_text(row.base_gaps)}", file=output)
        print(f"short-overload cutoff: ell <= {row.short_ell}", file=output)
        print(file=output)
        print(
            "| rank | source | first ell | lead | lead*n | floor/loss | "
            "ceiling roots:first ell | gaps |",
            file=output,
        )
        print("|---:|---:|---:|---:|---:|---|---|---|", file=output)
        for rank, witness in enumerate(row.witnesses[:top], start=1):
            print(
                f"| {rank} "
                + _witness_summary(witness, row.row[0]),
                file=output,
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="*", metavar="N,U", default=())
    parser.add_argument(
        "--family-b",
        type=int,
        action="append",
        default=None,
        help="include long-corridor family row with A/B counts (b+1,b)",
    )
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-loss", type=float, default=0.35)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--short-ell", type=int, default=4)
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.top <= 0:
        raise SystemExit("--top must be positive")
    rows = tuple(parse_row(row) for row in args.rows) + tuple(
        family_row_from_b_count(b_count) for b_count in (args.family_b or ())
    )
    if not rows:
        raise SystemExit("provide --rows and/or --family-b")
    results = tuple(
        run_ab_overload_audit(
            row,
            floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
            max_weighted_loss=args.max_weighted_loss,
            gap_bits=tuple(args.gap_bit or (8.0,)),
            short_ell=args.short_ell,
        )
        for row in rows
    )
    handle_context = (
        args.output.open("w", encoding="utf-8")
        if args.output
        else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(results, output=handle or sys.stdout, top=args.top)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
