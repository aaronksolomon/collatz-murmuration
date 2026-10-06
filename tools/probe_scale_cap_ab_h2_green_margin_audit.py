"""Unified Green-margin certificates for exact-H2 words near AB."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.correction_budget import candidate_cycle_numerators
from collatz.cycles import cycle_denominator, cyclic_rotations
from tools.probe_scale_cap_ab_h2_orientation_audit import (
    DEFAULT_ROWS,
    AlignmentEvent,
    OrientationRowAudit,
    _green_for_event,
    iter_alignment_events,
)

_ERROR_TOLERANCE = 1e-9


@dataclass(frozen=True)
class GreenMarginCertificate:
    """One active-set Green-margin certificate for an H2 alignment."""

    route: str
    signature: tuple[str, str, str, str, str]
    factorized: bool
    bridge_bits: tuple[int, ...]
    bridge_transfer: Fraction
    bridge_gap_coefficient: Fraction
    tail_bits: tuple[int, ...]
    tail_transfer: Fraction
    impulse_margin_times_n: float
    ab_well_slack_times_n: float
    certified_relative_deficit_times_n: float
    actual_relative_deficit_times_n: float
    certified_lead_times_n: float
    actual_lead_times_n: float
    margin_error_times_n: float
    sites: tuple[int, int, int, int]

    @property
    def bridge_text(self) -> str:
        return "".join(str(bit) for bit in self.bridge_bits)

    @property
    def tail_text(self) -> str:
        return "".join(str(bit) for bit in self.tail_bits)

    @property
    def exact_margin(self) -> bool:
        return self.factorized and abs(self.margin_error_times_n) <= _ERROR_TOLERANCE


@dataclass(frozen=True)
class GreenMarginWord:
    """One exact-H2 word and its best Green-margin certificate."""

    word_int: int
    route: str
    lead_times_n: float
    floor_ratio: float
    event_count: int
    certificate: GreenMarginCertificate | None

    @property
    def certified(self) -> bool:
        return self.certificate is not None and self.certificate.exact_margin


@dataclass(frozen=True)
class GreenMarginRow:
    """Unified Green-margin audit for one row."""

    row: tuple[int, int]
    routes: tuple[str, ...] | None
    word_count: int
    words: tuple[GreenMarginWord, ...]

    @property
    def edge_lead_times_n(self) -> float | None:
        return self.words[0].lead_times_n if self.words else None

    @property
    def certified_word_count(self) -> int:
        return sum(word.certified for word in self.words)

    @property
    def max_abs_margin_error_times_n(self) -> float | None:
        errors = [
            abs(word.certificate.margin_error_times_n)
            for word in self.words
            if word.certificate is not None
        ]
        return max(errors) if errors else None


def _arc_bits(word: tuple[int, ...], *, start: int, end: int) -> tuple[int, ...]:
    length = len(word)
    current = start % length
    target = end % length
    bits: list[int] = []
    while current != target:
        bits.append(word[current])
        current = (current + 1) % length
    return tuple(bits)


def _transfer(bits: tuple[int, ...]) -> Fraction:
    return Fraction(3 ** sum(bits), 2 ** len(bits))


def _lead_from_relative_deficit(relative_deficit: float, n: int) -> float:
    if relative_deficit >= 1.0:
        return float("inf")
    return -n * log2(1.0 - relative_deficit)


def _fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _signature_text(signature: tuple[str, str, str, str, str]) -> str:
    _route, delta, deleted, insert_context, defects = signature
    return f"{delta}/{deleted}/{insert_context}/{defects}"


def _coefficient_range_text(coefficients: Iterable[Fraction]) -> str:
    values = tuple(coefficients)
    if not values:
        return "-"
    lo = min(values)
    hi = max(values)
    if lo == hi:
        return _fraction_text(lo)
    return f"{_fraction_text(lo)}..{_fraction_text(hi)}"


def green_margin_certificate(
    audit: OrientationRowAudit,
    event: AlignmentEvent,
) -> GreenMarginCertificate:
    """Return the active-set Green-margin certificate for one alignment."""

    aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
    denominator = cycle_denominator(aligned_ab)
    ab_rhos = candidate_cycle_numerators(aligned_ab)
    ab_min = min(ab_rhos)
    diagnostic = _green_for_event(audit, event)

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
    insert_bits = _arc_bits(
        event.word,
        start=event.inserted_one + 1,
        end=diagnostic.minimizer,
    )
    factorized = insert_bits == bridge_bits + tail_bits

    bridge_transfer = _transfer(bridge_bits)
    tail_transfer = _transfer(tail_bits)
    removed_potential = Fraction(2 * ab_rhos[event.removed_one] + denominator, 2)
    inserted_potential = Fraction(2 * ab_rhos[event.inserted_one] + denominator, 2)
    bridge_gap = removed_potential - bridge_transfer * inserted_potential
    bridge_gap_coefficient = bridge_gap / denominator

    impulse_relative_deficit = float(
        tail_transfer * (2 ** audit.row[0]) * bridge_gap_coefficient / ab_min
    )
    certified_relative_deficit = impulse_relative_deficit - diagnostic.ab_well_slack
    certified_lead_times_n = _lead_from_relative_deficit(
        certified_relative_deficit,
        audit.row[0],
    )
    return GreenMarginCertificate(
        route=event.route,
        signature=event.signature,
        factorized=factorized,
        bridge_bits=bridge_bits,
        bridge_transfer=bridge_transfer,
        bridge_gap_coefficient=bridge_gap_coefficient,
        tail_bits=tail_bits,
        tail_transfer=tail_transfer,
        impulse_margin_times_n=impulse_relative_deficit * audit.row[0],
        ab_well_slack_times_n=diagnostic.ab_well_slack_times_n,
        certified_relative_deficit_times_n=certified_relative_deficit * audit.row[0],
        actual_relative_deficit_times_n=diagnostic.relative_deficit_times_n,
        certified_lead_times_n=certified_lead_times_n,
        actual_lead_times_n=diagnostic.lead_times_n,
        margin_error_times_n=(certified_relative_deficit - diagnostic.relative_deficit)
        * audit.row[0],
        sites=(
            event.removed_one,
            event.inserted_one,
            diagnostic.minimizer,
            diagnostic.ab_minimizer,
        ),
    )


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


def _best_certificate(
    audit: OrientationRowAudit,
    events: Iterable[AlignmentEvent],
) -> GreenMarginCertificate | None:
    certificates = [green_margin_certificate(audit, event) for event in events]
    if not certificates:
        return None
    return min(certificates, key=_certificate_key)


def _included(event: AlignmentEvent, routes: tuple[str, ...] | None) -> bool:
    if event.route == "ab-rotation":
        return False
    return routes is None or event.route in routes


def run_green_margin_audit(
    row: tuple[int, int],
    *,
    routes: tuple[str, ...] | None = ("residual-defect",),
) -> GreenMarginRow:
    """Return unified Green-margin certificates for selected exact-H2 words."""

    audit, events = iter_alignment_events(row)
    grouped: dict[int, list[AlignmentEvent]] = defaultdict(list)
    for event in events:
        if _included(event, routes):
            grouped[event.record.word_int].append(event)

    words = []
    for word_events in grouped.values():
        first = word_events[0]
        lead_times_n = (audit.ab_record.candidate_min_bits - first.record.candidate_min_bits) * row[
            0
        ]
        words.append(
            GreenMarginWord(
                word_int=first.record.word_int,
                route=first.route,
                lead_times_n=lead_times_n,
                floor_ratio=first.record.floor_ratio,
                event_count=len(word_events),
                certificate=_best_certificate(audit, word_events),
            )
        )

    return GreenMarginRow(
        row=row,
        routes=routes,
        word_count=len(words),
        words=tuple(sorted(words, key=lambda word: (word.lead_times_n, word.word_int))),
    )


def audit_rows(
    rows: Iterable[tuple[int, int]],
    *,
    routes: tuple[str, ...] | None = ("residual-defect",),
) -> tuple[GreenMarginRow, ...]:
    """Return unified Green-margin audits for all requested rows."""

    return tuple(run_green_margin_audit(row, routes=routes) for row in rows)


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return str(value)
    return f"{value:.6g}"


def print_report(
    rows: tuple[GreenMarginRow, ...],
    output: TextIO,
    *,
    top: int,
) -> None:
    """Print a markdown unified Green-margin report."""

    print("# AB H2 Unified Green-Margin Audit", file=output)
    print(file=output)
    print(
        "For each selected exact-H2 word, this report chooses an alignment and "
        "computes the active-set certificate",
        file=output,
    )
    print(file=output)
    print("```math", file=output)
    print(
        r"\text{certified deficit}"
        r"="
        r"\frac{K_{\text{tail}}2^n}{\rho_{\min}(A)}"
        r"\left["
        r"\frac{"
        r"\left(\rho_p+\frac D2\right)"
        r"-K_{\text{bridge}}\left(\rho_q+\frac D2\right)"
        r"}{D}"
        r"\right]"
        r"-\text{AB slack}.",
        file=output,
    )
    print("```", file=output)
    print(file=output)
    print(
        "This is the proposed unifier: bridge impulse margin minus AB-well "
        "slack, transported by the tail product.",
        file=output,
    )
    print(file=output)
    print(
        "| row | routes | words | edge lead*n | certified words | max error*n | bridge classes |",
        file=output,
    )
    print("|---|---|---:|---:|---:|---:|---|", file=output)
    for row in rows:
        bridge_counts = Counter(
            word.certificate.bridge_text for word in row.words if word.certificate is not None
        )
        bridges = ", ".join(f"`{bridge}`:{count}" for bridge, count in bridge_counts.most_common(6))
        routes_text = "all" if row.routes is None else ",".join(row.routes)
        print(
            f"| ({row.row[0]},{row.row[1]}) | `{routes_text}` | "
            f"{row.word_count} | {_fmt(row.edge_lead_times_n)} | "
            f"{row.certified_word_count} | "
            f"{_fmt(row.max_abs_margin_error_times_n)} | {bridges} |",
            file=output,
        )

    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        bridge_groups: dict[str, list[GreenMarginWord]] = defaultdict(list)
        for word in row.words:
            if word.certificate is not None:
                bridge_groups[word.certificate.bridge_text].append(word)

        print(file=output)
        print("### Bridge-Class Envelope", file=output)
        print(file=output)
        print(
            "| bridge | words | min lead*n | max lead*n | coeff range | "
            "max slack*n | first signature | first tail |",
            file=output,
        )
        print("|---|---:|---:|---:|---:|---:|---|---|", file=output)
        for bridge, bridge_words in sorted(
            bridge_groups.items(),
            key=lambda item: (
                min(word.lead_times_n for word in item[1]),
                item[0],
            ),
        )[:top]:
            first_word = min(
                bridge_words,
                key=lambda word: (word.lead_times_n, word.word_int),
            )
            first_certificate = first_word.certificate
            if first_certificate is None:
                continue
            certificates = [
                word.certificate for word in bridge_words if word.certificate is not None
            ]
            max_slack = max(certificate.ab_well_slack_times_n for certificate in certificates)
            coefficient_range = _coefficient_range_text(
                certificate.bridge_gap_coefficient for certificate in certificates
            )
            print(
                f"| `{bridge}` | {len(bridge_words)} | "
                f"{_fmt(min(word.lead_times_n for word in bridge_words))} | "
                f"{_fmt(max(word.lead_times_n for word in bridge_words))} | "
                f"`{coefficient_range}` | "
                f"{_fmt(max_slack)} | "
                f"`{_signature_text(first_certificate.signature)}` | "
                f"`{first_certificate.tail_text}` |",
                file=output,
            )

        print(file=output)
        print("### Leading Words", file=output)
        edge = row.edge_lead_times_n
        print(file=output)
        print(
            "| rank | route | lead*n | cert lead*n | cert/edge | floor | "
            "signature | impulse*n | slack*n | margin*n | actual rel*n | "
            "error*n | bridge | coeff | tail | sites |",
            file=output,
        )
        print(
            "|---:|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---:|---|---|",
            file=output,
        )
        for rank, word in enumerate(row.words[:top], start=1):
            certificate = word.certificate
            if certificate is None:
                continue
            remove, insert, minimizer, ab_minimizer = certificate.sites
            edge_ratio = (
                None if edge is None or edge == 0 else certificate.certified_lead_times_n / edge
            )
            print(
                f"| {rank} | {word.route} | {_fmt(word.lead_times_n)} | "
                f"{_fmt(certificate.certified_lead_times_n)} | "
                f"{_fmt(edge_ratio)} | {_fmt(word.floor_ratio)} | "
                f"`{_signature_text(certificate.signature)}` | "
                f"{_fmt(certificate.impulse_margin_times_n)} | "
                f"{_fmt(certificate.ab_well_slack_times_n)} | "
                f"{_fmt(certificate.certified_relative_deficit_times_n)} | "
                f"{_fmt(certificate.actual_relative_deficit_times_n)} | "
                f"{_fmt(certificate.margin_error_times_n)} | "
                f"`{certificate.bridge_text}` "
                f"({'yes' if certificate.factorized else 'no'}) | "
                f"`{_fraction_text(certificate.bridge_gap_coefficient)}` | "
                f"`{certificate.tail_text}` | "
                f"remove {remove}, insert {insert}, min {minimizer}, "
                f"ABmin {ab_minimizer} |",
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
        "--route",
        action="append",
        help="Route to include. Repeat for multiple routes. Defaults to residual-defect.",
    )
    parser.add_argument("--all-routes", action="store_true")
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_green_margin_audit_20260611.md"),
    )
    args = parser.parse_args()

    if args.top <= 0:
        raise ValueError("top must be positive")
    if args.all_routes:
        routes = None
    else:
        routes = tuple(args.route or ("residual-defect",))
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
