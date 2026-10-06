"""Audit local phase templates for positive-slack AB H2 records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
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
from tools.probe_scale_cap_ab_h2_active_envelope_audit import _active_record
from tools.probe_scale_cap_ab_h2_positive_slack_debit_audit import (
    PositiveSlackDebitRecord,
    _best_records,
    _debit_record,
)

DEFAULT_ROWS: tuple[tuple[int, int], ...] = (
    (12, 7),
    (20, 12),
    (23, 14),
    (24, 14),
    (27, 17),
    (32, 20),
    (40, 24),
    (48, 30),
)


@dataclass(frozen=True)
class PositiveSlackPhaseRecord:
    """One distinct local phase template among positive-slack H2 records."""

    row: tuple[int, int]
    rank: int
    debit: PositiveSlackDebitRecord
    ab_min_to_removed_arc: tuple[int, ...]
    removed_successor_to_min_arc: tuple[int, ...]

    @property
    def edge_margin_ratio(self) -> Fraction:
        return self.debit.edge_margin_ratio

    @property
    def bridge_text(self) -> str:
        return self.debit.active.bridge_text

    @property
    def tail_text(self) -> str:
        return self.debit.active.tail_text

    @property
    def min_to_removed_text(self) -> str:
        return _bits_text(self.ab_min_to_removed_arc)

    @property
    def removed_successor_to_min_text(self) -> str:
        return _bits_text(self.removed_successor_to_min_arc)


@dataclass(frozen=True)
class TailEmptyArcFormula:
    """Symbolic cancellation margin for a tail-empty right-adjacent arc."""

    arc_bits: tuple[int, ...]
    transfer: Fraction
    forcing: Fraction
    ns_coefficient: Fraction
    n_power_coefficient: Fraction
    u_power_coefficient: Fraction


def _arc(bits: tuple[int, ...], start: int, end: int) -> tuple[int, ...]:
    """Return the inclusive cyclic arc from start to end."""

    length = len(bits)
    index = start % length
    out = []
    while True:
        out.append(bits[index])
        if index == end % length:
            return tuple(out)
        index = (index + 1) % length
        if len(out) > length:
            raise ValueError("cyclic arc did not terminate")


def _bits_text(bits: tuple[int, ...]) -> str:
    if not bits:
        return "empty"
    return "".join(str(bit) for bit in bits)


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


def tail_empty_arc_formula(arc_bits: tuple[int, ...]) -> TailEmptyArcFormula:
    """Return the tail-empty cancellation formula for an AB trough arc.

    If `arc_bits` carries the AB minimum to the removed one and
    $S=S(a,b)$ is the upper-mechanical trough sum, this returns coefficients
    for

    ```text
    margin = c_NS 2^n S + c_N 2^n + c_U 3^u.
    ```
    """

    transfer = Fraction(1)
    forcing = Fraction(0)
    for bit in arc_bits:
        bit_transfer = Fraction(3, 2) if bit else Fraction(1, 2)
        transfer = bit_transfer * transfer
        forcing = bit_transfer * forcing + Fraction(1, 4)

    rho_min = {
        "NS": Fraction(2, 3),
        "N": Fraction(1),
        "U": Fraction(-1, 3),
    }
    shifted_min = {
        "NS": Fraction(2, 3),
        "N": Fraction(3, 2),
        "U": Fraction(-5, 6),
    }
    rho_p = {key: transfer * value for key, value in shifted_min.items()}
    rho_p["N"] += forcing - Fraction(1, 2)
    rho_p["U"] -= forcing - Fraction(1, 2)

    margin = dict(rho_min)
    for key, value in rho_p.items():
        margin[key] -= value / 2
    margin["U"] -= Fraction(1, 6)
    return TailEmptyArcFormula(
        arc_bits=arc_bits,
        transfer=transfer,
        forcing=forcing,
        ns_coefficient=margin["NS"],
        n_power_coefficient=margin["N"],
        u_power_coefficient=margin["U"],
    )


def _phase_key(record: PositiveSlackPhaseRecord) -> tuple[object, ...]:
    return (
        record.debit.active.signature,
        record.debit.active.bridge_bits,
        record.debit.active.tail_bits,
        record.ab_min_to_removed_arc,
        record.removed_successor_to_min_arc,
        record.debit.tail_empty_right_adjacent,
    )


def positive_slack_phase_records(
    row: tuple[int, int],
    *,
    limit: int = 8,
) -> tuple[PositiveSlackPhaseRecord, ...]:
    """Return the first distinct positive-slack phase templates for one row."""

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

    records = []
    for _word_events, event, certificate in selected:
        debit = _debit_record(
            row=row,
            audit=audit,
            event=event,
            certificate=certificate,
            edge_record=edge_record,
            edge_lead_times_n=edge_lead_times_n,
        )
        if debit is None:
            continue

        aligned_ab = cyclic_rotations(audit.ab_word)[event.shift]
        removed, _inserted, minimizer, ab_minimizer = debit.active.sites
        records.append(
            PositiveSlackPhaseRecord(
                row=row,
                rank=0,
                debit=debit,
                ab_min_to_removed_arc=_arc(aligned_ab, ab_minimizer + 1, removed),
                removed_successor_to_min_arc=_arc(aligned_ab, removed + 1, minimizer),
            )
        )

    records.sort(
        key=lambda item: (
            item.debit.active.combined_numerator_margin,
            len(item.ab_min_to_removed_arc),
            len(item.removed_successor_to_min_arc),
            item.debit.active.signature,
            item.debit.active.bridge_bits,
            item.debit.active.tail_bits,
        )
    )
    distinct = []
    seen = set()
    for record in records:
        key = _phase_key(record)
        if key in seen:
            continue
        seen.add(key)
        distinct.append(
            PositiveSlackPhaseRecord(
                row=record.row,
                rank=len(distinct) + 1,
                debit=record.debit,
                ab_min_to_removed_arc=record.ab_min_to_removed_arc,
                removed_successor_to_min_arc=record.removed_successor_to_min_arc,
            )
        )
        if len(distinct) >= limit:
            break
    return tuple(distinct)


def audit_rows(
    rows: Iterable[tuple[int, int]],
    *,
    limit: int = 8,
) -> tuple[tuple[int, int, tuple[PositiveSlackPhaseRecord, ...]], ...]:
    """Return distinct positive-slack phase templates for requested rows."""

    return tuple((row[0], row[1], positive_slack_phase_records(row, limit=limit)) for row in rows)


def print_report(
    rows: tuple[tuple[int, int, tuple[PositiveSlackPhaseRecord, ...]], ...],
    output: TextIO,
) -> None:
    """Print a markdown report for local positive-slack phase templates."""

    print("# AB H2 Positive-Slack Phase Audit", file=output)
    print(file=output)
    print(
        "This audit lists the first distinct positive-slack local templates by "
        "combined active margin.",
        file=output,
    )
    print(
        "`min->p` is the inclusive AB arc from the AB minimizer successor to the "
        "removed one. `p+1->s` is the inclusive arc from the removed successor to "
        "the active minimizer.",
        file=output,
    )
    print(file=output)

    for n, u, records in rows:
        print(f"## Row ({n},{u})", file=output)
        print(file=output)
        print(
            "| rank | margin/edge | signature | bridge | tail | min->p | p+1->s | "
            "tail-empty RA | formula exact | impulse/edge | slack/edge | sites |",
            file=output,
        )
        print("|---:|---:|---|---|---|---|---|---:|---:|---:|---:|---|", file=output)
        for record in records:
            debit = record.debit
            print(
                f"| {record.rank} | "
                f"`{_fraction_text(debit.edge_margin_ratio)}` | "
                f"`{_signature_text(debit.active.signature)}` | "
                f"`{debit.active.bridge_text or 'empty'}` | "
                f"`{debit.active.tail_text or 'empty'}` | "
                f"`{record.min_to_removed_text}` | "
                f"`{record.removed_successor_to_min_text}` | "
                f"{debit.tail_empty_right_adjacent} | "
                f"{debit.tail_empty_formula_exact} | "
                f"`{_fraction_text(debit.impulse_edge_ratio)}` | "
                f"`{_fraction_text(debit.slack_edge_ratio)}` | "
                f"`{debit.active.sites}` |",
                file=output,
            )
        print(file=output)


def _parse_row(text: str) -> tuple[int, int]:
    try:
        n_text, u_text = text.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=_parse_row)
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_positive_slack_phase_audit_20260611.md"),
    )
    args = parser.parse_args()

    rows = tuple(args.row) if args.row else DEFAULT_ROWS
    handle_context = (
        args.output.open("w", encoding="utf-8") if args.output else contextlib.nullcontext()
    )
    with handle_context as output:
        print_report(audit_rows(rows, limit=args.limit), output)
    if args.output:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
