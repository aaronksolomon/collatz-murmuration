"""Audit residual-H2 tail transfers against the AB product bound."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from math import log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_scale_cap_ab_h2_orientation_audit import (
    DEFAULT_ROWS,
    OrientationRowAudit,
    SignatureStats,
    _green_for_event,
    iter_alignment_events,
    residual_green_factor,
)
from tools.survey_integer_near_cycles import parse_row

_LOG2_THREE = log2(3.0)
_LOG2_TWENTY_FOUR = log2(24.0)


@dataclass(frozen=True)
class ResidualTailWitness:
    """One residual signature-best event with tail-transfer data."""

    row: tuple[int, int]
    signature: tuple[str, str, str, str, str]
    lead_times_n: float
    relative_deficit_times_n: float
    ab_well_slack_times_n: float
    tail_length: int
    tail_ones: int
    tail_transfer: float
    lambda_bits: float
    tail_lambda_bits: float
    tail_bound: float
    bound_ratio: float
    bridge_length: int
    bridge_ones: int
    bridge_transfer: float
    rho_over_bridge: float
    inserted_in_tail: bool
    tail_boost_over_ab: float

    @property
    def tail_lambda_excess(self) -> float:
        return self.tail_lambda_bits - self.lambda_bits

    @property
    def zero_slack(self) -> bool:
        return abs(self.ab_well_slack_times_n) < 1e-12


@dataclass(frozen=True)
class ResidualTailRow:
    """Residual tail-transfer audit for one row."""

    row: tuple[int, int]
    lambda_bits: float
    residual_signature_count: int
    witnesses: tuple[ResidualTailWitness, ...]

    @property
    def best_witness(self) -> ResidualTailWitness | None:
        return self.witnesses[0] if self.witnesses else None

    @property
    def min_bound_ratio(self) -> float | None:
        if not self.witnesses:
            return None
        return min(witness.bound_ratio for witness in self.witnesses)

    @property
    def min_zero_slack_bound_ratio(self) -> float | None:
        zero_slack = [witness.bound_ratio for witness in self.witnesses if witness.zero_slack]
        return min(zero_slack) if zero_slack else None

    @property
    def max_tail_lambda_excess(self) -> float | None:
        if not self.witnesses:
            return None
        return max(witness.tail_lambda_excess for witness in self.witnesses)


def residual_tail_bound(lambda_bits: float) -> float:
    """Return the adjacent-product lower bound used for residual tails."""

    return 2.0 ** (-lambda_bits) / 24.0


def tail_lambda_bits(length: int, ones: int) -> float:
    """Return ``-log2(K)`` for an arc with transfer ``K=3^ones/2^length``."""

    return length - ones * _LOG2_THREE


def _lambda_bits(row: tuple[int, int]) -> float:
    return row[0] - row[1] * _LOG2_THREE


def cyclic_arc_contains(
    *,
    length: int,
    start: int,
    end: int,
    index: int,
) -> bool:
    """Return whether ``index`` lies in the cyclic half-open arc ``[start,end)``."""

    if length <= 0:
        raise ValueError("length must be positive")
    current = start % length
    target = end % length
    normalized_index = index % length
    while current != target:
        if current == normalized_index:
            return True
        current = (current + 1) % length
    return False


def _residual_stats(audit: OrientationRowAudit) -> tuple[SignatureStats, ...]:
    return tuple(stat for stat in audit.signature_stats if stat.signature[0] == "residual-defect")


def _tail_witness(
    audit: OrientationRowAudit,
    stat: SignatureStats,
) -> ResidualTailWitness:
    diagnostic = _green_for_event(audit, stat.best_event)
    factor = residual_green_factor(audit, stat.best_event, diagnostic)
    lambda_bits = _lambda_bits(audit.row)
    tail_lambda = tail_lambda_bits(factor.tail_length, factor.tail_ones)
    bound = residual_tail_bound(lambda_bits)
    inserted_in_tail = cyclic_arc_contains(
        length=audit.row[0],
        start=stat.best_event.removed_one + 1,
        end=diagnostic.minimizer,
        index=stat.best_event.inserted_one,
    )
    return ResidualTailWitness(
        row=audit.row,
        signature=stat.signature,
        lead_times_n=stat.lead_times_n,
        relative_deficit_times_n=diagnostic.relative_deficit_times_n,
        ab_well_slack_times_n=diagnostic.ab_well_slack_times_n,
        tail_length=factor.tail_length,
        tail_ones=factor.tail_ones,
        tail_transfer=factor.tail_transfer,
        lambda_bits=lambda_bits,
        tail_lambda_bits=tail_lambda,
        tail_bound=bound,
        bound_ratio=factor.tail_transfer / bound,
        bridge_length=factor.bridge_length,
        bridge_ones=factor.bridge_ones,
        bridge_transfer=factor.bridge_transfer,
        rho_over_bridge=factor.rho_over_bridge,
        inserted_in_tail=inserted_in_tail,
        tail_boost_over_ab=3.0 if inserted_in_tail else 1.0,
    )


def run_residual_tail_audit(row: tuple[int, int]) -> ResidualTailRow:
    """Return residual-H2 signature-best tail-transfer diagnostics for one row."""

    audit, _events = iter_alignment_events(row)
    witnesses = tuple(_tail_witness(audit, stat) for stat in _residual_stats(audit))
    return ResidualTailRow(
        row=row,
        lambda_bits=_lambda_bits(row),
        residual_signature_count=len(witnesses),
        witnesses=witnesses,
    )


def audit_rows(rows: Iterable[tuple[int, int]]) -> tuple[ResidualTailRow, ...]:
    """Return residual tail audits for all requested rows."""

    return tuple(run_residual_tail_audit(row) for row in rows)


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def print_report(
    rows: tuple[ResidualTailRow, ...],
    output: TextIO,
    *,
    top: int,
) -> None:
    """Print a markdown residual-tail audit report."""

    print("# AB H2 Residual Tail-Transfer Audit", file=output)
    print(file=output)
    print(
        "This report checks true residual H2 signature-best events against the "
        "same product lower bound used by the adjacent template:",
        file=output,
    )
    print(file=output)
    print("```math", file=output)
    print(r"K_{\text{tail}}\ge \frac{2^{-\Lambda}}{24}.", file=output)
    print("```", file=output)
    print(file=output)
    print(
        "Equivalently, for a tail arc of length `L` with `a` one-bits, "
        "`tail_lambda - Lambda <= log2(24)`.",
        file=output,
    )
    print(file=output)
    print(
        "| row | Lambda | residual sigs | best lead*n | min K/bound | "
        "min zero-slack K/bound | max tail excess |",
        file=output,
    )
    print("|---|---:|---:|---:|---:|---:|---:|", file=output)
    for row in rows:
        best = row.best_witness
        print(
            f"| ({row.row[0]},{row.row[1]}) | {_fmt(row.lambda_bits)} | "
            f"{row.residual_signature_count} | "
            f"{_fmt(None if best is None else best.lead_times_n)} | "
            f"{_fmt(row.min_bound_ratio)} | "
            f"{_fmt(row.min_zero_slack_bound_ratio)} | "
            f"{_fmt(row.max_tail_lambda_excess)} |",
            file=output,
        )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(file=output)
        print(
            "| route | delta | deleted | insert ctx | defects | lead*n | rel def*n | "
            "AB slack*n | tail | K | K/bound | tail excess | boost | bridge | rho/K |",
            file=output,
        )
        print(
            "|---|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|---:|",
            file=output,
        )
        for witness in row.witnesses[:top]:
            route, delta, deleted, insert_context, defects = witness.signature
            print(
                f"| {route} | {delta} | {deleted} | {insert_context} | {defects} | "
                f"{_fmt(witness.lead_times_n)} | "
                f"{_fmt(witness.relative_deficit_times_n)} | "
                f"{_fmt(witness.ab_well_slack_times_n)} | "
                f"L={witness.tail_length},1s={witness.tail_ones} | "
                f"{_fmt(witness.tail_transfer)} | "
                f"{_fmt(witness.bound_ratio)} | "
                f"{_fmt(witness.tail_lambda_excess)} | "
                f"{_fmt(witness.tail_boost_over_ab)} | "
                f"L={witness.bridge_length},1s={witness.bridge_ones},"
                f"K={_fmt(witness.bridge_transfer)} | "
                f"{_fmt(witness.rho_over_bridge)} |",
                file=output,
            )
    print(file=output)
    print(
        f"Reference: `log2(24) = {_LOG2_TWENTY_FOUR:.6g}`.  Values in the "
        "`max tail excess` column below this threshold satisfy the product bound.",
        file=output,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working_data/scale_cap_ab_h2_residual_tail_audit_20260611.md"),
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
