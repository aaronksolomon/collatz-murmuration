"""Cap-independent exact-H2 orientation audit around the A/B word."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from collections.abc import Iterable
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import candidate_cycle_numerators, row_min_odd_cap
from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    cyclic_rotations,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_scale_cap_ab_h2_deficit_scaling import H2CohortScaling
from tools.probe_scale_cap_ab_h2_green import (
    GreenDiagnostic,
    cyclic_arc_stats,
    green_diagnostic_for_witness,
)
from tools.probe_scale_cap_ab_h2_ladder_dominance import _is_adjacent_covered
from tools.probe_scale_cap_ab_h2_separated_defect import (
    ScoringContext,
    classify_record,
)
from tools.probe_scale_cap_ab_local_optimizer import LocalScoredWord
from tools.probe_scale_cap_ab_witness_audit import AbDistance
from tools.probe_symbolic_scale_cap_frontier import ScaleCapRecord
from tools.probe_weighted_recovery_profiles import ab_profile_context

DEFAULT_ROWS: tuple[tuple[int, int], ...] = (
    (12, 7),
    (16, 10),
    (20, 12),
    (23, 14),
    (27, 17),
    (32, 20),
    (40, 25),
)


@dataclass(frozen=True)
class WordRoute:
    """One unique exact-H2 word and its proof-route classification."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    route: str


@dataclass(frozen=True)
class AlignmentEvent:
    """One exact-H2 alignment event against one AB rotation."""

    word: tuple[int, ...]
    record: ScaleCapRecord
    route: str
    shift: int
    removed_one: int
    inserted_one: int
    delta: int
    deleted_type: str
    insertion_context: str
    defect_inventory: str

    @property
    def signature(self) -> tuple[str, str, str, str, str]:
        return (
            self.route,
            _delta_label(self.delta, len(self.word)),
            self.deleted_type,
            self.insertion_context,
            self.defect_inventory,
        )


@dataclass(frozen=True)
class SignatureStats:
    """Aggregate exact-H2 orientation data for one signature."""

    signature: tuple[str, str, str, str, str]
    event_count: int
    unique_word_count: int
    best_event: AlignmentEvent
    lead_times_n: float


@dataclass(frozen=True)
class OrientationRowAudit:
    """Exact-H2 orientation audit for one row."""

    row: tuple[int, int]
    ab_word: tuple[int, ...]
    ab_record: ScaleCapRecord
    unique_word_count: int
    event_count: int
    signature_stats: tuple[SignatureStats, ...]


@dataclass(frozen=True)
class ResidualGreenFactor:
    """Local factorization of the best residual Green imbalance."""

    bridge_length: int
    bridge_ones: int
    bridge_transfer: float
    tail_length: int
    tail_ones: int
    tail_transfer: float
    rho_min_over_2n: float
    rho_factor: float
    rho_over_bridge: float
    dominance_ratio: float
    row_scaled_deficit: float


def _scoring_context(row: tuple[int, int], ab_word: tuple[int, ...]) -> ScoringContext:
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    return ScoringContext(
        row=row,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        row_cap_bits=log2(row_min_odd_cap(*row)),
        gap_bits=(8.0,),
        profile_cap_cache={},
        record_cache={},
    )


def _deleted_type(target: tuple[int, ...], removed_one: int) -> str:
    before = target[(removed_one - 1) % len(target)]
    after = target[(removed_one + 1) % len(target)]
    if before == 0 and after == 0:
        return "singleton"
    if before == 0 and after == 1:
        return "first-of-B"
    if before == 1 and after == 0:
        return "second-of-B"
    return "internal"


def _one_run_ending_at(word: tuple[int, ...], index: int) -> int:
    length = 0
    while length < len(word) and word[(index - length) % len(word)] == 1:
        length += 1
    return length


def _one_run_starting_at(word: tuple[int, ...], index: int) -> int:
    length = 0
    while length < len(word) and word[(index + length) % len(word)] == 1:
        length += 1
    return length


def _block_label(one_run_length: int) -> str:
    if one_run_length == 1:
        return "A"
    if one_run_length == 2:
        return "B"
    return f"L{one_run_length}"


def _insertion_context(target: tuple[int, ...], inserted_one: int) -> str:
    left = _block_label(_one_run_ending_at(target, inserted_one - 1))
    right = _block_label(_one_run_starting_at(target, inserted_one + 1))
    return f"{left}->{right}"


def _defect_inventory(word: tuple[int, ...]) -> str:
    pairs = boundary_run_pairs(word)
    one_excess = sum(max(ones - 2, 0) for ones, _zeros in pairs)
    zero_excess = sum(max(zeros - 1, 0) for _ones, zeros in pairs)
    return f"o{one_excess}/z{zero_excess}"


def _delta_label(delta: int, n: int) -> str:
    if delta == 1:
        return "left-adjacent"
    if delta == n - 1:
        return "right-adjacent"
    return str(delta)


def _flip_word(
    target: tuple[int, ...],
    *,
    removed_one: int,
    inserted_one: int,
) -> tuple[int, ...]:
    bits = list(target)
    bits[removed_one] = 0
    bits[inserted_one] = 1
    return tuple(bits)


def _route_for_word(
    word: tuple[int, ...],
    *,
    record: ScaleCapRecord,
    ab_word: tuple[int, ...],
    ab_rotation_ints: frozenset[int],
    context: ScoringContext,
) -> str:
    if record.word_int in ab_rotation_ints:
        return "ab-rotation"
    if _is_adjacent_covered(word, ab_word):
        return "adjacent-covered"
    classified = classify_record(word, record, ab_word, context=context)
    return classified.kind


def _word_route(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_rotation_ints: frozenset[int],
    context: ScoringContext,
) -> WordRoute:
    record = context.score(word)
    return WordRoute(
        word=word,
        record=record,
        route=_route_for_word(
            word,
            record=record,
            ab_word=ab_word,
            ab_rotation_ints=ab_rotation_ints,
            context=context,
        ),
    )


def iter_alignment_events(
    row: tuple[int, int],
) -> tuple[OrientationRowAudit, tuple[AlignmentEvent, ...]]:
    """Return a row audit and all exact-H2 AB-rotation alignment events."""

    ab_word = uniform_ab_parity_vector(*row)
    context = _scoring_context(row, ab_word)
    ab_record = context.score(ab_word)
    ab_rotation_ints = frozenset(
        parity_vector_to_int(rotation) for rotation in cyclic_rotations(ab_word)
    )
    routes: dict[int, WordRoute] = {}
    events: list[AlignmentEvent] = []

    for shift, target in enumerate(cyclic_rotations(ab_word)):
        ones = tuple(index for index, bit in enumerate(target) if bit == 1)
        zeros = tuple(index for index, bit in enumerate(target) if bit == 0)
        for removed_one in ones:
            for inserted_one in zeros:
                word = _flip_word(
                    target,
                    removed_one=removed_one,
                    inserted_one=inserted_one,
                )
                word_int = parity_vector_to_int(word)
                route = routes.get(word_int)
                if route is None:
                    route = _word_route(
                        word,
                        ab_word=ab_word,
                        ab_rotation_ints=ab_rotation_ints,
                        context=context,
                    )
                    routes[word_int] = route
                delta = (removed_one - inserted_one) % len(word)
                events.append(
                    AlignmentEvent(
                        word=word,
                        record=route.record,
                        route=route.route,
                        shift=shift,
                        removed_one=removed_one,
                        inserted_one=inserted_one,
                        delta=delta,
                        deleted_type=_deleted_type(target, removed_one),
                        insertion_context=_insertion_context(target, inserted_one),
                        defect_inventory=_defect_inventory(word),
                    )
                )

    audit = OrientationRowAudit(
        row=row,
        ab_word=ab_word,
        ab_record=ab_record,
        unique_word_count=len(routes),
        event_count=len(events),
        signature_stats=_signature_stats(events, ab_record=ab_record, n=row[0]),
    )
    return audit, tuple(events)


def _signature_stats(
    events: Iterable[AlignmentEvent],
    *,
    ab_record: ScaleCapRecord,
    n: int,
) -> tuple[SignatureStats, ...]:
    grouped: dict[tuple[str, str, str, str, str], list[AlignmentEvent]] = {}
    for event in events:
        grouped.setdefault(event.signature, []).append(event)

    stats = []
    for signature, items in grouped.items():
        best = max(items, key=lambda event: event.record.candidate_min_bits)
        unique_words = {event.record.word_int for event in items}
        stats.append(
            SignatureStats(
                signature=signature,
                event_count=len(items),
                unique_word_count=len(unique_words),
                best_event=best,
                lead_times_n=(ab_record.candidate_min_bits - best.record.candidate_min_bits) * n,
            )
        )
    return tuple(
        sorted(
            stats,
            key=lambda item: (
                item.lead_times_n,
                item.signature,
            ),
        )
    )


def audit_rows(rows: Iterable[tuple[int, int]]) -> tuple[OrientationRowAudit, ...]:
    return tuple(iter_alignment_events(row)[0] for row in rows)


def _fmt(value: float) -> str:
    return f"{value:.6f}"


def _green_for_event(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
) -> GreenDiagnostic:
    lead_bits = audit.ab_record.candidate_min_bits - event.record.candidate_min_bits
    item = LocalScoredWord(
        word=event.word,
        record=event.record,
        distance=AbDistance(
            hamming=2,
            hamming_shift=event.shift,
            weighted_cost=0.0,
            weighted_shift=event.shift,
            hamming_at_weighted=2,
        ),
    )
    cohort = H2CohortScaling(
        label="best-residual",
        count=0,
        ab_count=0,
        h2_count=0,
        best_ab_candidate=None,
        best_h2_candidate=item,
        lead_bits=lead_bits,
    )
    return green_diagnostic_for_witness(
        row=audit.row,
        cohort=cohort,
        local_words=audit.unique_word_count,
        max_weighted_cost=float("inf"),
        h2_item=item,
    )


def residual_green_factor(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
    diagnostic: GreenDiagnostic,
) -> ResidualGreenFactor:
    """Return the short-bridge factorization of one residual Green imbalance."""

    aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
    denominator = cycle_denominator(aligned_ab)
    rhos = candidate_cycle_numerators(aligned_ab)
    ab_min = min(rhos)
    bridge = cyclic_arc_stats(
        event.word,
        start=event.inserted_one + 1,
        end=event.removed_one + 1,
    )
    bridge_transfer = 2.0**bridge.log2_transfer
    tail_transfer = 2.0**diagnostic.remove_arc.log2_transfer
    rho_factor = (2 * rhos[event.removed_one] + denominator) / (
        2 * rhos[event.inserted_one] + denominator
    )
    return ResidualGreenFactor(
        bridge_length=bridge.length,
        bridge_ones=bridge.one_count,
        bridge_transfer=bridge_transfer,
        tail_length=diagnostic.remove_arc.length,
        tail_ones=diagnostic.remove_arc.one_count,
        tail_transfer=tail_transfer,
        rho_min_over_2n=ab_min / (2.0**audit.row[0]),
        rho_factor=rho_factor,
        rho_over_bridge=rho_factor / bridge_transfer,
        dominance_ratio=abs(diagnostic.negative_term) / diagnostic.positive_term,
        row_scaled_deficit=(
            audit.row[0] * tail_transfer * 9.0 * (2.0**audit.row[0]) / (16.0 * ab_min)
        ),
    )


def render_markdown(
    audits: Iterable[OrientationRowAudit],
    *,
    top: int = 24,
) -> str:
    lines = [
        "# Scale-Cap A/B H2 Orientation Audit",
        "",
        "This cap-independent audit enumerates every exact-H2 word obtained by",
        "flipping one `1 -> 0` and one `0 -> 1` in every AB rotation.  It then",
        "deduplicates words for scoring but keeps alignment events for structural",
        "signatures.",
        "",
        "Signatures are `(route, delta, deleted type, insertion context, defects)`.",
        "`left-adjacent` means `(removed - inserted) mod n = 1`;",
        "`right-adjacent` means the opposite adjacent orientation.",
        "",
    ]
    for audit in audits:
        lines.extend(
            [
                f"## Row ({audit.row[0]},{audit.row[1]})",
                "",
                f"- exact-H2 alignment events: `{audit.event_count}`",
                f"- unique exact-H2 words: `{audit.unique_word_count}`",
                "",
                "| route | delta | deleted | insert ctx | defects | events | words | "
                "best lead*n | best floor | best run pairs |",
                "| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
            ]
        )
        for stat in audit.signature_stats[:top]:
            route, delta, deleted_type, insertion_context, defects = stat.signature
            lines.append(
                "| "
                f"{route} | {delta} | {deleted_type} | {insertion_context} | "
                f"{defects} | {stat.event_count} | {stat.unique_word_count} | "
                f"{_fmt(stat.lead_times_n)} | "
                f"{_fmt(stat.best_event.record.floor_ratio)} | "
                f"`{boundary_run_pairs(stat.best_event.word)}` |"
            )
        best_residual = next(
            (stat for stat in audit.signature_stats if stat.signature[0] == "residual-defect"),
            None,
        )
        if best_residual is not None:
            diagnostic = _green_for_event(audit, best_residual.best_event)
            factor = residual_green_factor(
                audit,
                best_residual.best_event,
                diagnostic,
            )
            lines.extend(
                [
                    "",
                    "Best true residual Green diagnostic:",
                    "",
                    "| lead*n | rel def*n | AB slack*n | neg | pos | net | "
                    "direct net | valid | sites |",
                    "| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |",
                    "| "
                    f"{_fmt(diagnostic.lead_times_n)} | "
                    f"{_fmt(diagnostic.relative_deficit_times_n)} | "
                    f"{_fmt(diagnostic.ab_well_slack_times_n)} | "
                    f"{_fmt(diagnostic.negative_term)} | "
                    f"{_fmt(diagnostic.positive_term)} | "
                    f"{_fmt(diagnostic.net_delta)} | "
                    f"{_fmt(diagnostic.direct_net_delta)} | "
                    f"{'yes' if diagnostic.recurrence_valid else 'no'} | "
                    f"remove {diagnostic.removed_one}, insert {diagnostic.inserted_one}, "
                    f"min {diagnostic.minimizer}, ABmin {diagnostic.ab_minimizer} |",
                    "",
                    "Short bridge factorization:",
                    "",
                    "| bridge L | bridge ones | bridge K | rho factor | rho/K | neg/pos |",
                    "| ---: | ---: | ---: | ---: | ---: | ---: |",
                    "| "
                    f"{factor.bridge_length} | "
                    f"{factor.bridge_ones} | "
                    f"{_fmt(factor.bridge_transfer)} | "
                    f"{_fmt(factor.rho_factor)} | "
                    f"{_fmt(factor.rho_over_bridge)} | "
                    f"{_fmt(factor.dominance_ratio)} |",
                    "",
                    "Tail transfer form:",
                    "",
                    "| tail L | tail ones | tail K | rho_min/2^n | "
                    "factorized rel def*n |",
                    "| ---: | ---: | ---: | ---: | ---: |",
                    "| "
                    f"{factor.tail_length} | "
                    f"{factor.tail_ones} | "
                    f"{_fmt(factor.tail_transfer)} | "
                    f"{_fmt(factor.rho_min_over_2n)} | "
                    f"{_fmt(factor.row_scaled_deficit)} |",
                ]
            )
        lines.append("")
    return "\n".join(lines)


def _parse_row(text: str) -> tuple[int, int]:
    try:
        n_text, u_text = text.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=_parse_row)
    parser.add_argument("--top", type=int, default=24)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_orientation_audit_20260611.md"),
    )
    args = parser.parse_args()

    rows = tuple(args.row) if args.row else DEFAULT_ROWS
    report = render_markdown(audit_rows(rows), top=args.top)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report)
    print(report)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
