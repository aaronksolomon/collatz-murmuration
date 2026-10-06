"""Audit word-level pinning of residual-H2 edge candidates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import defaultdict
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
from tools.survey_integer_near_cycles import parse_row

PINNED_RESIDUAL_SIGNATURE = (
    "residual-defect",
    "3",
    "first-of-B",
    "B->A",
    "o2/z1",
)
_EDGE_TOLERANCE = 1e-9


@dataclass(frozen=True)
class PinningCertificate:
    """One alignment certificate for the residual Green bridge pinning."""

    signature: tuple[str, str, str, str, str]
    ab_well_slack_times_n: float
    bridge_length: int
    bridge_ones: int
    bridge_transfer: float
    rho_over_bridge: float
    relative_deficit_times_n: float

    @property
    def pinned(self) -> bool:
        return (
            self.signature == PINNED_RESIDUAL_SIGNATURE
            and abs(self.ab_well_slack_times_n) < 1e-12
            and self.bridge_length == 3
            and self.bridge_ones == 1
            and self.rho_over_bridge > 1.0
        )


@dataclass(frozen=True)
class ResidualPinningWord:
    """One unique residual-H2 word and its available AB alignments."""

    word_int: int
    lead_times_n: float
    event_count: int
    signatures: tuple[tuple[str, str, str, str, str], ...]
    certificate: PinningCertificate | None

    @property
    def pinned(self) -> bool:
        return self.certificate is not None and self.certificate.pinned


@dataclass(frozen=True)
class ResidualPinningRow:
    """Word-level residual-H2 pinning summary for one row."""

    row: tuple[int, int]
    residual_word_count: int
    words: tuple[ResidualPinningWord, ...]

    @property
    def best_lead_times_n(self) -> float | None:
        return self.words[0].lead_times_n if self.words else None

    @property
    def best_word_count(self) -> int:
        best = self.best_lead_times_n
        if best is None:
            return 0
        return sum(abs(word.lead_times_n - best) <= _EDGE_TOLERANCE for word in self.words)

    @property
    def best_pinned_count(self) -> int:
        best = self.best_lead_times_n
        if best is None:
            return 0
        return sum(
            abs(word.lead_times_n - best) <= _EDGE_TOLERANCE and word.pinned for word in self.words
        )

    @property
    def pinned_word_count(self) -> int:
        return sum(word.pinned for word in self.words)

    @property
    def first_unpinned_word(self) -> ResidualPinningWord | None:
        return next((word for word in self.words if not word.pinned), None)

    @property
    def first_unpinned_lead_times_n(self) -> float | None:
        word = self.first_unpinned_word
        return None if word is None else word.lead_times_n

    @property
    def pinning_gap_times_n(self) -> float | None:
        best = self.best_lead_times_n
        unpinned = self.first_unpinned_lead_times_n
        if best is None or unpinned is None:
            return None
        return unpinned - best

    @property
    def edge_pinning_holds(self) -> bool:
        return self.best_word_count > 0 and self.best_word_count == self.best_pinned_count


def _lead_times_n(audit: OrientationRowAudit, event: AlignmentEvent) -> float:
    return (audit.ab_record.candidate_min_bits - event.record.candidate_min_bits) * audit.row[0]


def _signature_key(signature: tuple[str, str, str, str, str]) -> tuple[str, str, str, str, str]:
    return signature


def _unique_signatures(
    events: Iterable[AlignmentEvent],
) -> tuple[tuple[str, str, str, str, str], ...]:
    return tuple(sorted({event.signature for event in events}, key=_signature_key))


def _pinning_certificate(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
) -> PinningCertificate:
    diagnostic = _green_for_event(audit, event)
    factor = residual_green_factor(audit, event, diagnostic)
    return PinningCertificate(
        signature=event.signature,
        ab_well_slack_times_n=diagnostic.ab_well_slack_times_n,
        bridge_length=factor.bridge_length,
        bridge_ones=factor.bridge_ones,
        bridge_transfer=factor.bridge_transfer,
        rho_over_bridge=factor.rho_over_bridge,
        relative_deficit_times_n=diagnostic.relative_deficit_times_n,
    )


def _best_pinning_certificate(
    audit: OrientationRowAudit,
    events: Iterable[AlignmentEvent],
) -> PinningCertificate | None:
    certificates = [
        _pinning_certificate(audit, event)
        for event in events
        if event.signature == PINNED_RESIDUAL_SIGNATURE
    ]
    if not certificates:
        return None
    return min(
        certificates,
        key=lambda certificate: (
            0 if certificate.pinned else 1,
            abs(certificate.ab_well_slack_times_n),
            -certificate.rho_over_bridge,
        ),
    )


def _pinning_word(
    audit: OrientationRowAudit,
    events: tuple[AlignmentEvent, ...],
) -> ResidualPinningWord:
    first = events[0]
    return ResidualPinningWord(
        word_int=first.record.word_int,
        lead_times_n=_lead_times_n(audit, first),
        event_count=len(events),
        signatures=_unique_signatures(events),
        certificate=_best_pinning_certificate(audit, events),
    )


def run_residual_pinning_audit(row: tuple[int, int]) -> ResidualPinningRow:
    """Return word-level pinning diagnostics for residual-H2 words in one row."""

    audit, events = iter_alignment_events(row)
    residual_events: dict[int, list[AlignmentEvent]] = defaultdict(list)
    for event in events:
        if event.route == "residual-defect":
            residual_events[event.record.word_int].append(event)
    words = tuple(
        sorted(
            (_pinning_word(audit, tuple(word_events)) for word_events in residual_events.values()),
            key=lambda word: (word.lead_times_n, word.word_int),
        )
    )
    return ResidualPinningRow(
        row=row,
        residual_word_count=len(words),
        words=words,
    )


def audit_rows(rows: Iterable[tuple[int, int]]) -> tuple[ResidualPinningRow, ...]:
    """Return residual pinning audits for all requested rows."""

    return tuple(run_residual_pinning_audit(row) for row in rows)


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def _signature_text(signatures: tuple[tuple[str, str, str, str, str], ...]) -> str:
    labels = []
    for _route, delta, deleted, insert_context, defects in signatures:
        labels.append(f"{delta}/{deleted}/{insert_context}/{defects}")
    return "; ".join(labels)


def print_report(
    rows: tuple[ResidualPinningRow, ...],
    output: TextIO,
    *,
    top: int,
) -> None:
    """Print a markdown residual pinning audit report."""

    print("# AB H2 Residual Edge-Pinning Audit", file=output)
    print(file=output)
    print(
        "This report groups true residual exact-H2 words by word, not by "
        "alignment event.  The pinning test asks whether every residual word "
        "tied for the residual edge has an alignment with signature "
        "`delta=3`, deleted first-of-B, insertion context `B->A`, defects "
        "`o2/z1`, zero AB-well slack, and short bridge `L=3`, `1s=1`.",
        file=output,
    )
    print(file=output)
    print(
        "| row | residual words | best lead*n | best words | best pinned | "
        "edge pinned | first unpinned lead*n | pinning gap*n | pinned words |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---|---:|---:|---:|", file=output)
    for row in rows:
        print(
            f"| ({row.row[0]},{row.row[1]}) | {row.residual_word_count} | "
            f"{_fmt(row.best_lead_times_n)} | {row.best_word_count} | "
            f"{row.best_pinned_count} | {'yes' if row.edge_pinning_holds else 'no'} | "
            f"{_fmt(row.first_unpinned_lead_times_n)} | "
            f"{_fmt(row.pinning_gap_times_n)} | {row.pinned_word_count} |",
            file=output,
        )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(file=output)
        print(
            "| rank | lead*n | pinned | events | signatures | slack*n | bridge | rho/K |",
            file=output,
        )
        print("|---:|---:|---|---:|---|---:|---|---:|", file=output)
        for rank, word in enumerate(row.words[:top], start=1):
            certificate = word.certificate
            bridge_text = (
                "-"
                if certificate is None
                else (
                    f"L={certificate.bridge_length},"
                    f"1s={certificate.bridge_ones},"
                    f"K={_fmt(certificate.bridge_transfer)}"
                )
            )
            print(
                f"| {rank} | {_fmt(word.lead_times_n)} | "
                f"{'yes' if word.pinned else 'no'} | {word.event_count} | "
                f"`{_signature_text(word.signatures)}` | "
                f"{_fmt(None if certificate is None else certificate.ab_well_slack_times_n)} | "
                f"{bridge_text} | "
                f"{_fmt(None if certificate is None else certificate.rho_over_bridge)} |",
                file=output,
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_residual_pinning_audit_20260611.md"),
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
