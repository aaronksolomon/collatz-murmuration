"""Exact shell-envelope probe for unified ladder/slack questions."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import itertools
import sys
from dataclasses import dataclass
from math import comb, log2
from pathlib import Path
from typing import Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import row_min_odd_cap
from collatz.cycles import parity_vector_to_int, rho_vector, uniform_ab_parity_vector
from tools.probe_scale_cap_ab_local_optimizer import LocalScoredWord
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
class EnvelopeWitness:
    """One exact-row word with envelope diagnostics."""

    item: LocalScoredWord
    signature: MoveRunSignature
    rho_spread_bits: float


@dataclass(frozen=True)
class ShellEnvelope:
    """Best witnesses inside one cyclic-Hamming shell."""

    hamming: int
    count: int
    best_candidate: EnvelopeWitness
    best_slack: EnvelopeWitness
    max_rho_spread: EnvelopeWitness


@dataclass(frozen=True)
class CohortEnvelope:
    """Shell envelopes for one row cohort."""

    label: str
    count: int
    shells: tuple[ShellEnvelope, ...]


@dataclass(frozen=True)
class RowEnvelope:
    """Unified ladder/slack envelope for one exact row."""

    row: tuple[int, int]
    word_count: int
    ab_word_int: int
    ab_candidate_bits: float
    cost_bin: float
    cohorts: tuple[CohortEnvelope, ...]


class ShellAccumulator:
    """Streaming accumulator for one Hamming shell."""

    def __init__(self, *, hamming: int) -> None:
        self.hamming = hamming
        self.count = 0
        self.best_candidate: EnvelopeWitness | None = None
        self.best_slack: EnvelopeWitness | None = None
        self.max_rho_spread: EnvelopeWitness | None = None

    def update(self, witness: EnvelopeWitness) -> None:
        """Update this shell with one witness."""
        self.count += 1
        if (
            self.best_candidate is None
            or _candidate_key(witness.item.record)
            > _candidate_key(self.best_candidate.item.record)
        ):
            self.best_candidate = witness
        if (
            self.best_slack is None
            or _slack_key(witness.item.record)
            > _slack_key(self.best_slack.item.record)
        ):
            self.best_slack = witness
        if (
            self.max_rho_spread is None
            or _spread_key(witness) > _spread_key(self.max_rho_spread)
        ):
            self.max_rho_spread = witness

    def result(self) -> ShellEnvelope:
        """Return the finalized shell envelope."""
        if (
            self.best_candidate is None
            or self.best_slack is None
            or self.max_rho_spread is None
        ):
            raise ValueError("cannot finalize empty shell")
        return ShellEnvelope(
            hamming=self.hamming,
            count=self.count,
            best_candidate=self.best_candidate,
            best_slack=self.best_slack,
            max_rho_spread=self.max_rho_spread,
        )


class CohortAccumulator:
    """Streaming accumulator for one cohort."""

    def __init__(self, *, spec: CohortSpec) -> None:
        self.spec = spec
        self.count = 0
        self.shells: dict[int, ShellAccumulator] = {}

    def update(self, witness: EnvelopeWitness) -> None:
        """Update this cohort with one witness if selected."""
        if not self.spec.predicate(witness.item.record):
            return
        self.count += 1
        hamming = witness.item.distance.hamming
        shell = self.shells.get(hamming)
        if shell is None:
            shell = ShellAccumulator(hamming=hamming)
            self.shells[hamming] = shell
        shell.update(witness)

    def result(self) -> CohortEnvelope:
        """Return finalized shell envelopes for this cohort."""
        return CohortEnvelope(
            label=self.spec.label,
            count=self.count,
            shells=tuple(
                self.shells[hamming].result() for hamming in sorted(self.shells)
            ),
        )


def _enum_words(n: int, u: int) -> Iterable[tuple[int, ...]]:
    """Yield every fixed-row parity word."""
    for combo in itertools.combinations(range(n), u):
        bits = [0] * n
        for position in combo:
            bits[position] = 1
        yield tuple(bits)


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


def _spread_key(witness: EnvelopeWitness) -> tuple[float, ...]:
    record = witness.item.record
    return (
        witness.rho_spread_bits,
        record.profile_slack_bits,
        record.candidate_min_bits,
    )


def _rho_spread_bits(word: tuple[int, ...]) -> float:
    rhos = rho_vector(word)
    return log2(max(rhos)) - log2(min(rhos))


def _witness(
    word: tuple[int, ...],
    *,
    row: tuple[int, int],
    ab_word: tuple[int, ...],
    ab_local_minima: int,
    ab_max_one_run: int,
    ab_max_zero_run: int,
    cost_bin: float,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    row_cap_bits: float,
    gap_bits: tuple[float, ...],
    profile_cap_cache: dict[tuple[int, ...], float],
) -> EnvelopeWitness:
    record = score_word(
        word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
    )
    item = LocalScoredWord(
        word=word,
        record=record,
        distance=ab_distance(word, ab_word),
    )
    return EnvelopeWitness(
        item=item,
        signature=move_run_signature(
            item,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
        ),
        rho_spread_bits=_rho_spread_bits(word),
    )


def run_shell_envelope(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    gap_bits: tuple[float, ...],
    cost_bin: float,
    progress_every: int = 0,
    output: TextIO | None = None,
) -> RowEnvelope:
    """Run the exact shell-envelope probe for one row."""
    if cost_bin <= 0:
        raise ValueError("cost_bin must be positive")
    n, u = row
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    row_cap_bits = log2(row_min_odd_cap(*row))
    profile_cap_cache: dict[tuple[int, ...], float] = {}
    ab_witness = _witness(
        ab_word,
        row=row,
        ab_word=ab_word,
        ab_local_minima=0,
        ab_max_one_run=0,
        ab_max_zero_run=0,
        cost_bin=cost_bin,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
    )
    ab_local_minima = ab_witness.item.record.local_minima
    ab_max_one_run = ab_witness.item.record.max_one_run
    ab_max_zero_run = ab_witness.item.record.max_zero_run
    specs = cohort_specs(
        floor_thresholds=floor_thresholds,
        max_losses=max_losses,
    )
    accumulators = tuple(CohortAccumulator(spec=spec) for spec in specs)
    word_count = comb(n, u)
    for index, word in enumerate(_enum_words(n, u), start=1):
        witness = _witness(
            word,
            row=row,
            ab_word=ab_word,
            ab_local_minima=ab_local_minima,
            ab_max_one_run=ab_max_one_run,
            ab_max_zero_run=ab_max_zero_run,
            cost_bin=cost_bin,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            row_cap_bits=row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=profile_cap_cache,
        )
        for accumulator in accumulators:
            accumulator.update(witness)
        if output is not None and progress_every > 0 and index % progress_every == 0:
            print(
                f"PROGRESS row={n},{u} {index}/{word_count} "
                f"profiles={len(profile_cap_cache)}",
                file=output,
                flush=True,
            )
    return RowEnvelope(
        row=row,
        word_count=word_count,
        ab_word_int=parity_vector_to_int(ab_word),
        ab_candidate_bits=ab_witness.item.record.candidate_min_bits,
        cost_bin=cost_bin,
        cohorts=tuple(accumulator.result() for accumulator in accumulators),
    )


def _fmt(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:.6g}"


def _signature_text(signature: MoveRunSignature) -> str:
    return (
        f"H={signature.hamming}, W<={signature.weighted_cost_band:.3g}, "
        f"dm={signature.local_minima_delta:+d}, "
        f"d1={signature.max_one_run_delta:+d}, "
        f"d0={signature.max_zero_run_delta:+d}"
    )


def _word_text(witness: EnvelopeWitness) -> str:
    return str(witness.item.record.word_int)


def _deficit_times_n(row: RowEnvelope, witness: EnvelopeWitness) -> float:
    return (
        row.ab_candidate_bits - witness.item.record.candidate_min_bits
    ) * row.row[0]


def _witness_summary(row: RowEnvelope, witness: EnvelopeWitness) -> str:
    record = witness.item.record
    return (
        f"word={_word_text(witness)}, "
        f"def*n={_fmt(_deficit_times_n(row, witness))}, "
        f"cand={_fmt(record.candidate_min_bits)}, "
        f"floor={_fmt(record.floor_ratio)}, "
        f"slack={_fmt(record.profile_slack_bits)}, "
        f"spread={_fmt(witness.rho_spread_bits)}, "
        f"W={_fmt(witness.item.distance.weighted_cost)}, "
        f"{_signature_text(witness.signature)}"
    )


def print_report(rows: tuple[RowEnvelope, ...], output: TextIO) -> None:
    """Print a markdown shell-envelope report."""
    print("# Unified Ladder/Slack Shell Envelope Probe", file=output)
    print(file=output)
    print(
        "This exact-row report groups words by cyclic Hamming distance from the "
        "AB necklace and records the candidate-minimum edge, profile-slack "
        "edge, and cyclic-rho-spread edge in each shell.",
        file=output,
    )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(f"words: {row.word_count:,}", file=output)
        print(f"AB word: {row.ab_word_int}", file=output)
        print(f"AB candidate bits: {_fmt(row.ab_candidate_bits)}", file=output)
        print(f"cost bin: {row.cost_bin:g}", file=output)
        for cohort in row.cohorts:
            print(file=output)
            print(f"### {cohort.label}", file=output)
            print(f"selected: {cohort.count:,}", file=output)
            print(file=output)
            print(
                "| H | count | best candidate | best profile slack | max rho spread |",
                file=output,
            )
            print("|---:|---:|---|---|---|", file=output)
            for shell in cohort.shells:
                print(
                    f"| {shell.hamming} | {shell.count:,} | "
                    f"{_witness_summary(row, shell.best_candidate)} | "
                    f"{_witness_summary(row, shell.best_slack)} | "
                    f"{_witness_summary(row, shell.max_rho_spread)} |",
                    file=output,
                )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--max-loss", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--cost-bin", type=float, default=0.05)
    parser.add_argument("--progress-every", type=int, default=50_000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.cost_bin <= 0:
        raise SystemExit("--cost-bin must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    rows = tuple(
        run_shell_envelope(
            parse_row(row),
            floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
            max_losses=tuple(args.max_loss or ()),
            gap_bits=tuple(args.gap_bit or (8.0,)),
            cost_bin=args.cost_bin,
            progress_every=args.progress_every,
            output=None if args.output else sys.stderr,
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
