#!/usr/bin/env python3
"""Backsolve gap-column periods for constant-baseline abstract rows."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from datetime import date
from pathlib import Path
from typing import TextIO

CSV_FIELDS = [
    "source_row",
    "u",
    "m",
    "N",
    "tau",
    "z",
    "g",
    "least_period",
    "repetition_index",
    "zeta",
    "phase_deltas",
    "column_words",
    "pair_word",
    "repeated_column_a",
    "repeated_column_period_exists",
    "shift_equiv_a",
    "shift_equiv_b",
    "shift_equiv_period",
    "shift_equiv_exists",
    "primitive_period_a",
    "primitive_period_b",
    "primitive_period_column_check",
    "primitive_period_b_by_s",
    "primitive_period_skew_column_check",
    "primitive_period_skew_b_values",
    "primitive_period_beta_by_s",
    "primitive_period_beta_constant",
    "primitive_period_beta_value",
    "pair_word_period_a",
    "pair_word_period_exists",
    "candidate_primitive",
    "failure_stage",
]


def _period(g: tuple[int, ...]) -> int:
    u = len(g)
    for period in range(1, u):
        if u % period == 0 and all(g[index] == g[index % period] for index in range(u)):
            return period
    return u


def _orbit_indices(u: int, tau: int, residue: int, n: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n))


def _columns(g: tuple[int, ...], tau: int, m: int, n: int) -> list[list[int]]:
    return [[g[index] for index in _orbit_indices(len(g), tau, residue, n)] for residue in range(m)]


def _column_shift_holds(columns: list[list[int]], a: int, b: int) -> bool:
    m = len(columns)
    n = len(columns[0])
    return all(columns[(s + a) % m][(k + b) % n] == columns[s][k] for s in range(m) for k in range(n))


def _first_repeated_column_period(columns: list[list[int]]) -> int | str:
    m = len(columns)
    for a in range(1, m):
        if all(columns[(s + a) % m] == columns[s] for s in range(m)):
            return a
    return ""


def _first_shift_equiv_period(
    columns: list[list[int]], m: int, n: int, tau: int
) -> tuple[int | str, int | str, int | str]:
    d = tau // m
    for a in range(m):
        for b in range(n):
            if a == 0 and b == 0:
                continue
            if _column_shift_holds(columns, a, b):
                period = (a + m * ((b * d) % n)) % (m * n)
                if period:
                    return a, b, period
    return "", "", ""


def _primitive_period_coordinates(period: int, m: int, n: int, tau: int) -> tuple[int, int]:
    a = period % m
    quotient = (period - a) // m
    d_inverse = pow(tau // m, -1, n)
    return a, (quotient * d_inverse) % n


def _primitive_period_skew_data(
    columns: list[list[int]], zeta: list[int], period: int, m: int, n: int, tau: int
) -> tuple[list[int], bool, list[int], bool, int | str]:
    a = period % m
    quotient = (period - a) // m
    d_inverse = pow(tau // m, -1, n)
    b_by_s = [((quotient + ((s + a) // m)) * d_inverse) % n for s in range(m)]
    check = all(
        columns[(s + a) % m][(k + b_by_s[s]) % n] == columns[s][k]
        for s in range(m)
        for k in range(n)
    )
    beta_by_s = [(zeta[(s + a) % m] - zeta[s] - b_by_s[s]) % n for s in range(m)]
    beta_constant = len(set(beta_by_s)) == 1
    beta_value = beta_by_s[0] if beta_constant else ""
    return b_by_s, check, beta_by_s, beta_constant, beta_value


def _first_pair_word_period(pair_word: list[tuple[int, int]]) -> int | str:
    m = len(pair_word)
    for a in range(1, m):
        if all(pair_word[(s + a) % m] == pair_word[s] for s in range(m)):
            return a
    return ""


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input-csv",
        type=Path,
        default=Path("working_data/terminal_full_long_orbit_abstract_constB_u18_20260710.csv"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path("working_data/terminal_full_constB_period_backsolve_u18_20260710.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path("working_data/terminal_full_constB_period_backsolve_u18_20260710.md"),
    )
    parser.add_argument("--progress-interval", type=int, default=10)
    parser.add_argument("--heartbeat-seconds", type=float, default=5.0)
    return parser.parse_args()


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    accepted = 0
    rows: list[dict[str, object]] = []
    last = start
    with args.input_csv.open(newline="") as input_handle, args.output_csv.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        output_handle.flush()
        for source_row, row in enumerate(reader, start=2):
            scanned += 1
            if row["column_baseline_constant"] != "True" or row["zeta_is_constant"] != "False":
                continue
            accepted += 1
            u = int(row["u"])
            tau = int(row["tau"])
            m = int(row["m"])
            n = int(row["N"])
            g = tuple(json.loads(row["candidate_g"]))
            zeta = list(json.loads(row["zeta_by_residue"]))
            phase_deltas = [(zeta[(s + 1) % m] - zeta[s]) % n for s in range(m)]
            column_words = _columns(g, tau, m, n)
            pair_word = [(zeta[s], zeta[(s + 1) % m]) for s in range(m)]
            least_period = _period(g)
            repetition_index = u // least_period
            repeated_column_a = _first_repeated_column_period(column_words)
            shift_a, shift_b, shift_period = _first_shift_equiv_period(column_words, m, n, tau)
            primitive_a, primitive_b = _primitive_period_coordinates(least_period, m, n, tau)
            primitive_check = _column_shift_holds(column_words, primitive_a, primitive_b)
            (
                primitive_b_by_s,
                primitive_skew_check,
                primitive_beta_by_s,
                primitive_beta_constant,
                primitive_beta_value,
            ) = _primitive_period_skew_data(
                column_words, zeta, least_period, m, n, tau
            )
            pair_period_a = _first_pair_word_period(pair_word)
            result = {
                "source_row": source_row,
                "u": u,
                "m": m,
                "N": n,
                "tau": tau,
                "z": sum(g),
                "g": json.dumps(g),
                "least_period": least_period,
                "repetition_index": repetition_index,
                "zeta": json.dumps(zeta),
                "phase_deltas": json.dumps(phase_deltas),
                "column_words": json.dumps(column_words),
                "pair_word": json.dumps(pair_word),
                "repeated_column_a": repeated_column_a,
                "repeated_column_period_exists": repeated_column_a != "",
                "shift_equiv_a": shift_a,
                "shift_equiv_b": shift_b,
                "shift_equiv_period": shift_period,
                "shift_equiv_exists": shift_a != "",
                "primitive_period_a": primitive_a,
                "primitive_period_b": primitive_b,
                "primitive_period_column_check": primitive_check,
                "primitive_period_b_by_s": json.dumps(primitive_b_by_s),
                "primitive_period_skew_column_check": primitive_skew_check,
                "primitive_period_skew_b_values": json.dumps(sorted(set(primitive_b_by_s))),
                "primitive_period_beta_by_s": json.dumps(primitive_beta_by_s),
                "primitive_period_beta_constant": primitive_beta_constant,
                "primitive_period_beta_value": primitive_beta_value,
                "pair_word_period_a": pair_period_a,
                "pair_word_period_exists": pair_period_a != "",
                "candidate_primitive": row["candidate_primitive"],
                "failure_stage": row["failure_stage"],
            }
            rows.append(result)
            writer.writerow(result)
            output_handle.flush()
            now = time.monotonic()
            if accepted % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(
                    f"PROGRESS scanned={scanned} accepted={accepted} elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    counters = {
        "failure_stage": Counter(str(row["failure_stage"]) for row in rows),
        "least_period": Counter(str(row["least_period"]) for row in rows),
        "repetition_index": Counter(str(row["repetition_index"]) for row in rows),
        "repeated_column_period_exists": Counter(str(row["repeated_column_period_exists"]) for row in rows),
        "shift_equiv_exists": Counter(str(row["shift_equiv_exists"]) for row in rows),
        "primitive_period_column_check": Counter(str(row["primitive_period_column_check"]) for row in rows),
        "primitive_period_skew_column_check": Counter(
            str(row["primitive_period_skew_column_check"]) for row in rows
        ),
        "primitive_period_skew_b_values": Counter(str(row["primitive_period_skew_b_values"]) for row in rows),
        "primitive_period_beta_constant": Counter(str(row["primitive_period_beta_constant"]) for row in rows),
        "primitive_period_beta_value": Counter(str(row["primitive_period_beta_value"]) for row in rows),
        "pair_word_period_exists": Counter(str(row["pair_word_period_exists"]) for row in rows),
        "primitive_ab": Counter(f"({row['primitive_period_a']},{row['primitive_period_b']})" for row in rows),
        "shift_ab": Counter(f"({row['shift_equiv_a']},{row['shift_equiv_b']})" for row in rows),
    }
    lines = [
        "# Constant-Baseline Period Backsolve Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- input CSV: `{args.input_csv}`",
        f"- output CSV: `{args.output_csv}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Summary",
        "",
        f"- scanned rows: `{scanned}`",
        f"- accepted constant-B / nonconstant-zeta rows: `{accepted}`",
    ]
    for key, counter in counters.items():
        lines.append(f"- {key}: `{dict(counter)}`")
    args.output_md.write_text("\n".join(lines) + "\n")
    print("=" * 72, file=output, flush=True)
    print(f"Scanned rows: {scanned}", file=output, flush=True)
    print(f"Accepted rows: {accepted}", file=output, flush=True)
    print(f"Wrote CSV: {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown: {args.output_md}", file=output, flush=True)


def main() -> None:
    run_probe(_parse_args(), None)


if __name__ == "__main__":
    main()
