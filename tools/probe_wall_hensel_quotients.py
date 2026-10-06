#!/usr/bin/env python3
"""Measure mechanical Hensel-quotient valuations on declared row panels.

The probe streams one exact row record at a time.  It reads the Hensel
valuation from the lifted mechanical address and computes the odd quotient
modulo a small power of two without materializing the full translation
numerator.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_wall_forced_address import (  # noqa: E402
    CylinderState,
    extend_cylinder_state,
    mechanical_rooted_word,
)

FIELDS = (
    "panel",
    "row_type",
    "k",
    "j",
    "n",
    "u",
    "d",
    "epsilon",
    "alpha",
    "B",
    "C_B",
    "valuation_censored",
    "next_partial_quotient",
    "B_mod_u_over_d",
    "u_mod_2",
    "u_mod_4",
    "u_mod_8",
    "u_mod_16",
    "chi_odd_mod_2_16",
)


@dataclass(frozen=True)
class ProbeRow:
    panel: str
    row_type: str
    k: str
    j: str
    n: int
    u: int
    epsilon: float
    next_partial_quotient: str


def _continued_fraction_coefficients(count: int = 40) -> tuple[int, ...]:
    with localcontext() as context:
        context.prec = 120
        value = Decimal(3).ln() / Decimal(2).ln()
        coefficients: list[int] = []
        for _ in range(count):
            integer = int(value)
            coefficients.append(integer)
            remainder = value - integer
            if not remainder:
                break
            value = 1 / remainder
    return tuple(coefficients)


def _catalog_rows(path: Path, *, min_n: int, max_n: int) -> list[ProbeRow]:
    coefficients = _continued_fraction_coefficients()
    records: list[ProbeRow] = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            n = int(row["n"])
            if row["D_positive"] != "True" or not min_n <= n <= max_n:
                continue
            k = int(row["k"])
            next_partial = str(coefficients[k + 1]) if k + 1 < len(coefficients) else ""
            records.append(
                ProbeRow(
                    panel="catalog",
                    row_type=row["row_type"],
                    k=row["k"],
                    j=row["j"],
                    n=n,
                    u=int(row["u"]),
                    epsilon=float(row["epsilon"]),
                    next_partial_quotient=next_partial,
                )
            )
    return records


def _generic_rows(*, min_n: int, dense_max_n: int, log_max_n: int, log_points: int) -> list[ProbeRow]:
    slope = math.log2(3)
    sizes = set(range(min_n, dense_max_n + 1))
    if log_max_n > dense_max_n and log_points > 0:
        log_lo = math.log(dense_max_n + 1)
        log_hi = math.log(log_max_n)
        for index in range(log_points):
            fraction = index / max(1, log_points - 1)
            sizes.add(round(math.exp(log_lo + fraction * (log_hi - log_lo))))
    rows: list[ProbeRow] = []
    for n in sorted(sizes):
        u = math.floor(n / slope)
        epsilon = n - u * slope
        rows.append(
            ProbeRow(
                panel="generic",
                row_type="maximal_positive_D",
                k="",
                j="",
                n=n,
                u=u,
                epsilon=epsilon,
                next_partial_quotient="",
            )
        )
    return rows


def hensel_record(row: ProbeRow, *, alpha: float, odd_modulus_bits: int = 16) -> dict[str, object]:
    word = mechanical_rooted_word(row.n, row.u)
    cap = min(row.n, math.ceil(alpha * row.n))
    state = CylinderState(residue=0, endpoint=0, odd_coefficient=1, modulus=1)
    residue_at_cap = 0
    first_lift: int | None = None
    stop = row.n
    for index, bit in enumerate(word):
        if index >= stop:
            break
        if index == cap:
            residue_at_cap = state.residue
        state, lift_bit = extend_cylinder_state(state, bit)
        if index >= cap and lift_bit and first_lift is None:
            first_lift = index
            stop = min(row.n, index + odd_modulus_bits + 1)
    if cap == row.n:
        residue_at_cap = state.residue
    censored = first_lift is None
    valuation = row.n - cap if censored else first_lift - cap
    address_quotient = (state.residue - residue_at_cap) >> cap
    modulus = 1 << (valuation + odd_modulus_bits)
    denominator_mod = (pow(2, row.n, modulus) - pow(3, row.u, modulus)) % modulus
    chi_mod = denominator_mod * (address_quotient % modulus) % modulus
    odd_mod = (chi_mod >> valuation) % (1 << odd_modulus_bits)
    divisor = math.gcd(row.n, row.u)
    return {
        "panel": row.panel,
        "row_type": row.row_type,
        "k": row.k,
        "j": row.j,
        "n": row.n,
        "u": row.u,
        "d": divisor,
        "epsilon": f"{row.epsilon:.16g}",
        "alpha": f"{alpha:.6g}",
        "B": cap,
        "C_B": valuation,
        "valuation_censored": int(censored),
        "next_partial_quotient": row.next_partial_quotient,
        "B_mod_u_over_d": cap % (row.u // divisor),
        "u_mod_2": row.u % 2,
        "u_mod_4": row.u % 4,
        "u_mod_8": row.u % 8,
        "u_mod_16": row.u % 16,
        "chi_odd_mod_2_16": odd_mod,
    }


def _write_progress(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def run(args: argparse.Namespace) -> None:
    catalog = _catalog_rows(args.catalog, min_n=args.min_n, max_n=args.log_max_n)
    generic = _generic_rows(
        min_n=args.min_n,
        dense_max_n=args.dense_max_n,
        log_max_n=args.log_max_n,
        log_points=args.log_points,
    )
    catalog_keys = {(row.n, row.u) for row in catalog}
    rows = catalog + [row for row in generic if (row.n, row.u) not in catalog_keys]
    total = len(rows) * len(args.alphas)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    last_report = started
    tails: dict[int, int] = {}
    maximum = -1
    maximum_row = ""
    completed = 0
    with args.output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        for row in rows:
            for alpha in args.alphas:
                record = hensel_record(row, alpha=alpha)
                writer.writerow(record)
                handle.flush()
                completed += 1
                valuation = int(record["C_B"])
                for threshold in range(valuation + 1):
                    tails[threshold] = tails.get(threshold, 0) + 1
                if valuation > maximum:
                    maximum = valuation
                    maximum_row = f"({row.n},{row.u}),alpha={alpha:g},{row.panel}"
                now = time.monotonic()
                progress = {
                    "status": "running",
                    "records_completed": completed,
                    "records_total": total,
                    "current_n": row.n,
                    "maximum_C_B": maximum,
                    "maximum_row": maximum_row,
                    "tail_counts": tails,
                    "arguments": vars_for_json(args),
                }
                _write_progress(args.progress, progress)
                if now - last_report >= 3 or completed == total:
                    print(
                        f"[progress] {completed}/{total} n={row.n} C_B={valuation} "
                        f"max={maximum} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    last_report = now
    final = {
        "status": "complete",
        "records_completed": completed,
        "records_total": total,
        "maximum_C_B": maximum,
        "maximum_row": maximum_row,
        "tail_counts": tails,
        "arguments": vars_for_json(args),
    }
    _write_progress(args.progress, final)
    tail_lines = [
        f"| {threshold} | {tails.get(threshold, 0)} | {tails.get(threshold, 0) / total:.8g} | {2 ** (-threshold):.8g} |"
        for threshold in range(maximum + 1)
    ]
    args.summary.write_text(
        "# Wall Hensel-Quotient Panel\n\n"
        "Status: complete exact finite panel.\n\n"
        f"Records: `{total}`; maximum $C_B$: `{maximum}` at `{maximum_row}`.\n\n"
        "| $c$ | $C_B\\ge c$ | observed tail | $2^{-c}$ |\n"
        "|---:|---:|---:|---:|\n" + "\n".join(tail_lines) + "\n\n"
        f"- raw rows: `{args.output}`\n- progress: `{args.progress}`\n"
        "- arithmetic: exact incremental parity-cylinder lifting; no claim beyond the declared panels.\n"
    )
    print(f"[complete] records={total} summary={args.summary}", flush=True)


def vars_for_json(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("data/convergents_log2_3.csv"))
    parser.add_argument("--min-n", type=int, default=505)
    parser.add_argument("--dense-max-n", type=int, default=5_000)
    parser.add_argument("--log-max-n", type=int, default=1_000_000)
    parser.add_argument("--log-points", type=int, default=256)
    parser.add_argument("--alphas", type=float, nargs="+", default=(0.10, 0.25))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    args.alphas = tuple(args.alphas)
    return args


if __name__ == "__main__":
    run(parse_args())
