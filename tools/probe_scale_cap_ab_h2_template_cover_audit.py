"""Audit template coverage for active AB H2 Green certificates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
from collections import Counter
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

from collatz.cycles import cyclic_rotations
from tools.probe_scale_cap_ab_h2_active_envelope_audit import (
    ActiveEnvelopeRecord,
    _active_record,
)
from tools.probe_scale_cap_ab_h2_orientation_audit import DEFAULT_ROWS
from tools.probe_scale_cap_ab_h2_positive_slack_debit_audit import (
    _best_records,
)
from tools.probe_scale_cap_ab_h2_positive_slack_phase_audit import _arc, _bits_text

DEFAULT_MARGIN_CUTOFF = Fraction(2, 1)
DEFAULT_FINITE_BLOCK_CUTOFF = 8


@dataclass(frozen=True)
class TemplateCoverRecord:
    """Template classification for one selected active H2 certificate."""

    active: ActiveEnvelopeRecord
    margin_edge_ratio: Fraction
    template: str
    min_to_removed_arc: tuple[int, ...] | None

    @property
    def near_edge(self) -> bool:
        return self.margin_edge_ratio < DEFAULT_MARGIN_CUTOFF

    @property
    def arc_text(self) -> str:
        if self.min_to_removed_arc is None:
            return "-"
        return _bits_text(self.min_to_removed_arc)


@dataclass(frozen=True)
class TemplateCoverRow:
    """Template coverage summary for one row."""

    row: tuple[int, int]
    finite_block_cutoff: int
    records: tuple[TemplateCoverRecord, ...]

    @property
    def template_counts(self) -> Counter[str]:
        return Counter(record.template for record in self.records)

    @property
    def near_edge_uncovered(self) -> tuple[TemplateCoverRecord, ...]:
        return tuple(
            record for record in self.records if record.near_edge and record.template == "uncovered"
        )

    @property
    def min_nonedge(self) -> TemplateCoverRecord | None:
        nonedge = [record for record in self.records if record.margin_edge_ratio > 1]
        if not nonedge:
            return None
        return min(nonedge, key=lambda record: record.margin_edge_ratio)


def _signature_text(signature: tuple[str, str, str, str, str]) -> str:
    _route, delta, deleted, insert_context, defects = signature
    return f"{delta}/{deleted}/{insert_context}/{defects}"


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


def _ab_block_counts(row: tuple[int, int]) -> tuple[int, int]:
    n, u = row
    return 2 * n - 3 * u, 2 * u - n


def _tail_empty_min_arc(
    *,
    row: tuple[int, int],
    active: ActiveEnvelopeRecord,
    aligned_ab: tuple[int, ...],
) -> tuple[int, ...] | None:
    removed, inserted, minimizer, ab_minimizer = active.sites
    if active.tail_text != "":
        return None
    if inserted != minimizer:
        return None
    if inserted != (removed + 1) % row[0]:
        return None
    return _arc(aligned_ab, ab_minimizer + 1, removed)


def _classify_template(
    *,
    row: tuple[int, int],
    active: ActiveEnvelopeRecord,
    edge: ActiveEnvelopeRecord,
    aligned_ab: tuple[int, ...],
    finite_block_cutoff: int,
) -> tuple[str, tuple[int, ...] | None]:
    margin_edge_ratio = active.combined_numerator_margin / edge.combined_numerator_margin
    arc = _tail_empty_min_arc(row=row, active=active, aligned_ab=aligned_ab)

    if active.ab_slack_numerator == 0:
        if active.bridge_text == "100":
            return ("zero-edge-100" if margin_edge_ratio == 1 else "zero-100-tail-lift", None)
        if active.bridge_text == "1100":
            return ("zero-primitive-1100", None)
        return ("zero-extension", None)

    if arc is not None:
        arc_text = _bits_text(arc)
        if arc_text in {"1", "101", "1011"}:
            return (f"positive-tail-empty-{arc_text}", arc)
        return ("positive-tail-empty-long", arc)

    if active.bridge_text == "101100":
        if active.signature[2:] == ("first-of-B", "B->A", "o2/z1"):
            return ("positive-primitive-101100", None)
        return ("positive-101100-other-phase", None)

    _a_blocks, b_blocks = _ab_block_counts(row)
    if margin_edge_ratio < DEFAULT_MARGIN_CUTOFF and b_blocks < finite_block_cutoff:
        return ("finite-small-b-positive", arc)

    if margin_edge_ratio >= DEFAULT_MARGIN_CUTOFF:
        return ("far-positive", arc)
    return ("uncovered", arc)


def run_template_cover_audit(
    row: tuple[int, int],
    *,
    finite_block_cutoff: int = DEFAULT_FINITE_BLOCK_CUTOFF,
) -> TemplateCoverRow:
    """Return template coverage for one row."""

    audit, selected = _best_records(row)
    if not selected:
        return TemplateCoverRow(
            row=row,
            finite_block_cutoff=finite_block_cutoff,
            records=(),
        )
    edge_lead_times_n = (
        audit.ab_record.candidate_min_bits - selected[0][1].record.candidate_min_bits
    ) * row[0]
    edge = _active_record(
        audit,
        selected[0][1],
        selected[0][2],
        edge_lead_times_n=edge_lead_times_n,
    )

    records = []
    for _word_events, event, certificate in selected:
        active = _active_record(
            audit,
            event,
            certificate,
            edge_lead_times_n=edge_lead_times_n,
        )
        aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
        template, arc = _classify_template(
            row=row,
            active=active,
            edge=edge,
            aligned_ab=aligned_ab,
            finite_block_cutoff=finite_block_cutoff,
        )
        records.append(
            TemplateCoverRecord(
                active=active,
                margin_edge_ratio=active.combined_numerator_margin / edge.combined_numerator_margin,
                template=template,
                min_to_removed_arc=arc,
            )
        )
    return TemplateCoverRow(
        row=row,
        finite_block_cutoff=finite_block_cutoff,
        records=tuple(records),
    )


def audit_rows(
    rows: Iterable[tuple[int, int]],
    *,
    finite_block_cutoff: int = DEFAULT_FINITE_BLOCK_CUTOFF,
) -> tuple[TemplateCoverRow, ...]:
    """Return template coverage for requested rows."""

    return tuple(
        run_template_cover_audit(row, finite_block_cutoff=finite_block_cutoff) for row in rows
    )


def print_report(rows: tuple[TemplateCoverRow, ...], output: TextIO) -> None:
    """Print a markdown template-coverage report."""

    print("# AB H2 Template Cover Audit", file=output)
    print(file=output)
    print(
        "This audit classifies every selected active residual H2 certificate "
        "against the current zero-slack and positive-slack template system.",
        file=output,
    )
    print(
        f"`near edge` means margin/edge < `{_fraction_text(DEFAULT_MARGIN_CUTOFF)}`.",
        file=output,
    )
    print(
        "`finite-small-b-positive` marks positive-slack near-edge records outside "
        "the large-row template list with AB block count below the configured "
        "finite cutoff.",
        file=output,
    )
    print(file=output)
    print(
        "| row | records | min nonedge ratio | min nonedge template | "
        "near-edge uncovered | template counts |",
        file=output,
    )
    print("|---|---:|---:|---|---:|---|", file=output)
    for row in rows:
        minimum = row.min_nonedge
        counts = ", ".join(
            f"`{template}`={count}" for template, count in sorted(row.template_counts.items())
        )
        print(
            f"| ({row.row[0]},{row.row[1]}) | "
            f"{len(row.records)} | "
            f"`{_fraction_text(minimum.margin_edge_ratio if minimum else None)}` | "
            f"`{minimum.template if minimum else '-'}` | "
            f"{len(row.near_edge_uncovered)} | "
            f"{counts} |",
            file=output,
        )

    for row in rows:
        interesting = [
            record
            for record in row.records
            if record.margin_edge_ratio < DEFAULT_MARGIN_CUTOFF or record.template == "uncovered"
        ]
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]}) Near Edge", file=output)
        print(file=output)
        print(
            "| margin/edge | template | bridge | tail | arc | signature | sites |",
            file=output,
        )
        print("|---:|---|---|---|---|---|---|", file=output)
        for record in sorted(interesting, key=lambda item: item.margin_edge_ratio):
            active = record.active
            print(
                f"| `{_fraction_text(record.margin_edge_ratio)}` | "
                f"`{record.template}` | "
                f"`{active.bridge_text or 'empty'}` | "
                f"`{active.tail_text or 'empty'}` | "
                f"`{record.arc_text}` | "
                f"`{_signature_text(active.signature)}` | "
                f"`{active.sites}` |",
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
    parser.add_argument("--finite-block-cutoff", type=int, default=DEFAULT_FINITE_BLOCK_CUTOFF)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_template_cover_audit_20260612.md"),
    )
    args = parser.parse_args()

    rows = tuple(args.row) if args.row else DEFAULT_ROWS + ((64, 40),)
    handle_context = (
        args.output.open("w", encoding="utf-8") if args.output else contextlib.nullcontext()
    )
    with handle_context as output:
        print_report(
            audit_rows(rows, finite_block_cutoff=args.finite_block_cutoff),
            output,
        )
    if args.output:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
