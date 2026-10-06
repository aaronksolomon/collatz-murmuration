"""Audit active-set combined Green envelopes for residual exact-H2 words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, replace
from fractions import Fraction
from math import isfinite
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import candidate_cycle_numerators
from collatz.cycles import cyclic_rotations
from tools.probe_scale_cap_ab_h2_green_margin_audit import (
    GreenMarginCertificate,
    green_margin_certificate,
)
from tools.probe_scale_cap_ab_h2_orientation_audit import (
    DEFAULT_ROWS,
    AlignmentEvent,
    OrientationRowAudit,
    iter_alignment_events,
)

_ERROR_TOLERANCE = 1e-9


@dataclass(frozen=True)
class ActiveEnvelopeRecord:
    """Best active-set combined-margin certificate for one exact-H2 word."""

    word_int: int
    route: str
    lead_times_n: float
    edge_gap_times_n: float
    floor_ratio: float
    event_count: int
    signature: tuple[str, str, str, str, str]
    active_order: str
    factorized: bool
    exact_margin: bool
    bridge_bits: tuple[int, ...]
    bridge_gap_coefficient: Fraction
    tail_bits: tuple[int, ...]
    tail_transfer: Fraction
    impulse_numerator_margin: Fraction
    ab_slack_numerator: Fraction
    combined_numerator_margin: Fraction
    impulse_relative_deficit_times_n: float
    ab_well_slack_times_n: float
    combined_relative_deficit_times_n: float
    margin_error_times_n: float
    sites: tuple[int, int, int, int]

    @property
    def bridge_text(self) -> str:
        return "".join(str(bit) for bit in self.bridge_bits)

    @property
    def tail_text(self) -> str:
        return "".join(str(bit) for bit in self.tail_bits)

    @property
    def bridge_length(self) -> int:
        return len(self.bridge_bits)

    @property
    def tail_length(self) -> int:
        return len(self.tail_bits)


@dataclass(frozen=True)
class ActiveEnvelopeRow:
    """Active-set combined-envelope audit for one row."""

    row: tuple[int, int]
    routes: tuple[str, ...] | None
    records: tuple[ActiveEnvelopeRecord, ...]

    @property
    def word_count(self) -> int:
        return len(self.records)

    @property
    def edge_lead_times_n(self) -> float | None:
        return self.records[0].lead_times_n if self.records else None

    @property
    def exact_count(self) -> int:
        return sum(record.exact_margin for record in self.records)

    @property
    def max_abs_error_times_n(self) -> float | None:
        errors = [abs(record.margin_error_times_n) for record in self.records]
        return max(errors) if errors else None

    @property
    def active_order_counts(self) -> Counter[str]:
        return Counter(record.active_order for record in self.records)


def _forward_distance(length: int, start: int, end: int) -> int:
    return (end - start) % length


def _active_order_text(
    *,
    length: int,
    inserted_one: int,
    removed_one: int,
    minimizer: int,
) -> str:
    insert_anchor = (inserted_one + 1) % length
    remove_anchor = (removed_one + 1) % length
    insert_to_remove = _forward_distance(length, insert_anchor, remove_anchor)
    remove_to_min = _forward_distance(length, remove_anchor, minimizer)
    insert_to_min = _forward_distance(length, insert_anchor, minimizer)
    if insert_to_min == insert_to_remove + remove_to_min:
        return "insert+1->remove+1->min"
    min_to_remove = _forward_distance(length, minimizer, remove_anchor)
    if insert_to_remove == insert_to_min + min_to_remove:
        return "insert+1->min->remove+1"
    return "remove+1-between-wrap"


def _fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return str(value)
    return f"{value:.6g}"


def _signature_text(signature: tuple[str, str, str, str, str]) -> str:
    _route, delta, deleted, insert_context, defects = signature
    return f"{delta}/{deleted}/{insert_context}/{defects}"


def _certificate_key(certificate: GreenMarginCertificate) -> tuple[object, ...]:
    return (
        0 if certificate.exact_margin else 1,
        0 if certificate.factorized else 1,
        abs(certificate.ab_well_slack_times_n),
        certificate.bridge_gap_coefficient,
        len(certificate.bridge_bits),
        abs(certificate.margin_error_times_n),
        certificate.signature,
    )


def _best_active_event(
    audit: OrientationRowAudit,
    events: Iterable[AlignmentEvent],
) -> tuple[AlignmentEvent, GreenMarginCertificate] | None:
    candidates = [(event, green_margin_certificate(audit, event)) for event in events]
    if not candidates:
        return None
    return min(candidates, key=lambda item: _certificate_key(item[1]))


def _included(event: AlignmentEvent, routes: tuple[str, ...] | None) -> bool:
    if event.route == "ab-rotation":
        return False
    return routes is None or event.route in routes


def _active_record(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
    certificate: GreenMarginCertificate,
    *,
    edge_lead_times_n: float,
) -> ActiveEnvelopeRecord:
    aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
    ab_rhos = candidate_cycle_numerators(aligned_ab)
    ab_min = min(ab_rhos)
    removed, inserted, minimizer, ab_minimizer = certificate.sites
    impulse_numerator_margin = (
        certificate.tail_transfer * (2 ** audit.row[0]) * certificate.bridge_gap_coefficient
    )
    ab_slack_numerator = Fraction(ab_rhos[minimizer] - ab_min, 1)
    combined_numerator_margin = impulse_numerator_margin - ab_slack_numerator
    combined_relative_deficit_times_n = float(combined_numerator_margin * audit.row[0] / ab_min)
    lead_times_n = (
        audit.ab_record.candidate_min_bits - event.record.candidate_min_bits
    ) * audit.row[0]
    return ActiveEnvelopeRecord(
        word_int=event.record.word_int,
        route=event.route,
        lead_times_n=lead_times_n,
        edge_gap_times_n=lead_times_n - edge_lead_times_n,
        floor_ratio=event.record.floor_ratio,
        event_count=0,
        signature=certificate.signature,
        active_order=_active_order_text(
            length=audit.row[0],
            inserted_one=inserted,
            removed_one=removed,
            minimizer=minimizer,
        ),
        factorized=certificate.factorized,
        exact_margin=certificate.exact_margin,
        bridge_bits=certificate.bridge_bits,
        bridge_gap_coefficient=certificate.bridge_gap_coefficient,
        tail_bits=certificate.tail_bits,
        tail_transfer=certificate.tail_transfer,
        impulse_numerator_margin=impulse_numerator_margin,
        ab_slack_numerator=ab_slack_numerator,
        combined_numerator_margin=combined_numerator_margin,
        impulse_relative_deficit_times_n=certificate.impulse_margin_times_n,
        ab_well_slack_times_n=certificate.ab_well_slack_times_n,
        combined_relative_deficit_times_n=combined_relative_deficit_times_n,
        margin_error_times_n=certificate.margin_error_times_n,
        sites=(removed, inserted, minimizer, ab_minimizer),
    )


def run_active_envelope_audit(
    row: tuple[int, int],
    *,
    routes: tuple[str, ...] | None = ("residual-defect",),
) -> ActiveEnvelopeRow:
    """Return active-set combined-envelope certificates for selected H2 words."""

    audit, events = iter_alignment_events(row)
    grouped: dict[int, list[AlignmentEvent]] = defaultdict(list)
    for event in events:
        if _included(event, routes):
            grouped[event.record.word_int].append(event)

    selected: list[tuple[list[AlignmentEvent], AlignmentEvent, GreenMarginCertificate]] = []
    for word_events in grouped.values():
        best = _best_active_event(audit, word_events)
        if best is not None:
            selected.append((word_events, best[0], best[1]))
    selected.sort(
        key=lambda item: (
            (audit.ab_record.candidate_min_bits - item[1].record.candidate_min_bits) * row[0],
            item[1].record.word_int,
        )
    )
    edge_lead = (
        0.0
        if not selected
        else (audit.ab_record.candidate_min_bits - selected[0][1].record.candidate_min_bits)
        * row[0]
    )
    records = []
    for word_events, event, certificate in selected:
        record = _active_record(
            audit,
            event,
            certificate,
            edge_lead_times_n=edge_lead,
        )
        records.append(replace(record, event_count=len(word_events)))
    return ActiveEnvelopeRow(
        row=row,
        routes=routes,
        records=tuple(records),
    )


def audit_rows(
    rows: Iterable[tuple[int, int]],
    *,
    routes: tuple[str, ...] | None = ("residual-defect",),
) -> tuple[ActiveEnvelopeRow, ...]:
    """Return active-set combined-envelope audits for all requested rows."""

    return tuple(run_active_envelope_audit(row, routes=routes) for row in rows)


def _bridge_groups(
    row: ActiveEnvelopeRow,
) -> list[tuple[str, tuple[ActiveEnvelopeRecord, ...]]]:
    grouped: dict[str, list[ActiveEnvelopeRecord]] = defaultdict(list)
    for record in row.records:
        grouped[record.bridge_text].append(record)
    return [
        (bridge, tuple(records))
        for bridge, records in sorted(
            grouped.items(),
            key=lambda item: (
                min(record.lead_times_n for record in item[1]),
                item[0],
            ),
        )
    ]


def _slack_groups(
    row: ActiveEnvelopeRow,
) -> tuple[tuple[str, tuple[ActiveEnvelopeRecord, ...]], ...]:
    zero_slack = tuple(record for record in row.records if record.ab_slack_numerator == 0)
    positive_slack = tuple(record for record in row.records if record.ab_slack_numerator > 0)
    return (
        ("zero-slack", zero_slack),
        ("positive-slack", positive_slack),
    )


def print_report(
    rows: tuple[ActiveEnvelopeRow, ...],
    output: TextIO,
    *,
    top: int,
) -> None:
    """Print a markdown active-set combined-envelope report."""

    print("# AB H2 Active-Set Combined Envelope Audit", file=output)
    print(file=output)
    print(
        "This audit selects one active Green certificate per word and records "
        "the exact combined numerator margin:",
        file=output,
    )
    print(file=output)
    print("```math", file=output)
    print(
        r"K_{\text{tail}}2^n g_{p,q}"
        r"-"
        r"\left(\rho_s(A)-\rho_{\min}(A)\right).",
        file=output,
    )
    print("```", file=output)
    print(file=output)
    print(
        "| row | routes | words | exact | edge lead*n | max error*n | active orders |",
        file=output,
    )
    print("|---|---|---:|---:|---:|---:|---|", file=output)
    for row in rows:
        routes_text = "all" if row.routes is None else ",".join(row.routes)
        orders = ", ".join(
            f"`{order}`:{count}" for order, count in row.active_order_counts.most_common()
        )
        print(
            f"| ({row.row[0]},{row.row[1]}) | `{routes_text}` | "
            f"{row.word_count} | {row.exact_count} | "
            f"{_fmt(row.edge_lead_times_n)} | "
            f"{_fmt(row.max_abs_error_times_n)} | {orders} |",
            file=output,
        )

    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(file=output)
        print("### Slack Split", file=output)
        print(file=output)
        print(
            "| class | records | first bridge | first lead*n | min margin/edge | "
            "min impulse/edge | slack/edge at min | max slack*n | min tail | "
            "min signature |",
            file=output,
        )
        print("|---|---:|---|---:|---:|---:|---:|---:|---|---|", file=output)
        edge = row.records[0] if row.records else None
        for label, records in _slack_groups(row):
            if not records:
                print(
                    f"| {label} | 0 | - | - | - | - | - | - | - | - |",
                    file=output,
                )
                continue
            first = min(records, key=lambda record: (record.lead_times_n, record.word_int))
            minimum = min(records, key=lambda record: record.combined_numerator_margin)
            margin_ratio = None
            impulse_ratio = None
            slack_ratio = None
            if edge is not None:
                margin_ratio = float(
                    minimum.combined_numerator_margin / edge.combined_numerator_margin
                )
                impulse_ratio = float(
                    minimum.impulse_numerator_margin / edge.impulse_numerator_margin
                )
                slack_ratio = float(minimum.ab_slack_numerator / edge.combined_numerator_margin)
            print(
                f"| {label} | {len(records)} | `{first.bridge_text}` | "
                f"{_fmt(first.lead_times_n)} | "
                f"{_fmt(margin_ratio)} | {_fmt(impulse_ratio)} | "
                f"{_fmt(slack_ratio)} | "
                f"{_fmt(max(record.ab_well_slack_times_n for record in records))} | "
                f"`{minimum.tail_text}` | "
                f"`{_signature_text(minimum.signature)}` |",
                file=output,
            )

        print(file=output)
        print("### Bridge Envelope", file=output)
        print(file=output)
        print(
            "| bridge | words | min lead*n | min gap*n | min margin/edge | "
            "min impulse/edge | coeff range | combined*n range | max slack*n | "
            "orders | first tail |",
            file=output,
        )
        print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|", file=output)
        for bridge, records in _bridge_groups(row)[:top]:
            coeffs = [record.bridge_gap_coefficient for record in records]
            margins = [record.combined_relative_deficit_times_n for record in records]
            slacks = [record.ab_well_slack_times_n for record in records]
            order_counts = Counter(record.active_order for record in records)
            order_text = ", ".join(
                f"`{order}`:{count}" for order, count in order_counts.most_common()
            )
            first = min(records, key=lambda record: (record.lead_times_n, record.word_int))
            min_margin = min(record.combined_numerator_margin for record in records)
            min_impulse = min(record.impulse_numerator_margin for record in records)
            margin_ratio = None
            impulse_ratio = None
            if edge is not None:
                margin_ratio = float(min_margin / edge.combined_numerator_margin)
                impulse_ratio = float(min_impulse / edge.impulse_numerator_margin)
            print(
                f"| `{bridge}` | {len(records)} | "
                f"{_fmt(min(record.lead_times_n for record in records))} | "
                f"{_fmt(min(record.edge_gap_times_n for record in records))} | "
                f"{_fmt(margin_ratio)} | "
                f"{_fmt(impulse_ratio)} | "
                f"`{_fraction_range_text(coeffs)}` | "
                f"{_fmt(min(margins))}..{_fmt(max(margins))} | "
                f"{_fmt(max(slacks))} | {order_text} | "
                f"`{first.tail_text}` |",
                file=output,
            )

        print(file=output)
        print("### Leading Active Certificates", file=output)
        print(file=output)
        print(
            "| rank | lead*n | gap*n | order | bridge | coeff | tail | "
            "combined*n | impulse*n | slack numerator | signature | sites |",
            file=output,
        )
        print(
            "|---:|---:|---:|---|---|---:|---|---:|---:|---:|---|---|",
            file=output,
        )
        for rank, record in enumerate(row.records[:top], start=1):
            removed, inserted, minimizer, ab_minimizer = record.sites
            print(
                f"| {rank} | {_fmt(record.lead_times_n)} | "
                f"{_fmt(record.edge_gap_times_n)} | "
                f"`{record.active_order}` | `{record.bridge_text}` | "
                f"`{_fraction_text(record.bridge_gap_coefficient)}` | "
                f"`{record.tail_text}` | "
                f"{_fmt(record.combined_relative_deficit_times_n)} | "
                f"{_fmt(record.impulse_relative_deficit_times_n)} | "
                f"`{_fraction_text(record.ab_slack_numerator)}` | "
                f"`{_signature_text(record.signature)}` | "
                f"remove {removed}, insert {inserted}, min {minimizer}, "
                f"ABmin {ab_minimizer} |",
                file=output,
            )


def _fraction_range_text(values: Iterable[Fraction]) -> str:
    fractions = tuple(values)
    if not fractions:
        return "-"
    low = min(fractions)
    high = max(fractions)
    if low == high:
        return _fraction_text(low)
    return f"{_fraction_text(low)}..{_fraction_text(high)}"


def _parse_row(text: str) -> tuple[int, int]:
    try:
        n_text, u_text = text.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=_parse_row)
    parser.add_argument(
        "--route",
        action="append",
        help="Route to include. Repeat for multiple routes. Defaults to residual-defect.",
    )
    parser.add_argument("--all-routes", action="store_true")
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_active_envelope_audit_20260611.md"),
    )
    args = parser.parse_args()

    if args.top <= 0:
        raise ValueError("top must be positive")
    routes = None if args.all_routes else tuple(args.route or ("residual-defect",))
    rows = audit_rows(tuple(args.row) if args.row else DEFAULT_ROWS, routes=routes)
    handle_context = (
        args.output.open("w", encoding="utf-8") if args.output else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(rows, output=handle or sys.stdout, top=args.top)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
