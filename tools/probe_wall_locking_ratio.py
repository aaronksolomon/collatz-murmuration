#!/usr/bin/env python3
"""Stream exact-grid minimum-root locking ratios on declared row catalogs."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from pathlib import Path

import mpmath

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from collatz.wall_unification import locking_grid_minimum

FIELDS = (
    "row_type",
    "k",
    "j",
    "n",
    "u",
    "epsilon",
    "grid_phase",
    "grid_gap",
    "mu_exact",
    "ab_weight_min",
    "log2_m_A",
    "log2_x_lock",
    "log2_theta_lock",
    "theta_lock",
    "theta_below_one",
    "row_seconds",
)


def locking_metrics(*, n: int, u: int, epsilon_text: str) -> dict[str, object]:
    """Return locking-ratio metrics with exact rational grid minimization."""
    if n <= 0 or not 1 < u < n:
        raise ValueError("locking metrics require n > u > 1")
    epsilon = mpmath.mpf(epsilon_text)
    if epsilon <= 0:
        raise ValueError("locking metrics require positive epsilon")

    grid_gap, grid_phase = locking_grid_minimum(n, u)
    mu = epsilon / u + mpmath.mpf(grid_gap.numerator) / grid_gap.denominator
    log_two = mpmath.log(2)
    log2_x_lock = -mpmath.log(3, 2) - mpmath.log(mpmath.expm1(mu * log_two), 2)

    ab_word = uniform_ab_parity_vector(n, u)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    if not math.isfinite(ab_weight) or ab_weight <= 0:
        raise ArithmeticError("AB reciprocal-prefix weight is not positive and finite")
    log2_m_a = mpmath.log(ab_weight, 2) - 1 - mpmath.log(mpmath.expm1(epsilon * log_two), 2)
    log2_theta = log2_x_lock - log2_m_a
    theta = mpmath.power(2, log2_theta)
    return {
        "grid_phase": grid_phase,
        "grid_gap": f"{grid_gap.numerator}/{grid_gap.denominator}",
        "mu_exact": mpmath.nstr(mu, 40),
        "ab_weight_min": f"{ab_weight:.17g}",
        "log2_m_A": mpmath.nstr(log2_m_a, 30),
        "log2_x_lock": mpmath.nstr(log2_x_lock, 30),
        "log2_theta_lock": mpmath.nstr(log2_theta, 30),
        "theta_lock": mpmath.nstr(theta, 30),
        "theta_below_one": int(log2_theta < 0),
    }


def write_progress(
    path: Path,
    *,
    status: str,
    processed: int,
    eligible: int,
    current_row: tuple[int, int] | None,
    started: float,
    min_log_theta: tuple[float, int, int] | None,
    max_log_theta: tuple[float, int, int] | None,
) -> None:
    """Durably replace the progress checkpoint."""
    payload = {
        "status": status,
        "processed": processed,
        "eligible": eligible,
        "current_row": list(current_row) if current_row else None,
        "elapsed_seconds": time.monotonic() - started,
        "min_log2_theta": list(min_log_theta) if min_log_theta else None,
        "max_log2_theta": list(max_log_theta) if max_log_theta else None,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(path: Path, *, rows: list[dict[str, object]], input_path: Path, max_n: int) -> None:
    """Write one factual multi-row summary."""
    below = sum(int(row["theta_below_one"]) for row in rows)
    minimum = min(rows, key=lambda row: float(row["log2_theta_lock"])) if rows else None
    maximum = max(rows, key=lambda row: float(row["log2_theta_lock"])) if rows else None
    lines = [
        "# Wall-Unification Locking-Ratio Scan",
        "",
        "Status: exact rational-grid minimum with floating AB floor evaluation",
        "",
        f"- input catalog: `{input_path}`",
        f"- declared maximum length: `{max_n}`",
        f"- processed positive-denominator rows: `{len(rows)}`",
        f"- rows with $\\theta_{{\\mathrm{{lock}}}}<1$: `{below}`",
    ]
    if minimum and maximum:
        minimum_line = (
            "- minimum $\\log_2\\theta_{\\mathrm{lock}}$: "
            f"`{minimum['log2_theta_lock']}` at `({minimum['n']},{minimum['u']})`"
        )
        maximum_line = (
            "- maximum $\\log_2\\theta_{\\mathrm{lock}}$: "
            f"`{maximum['log2_theta_lock']}` at `({maximum['n']},{maximum['u']})`"
        )
        lines.extend(
            [
                minimum_line,
                maximum_line,
            ]
        )
    lines.extend(
        [
            "",
            "The grid term is minimized exactly as a rational number. Epsilon",
            "uses the high-precision catalog value. The AB floor uses the existing",
            "double-precision reciprocal-prefix recurrence; claims beyond that",
            "arithmetic boundary are not made.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    """Run the streaming catalog scan."""
    input_path = Path(args.input)
    output_path = Path(args.output)
    progress_path = Path(args.progress)
    summary_path = Path(args.summary)
    for path in (output_path, progress_path, summary_path):
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not args.overwrite:
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    with input_path.open(newline="") as handle:
        catalog = [
            row
            for row in csv.DictReader(handle)
            if row["D_positive"] == "True" and 2 < int(row["n"]) <= args.max_n and int(row["u"]) > 1
        ]

    mpmath.mp.dps = args.decimal_digits
    started = time.monotonic()
    rows: list[dict[str, object]] = []
    min_log_theta: tuple[float, int, int] | None = None
    max_log_theta: tuple[float, int, int] | None = None
    write_progress(
        progress_path,
        status="running",
        processed=0,
        eligible=len(catalog),
        current_row=None,
        started=started,
        min_log_theta=None,
        max_log_theta=None,
    )

    with output_path.open("w", newline="") as output_handle:
        writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
        writer.writeheader()
        output_handle.flush()
        for index, source in enumerate(catalog, start=1):
            n = int(source["n"])
            u = int(source["u"])
            row_started = time.monotonic()
            print(f"[row-start] index={index}/{len(catalog)} n={n} u={u}", flush=True)
            metrics = locking_metrics(n=n, u=u, epsilon_text=source["epsilon"])
            row: dict[str, object] = {
                "row_type": source["row_type"],
                "k": source["k"],
                "j": source["j"],
                "n": n,
                "u": u,
                "epsilon": source["epsilon"],
                **metrics,
                "row_seconds": f"{time.monotonic() - row_started:.6f}",
            }
            writer.writerow(row)
            output_handle.flush()
            rows.append(row)

            log_theta = float(row["log2_theta_lock"])
            candidate = (log_theta, n, u)
            min_log_theta = candidate if min_log_theta is None or candidate < min_log_theta else min_log_theta
            max_log_theta = candidate if max_log_theta is None or candidate > max_log_theta else max_log_theta
            write_progress(
                progress_path,
                status="running",
                processed=index,
                eligible=len(catalog),
                current_row=(n, u),
                started=started,
                min_log_theta=min_log_theta,
                max_log_theta=max_log_theta,
            )
            write_summary(summary_path, rows=rows, input_path=input_path, max_n=args.max_n)
            print(
                f"[row-done] n={n} u={u} log2_theta={row['log2_theta_lock']} elapsed={row['row_seconds']}s",
                flush=True,
            )

    write_progress(
        progress_path,
        status="complete",
        processed=len(rows),
        eligible=len(catalog),
        current_row=None,
        started=started,
        min_log_theta=min_log_theta,
        max_log_theta=max_log_theta,
    )
    write_summary(summary_path, rows=rows, input_path=input_path, max_n=args.max_n)
    print(f"[complete] rows={len(rows)} output={output_path} summary={summary_path}", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/convergents_log2_3.csv")
    parser.add_argument("--max-n", type=int, default=1_000_000)
    parser.add_argument("--decimal-digits", type=int, default=80)
    parser.add_argument("--output", default="working_data/wall_unification/locking_ratio_rows_20260717.csv")
    parser.add_argument("--progress", default="working_data/wall_unification/locking_ratio_progress_20260717.json")
    parser.add_argument("--summary", default="working_data/wall_unification/locking_ratio_summary_20260717.md")
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
