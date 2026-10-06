"""Analyze candidate decomposition lemmas for integer-itinerary diagnostics.

Input is one or more CSV files produced by
``probe_integer_itinerary_diagnostics.py``.  The analyzer tests the proposed
two-step bridge:

1. low quotient spread forces mass delay;
2. low mass delay cannot coexist with high floor and low Green loss.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path


@dataclass(frozen=True)
class DiagnosticRow:
    """One row from an integer-itinerary diagnostic CSV."""

    source: Path
    length: int
    odd_steps: int
    cap_bits: int
    start: int
    floor: float
    return_bits: float
    green_loss: float
    well_distance: float
    mass_delay: float
    max_arc_sigma: float
    max_prefix_excess: float
    min_prefix_excess: float
    quotient_spread: float


@dataclass(frozen=True)
class GateResult:
    """Summary of one implication gate."""

    name: str
    antecedent_count: int
    counterexample_count: int
    best_counterexample: DiagnosticRow | None


def parse_float(text: str) -> float:
    """Parse a float, including empty fields as NaN."""
    return float("nan") if text == "" else float(text)


def read_rows(paths: tuple[Path, ...]) -> tuple[DiagnosticRow, ...]:
    """Read diagnostic rows from CSV files."""
    rows: list[DiagnosticRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for item in reader:
                rows.append(
                    DiagnosticRow(
                        source=path,
                        length=int(item["length"]),
                        odd_steps=int(item["odd_steps"]),
                        cap_bits=int(item["cap_bits"]),
                        start=int(item["start"]),
                        floor=parse_float(item["floor"]),
                        return_bits=parse_float(item["return_bits"]),
                        green_loss=parse_float(item["green_floor_loss_bits"]),
                        well_distance=parse_float(item.get("green_well_distance_fraction", "")),
                        mass_delay=parse_float(item["mass_delay"]),
                        max_arc_sigma=parse_float(item["max_arc_sigma_error"]),
                        max_prefix_excess=parse_float(item["max_prefix_excess"]),
                        min_prefix_excess=parse_float(item["min_prefix_excess"]),
                        quotient_spread=parse_float(item["quotient_spread_bits"]),
                    )
                )
    return tuple(rows)


def finite_rows(rows: tuple[DiagnosticRow, ...]) -> tuple[DiagnosticRow, ...]:
    """Return rows whose primary diagnostics are finite."""
    return tuple(
        row
        for row in rows
        if all(
            isfinite(value)
            for value in (
                row.floor,
                row.green_loss,
                row.well_distance,
                row.mass_delay,
                row.max_arc_sigma,
                row.max_prefix_excess,
                row.min_prefix_excess,
                row.quotient_spread,
            )
        )
    )


def best_by_floor(rows: tuple[DiagnosticRow, ...]) -> DiagnosticRow | None:
    """Return highest-floor row, breaking ties by return bits."""
    if not rows:
        return None
    return max(rows, key=lambda row: (row.floor, row.return_bits))


def gate_result(
    *,
    name: str,
    rows: tuple[DiagnosticRow, ...],
    antecedent,
    consequent,
) -> GateResult:
    """Evaluate one implication over rows."""
    selected = tuple(row for row in rows if antecedent(row))
    counterexamples = tuple(row for row in selected if not consequent(row))
    return GateResult(
        name=name,
        antecedent_count=len(selected),
        counterexample_count=len(counterexamples),
        best_counterexample=best_by_floor(counterexamples),
    )


def fmt(value: float) -> str:
    """Format compact finite float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def print_gate_result(result: GateResult) -> None:
    """Print one gate result as Markdown."""
    row = result.best_counterexample
    if row is None:
        print(f"| {result.name} | {result.antecedent_count} | 0 | - | - | - | - | - |")
        return
    print(
        f"| {result.name} | {result.antecedent_count} | {result.counterexample_count} | "
        f"`({row.length},{row.odd_steps})` B={row.cap_bits} start={row.start} | "
        f"{fmt(row.floor)} | {fmt(row.green_loss)} | {fmt(row.well_distance)} | "
        f"{fmt(row.mass_delay)} | {fmt(row.max_arc_sigma)} | {fmt(row.quotient_spread)} |"
    )


def main() -> None:
    """Run decomposition analysis."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--quotient-spread-gate", type=float, default=5.0)
    parser.add_argument("--mass-delay-gate", type=float, default=0.27)
    parser.add_argument("--floor-gate", type=float, default=0.5)
    parser.add_argument("--green-gate", type=float, default=1.0)
    parser.add_argument("--well-distance-gate", type=float, default=0.05)
    parser.add_argument("--parity-sigma-gate", type=float, default=1.0)
    args = parser.parse_args()

    rows = finite_rows(read_rows(tuple(args.csv)))
    print("# Integer-Itinerary Decomposition Analysis")
    print()
    print(f"Rows analyzed: `{len(rows)}`")
    print()
    print("Gates:")
    print()
    print(f"- quotient spread <= `{args.quotient_spread_gate}`")
    print(f"- mass delay <= `{args.mass_delay_gate}`")
    print(f"- floor >= `{args.floor_gate}`")
    print(f"- Green <= `{args.green_gate}`")
    print(f"- Green well distance <= `{args.well_distance_gate}`")
    print(f"- parity arc sigma <= `{args.parity_sigma_gate}`")
    print()

    results = (
        gate_result(
            name="low quotient spread => high mass delay",
            rows=rows,
            antecedent=lambda row: row.quotient_spread <= args.quotient_spread_gate,
            consequent=lambda row: row.mass_delay > args.mass_delay_gate,
        ),
        gate_result(
            name="low mass delay => floor/Green damage",
            rows=rows,
            antecedent=lambda row: row.mass_delay <= args.mass_delay_gate,
            consequent=lambda row: row.floor < args.floor_gate or row.green_loss > args.green_gate,
        ),
        gate_result(
            name="low quotient spread + low mass delay => floor/Green damage",
            rows=rows,
            antecedent=lambda row: (
                row.quotient_spread <= args.quotient_spread_gate
                and row.mass_delay <= args.mass_delay_gate
            ),
            consequent=lambda row: row.floor < args.floor_gate or row.green_loss > args.green_gate,
        ),
        gate_result(
            name="low parity fluctuation => floor/Green damage",
            rows=rows,
            antecedent=lambda row: row.max_arc_sigma <= args.parity_sigma_gate,
            consequent=lambda row: row.floor < args.floor_gate or row.green_loss > args.green_gate,
        ),
        gate_result(
            name="low parity fluctuation => phase/floor/Green damage",
            rows=rows,
            antecedent=lambda row: row.max_arc_sigma <= args.parity_sigma_gate,
            consequent=lambda row: (
                row.floor < args.floor_gate
                or row.green_loss > args.green_gate
                or row.well_distance > args.well_distance_gate
            ),
        ),
        gate_result(
            name="low parity fluctuation => active-well displacement",
            rows=rows,
            antecedent=lambda row: row.max_arc_sigma <= args.parity_sigma_gate,
            consequent=lambda row: row.well_distance > args.well_distance_gate,
        ),
        gate_result(
            name="low parity + low spread + low delay => floor/Green damage",
            rows=rows,
            antecedent=lambda row: (
                row.max_arc_sigma <= args.parity_sigma_gate
                and row.quotient_spread <= args.quotient_spread_gate
                and row.mass_delay <= args.mass_delay_gate
            ),
            consequent=lambda row: row.floor < args.floor_gate or row.green_loss > args.green_gate,
        ),
        gate_result(
            name="full dangerous cell empty",
            rows=rows,
            antecedent=lambda row: (
                row.quotient_spread <= args.quotient_spread_gate
                and row.mass_delay <= args.mass_delay_gate
                and row.max_arc_sigma <= args.parity_sigma_gate
                and row.floor >= args.floor_gate
                and row.green_loss <= args.green_gate
            ),
            consequent=lambda _row: False,
        ),
    )

    print(
        "| implication | antecedent | counterexamples | best counterexample | "
        "floor | Green | well dist | delay | arc sigma | q spread |"
    )
    print("|---|---:|---:|---|---:|---:|---:|---:|---:|---:|")
    for result in results:
        print_gate_result(result)


if __name__ == "__main__":
    main()
