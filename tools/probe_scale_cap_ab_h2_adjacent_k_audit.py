"""Audit adjacent-template transfer products against the lambda bound."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import sys
from dataclasses import dataclass
from math import log2
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_scale_cap_ab_h2_template_classifier import (
    TemplateWitness,
    run_template_classification,
)
from tools.survey_integer_near_cycles import parse_row

_LOG2_THREE = log2(3.0)
_ADJACENT_K_BOUND_FACTOR = 1.0 / 24.0


@dataclass(frozen=True)
class AdjacentKWitness:
    """One adjacent-template H2 witness with transfer-product data."""

    row: tuple[int, int]
    cohort: str
    rank: int
    template: str
    lead_bits: float
    lambda_bits: float
    k_transfer: float
    k_bound: float
    arc_length: int
    arc_ones: int

    @property
    def lead_times_n(self) -> float:
        return self.lead_bits * self.row[0]

    @property
    def k_ratio(self) -> float:
        return self.k_transfer / self.k_bound


@dataclass(frozen=True)
class AdjacentKRow:
    """Adjacent K audit for one row."""

    row: tuple[int, int]
    lambda_bits: float
    max_weighted_cost: float
    witnesses: tuple[AdjacentKWitness, ...]

    @property
    def min_k_ratio(self) -> float | None:
        if not self.witnesses:
            return None
        return min(witness.k_ratio for witness in self.witnesses)


def adjacent_k_bound(lambda_bits: float) -> float:
    """Return the proved adjacent transfer lower bound."""
    return _ADJACENT_K_BOUND_FACTOR * 2.0 ** (-lambda_bits)


def _is_adjacent_template(witness: TemplateWitness) -> bool:
    return witness.template in {"adjacent-zero-local", "adjacent-zero-slack"}


def _adjacent_k_witness(
    row: tuple[int, int],
    witness: TemplateWitness,
) -> AdjacentKWitness:
    lambda_bits = row[0] - row[1] * _LOG2_THREE
    k_transfer = 2.0 ** witness.diagnostic.remove_arc.log2_transfer
    return AdjacentKWitness(
        row=row,
        cohort=witness.cohort,
        rank=witness.rank,
        template=witness.template,
        lead_bits=witness.lead_bits,
        lambda_bits=lambda_bits,
        k_transfer=k_transfer,
        k_bound=adjacent_k_bound(lambda_bits),
        arc_length=witness.diagnostic.remove_arc.length,
        arc_ones=witness.diagnostic.remove_arc.one_count,
    )


def run_adjacent_k_audit(
    row: tuple[int, int],
    *,
    floor_thresholds: tuple[float, ...],
    gap_bits: tuple[float, ...],
    max_weighted_cost: float,
    top: int,
) -> AdjacentKRow:
    """Return adjacent-template K diagnostics for selected H2 witnesses."""
    if top <= 0:
        raise ValueError("top must be positive")
    result = run_template_classification(
        row,
        floor_thresholds=floor_thresholds,
        gap_bits=gap_bits,
        max_weighted_cost=max_weighted_cost,
        top=top,
    )
    witnesses = tuple(
        _adjacent_k_witness(result.row, witness)
        for cohort in result.cohorts
        for witness in cohort.witnesses
        if _is_adjacent_template(witness)
    )
    return AdjacentKRow(
        row=result.row,
        lambda_bits=result.row[0] - result.row[1] * _LOG2_THREE,
        max_weighted_cost=max_weighted_cost,
        witnesses=witnesses,
    )


def _fmt(value: float | int | None) -> str:
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    return f"{value:.6g}"


def print_report(rows: tuple[AdjacentKRow, ...], output: TextIO) -> None:
    """Print a markdown adjacent-K audit report."""
    print("# AB Hamming-2 Adjacent K Audit", file=output)
    print(file=output)
    print(
        "This report compares observed adjacent-template transfer products "
        "against the proved lower bound `K >= 2^-Lambda / 24`.",
        file=output,
    )
    print(file=output)
    print("| row | Lambda | witnesses | min K/bound |", file=output)
    print("|---|---:|---:|---:|", file=output)
    for row in rows:
        print(
            f"| ({row.row[0]},{row.row[1]}) | {_fmt(row.lambda_bits)} | "
            f"{len(row.witnesses)} | {_fmt(row.min_k_ratio)} |",
            file=output,
        )
    for row in rows:
        print(file=output)
        print(f"## Row ({row.row[0]},{row.row[1]})", file=output)
        print(f"weighted cost <= {row.max_weighted_cost:g}", file=output)
        print(file=output)
        print(
            "| cohort | rank | template | lead*n | K | bound | K/bound | arc |",
            file=output,
        )
        print("|---|---:|---|---:|---:|---:|---:|---|", file=output)
        for witness in row.witnesses:
            print(
                f"| {witness.cohort} | {witness.rank} | {witness.template} | "
                f"{_fmt(witness.lead_times_n)} | {_fmt(witness.k_transfer)} | "
                f"{_fmt(witness.k_bound)} | {_fmt(witness.k_ratio)} | "
                f"L={witness.arc_length},1s={witness.arc_ones} |",
                file=output,
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", metavar="N,U", required=True)
    parser.add_argument("--threshold", type=float, action="append", default=None)
    parser.add_argument("--gap-bit", type=float, action="append", default=None)
    parser.add_argument("--max-weighted-cost", type=float, default=0.35)
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    rows = tuple(
        run_adjacent_k_audit(
            parse_row(row),
            floor_thresholds=tuple(args.threshold or (0.9, 0.95)),
            gap_bits=tuple(args.gap_bit or (8.0,)),
            max_weighted_cost=args.max_weighted_cost,
            top=args.top,
        )
        for row in args.rows
    )
    handle_context = (
        args.output.open("w", encoding="utf-8")
        if args.output
        else contextlib.nullcontext()
    )
    with handle_context as handle:
        print_report(rows, output=handle or sys.stdout)
    if args.output is not None:
        print(f"wrote report: {args.output}")


if __name__ == "__main__":
    main()
