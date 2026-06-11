"""Audit routing classes for AB-local Hamming-2 shell candidates."""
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
from collatz.cycle_analysis import upper_mechanical_gap_lengths
from collatz.cycles import (
    ab_block_pattern,
    ab_counts,
    block_pattern_from_gap_lengths,
    canonical_block_pattern,
    cyclic_rotations,
    parity_vector_to_int,
    predecessor_gap_transfer,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_deficit_scaling import H2CohortScaling
from tools.probe_scale_cap_ab_h2_green import (
    GreenDiagnostic,
    green_diagnostic_for_witness,
)
from tools.probe_scale_cap_ab_h2_ladder_dominance import (
    _is_adjacent_covered,
    _mixed_block_split_word,
)
from tools.probe_scale_cap_ab_h2_template_classifier import (
    _best_proof_alignment,
    _h2_alignment_shifts,
)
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
class AdjacentEndpointCertificate:
    """Proof-facing certificate for an adjacent zero-slack endpoint."""

    shift: int
    removed_one: int
    inserted_one: int
    minimizer: int
    ab_minimizer: int
    slack_times_n: float
    remove_arc_length: int
    remove_arc_ones: int
    insert_arc_length: int
    insert_arc_ones: int
    log2_transfer: float

    @property
    def transfer_product(self) -> float:
        """Return the adjacent Green transfer product ``K``."""
        return 2.0**self.log2_transfer


@dataclass(frozen=True)
class RouteWitness:
    """One Hamming-2 witness with its best known routing class."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    route: str
    template: str
    lead_bits: float
    split_gain_bits: float | None = None
    split_template: str | None = None
    split_in_shell: bool | None = None
    split_windows: tuple[str, str, str] | None = None
    cleanup_steps: int | None = None
    cleanup_gain_bits: float | None = None
    cleanup_template: str | None = None
    adjacent_endpoint: AdjacentEndpointCertificate | None = None

    @property
    def lead_times_n(self) -> float:
        return self.lead_bits * len(self.word)


@dataclass(frozen=True)
class RoutingCohort:
    """Routing summary for one selected shell cohort."""

    label: str
    count: int
    ab_count: int
    h2_count: int
    route_counts: tuple[tuple[str, int, float], ...]
    best_h2: RouteWitness | None
    best_non_adjacent: RouteWitness | None
    best_unresolved: RouteWitness | None


@dataclass(frozen=True)
class RoutingRow:
    """Routing audit for one row."""

    row: tuple[int, int]
    word_count: int
    local_words: int
    max_weighted_cost: float
    cohorts: tuple[RoutingCohort, ...]


class RoutingAccumulator:
    """Collect scored words for one routing cohort."""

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
        """Update the cohort with one scored local word."""
        if not self.spec.predicate(record):
            return
        self.count += 1
        item = LocalScoredWord(
            word=word,
            record=record,
            distance=ab_distance(word, self.ab_word),
        )
        if parity_vector_to_int(word) in self.ab_rotation_ints:
            self.ab_items.append(item)
        elif _h2_alignment_shifts(word, self.ab_word):
            self.h2_items.append(item)

    def result(
        self,
        *,
        row: tuple[int, int],
        ab_one_transfer_patterns: frozenset[str],
        ab_weight: float,
        ab_prefixes: tuple[float, ...],
        row_cap_bits: float,
        gap_bits: tuple[float, ...],
        profile_cap_cache: dict[tuple[int, ...], float],
        local_words: int,
        max_weighted_cost: float,
    ) -> RoutingCohort:
        """Return the routing summary for this cohort."""
        if not self.ab_items:
            raise ValueError(f"cohort {self.spec.label} has no AB records")
        best_ab = max(self.ab_items, key=lambda item: _candidate_key(item.record))
        witnesses = tuple(
            _route_witness(
                row=row,
                spec=self.spec,
                item=item,
                best_ab=best_ab,
                ab_one_transfer_patterns=ab_one_transfer_patterns,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
            )
            for item in self.h2_items
        )
        sorted_witnesses = tuple(
            sorted(
                witnesses,
                key=lambda witness: _candidate_key(witness.record),
                reverse=True,
            )
        )
        route_counts = _route_counts(sorted_witnesses)
        non_adjacent = tuple(
            witness for witness in sorted_witnesses if witness.route != "adjacent"
        )
        unresolved = tuple(
            witness for witness in sorted_witnesses if witness.route == "unresolved"
        )
        return RoutingCohort(
            label=self.spec.label,
            count=self.count,
            ab_count=len(self.ab_items),
            h2_count=len(self.h2_items),
            route_counts=route_counts,
            best_h2=sorted_witnesses[0] if sorted_witnesses else None,
            best_non_adjacent=non_adjacent[0] if non_adjacent else None,
            best_unresolved=unresolved[0] if unresolved else None,
        )


def _candidate_key(record: ScaleCapRecord) -> tuple[float, ...]:
    return (
        record.candidate_min_bits,
        record.profile_slack_bits,
        record.floor_ratio,
        -record.weighted_loss_bits,
    )


def _route_counts(witnesses: tuple[RouteWitness, ...]) -> tuple[tuple[str, int, float], ...]:
    counts: dict[str, int] = defaultdict(int)
    best_lead: dict[str, float] = {}
    for witness in witnesses:
        counts[witness.route] += 1
        best_lead[witness.route] = min(
            best_lead.get(witness.route, float("inf")),
            witness.lead_bits,
        )
    return tuple(
        sorted(
            (
                (route, count, best_lead[route])
                for route, count in counts.items()
            ),
            key=lambda item: (item[2], item[0]),
        )
    )


def _ab_one_transfer_patterns(row: tuple[int, int]) -> frozenset[str]:
    a_count, b_count = ab_counts(*row)
    if b_count < 1:
        return frozenset()
    base_gaps = upper_mechanical_gap_lengths(a_count, b_count)
    patterns = set()
    for source_index, source_gap in enumerate(base_gaps):
        if source_gap == 0:
            continue
        patterns.add(
            canonical_block_pattern(
                block_pattern_from_gap_lengths(
                    predecessor_gap_transfer(base_gaps, source_index)
                )
            )
        )
    return frozenset(patterns)


def _is_ab_one_transfer(
    word: tuple[int, ...],
    ab_one_transfer_patterns: frozenset[str],
) -> bool:
    try:
        return ab_block_pattern(word) in ab_one_transfer_patterns
    except ValueError:
        return False


def _classify_item_template(
    *,
    row: tuple[int, int],
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    local_words: int,
    max_weighted_cost: float,
    lead_bits: float,
) -> tuple[str, LocalScoredWord]:
    cohort = H2CohortScaling(
        label="routing",
        count=0,
        ab_count=0,
        h2_count=0,
        best_ab_candidate=best_ab,
        best_h2_candidate=item,
        lead_bits=lead_bits,
    )
    _diagnostic, template = _best_proof_alignment(
        row=row,
        cohort=cohort,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        item=item,
    )
    return template


def _alignment_item(item: LocalScoredWord, *, shift: int) -> LocalScoredWord:
    """Return ``item`` with its exact H2 AB alignment set to ``shift``."""
    return LocalScoredWord(
        word=item.word,
        record=item.record,
        distance=replace(item.distance, hamming=2, hamming_shift=shift),
    )


def _certificate_from_diagnostic(
    diagnostic: GreenDiagnostic,
    *,
    shift: int,
    slack_tolerance: float = 1e-9,
) -> AdjacentEndpointCertificate | None:
    """Return an adjacent zero-slack certificate if the diagnostic has one."""
    n = diagnostic.row[0]
    if (diagnostic.removed_one - diagnostic.inserted_one) % n != 1:
        return None
    if diagnostic.ab_well_slack_times_n > slack_tolerance:
        return None
    if not diagnostic.recurrence_valid:
        return None
    return AdjacentEndpointCertificate(
        shift=shift,
        removed_one=diagnostic.removed_one,
        inserted_one=diagnostic.inserted_one,
        minimizer=diagnostic.minimizer,
        ab_minimizer=diagnostic.ab_minimizer,
        slack_times_n=diagnostic.ab_well_slack_times_n,
        remove_arc_length=diagnostic.remove_arc.length,
        remove_arc_ones=diagnostic.remove_arc.one_count,
        insert_arc_length=diagnostic.insert_arc.length,
        insert_arc_ones=diagnostic.insert_arc.one_count,
        log2_transfer=diagnostic.remove_arc.log2_transfer,
    )


def _adjacent_endpoint_certificate(
    *,
    row: tuple[int, int],
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    local_words: int,
    max_weighted_cost: float,
) -> AdjacentEndpointCertificate | None:
    """Return the strongest adjacent zero-slack endpoint certificate, if any."""
    ab_word = uniform_ab_parity_vector(*row)
    lead = best_ab.record.candidate_min_bits - item.record.candidate_min_bits
    cohort = H2CohortScaling(
        label="endpoint",
        count=0,
        ab_count=0,
        h2_count=0,
        best_ab_candidate=best_ab,
        best_h2_candidate=item,
        lead_bits=lead,
    )
    certificates: list[AdjacentEndpointCertificate] = []
    for shift in _h2_alignment_shifts(item.word, ab_word):
        diagnostic = green_diagnostic_for_witness(
            row=row,
            cohort=cohort,
            local_words=local_words,
            max_weighted_cost=max_weighted_cost,
            h2_item=_alignment_item(item, shift=shift),
        )
        certificate = _certificate_from_diagnostic(diagnostic, shift=shift)
        if certificate is not None:
            certificates.append(certificate)
    return max(
        certificates,
        key=lambda certificate: certificate.log2_transfer,
        default=None,
    )


def _h2_sites(
    word: tuple[int, ...],
    target: tuple[int, ...],
) -> tuple[int, int] | None:
    changed = tuple(
        index
        for index, (target_bit, bit) in enumerate(zip(target, word, strict=True))
        if target_bit != bit
    )
    if len(changed) != 2:
        return None
    removed = tuple(index for index in changed if target[index] == 1)
    inserted = tuple(index for index in changed if target[index] == 0)
    if len(removed) != 1 or len(inserted) != 1:
        return None
    return removed[0], inserted[0]


def _split_route(
    *,
    row: tuple[int, int],
    spec: CohortSpec,
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    row_cap_bits: float,
    gap_bits: tuple[float, ...],
    profile_cap_cache: dict[tuple[int, ...], float],
    local_words: int,
    max_weighted_cost: float,
) -> tuple[
    str,
    float | None,
    str | None,
    bool | None,
    tuple[str, str, str] | None,
    AdjacentEndpointCertificate | None,
]:
    ab_word = uniform_ab_parity_vector(*row)
    split = _mixed_block_split_word(item.word, ab_word)
    if split is None:
        return "unresolved", None, None, None, None, None
    split_word, target_window, uncovered_window, comparator_window = split
    split_record = score_word(
        split_word,
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
    )
    split_distance = ab_distance(split_word, ab_word)
    split_item = LocalScoredWord(
        word=split_word,
        record=split_record,
        distance=split_distance,
    )
    split_lead = best_ab.record.candidate_min_bits - split_record.candidate_min_bits
    split_template = _classify_item_template(
        row=row,
        item=split_item,
        best_ab=best_ab,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        lead_bits=split_lead,
    )
    split_in_shell = (
        split_distance.weighted_cost <= max_weighted_cost
        and bool(_h2_alignment_shifts(split_word, ab_word))
        and spec.predicate(split_record)
    )
    endpoint = _adjacent_endpoint_certificate(
        row=row,
        item=split_item,
        best_ab=best_ab,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
    )
    adjacent_covered = _is_adjacent_covered(split_word, ab_word)
    gain = split_record.candidate_min_bits - item.record.candidate_min_bits
    if (
        gain > 0
        and split_in_shell
        and adjacent_covered
    ):
        route = "split-to-adjacent"
    else:
        route = "unresolved"
    return (
        route,
        gain,
        split_template,
        split_in_shell,
        (target_window, uncovered_window, comparator_window),
        endpoint,
    )


def _previous_target_one(
    target: tuple[int, ...],
    *,
    inserted: int,
    removed: int,
) -> int | None:
    n = len(target)
    index = (removed - 1) % n
    while index != inserted:
        if target[index] == 1:
            return index
        index = (index - 1) % n
    return None


def _cleanup_route(
    *,
    row: tuple[int, int],
    spec: CohortSpec,
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    ab_one_transfer_patterns: frozenset[str],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    row_cap_bits: float,
    gap_bits: tuple[float, ...],
    profile_cap_cache: dict[tuple[int, ...], float],
    local_words: int,
    max_weighted_cost: float,
) -> tuple[
    str,
    int | None,
    float | None,
    str | None,
    AdjacentEndpointCertificate | None,
]:
    ab_word = uniform_ab_parity_vector(*row)
    rotations = cyclic_rotations(ab_word)
    for shift in _h2_alignment_shifts(item.word, ab_word):
        target = rotations[shift]
        sites = _h2_sites(item.word, target)
        if sites is None:
            continue
        removed, inserted = sites
        current_word = item.word
        current_record = item.record
        steps = 0
        while (removed - inserted) % row[0] > 1 and steps < row[0]:
            next_removed = _previous_target_one(
                target,
                inserted=inserted,
                removed=removed,
            )
            if next_removed is None or current_word[next_removed] != 1:
                break
            bits = list(current_word)
            bits[removed] = 1
            bits[next_removed] = 0
            next_word = tuple(bits)
            next_record = score_word(
                next_word,
                row=row,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
            )
            if next_record.candidate_min_bits <= current_record.candidate_min_bits:
                break
            steps += 1
            current_word = next_word
            current_record = next_record
            removed = next_removed
            current_distance = ab_distance(current_word, ab_word)
            current_item = LocalScoredWord(
                word=current_word,
                record=current_record,
                distance=current_distance,
            )
            current_lead = (
                best_ab.record.candidate_min_bits
                - current_record.candidate_min_bits
            )
            template = _classify_item_template(
                row=row,
                item=current_item,
                best_ab=best_ab,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
                lead_bits=current_lead,
            )
            in_shell = (
                current_distance.weighted_cost <= max_weighted_cost
                and bool(_h2_alignment_shifts(current_word, ab_word))
                and spec.predicate(current_record)
            )
            endpoint = _adjacent_endpoint_certificate(
                row=row,
                item=current_item,
                best_ab=best_ab,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
            )
            if in_shell and _is_adjacent_covered(current_word, ab_word):
                return (
                    "cleanup-to-adjacent",
                    steps,
                    current_record.candidate_min_bits
                    - item.record.candidate_min_bits,
                    template,
                    endpoint,
                )
            if in_shell and _is_ab_one_transfer(
                current_word,
                ab_one_transfer_patterns,
            ):
                return (
                    "cleanup-to-ab-one-transfer",
                    steps,
                    current_record.candidate_min_bits
                    - item.record.candidate_min_bits,
                    template,
                    None,
                )
    return "unresolved", None, None, None, None


def _route_witness(
    *,
    row: tuple[int, int],
    spec: CohortSpec,
    item: LocalScoredWord,
    best_ab: LocalScoredWord,
    ab_one_transfer_patterns: frozenset[str],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    row_cap_bits: float,
    gap_bits: tuple[float, ...],
    profile_cap_cache: dict[tuple[int, ...], float],
    local_words: int,
    max_weighted_cost: float,
) -> RouteWitness:
    lead_bits = best_ab.record.candidate_min_bits - item.record.candidate_min_bits
    template = _classify_item_template(
        row=row,
        item=item,
        best_ab=best_ab,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        lead_bits=lead_bits,
    )
    endpoint = _adjacent_endpoint_certificate(
        row=row,
        item=item,
        best_ab=best_ab,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
    )
    if _is_adjacent_covered(item.word, uniform_ab_parity_vector(*row)):
        return RouteWitness(
            word=item.word,
            record=item.record,
            route="adjacent",
            template=template,
            lead_bits=lead_bits,
            adjacent_endpoint=endpoint,
        )
    if _is_ab_one_transfer(item.word, ab_one_transfer_patterns):
        return RouteWitness(
            word=item.word,
            record=item.record,
            route="ab-one-transfer",
            template=template,
            lead_bits=lead_bits,
        )
    route, gain, split_template, split_in_shell, windows, split_endpoint = _split_route(
        row=row,
        spec=spec,
        item=item,
        best_ab=best_ab,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=row_cap_bits,
        gap_bits=gap_bits,
        profile_cap_cache=profile_cap_cache,
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
    )
    if route == "unresolved":
        (
            cleanup_route,
            cleanup_steps,
            cleanup_gain,
            cleanup_template,
            cleanup_endpoint,
        ) = _cleanup_route(
            row=row,
            spec=spec,
            item=item,
            best_ab=best_ab,
            ab_one_transfer_patterns=ab_one_transfer_patterns,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            row_cap_bits=row_cap_bits,
            gap_bits=gap_bits,
            profile_cap_cache=profile_cap_cache,
            local_words=local_words,
            max_weighted_cost=max_weighted_cost,
        )
        if cleanup_route != "unresolved":
            return RouteWitness(
                word=item.word,
                record=item.record,
                route=cleanup_route,
                template=template,
                lead_bits=lead_bits,
                cleanup_steps=cleanup_steps,
                cleanup_gain_bits=cleanup_gain,
                cleanup_template=cleanup_template,
                adjacent_endpoint=cleanup_endpoint,
            )
    return RouteWitness(
        word=item.word,
        record=item.record,
        route=route,
        template=template,
        lead_bits=lead_bits,
        split_gain_bits=gain,
        split_template=split_template,
        split_in_shell=split_in_shell,
        split_windows=windows,
        adjacent_endpoint=split_endpoint,
    )


def run_routing_audit(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
) -> RoutingRow:
    """Return routing diagnostics for one row."""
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
        RoutingAccumulator(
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
    ab_one_transfer_patterns = _ab_one_transfer_patterns(row)
    return RoutingRow(
        row=row,
        word_count=comb(*row),
        local_words=local_words,
        max_weighted_cost=max_weighted_cost,
        cohorts=tuple(
            accumulator.result(
                row=row,
                ab_one_transfer_patterns=ab_one_transfer_patterns,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                row_cap_bits=row_cap_bits,
                gap_bits=gap_bits,
                profile_cap_cache=profile_cap_cache,
                local_words=local_words,
                max_weighted_cost=max_weighted_cost,
            )
            for accumulator in accumulators
        ),
    )


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def _endpoint_text(certificate: AdjacentEndpointCertificate | None) -> str:
    if certificate is None:
        return ""
    return (
        "; endpoint="
        f"shift {certificate.shift}, "
        f"insert {certificate.inserted_one}, remove {certificate.removed_one}, "
        f"min {certificate.minimizer}, "
        f"slack*n={_fmt(certificate.slack_times_n)}, "
        f"logK={_fmt(certificate.log2_transfer)}"
    )


def _route_text(witness: RouteWitness | None) -> str:
    if witness is None:
        return "-"
    detail = witness.route
    if witness.route == "split-to-adjacent" and witness.split_windows is not None:
        detail += f" {witness.split_windows[1]}->{witness.split_windows[2]}"
    return (
        f"{detail}; template={witness.template}; "
        f"lead*n={_fmt(witness.lead_times_n)}"
        f"{_endpoint_text(witness.adjacent_endpoint)}"
    )


def print_report(rows: tuple[RoutingRow, ...], output: TextIO) -> None:
    """Print a markdown H2 routing report."""
    print("# AB Hamming-2 Routing Audit", file=output)
    print(file=output)
    print(
        "This report classifies high-floor AB-local Hamming-`2` shell words "
        "by the route needed by the bounded-Lambda H2 proof.",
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
            print("| route | count | best lead*n |", file=output)
            print("|---|---:|---:|", file=output)
            for route, count, best_lead in cohort.route_counts:
                print(
                    f"| {route} | {count} | {_fmt(best_lead * row.row[0])} |",
                    file=output,
                )
            print(file=output)
            print("| role | route summary |", file=output)
            print("|---|---|", file=output)
            print(f"| best H2 | {_route_text(cohort.best_h2)} |", file=output)
            print(
                f"| best non-adjacent | {_route_text(cohort.best_non_adjacent)} |",
                file=output,
            )
            print(
                f"| best unresolved | {_route_text(cohort.best_unresolved)} |",
                file=output,
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(
        run_routing_audit(
            parse_row(row),
            floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
            gap_bits=tuple(args.gap_bit or (8.0,)),
            max_weighted_cost=args.max_weighted_cost,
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
