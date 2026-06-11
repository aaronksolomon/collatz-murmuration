"""Audit AB-neighborhood structure of exact scale/cap frontier witnesses."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import itertools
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

from collatz.bridge_analysis import LOG2_THREE, rooted_reciprocal_prefix_contributions
from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import (
    boundary_run_pairs,
    cyclic_rotations,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_exact_frontier import (
    CohortSpec,
    cohort_specs,
    pareto_frontier,
    top_floor_cohort_specs,
)
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class ScoredWord:
    """A parity word and its scale/cap score."""

    word: tuple[int, ...]
    record: ScaleCapRecord


@dataclass(frozen=True)
class AbDistance:
    """Best cyclic AB-distance diagnostics for one word."""

    hamming: int
    hamming_shift: int
    weighted_cost: float
    weighted_shift: int
    hamming_at_weighted: int


@dataclass(frozen=True)
class WitnessAudit:
    """One selected scale/cap witness with AB-neighborhood diagnostics."""

    roles: tuple[str, ...]
    word: tuple[int, ...]
    record: ScaleCapRecord
    distance: AbDistance
    local_minima_delta: int
    max_one_run_delta: int
    max_zero_run_delta: int


@dataclass(frozen=True)
class CohortAudit:
    """Witness audit for one cohort."""

    label: str
    count: int
    witnesses: tuple[WitnessAudit, ...]


@dataclass(frozen=True)
class RowAudit:
    """AB-neighborhood witness audit for one fixed row."""

    row: tuple[int, int]
    word_count: int
    ab_word_int: int
    gap_bits: tuple[float, ...]
    cohorts: tuple[CohortAudit, ...]


def enum_words(n: int, u: int) -> tuple[tuple[int, ...], ...]:
    """Return every fixed-row parity word."""
    words = []
    for combo in itertools.combinations(range(n), u):
        bits = [0] * n
        for pos in combo:
            bits[pos] = 1
        words.append(tuple(bits))
    return tuple(words)


def run_stats(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return local-minimum count, max one-run, and max zero-run."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return 0, 0, len(word)
    return (
        len(pairs),
        max(one_run for one_run, _zero_run in pairs),
        max(zero_run for _one_run, zero_run in pairs),
    )


def rooted_one_potentials(word: tuple[int, ...]) -> tuple[float, ...]:
    """Return rooted one-insertion potential for every position."""
    potentials = []
    log_product_before = 0.0
    for bit in word:
        one_log_product = log_product_before + LOG2_THREE - 1.0
        potentials.append(2.0 ** (-one_log_product))
        log_product_before += (LOG2_THREE if bit else 0.0) - 1.0
    return tuple(potentials)


def weighted_mismatch_cost(
    word: tuple[int, ...],
    target: tuple[int, ...],
) -> float:
    """Return AB-weighted mismatch cost of ``word`` against rooted ``target``."""
    if len(word) != len(target):
        raise ValueError("words must have the same length")
    target_weight = sum(rooted_reciprocal_prefix_contributions(target))
    if target_weight <= 0:
        raise ValueError("target must contain at least one one bit")
    potentials = rooted_one_potentials(target)
    return sum(
        potential
        for bit, target_bit, potential in zip(word, target, potentials, strict=True)
        if bit != target_bit
    ) / target_weight


def ab_distance(word: tuple[int, ...], ab_word: tuple[int, ...]) -> AbDistance:
    """Return best cyclic unweighted and weighted AB distances."""
    if len(word) != len(ab_word):
        raise ValueError("words must have the same length")
    rotations = cyclic_rotations(ab_word)
    hamming_candidates = tuple(
        (
            sum(bit != target_bit for bit, target_bit in zip(word, target, strict=True)),
            shift,
        )
        for shift, target in enumerate(rotations)
    )
    hamming, hamming_shift = min(hamming_candidates)
    weighted_candidates = tuple(
        (
            weighted_mismatch_cost(word, target),
            hamming_candidates[shift][0],
            shift,
        )
        for shift, target in enumerate(rotations)
    )
    weighted_cost, hamming_at_weighted, weighted_shift = min(weighted_candidates)
    return AbDistance(
        hamming=hamming,
        hamming_shift=hamming_shift,
        weighted_cost=weighted_cost,
        weighted_shift=weighted_shift,
        hamming_at_weighted=hamming_at_weighted,
    )


def score_exact_row(
    row: tuple[int, int],
    *,
    gap_bits: tuple[float, ...],
    progress_every: int = 0,
    output: TextIO | None = None,
) -> tuple[ScoredWord, ...]:
    """Score every parity word in one fixed row."""
    n, u = row
    words = enum_words(n, u)
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    scored = []
    for index, word in enumerate(words, start=1):
        scored.append(
            ScoredWord(
                word=word,
                record=score_word(
                    word,
                    row=row,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                    row_cap_bits=row_cap_bits,
                    gap_bits=gap_bits,
                    profile_cap_cache=profile_cap_cache,
                ),
            )
        )
        if output is not None and progress_every > 0 and index % progress_every == 0:
            print(
                f"PROGRESS row={n},{u} {index}/{len(words)} "
                f"profiles={len(profile_cap_cache)}",
                file=output,
                flush=True,
            )
    return tuple(scored)


def _add_witness_role(
    roles_by_word: dict[int, list[str]],
    record: ScaleCapRecord | None,
    role: str,
) -> None:
    """Record one role for a witness word."""
    if record is None:
        return
    roles = roles_by_word.setdefault(record.word_int, [])
    if role not in roles:
        roles.append(role)


def _best_record(
    scored: tuple[ScoredWord, ...],
    key,
) -> ScaleCapRecord | None:
    """Return the record with maximal key from a scored cohort."""
    if not scored:
        return None
    return max((item.record for item in scored), key=key)


def audit_cohort(
    *,
    spec: CohortSpec,
    scored: tuple[ScoredWord, ...],
    ab_word: tuple[int, ...],
    gap_bits: tuple[float, ...],
    top_witnesses: int,
) -> CohortAudit:
    """Build the AB-neighborhood audit for one cohort."""
    selected = tuple(item for item in scored if spec.predicate(item.record))
    roles_by_word: dict[int, list[str]] = {}
    records_by_word = {item.record.word_int: item for item in selected}
    pareto_records = pareto_frontier(tuple(item.record for item in selected))[:top_witnesses]
    for rank, record in enumerate(pareto_records, start=1):
        _add_witness_role(roles_by_word, record, f"pareto#{rank}")
    _add_witness_role(
        roles_by_word,
        _best_record(
            selected,
            lambda record: (
                record.candidate_min_bits,
                record.profile_slack_bits,
                record.floor_ratio,
                -record.weighted_loss_bits,
            ),
        ),
        "best-cand",
    )
    _add_witness_role(
        roles_by_word,
        _best_record(
            selected,
            lambda record: (
                record.profile_slack_bits,
                record.candidate_min_bits,
                record.floor_ratio,
                -record.weighted_loss_bits,
            ),
        ),
        "best-slack",
    )
    if gap_bits:
        gap_index = len(gap_bits) - 1
        _add_witness_role(
            roles_by_word,
            _best_record(
                selected,
                lambda record: (
                    record.profile_bound_by_gap[gap_index],
                    record.profile_slack_bits,
                    record.candidate_min_bits,
                ),
            ),
            f"best-cap+{gap_bits[gap_index]:g}",
        )

    ab_local_minima, ab_max_one, ab_max_zero = run_stats(ab_word)
    witnesses = []
    for word_int, roles in roles_by_word.items():
        item = records_by_word[word_int]
        local_minima, max_one, max_zero = run_stats(item.word)
        witnesses.append(
            WitnessAudit(
                roles=tuple(roles),
                word=item.word,
                record=item.record,
                distance=ab_distance(item.word, ab_word),
                local_minima_delta=local_minima - ab_local_minima,
                max_one_run_delta=max_one - ab_max_one,
                max_zero_run_delta=max_zero - ab_max_zero,
            )
        )
    return CohortAudit(
        label=spec.label,
        count=len(selected),
        witnesses=tuple(
            sorted(
                witnesses,
                key=lambda witness: (
                    witness.distance.weighted_cost,
                    witness.distance.hamming,
                    -witness.record.candidate_min_bits,
                    -witness.record.profile_slack_bits,
                    witness.record.word_int,
                ),
            )
        ),
    )


def run_witness_audit(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    top_floor_fractions: tuple[float, ...],
    gap_bits: tuple[float, ...],
    top_witnesses: int,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> RowAudit:
    """Run an exact AB-neighborhood witness audit for one fixed row."""
    scored = score_exact_row(
        row,
        gap_bits=gap_bits,
        progress_every=progress_every,
        output=output,
    )
    records = tuple(item.record for item in scored)
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
    ) + top_floor_cohort_specs(records, top_floor_fractions)
    ab_word = uniform_ab_parity_vector(*row)
    return RowAudit(
        row=row,
        word_count=comb(*row),
        ab_word_int=parity_vector_to_int(ab_word),
        gap_bits=gap_bits,
        cohorts=tuple(
            audit_cohort(
                spec=spec,
                scored=scored,
                ab_word=ab_word,
                gap_bits=gap_bits,
                top_witnesses=top_witnesses,
            )
            for spec in specs
        ),
    )


def _fmt(value: float) -> str:
    return f"{value:.5g}"


def print_report(audits: tuple[RowAudit, ...], output: TextIO) -> None:
    """Print a markdown witness audit report."""
    print("# Scale/Cap AB Witness Audit", file=output)
    print(file=output)
    print(
        "This report inspects exact scale/cap frontier witnesses and measures "
        "their cyclic distance from the row AB word.",
        file=output,
    )
    for audit in audits:
        print(file=output)
        print(f"## Row ({audit.row[0]},{audit.row[1]})", file=output)
        print(f"words: {audit.word_count:,}", file=output)
        print(f"AB word: {audit.ab_word_int}", file=output)
        print(f"gap bits: {', '.join(f'{gap:g}' for gap in audit.gap_bits)}", file=output)
        for cohort in audit.cohorts:
            if not cohort.witnesses:
                continue
            print(file=output)
            print(f"### {cohort.label}", file=output)
            print(f"count: {cohort.count:,}", file=output)
            print(
                "| roles | word | cand-min | slack | floor | loss | H_AB | "
                "wAB | H@w | shift_w | dm/d1/d0 | cap_last |",
                file=output,
            )
            print(
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
                file=output,
            )
            gap_index = len(audit.gap_bits) - 1 if audit.gap_bits else None
            for witness in cohort.witnesses:
                record = witness.record
                cap_last = (
                    "-"
                    if gap_index is None
                    else _fmt(record.profile_bound_by_gap[gap_index])
                )
                print(
                    f"| {', '.join(witness.roles)} | {record.word_int} | "
                    f"{record.candidate_min_bits:.5g} | "
                    f"{record.profile_slack_bits:.5g} | "
                    f"{record.floor_ratio:.4g} | "
                    f"{record.weighted_loss_bits:.4g} | "
                    f"{witness.distance.hamming} | "
                    f"{witness.distance.weighted_cost:.5g} | "
                    f"{witness.distance.hamming_at_weighted} | "
                    f"{witness.distance.weighted_shift} | "
                    f"{witness.local_minima_delta}/"
                    f"{witness.max_one_run_delta}/"
                    f"{witness.max_zero_run_delta} | "
                    f"{cap_last} |",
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
    parser.add_argument("--top-witnesses", type=int, default=5)
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_combinations <= 0:
        raise SystemExit("--max-combinations must be positive")
    if args.top_witnesses <= 0:
        raise SystemExit("--top-witnesses must be positive")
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
        audits = []
        for row in rows:
            audits.append(
                run_witness_audit(
                    row,
                    floor_thresholds=tuple(args.threshold or (0.8, 0.9, 0.95)),
                    max_losses=tuple(args.max_loss or (0.5, 1.0)),
                    top_floor_fractions=tuple(args.top_floor_frac or (0.01, 0.05, 0.10)),
                    gap_bits=tuple(args.gap_bit or (0.0, 4.0, 8.0)),
                    top_witnesses=args.top_witnesses,
                    progress_every=args.progress_every,
                    output=sys.stdout,
                )
            )
        print_report(tuple(audits), output=handle or sys.stdout)
    if output is not None:
        print(f"wrote report: {output}")


if __name__ == "__main__":
    main()
