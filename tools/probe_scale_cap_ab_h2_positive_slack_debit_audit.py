"""Audit the positive-slack debit in the AB H2 active envelope."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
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
from tools.probe_scale_cap_ab_h2_active_envelope_audit import (
    ActiveEnvelopeRecord,
    _active_record,
    _best_active_event,
)
from tools.probe_scale_cap_ab_h2_green_margin_audit import GreenMarginCertificate
from tools.probe_scale_cap_ab_h2_orientation_audit import (
    DEFAULT_ROWS,
    AlignmentEvent,
    OrientationRowAudit,
    iter_alignment_events,
)


@dataclass(frozen=True)
class PositiveSlackDebitRecord:
    """One positive-slack active certificate with debit diagnostics."""

    active: ActiveEnvelopeRecord
    tail_empty_right_adjacent: bool
    tail_empty_formula_margin: Fraction | None
    tail_empty_formula_exact: bool
    edge_margin_ratio: Fraction
    impulse_edge_ratio: Fraction
    slack_edge_ratio: Fraction
    slack_impulse_ratio: Fraction
    cushion_impulse_ratio: Fraction


@dataclass(frozen=True)
class PositiveSlackDebitRow:
    """Positive-slack debit audit for one row."""

    row: tuple[int, int]
    positive_records: tuple[PositiveSlackDebitRecord, ...]
    edge_record: ActiveEnvelopeRecord

    @property
    def positive_count(self) -> int:
        return len(self.positive_records)

    @property
    def tail_empty_right_adjacent_count(self) -> int:
        return sum(record.tail_empty_right_adjacent for record in self.positive_records)

    @property
    def tail_empty_formula_exact_count(self) -> int:
        return sum(record.tail_empty_formula_exact for record in self.positive_records)

    @property
    def min_positive(self) -> PositiveSlackDebitRecord | None:
        if not self.positive_records:
            return None
        return min(
            self.positive_records,
            key=lambda record: record.active.combined_numerator_margin,
        )

    @property
    def min_tail_empty_right_adjacent(self) -> PositiveSlackDebitRecord | None:
        records = [record for record in self.positive_records if record.tail_empty_right_adjacent]
        if not records:
            return None
        return min(records, key=lambda record: record.active.combined_numerator_margin)

    @property
    def min_non_tail_empty_right_adjacent(self) -> PositiveSlackDebitRecord | None:
        records = [
            record for record in self.positive_records if not record.tail_empty_right_adjacent
        ]
        if not records:
            return None
        return min(records, key=lambda record: record.active.combined_numerator_margin)


def _fraction_text(value: Fraction | None) -> str:
    if value is None:
        return "-"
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


def _best_records(
    row: tuple[int, int],
) -> tuple[
    OrientationRowAudit,
    tuple[tuple[list[AlignmentEvent], AlignmentEvent, GreenMarginCertificate], ...],
]:
    audit, events = iter_alignment_events(row)
    grouped: dict[int, list[AlignmentEvent]] = defaultdict(list)
    for event in events:
        if event.route == "residual-defect":
            grouped[event.record.word_int].append(event)

    selected = []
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
    return audit, tuple(selected)


def _tail_empty_formula(
    *,
    row: tuple[int, int],
    audit: OrientationRowAudit,
    event: AlignmentEvent,
    active: ActiveEnvelopeRecord,
) -> Fraction | None:
    removed, inserted, minimizer, _ab_minimizer = active.sites
    if active.tail_text != "":
        return None
    if inserted != minimizer:
        return None
    if inserted != (removed + 1) % row[0]:
        return None

    aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
    ab_rhos = candidate_cycle_numerators(aligned_ab)
    ab_min = min(ab_rhos)
    return Fraction(ab_min, 1) - Fraction(ab_rhos[removed] + 3 ** (row[1] - 1), 2)


def _debit_record(
    *,
    row: tuple[int, int],
    audit: OrientationRowAudit,
    event: AlignmentEvent,
    certificate: GreenMarginCertificate,
    edge_record: ActiveEnvelopeRecord,
    edge_lead_times_n: float,
) -> PositiveSlackDebitRecord | None:
    active = _active_record(
        audit,
        event,
        certificate,
        edge_lead_times_n=edge_lead_times_n,
    )
    if active.ab_slack_numerator <= 0:
        return None

    formula_margin = _tail_empty_formula(
        row=row,
        audit=audit,
        event=event,
        active=active,
    )
    tail_empty_right_adjacent = formula_margin is not None and active.signature[1] == (
        "right-adjacent"
    )
    return PositiveSlackDebitRecord(
        active=active,
        tail_empty_right_adjacent=tail_empty_right_adjacent,
        tail_empty_formula_margin=formula_margin,
        tail_empty_formula_exact=formula_margin == active.combined_numerator_margin,
        edge_margin_ratio=active.combined_numerator_margin / edge_record.combined_numerator_margin,
        impulse_edge_ratio=active.impulse_numerator_margin / edge_record.impulse_numerator_margin,
        slack_edge_ratio=active.ab_slack_numerator / edge_record.combined_numerator_margin,
        slack_impulse_ratio=active.ab_slack_numerator / active.impulse_numerator_margin,
        cushion_impulse_ratio=active.combined_numerator_margin / active.impulse_numerator_margin,
    )


def run_positive_slack_debit_audit(row: tuple[int, int]) -> PositiveSlackDebitRow:
    """Return positive-slack debit diagnostics for one row."""

    audit, selected = _best_records(row)
    if not selected:
        raise ValueError(f"row {row} has no selected residual records")

    edge_lead_times_n = (
        audit.ab_record.candidate_min_bits - selected[0][1].record.candidate_min_bits
    ) * row[0]
    edge_record = _active_record(
        audit,
        selected[0][1],
        selected[0][2],
        edge_lead_times_n=edge_lead_times_n,
    )
    positive_records = []
    for _word_events, event, certificate in selected:
        record = _debit_record(
            row=row,
            audit=audit,
            event=event,
            certificate=certificate,
            edge_record=edge_record,
            edge_lead_times_n=edge_lead_times_n,
        )
        if record is not None:
            positive_records.append(record)
    return PositiveSlackDebitRow(
        row=row,
        positive_records=tuple(positive_records),
        edge_record=edge_record,
    )


def audit_rows(rows: Iterable[tuple[int, int]]) -> tuple[PositiveSlackDebitRow, ...]:
    """Return positive-slack debit audits for all requested rows."""

    return tuple(run_positive_slack_debit_audit(row) for row in rows)


def _record_text(record: PositiveSlackDebitRecord | None) -> tuple[str, ...]:
    if record is None:
        return ("-",) * 9
    active = record.active
    return (
        active.bridge_text,
        active.tail_text or "empty",
        _signature_text(active.signature),
        _fraction_text(record.edge_margin_ratio),
        _fraction_text(record.impulse_edge_ratio),
        _fraction_text(record.slack_edge_ratio),
        _fraction_text(record.slack_impulse_ratio),
        _fraction_text(record.cushion_impulse_ratio),
        _fraction_text(record.tail_empty_formula_margin),
    )


def print_report(rows: tuple[PositiveSlackDebitRow, ...], output: TextIO) -> None:
    """Print a markdown positive-slack debit report."""

    print("# AB H2 Positive-Slack Debit Audit", file=output)
    print(file=output)
    print(
        "This audit isolates positive AB-well slack in the active Green envelope.",
        file=output,
    )
    print(
        "For tail-empty right-adjacent events, the combined margin collapses to:",
        file=output,
    )
    print(file=output)
    print("```math", file=output)
    print(
        r"K_{\text{tail}}2^n g_{p,q}"
        r"-"
        r"\left(\rho_s(A)-\rho_{\min}(A)\right)"
        r"="
        r"\rho_{\min}(A)-\frac{\rho_p(A)+3^{u-1}}{2}.",
        file=output,
    )
    print("```", file=output)
    print(file=output)
    print(
        "| row | positive | tail-empty right-adjacent | exact formula | "
        "min positive margin/edge | min positive bridge | min tail-empty margin/edge | "
        "min non-tail-empty margin/edge |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---|---:|---:|", file=output)
    for row in rows:
        minimum = row.min_positive
        tail_empty = row.min_tail_empty_right_adjacent
        non_tail_empty = row.min_non_tail_empty_right_adjacent
        print(
            f"| ({row.row[0]},{row.row[1]}) | "
            f"{row.positive_count} | "
            f"{row.tail_empty_right_adjacent_count} | "
            f"{row.tail_empty_formula_exact_count} | "
            f"`{_fraction_text(minimum.edge_margin_ratio if minimum else None)}` | "
            f"`{minimum.active.bridge_text if minimum else '-'}` | "
            f"`{_fraction_text(tail_empty.edge_margin_ratio if tail_empty else None)}` | "
            f"`{_fraction_text(non_tail_empty.edge_margin_ratio if non_tail_empty else None)}` |",
            file=output,
        )

    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(file=output)
        print(
            "| class | bridge | tail | signature | margin/edge | impulse/edge | "
            "slack/edge | slack/impulse | cushion/impulse | formula margin |",
            file=output,
        )
        print("|---|---|---|---|---:|---:|---:|---:|---:|---:|", file=output)
        classes = (
            ("min positive", row.min_positive),
            ("min tail-empty right-adjacent", row.min_tail_empty_right_adjacent),
            ("min other positive", row.min_non_tail_empty_right_adjacent),
        )
        for label, record in classes:
            (
                bridge,
                tail,
                signature,
                margin_ratio,
                impulse_ratio,
                slack_ratio,
                slack_impulse_ratio,
                cushion_impulse_ratio,
                formula_margin,
            ) = _record_text(record)
            print(
                f"| {label} | `{bridge}` | `{tail}` | `{signature}` | "
                f"`{margin_ratio}` | `{impulse_ratio}` | `{slack_ratio}` | "
                f"`{slack_impulse_ratio}` | `{cushion_impulse_ratio}` | "
                f"`{formula_margin}` |",
                file=output,
            )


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
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_positive_slack_debit_audit_20260611.md"),
    )
    args = parser.parse_args()

    rows = audit_rows(tuple(args.row) if args.row else DEFAULT_ROWS + ((64, 40),))
    handle_context = (
        args.output.open("w", encoding="utf-8") if args.output else contextlib.nullcontext()
    )
    with handle_context as output:
        print_report(rows, output)
    if args.output:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
