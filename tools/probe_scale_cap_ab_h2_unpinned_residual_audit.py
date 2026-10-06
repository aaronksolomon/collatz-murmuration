"""Classify the first unpinned residual-H2 words below the pinned edge."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_scale_cap_ab_h2_orientation_audit import (
    DEFAULT_ROWS,
    AlignmentEvent,
    OrientationRowAudit,
    _green_for_event,
    iter_alignment_events,
    residual_green_factor,
)
from tools.probe_scale_cap_ab_h2_residual_green_factor import impulse_gap_coefficient
from tools.probe_scale_cap_ab_h2_residual_pinning_audit import PINNED_RESIDUAL_SIGNATURE
from tools.survey_integer_near_cycles import parse_row

_TOLERANCE = 1e-12


@dataclass(frozen=True)
class EventMechanism:
    """Mechanism data for one residual alignment event."""

    signature: tuple[str, str, str, str, str]
    mechanism: str
    ab_well_slack_times_n: float
    relative_deficit_times_n: float
    bridge_bits: tuple[int, ...]
    bridge_gap_coefficient: str
    bridge_transfer: float
    rho_over_bridge: float
    tail_bits: tuple[int, ...]
    tail_transfer: float
    sites: tuple[int, int, int, int]

    @property
    def bridge_text(self) -> str:
        return "".join(str(bit) for bit in self.bridge_bits)

    @property
    def tail_text(self) -> str:
        return "".join(str(bit) for bit in self.tail_bits)


@dataclass(frozen=True)
class UnpinnedResidualWord:
    """First unpinned residual word data for one row."""

    row: tuple[int, int]
    edge_lead_times_n: float
    lead_times_n: float
    event_count: int
    mechanisms: tuple[EventMechanism, ...]

    @property
    def gap_from_edge_times_n(self) -> float:
        return self.lead_times_n - self.edge_lead_times_n

    @property
    def best_mechanism(self) -> EventMechanism:
        return self.mechanisms[0]


@dataclass(frozen=True)
class UnpinnedResidualAudit:
    """First-unpinned residual summary for one row."""

    row: tuple[int, int]
    residual_word_count: int
    pinned_word_count: int
    first_unpinned: UnpinnedResidualWord | None


def _lead_times_n(audit: OrientationRowAudit, event: AlignmentEvent) -> float:
    return (audit.ab_record.candidate_min_bits - event.record.candidate_min_bits) * audit.row[0]


def _arc_bits(word: tuple[int, ...], *, start: int, end: int) -> tuple[int, ...]:
    length = len(word)
    current = start % length
    target = end % length
    bits: list[int] = []
    while current != target:
        bits.append(word[current])
        current = (current + 1) % length
    return tuple(bits)


def _event_pinned(audit: OrientationRowAudit, event: AlignmentEvent) -> bool:
    if event.signature != PINNED_RESIDUAL_SIGNATURE:
        return False
    diagnostic = _green_for_event(audit, event)
    factor = residual_green_factor(audit, event, diagnostic)
    return (
        abs(diagnostic.ab_well_slack_times_n) < _TOLERANCE
        and factor.bridge_length == 3
        and factor.bridge_ones == 1
        and factor.rho_over_bridge > 1.0
    )


def _word_pinned(audit: OrientationRowAudit, events: tuple[AlignmentEvent, ...]) -> bool:
    return any(_event_pinned(audit, event) for event in events)


def _mechanism_name(
    *,
    slack_times_n: float,
    bridge_length: int,
    tail_length: int,
) -> str:
    if abs(slack_times_n) < _TOLERANCE and bridge_length > 3:
        return "long-zero-slack-bridge"
    if abs(slack_times_n) >= _TOLERANCE and tail_length == 0:
        return "positive-slack-tail-zero"
    if abs(slack_times_n) >= _TOLERANCE and bridge_length > 3:
        return "slack-long-bridge"
    return "other"


def _event_mechanism(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
) -> EventMechanism:
    diagnostic = _green_for_event(audit, event)
    factor = residual_green_factor(audit, event, diagnostic)
    bridge_bits = _arc_bits(
        event.word,
        start=event.inserted_one + 1,
        end=event.removed_one + 1,
    )
    tail_bits = _arc_bits(
        event.word,
        start=event.removed_one + 1,
        end=diagnostic.minimizer,
    )
    return EventMechanism(
        signature=event.signature,
        mechanism=_mechanism_name(
            slack_times_n=diagnostic.ab_well_slack_times_n,
            bridge_length=factor.bridge_length,
            tail_length=factor.tail_length,
        ),
        ab_well_slack_times_n=diagnostic.ab_well_slack_times_n,
        relative_deficit_times_n=diagnostic.relative_deficit_times_n,
        bridge_bits=bridge_bits,
        bridge_gap_coefficient=str(impulse_gap_coefficient(bridge_bits)),
        bridge_transfer=factor.bridge_transfer,
        rho_over_bridge=factor.rho_over_bridge,
        tail_bits=tail_bits,
        tail_transfer=factor.tail_transfer,
        sites=(
            event.removed_one,
            event.inserted_one,
            diagnostic.minimizer,
            diagnostic.ab_minimizer,
        ),
    )


def _first_unpinned_word(
    audit: OrientationRowAudit,
    residual_events: Iterable[tuple[AlignmentEvent, ...]],
) -> UnpinnedResidualWord | None:
    words: list[tuple[float, bool, tuple[AlignmentEvent, ...]]] = []
    for events in residual_events:
        lead = _lead_times_n(audit, events[0])
        words.append((lead, _word_pinned(audit, events), events))
    if not words:
        return None
    words.sort(key=lambda item: (item[0], item[2][0].record.word_int))
    edge_lead = words[0][0]
    for lead, pinned, events in words:
        if pinned:
            continue
        mechanisms = tuple(
            sorted(
                (_event_mechanism(audit, event) for event in events),
                key=lambda item: (
                    abs(item.ab_well_slack_times_n),
                    item.mechanism,
                    item.bridge_bits,
                ),
            )
        )
        return UnpinnedResidualWord(
            row=audit.row,
            edge_lead_times_n=edge_lead,
            lead_times_n=lead,
            event_count=len(events),
            mechanisms=mechanisms,
        )
    return None


def run_unpinned_residual_audit(row: tuple[int, int]) -> UnpinnedResidualAudit:
    """Return first-unpinned residual diagnostics for one row."""

    audit, events = iter_alignment_events(row)
    grouped: dict[int, list[AlignmentEvent]] = defaultdict(list)
    for event in events:
        if event.route == "residual-defect":
            grouped[event.record.word_int].append(event)
    residual_events = tuple(tuple(events) for events in grouped.values())
    pinned_count = sum(_word_pinned(audit, events) for events in residual_events)
    return UnpinnedResidualAudit(
        row=row,
        residual_word_count=len(residual_events),
        pinned_word_count=pinned_count,
        first_unpinned=_first_unpinned_word(audit, residual_events),
    )


def audit_rows(rows: Iterable[tuple[int, int]]) -> tuple[UnpinnedResidualAudit, ...]:
    """Return first-unpinned residual diagnostics for all requested rows."""

    return tuple(run_unpinned_residual_audit(row) for row in rows)


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def _signature_text(signature: tuple[str, str, str, str, str]) -> str:
    _route, delta, deleted, insert_context, defects = signature
    return f"{delta}/{deleted}/{insert_context}/{defects}"


def print_report(
    rows: tuple[UnpinnedResidualAudit, ...],
    output: TextIO,
    *,
    top: int,
) -> None:
    """Print a markdown first-unpinned residual report."""

    print("# AB H2 First-Unpinned Residual Audit", file=output)
    print(file=output)
    print(
        "This report inspects the first residual words below the pinned residual "
        "edge that do not themselves admit the short pinned bridge.  These are "
        "not counterexamples to edge pinning; they indicate which secondary "
        "mechanisms need separate exclusion.",
        file=output,
    )
    print(file=output)
    print(
        "| row | residual words | pinned words | first unpinned lead*n | gap*n | "
        "mechanism | bridge | slack*n |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---|---|---:|", file=output)
    for row in rows:
        first = row.first_unpinned
        best = None if first is None else first.best_mechanism
        print(
            f"| ({row.row[0]},{row.row[1]}) | {row.residual_word_count} | "
            f"{row.pinned_word_count} | "
            f"{_fmt(None if first is None else first.lead_times_n)} | "
            f"{_fmt(None if first is None else first.gap_from_edge_times_n)} | "
            f"{'-' if best is None else best.mechanism} | "
            f"{'-' if best is None else best.bridge_text} | "
            f"{_fmt(None if best is None else best.ab_well_slack_times_n)} |",
            file=output,
        )
    print(file=output)
    counts = Counter(
        audit.first_unpinned.best_mechanism.mechanism
        for audit in rows
        if audit.first_unpinned is not None
    )
    print("Mechanism counts:", file=output)
    print(file=output)
    print("| mechanism | rows |", file=output)
    print("|---|---:|", file=output)
    for mechanism, count in sorted(counts.items()):
        print(f"| {mechanism} | {count} |", file=output)
    for row in rows:
        if row.first_unpinned is None:
            continue
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(
            f"edge lead*n: `{_fmt(row.first_unpinned.edge_lead_times_n)}`; "
            f"first unpinned lead*n: `{_fmt(row.first_unpinned.lead_times_n)}`; "
            f"gap*n: `{_fmt(row.first_unpinned.gap_from_edge_times_n)}`",
            file=output,
        )
        print(file=output)
        print(
            "| rank | signature | mechanism | slack*n | rel def*n | bridge bits | "
            "gap coeff | bridge K | rho/K | tail bits | tail K | sites |",
            file=output,
        )
        print(
            "|---:|---|---|---:|---:|---|---:|---:|---:|---|---:|---|",
            file=output,
        )
        for rank, mechanism in enumerate(row.first_unpinned.mechanisms[:top], start=1):
            remove, insert, minimizer, ab_minimizer = mechanism.sites
            print(
                f"| {rank} | `{_signature_text(mechanism.signature)}` | "
                f"{mechanism.mechanism} | "
                f"{_fmt(mechanism.ab_well_slack_times_n)} | "
                f"{_fmt(mechanism.relative_deficit_times_n)} | "
                f"`{mechanism.bridge_text}` | "
                f"`{mechanism.bridge_gap_coefficient}` | "
                f"{_fmt(mechanism.bridge_transfer)} | "
                f"{_fmt(mechanism.rho_over_bridge)} | "
                f"`{mechanism.tail_text}` | "
                f"{_fmt(mechanism.tail_transfer)} | "
                f"remove {remove}, insert {insert}, min {minimizer}, ABmin {ab_minimizer} |",
                file=output,
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_unpinned_residual_audit_20260611.md"),
    )
    args = parser.parse_args()

    if args.top <= 0:
        raise ValueError("top must be positive")
    rows = audit_rows(tuple(args.row) if args.row else DEFAULT_ROWS)
    handle_context = (
        args.output.open("w", encoding="utf-8") if args.output else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(rows, output=handle or sys.stdout, top=args.top)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
