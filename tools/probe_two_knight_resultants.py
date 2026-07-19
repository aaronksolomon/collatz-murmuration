#!/usr/bin/env python3
"""Exhaust legal two-Knight-interval complementary resultants.

For each coprime positive-denominator AB row, the probe enumerates every union
of exactly two maximal Knight intervals.  It records the raw complementary
resultant gcd, its intersection with the row modulus, and the exact Knight
residue separately.  This distinction isolates modulus-relevant root
switching from resultant factors that are coprime to ``D``.

Rows stream to CSV as workers finish.  Witnesses stream to JSONL, while a
progress checkpoint and Markdown summary are refreshed after every row.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator

import sympy as sp

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import knight_unit  # noqa: E402

X = sp.symbols("x")

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "cap_count",
    "max_common_gcd",
    "max_common_ratio",
    "max_common_intervals",
    "max_common_terms",
    "max_common_with_D",
    "max_knight_gcd",
    "max_modulus_switch_factor",
    "raw_overcount_count",
    "modulus_switch_count",
    "size_failure_count",
    "criterion_false_positive_count",
    "elapsed_seconds",
)


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int
    z: int
    denominator: int


@dataclass(frozen=True)
class CapMetrics:
    intervals: tuple[tuple[int, int], tuple[int, int]]
    terms: tuple[tuple[int, int], ...]
    resultant_two: int
    resultant_three: int
    common_gcd: int
    common_with_denominator: int
    knight_residue: int
    knight_gcd: int
    modulus_switch_factor: int


@dataclass(frozen=True)
class RowResult:
    n: int
    u: int
    z: int
    denominator: int
    cap_count: int
    max_common_gcd: int
    max_common_ratio: str
    max_common_intervals: tuple[tuple[int, int], tuple[int, int]]
    max_common_terms: tuple[tuple[int, int], ...]
    max_common_with_D: int
    max_knight_gcd: int
    max_modulus_switch_factor: int
    raw_overcount_count: int
    modulus_switch_count: int
    size_failure_count: int
    criterion_false_positive_count: int
    elapsed_seconds: float
    witnesses: tuple[dict[str, object], ...]


def valid_rows(n_min: int, n_max: int) -> tuple[RowSpec, ...]:
    """Return all eligible coprime AB rows in the declared length range."""
    rows: list[RowSpec] = []
    for n in range(n_min, n_max + 1):
        for u in range(1, n):
            z = n - u
            denominator = (1 << n) - 3**u
            if z >= 4 and z <= u < 2 * z and math.gcd(n, u) == 1 and denominator > 0:
                rows.append(RowSpec(n=n, u=u, z=z, denominator=denominator))
    return tuple(rows)


def two_intervals(
    max_rank: int,
) -> Iterator[tuple[tuple[int, int], tuple[int, int]]]:
    """Yield every union of two maximal intervals in ``1..max_rank``."""
    for a1 in range(1, max_rank + 1):
        for b1 in range(a1, max_rank + 1):
            for a2 in range(b1 + 2, max_rank + 1):
                for b2 in range(a2, max_rank + 1):
                    yield ((a1, b1), (a2, b2))


def cap_terms(
    intervals: tuple[tuple[int, int], tuple[int, int]],
) -> tuple[tuple[int, int], ...]:
    """Return the sparse coefficient terms of the R51 cap polynomial."""
    degree = intervals[-1][1] + 1
    coefficients: dict[int, int] = {degree: 1}
    for start, end in intervals:
        coefficients[degree - start] = coefficients.get(degree - start, 0) - 1
        coefficients[degree - end - 1] = coefficients.get(degree - end - 1, 0) + 1
    return tuple(sorted((exponent, coefficient) for exponent, coefficient in coefficients.items() if coefficient))


def evaluate_terms_mod(terms: tuple[tuple[int, int], ...], unit: int, modulus: int) -> int:
    """Evaluate sparse integer terms at ``unit`` modulo ``modulus``."""
    return sum(coefficient * pow(unit, exponent, modulus) for exponent, coefficient in terms) % modulus


def cap_metrics(
    row: RowSpec,
    intervals: tuple[tuple[int, int], tuple[int, int]],
    unit: int,
) -> CapMetrics:
    """Return exact complementary and Knight metrics for one cap."""
    terms = cap_terms(intervals)
    polynomial = sum(coefficient * X**exponent for exponent, coefficient in terms)
    resultant_two = abs(int(sp.resultant(polynomial, X**row.u - 2, X)))
    resultant_three = abs(int(sp.resultant(polynomial, X**row.n - 3, X)))
    common = math.gcd(resultant_two, resultant_three)
    common_with_denominator = math.gcd(row.denominator, common)
    knight_residue = evaluate_terms_mod(terms, unit, row.denominator)
    knight_gcd = math.gcd(row.denominator, knight_residue)
    if common_with_denominator % knight_gcd:
        raise ArithmeticError("Knight gcd must divide both complementary resultants")
    return CapMetrics(
        intervals=intervals,
        terms=terms,
        resultant_two=resultant_two,
        resultant_three=resultant_three,
        common_gcd=common,
        common_with_denominator=common_with_denominator,
        knight_residue=knight_residue,
        knight_gcd=knight_gcd,
        modulus_switch_factor=common_with_denominator // knight_gcd,
    )


def _witness(kind: str, row: RowSpec, metrics: CapMetrics) -> dict[str, object]:
    return {
        "kind": kind,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "intervals": metrics.intervals,
        "terms": metrics.terms,
        "resultant_two": metrics.resultant_two,
        "resultant_three": metrics.resultant_three,
        "common_gcd": metrics.common_gcd,
        "common_with_denominator": metrics.common_with_denominator,
        "knight_residue": metrics.knight_residue,
        "knight_gcd": metrics.knight_gcd,
        "modulus_switch_factor": metrics.modulus_switch_factor,
    }


def scan_row(row: RowSpec) -> RowResult:
    """Exhaust every legal two-interval cap in one row."""
    started = time.perf_counter()
    unit = knight_unit(row.n, row.u, row.denominator)
    count = 0
    max_metrics: CapMetrics | None = None
    max_common_with_denominator = 0
    max_knight_gcd = 0
    max_modulus_switch_factor = 0
    raw_overcount_count = 0
    modulus_switch_count = 0
    size_failure_count = 0
    criterion_false_positive_count = 0
    witnesses: list[dict[str, object]] = []
    for intervals in two_intervals(row.z - 1):
        metrics = cap_metrics(row, intervals, unit)
        count += 1
        if max_metrics is None or metrics.common_gcd > max_metrics.common_gcd:
            max_metrics = metrics
        max_common_with_denominator = max(max_common_with_denominator, metrics.common_with_denominator)
        max_knight_gcd = max(max_knight_gcd, metrics.knight_gcd)
        max_modulus_switch_factor = max(max_modulus_switch_factor, metrics.modulus_switch_factor)
        if metrics.common_gcd > metrics.knight_gcd:
            raw_overcount_count += 1
        if metrics.modulus_switch_factor > 1:
            modulus_switch_count += 1
            witnesses.append(_witness("modulus_root_switch", row, metrics))
        if metrics.common_gcd >= row.denominator:
            size_failure_count += 1
            witnesses.append(_witness("size_failure", row, metrics))
        if metrics.common_gcd % row.denominator == 0 and metrics.knight_residue:
            criterion_false_positive_count += 1
            witnesses.append(_witness("criterion_false_positive", row, metrics))
    expected = math.comb(row.z, 4)
    if count != expected:
        raise ArithmeticError(f"row {(row.n, row.u)} counted {count}, expected {expected}")
    if max_metrics is None:
        raise ArithmeticError("eligible row produced no two-interval caps")
    return RowResult(
        n=row.n,
        u=row.u,
        z=row.z,
        denominator=row.denominator,
        cap_count=count,
        max_common_gcd=max_metrics.common_gcd,
        max_common_ratio=f"{max_metrics.common_gcd / row.denominator:.17g}",
        max_common_intervals=max_metrics.intervals,
        max_common_terms=max_metrics.terms,
        max_common_with_D=max_common_with_denominator,
        max_knight_gcd=max_knight_gcd,
        max_modulus_switch_factor=max_modulus_switch_factor,
        raw_overcount_count=raw_overcount_count,
        modulus_switch_count=modulus_switch_count,
        size_failure_count=size_failure_count,
        criterion_false_positive_count=criterion_false_positive_count,
        elapsed_seconds=time.perf_counter() - started,
        witnesses=tuple(witnesses),
    )


def _row_dict(result: RowResult) -> dict[str, object]:
    payload = asdict(result)
    payload.pop("witnesses")
    payload["max_common_intervals"] = json.dumps(result.max_common_intervals)
    payload["max_common_terms"] = json.dumps(result.max_common_terms)
    return payload


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def _write_summary(
    path: Path,
    *,
    status: str,
    rows_completed: int,
    rows_total: int,
    caps_completed: int,
    totals: dict[str, int],
    global_max: dict[str, object] | None,
    args: argparse.Namespace,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Two-Knight-Interval Complementary-Resultant Census\n\n"
        f"Status: {status} exact finite census.\n\n"
        f"- rows completed: `{rows_completed}/{rows_total}`\n"
        f"- caps completed: `{caps_completed}`\n"
        f"- totals: `{json.dumps(totals, sort_keys=True)}`\n"
        f"- largest raw complementary gcd ratio: "
        f"`{json.dumps(global_max, sort_keys=True) if global_max else ''}`\n"
        f"- row summaries: `{args.output}`\n"
        f"- witness ledger: `{args.witness_output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command arguments: `{json.dumps(vars_for_json(args), sort_keys=True)}`\n\n"
        "All resultants, gcds, and Knight evaluations use exact integer "
        "arithmetic. Raw complementary factors are separated from their "
        "intersection with $D$; no claim is made beyond the declared rows and "
        "legal two-interval caps.\n"
    )


def run(args: argparse.Namespace) -> None:
    rows = valid_rows(args.n_min, args.n_max)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.witness_output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    rows_completed = 0
    caps_completed = 0
    caps_expected = sum(math.comb(row.z, 4) for row in rows)
    totals = {
        "raw_overcount_count": 0,
        "modulus_switch_count": 0,
        "size_failure_count": 0,
        "criterion_false_positive_count": 0,
    }
    global_max: dict[str, object] | None = None
    with (
        args.output.open("w", newline="") as output_handle,
        args.witness_output.open("w") as witness_handle,
        ProcessPoolExecutor(max_workers=args.workers) as executor,
    ):
        writer = csv.DictWriter(output_handle, fieldnames=ROW_FIELDS)
        writer.writeheader()
        output_handle.flush()
        initial_progress = {
            "status": "running",
            "rows_completed": 0,
            "rows_total": len(rows),
            "caps_completed": 0,
            "caps_expected": caps_expected,
            "totals": totals,
            "global_max": global_max,
            "arguments": vars_for_json(args),
        }
        _write_json(args.progress, initial_progress)
        _write_summary(
            args.summary,
            status="running",
            rows_completed=0,
            rows_total=len(rows),
            caps_completed=0,
            totals=totals,
            global_max=global_max,
            args=args,
        )
        pending = {executor.submit(scan_row, row): row for row in rows}
        while pending:
            done, pending = wait(pending, timeout=3, return_when=FIRST_COMPLETED)
            if not done:
                progress = {
                    "status": "running",
                    "rows_completed": rows_completed,
                    "rows_total": len(rows),
                    "caps_completed": caps_completed,
                    "caps_expected": caps_expected,
                    "pending_rows": len(pending),
                    "totals": totals,
                    "global_max": global_max,
                    "elapsed_seconds": time.monotonic() - started,
                    "arguments": vars_for_json(args),
                }
                _write_json(args.progress, progress)
                _write_summary(
                    args.summary,
                    status="running",
                    rows_completed=rows_completed,
                    rows_total=len(rows),
                    caps_completed=caps_completed,
                    totals=totals,
                    global_max=global_max,
                    args=args,
                )
                print(
                    f"[heartbeat] rows={rows_completed}/{len(rows)} caps={caps_completed} "
                    f"pending={len(pending)} elapsed={time.monotonic() - started:.1f}s",
                    flush=True,
                )
                continue
            for future in done:
                result = future.result()
                writer.writerow(_row_dict(result))
                output_handle.flush()
                for witness in result.witnesses:
                    witness_handle.write(json.dumps(witness, separators=(",", ":")) + "\n")
                    witness_handle.flush()
                rows_completed += 1
                caps_completed += result.cap_count
                for key in totals:
                    totals[key] += int(getattr(result, key))
                if global_max is None or float(result.max_common_ratio) > float(global_max["ratio"]):
                    global_max = {
                        "n": result.n,
                        "u": result.u,
                        "ratio": result.max_common_ratio,
                        "common_gcd": result.max_common_gcd,
                        "intervals": result.max_common_intervals,
                        "terms": result.max_common_terms,
                    }
                progress = {
                    "status": "running",
                    "rows_completed": rows_completed,
                    "rows_total": len(rows),
                    "caps_completed": caps_completed,
                    "caps_expected": caps_expected,
                    "totals": totals,
                    "global_max": global_max,
                    "arguments": vars_for_json(args),
                }
                _write_json(args.progress, progress)
                _write_summary(
                    args.summary,
                    status="running",
                    rows_completed=rows_completed,
                    rows_total=len(rows),
                    caps_completed=caps_completed,
                    totals=totals,
                    global_max=global_max,
                    args=args,
                )
                print(
                    f"[row] {rows_completed}/{len(rows)} row=({result.n},{result.u}) "
                    f"caps={result.cap_count} max_ratio={result.max_common_ratio} "
                    f"mod_switch={result.modulus_switch_count}",
                    flush=True,
                )
    final = {
        "status": "complete",
        "rows_completed": rows_completed,
        "rows_total": len(rows),
        "caps_completed": caps_completed,
        "caps_expected": caps_expected,
        "totals": totals,
        "global_max": global_max,
        "elapsed_seconds": time.monotonic() - started,
        "arguments": vars_for_json(args),
    }
    _write_json(args.progress, final)
    _write_summary(
        args.summary,
        status="complete",
        rows_completed=rows_completed,
        rows_total=len(rows),
        caps_completed=caps_completed,
        totals=totals,
        global_max=global_max,
        args=args,
    )
    print(f"[complete] rows={rows_completed} caps={caps_completed}", flush=True)


def vars_for_json(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=60)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--witness-output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
