#!/usr/bin/env python3
"""Audit the partial closure budget on mechanical prefix cylinders.

The probe evaluates the sign of the closure-budget comparison by exact integer
arithmetic.  Logarithmic margins are diagnostics only.  It streams one record
per row/cap, updates its summary and progress checkpoint after every row, and
recomputes the WU-R14 quarter-cap forced-completion deficit as an orientation
cross-check.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from pathlib import Path

import mpmath as mp

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_wall_forced_address import (  # noqa: E402
    CylinderState,
    extend_cylinder_state,
    forced_record,
    mechanical_rooted_word,
)

FIELDS = (
    "row_type",
    "k",
    "j",
    "n",
    "u",
    "alpha",
    "B",
    "prefix_ones",
    "epsilon",
    "R_bits",
    "R_mod_2_64",
    "H_bits",
    "H_mod_2_64",
    "rho_bits",
    "rho_mod_2_64",
    "closure_comparison",
    "closure_difference_bits",
    "closure_difference_mod_2_64",
    "log2_closure_ratio",
    "log2_closure_budget_over_epsilon",
    "log2_upper_bound_over_epsilon",
    "necessary_R_threshold_bits",
    "R_excess_bits",
    "quarter_forced_odd_count_delta",
)


def _signed_mod(value: int, modulus: int = 1 << 64) -> int:
    return ((value > 0) - (value < 0)) * (abs(value) % modulus)


def _mp_string(value: mp.mpf, digits: int = 16) -> str:
    return mp.nstr(value, digits, strip_zeros=False)


def closure_budget_record(
    *,
    n: int,
    u: int,
    alpha: float,
    cap: int,
    prefix_ones: int,
    state: CylinderState,
    row: dict[str, str],
    quarter_forced_delta: int | None = None,
) -> dict[str, object]:
    """Return one exact mechanical-prefix closure comparison."""
    if state.modulus != 1 << cap:
        raise ArithmeticError("cylinder modulus does not match the cap")
    if state.odd_coefficient != 3**prefix_ones:
        raise ArithmeticError("cylinder odd coefficient does not match the prefix weight")
    residue = state.residue
    endpoint = state.endpoint
    if residue <= 0:
        raise ValueError("closure-budget comparison requires a positive cylinder residue")
    numerator = state.modulus * endpoint - state.odd_coefficient * residue
    if numerator <= 0:
        raise ArithmeticError("mechanical prefix must have a positive affine numerator")

    left = pow(3, u - prefix_ones) * endpoint
    right = (1 << (n - cap)) * residue
    difference = left - right
    comparison = (difference > 0) - (difference < 0)

    with mp.workdps(80):
        epsilon = mp.mpf(n) - mp.mpf(u) * mp.log(mp.mpf(3), 2)
        if epsilon <= 0:
            raise ValueError("closure-budget comparison requires positive D")
        prefix_ratio = mp.mpf(numerator) / (mp.mpf(state.odd_coefficient) * residue)
        closure_budget = mp.log1p(prefix_ratio) / mp.log(2)
        log2_closure_ratio = mp.log(mp.mpf(left), 2) - mp.log(mp.mpf(right), 2)
        log2_budget_ratio = mp.log(closure_budget / epsilon, 2)
        log2_upper_ratio = mp.log(prefix_ratio / (epsilon * mp.log(2)), 2)
        threshold_bits = mp.log(
            mp.mpf(prefix_ones) * mp.power(2, epsilon) / (3 * epsilon * mp.log(2)),
            2,
        )
        residue_bits = mp.log(residue, 2)

    return {
        "row_type": row["row_type"],
        "k": row["k"],
        "j": row["j"],
        "n": n,
        "u": u,
        "alpha": f"{alpha:.2f}",
        "B": cap,
        "prefix_ones": prefix_ones,
        "epsilon": _mp_string(epsilon, 20),
        "R_bits": residue.bit_length(),
        "R_mod_2_64": residue % (1 << 64),
        "H_bits": endpoint.bit_length(),
        "H_mod_2_64": endpoint % (1 << 64),
        "rho_bits": numerator.bit_length(),
        "rho_mod_2_64": numerator % (1 << 64),
        "closure_comparison": comparison,
        "closure_difference_bits": abs(difference).bit_length(),
        "closure_difference_mod_2_64": _signed_mod(difference),
        "log2_closure_ratio": _mp_string(log2_closure_ratio),
        "log2_closure_budget_over_epsilon": _mp_string(log2_budget_ratio),
        "log2_upper_bound_over_epsilon": _mp_string(log2_upper_ratio),
        "necessary_R_threshold_bits": _mp_string(threshold_bits),
        "R_excess_bits": _mp_string(residue_bits - threshold_bits),
        "quarter_forced_odd_count_delta": ("" if quarter_forced_delta is None else quarter_forced_delta),
    }


def closure_budget_records(
    *,
    word: tuple[int, ...],
    row: dict[str, str],
    alphas: tuple[float, ...],
) -> list[dict[str, object]]:
    """Return exact closure-budget records for all requested caps."""
    n = len(word)
    u = int(row["u"])
    caps = {min(n, math.ceil(alpha * n)): alpha for alpha in alphas}
    quarter = math.ceil(n / 4)
    forced = forced_record(word=word, row=row) if quarter in caps else None
    quarter_delta = None if forced is None else int(forced["odd_count_delta"])
    state = CylinderState(residue=0, endpoint=0, odd_coefficient=1, modulus=1)
    one_count = 0
    records: list[dict[str, object]] = []
    for index, bit in enumerate(word):
        if index in caps:
            cap = index
            records.append(
                closure_budget_record(
                    n=n,
                    u=u,
                    alpha=caps[cap],
                    cap=cap,
                    prefix_ones=one_count,
                    state=state,
                    row=row,
                    quarter_forced_delta=quarter_delta if cap == quarter else None,
                )
            )
        state, _ = extend_cylinder_state(state, bit)
        one_count += bit
    if n in caps:
        records.append(
            closure_budget_record(
                n=n,
                u=u,
                alpha=caps[n],
                cap=n,
                prefix_ones=one_count,
                state=state,
                row=row,
                quarter_forced_delta=quarter_delta if n == quarter else None,
            )
        )
    if len(records) != len(caps):
        raise ArithmeticError("not every requested cap produced a closure record")
    return sorted(records, key=lambda record: int(record["B"]))


def _read_rows(path: Path, *, min_n: int, max_n: int) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [row for row in rows if row["D_positive"] == "True" and min_n <= int(row["n"]) <= max_n]


def _catalog_row_records(
    row: dict[str, str],
    alphas: tuple[float, ...],
) -> list[dict[str, object]]:
    word = mechanical_rooted_word(int(row["n"]), int(row["u"]))
    return closure_budget_records(word=word, row=row, alphas=alphas)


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
    records_completed: int,
    comparison_counts: dict[str, int],
    quarter_deficit_min: int | None,
    quarter_deficit_max: int | None,
    quarter_log2_min: str,
    quarter_log2_max: str,
    args: argparse.Namespace,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Wall Partial Closure-Budget Audit\n\n"
        f"Status: {status} exact finite catalog probe.\n\n"
        f"- rows completed: `{rows_completed}/{rows_total}`\n"
        f"- records completed: `{records_completed}`\n"
        f"- exact comparison counts (`-1` means $\\mathscr E<\\varepsilon$): "
        f"`{json.dumps(comparison_counts, sort_keys=True)}`\n"
        f"- quarter-cap forced odd-count deficit range: "
        f"`{quarter_deficit_min}` to `{quarter_deficit_max}`\n"
        f"- quarter-cap $\\log_2(\\mathscr E/\\varepsilon)$ range: "
        f"`{quarter_log2_min}` to `{quarter_log2_max}`\n"
        f"- raw rows: `{args.output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command arguments: `{json.dumps(vars_for_json(args), sort_keys=True)}`\n\n"
        "The comparison sign is obtained from the exact integer predicate "
        "$3^{u-k}H<2^{n-B}R$. Logarithmic columns are high-precision "
        "diagnostics. No claim is made beyond the declared catalog rows and caps.\n"
    )


def run(args: argparse.Namespace) -> None:
    rows = _read_rows(args.catalog, min_n=args.min_n, max_n=args.max_n)
    total_records = sum(
        len({min(int(row["n"]), math.ceil(alpha * int(row["n"]))) for alpha in args.alphas}) for row in rows
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    comparison_counts: dict[str, int] = {}
    quarter_deficits: list[int] = []
    quarter_logs: list[mp.mpf] = []
    records_completed = 0
    with (
        args.output.open("w", newline="") as handle,
        ThreadPoolExecutor(max_workers=1) as executor,
    ):
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        initial_progress = {
            "status": "running",
            "rows_completed": 0,
            "rows_total": len(rows),
            "records_completed": 0,
            "records_expected": total_records,
            "comparison_counts": comparison_counts,
            "arguments": vars_for_json(args),
        }
        _write_json(args.progress, initial_progress)
        _write_summary(
            args.summary,
            status="running",
            rows_completed=0,
            rows_total=len(rows),
            records_completed=0,
            comparison_counts=comparison_counts,
            quarter_deficit_min=None,
            quarter_deficit_max=None,
            quarter_log2_min="",
            quarter_log2_max="",
            args=args,
        )
        for ordinal, row in enumerate(rows, start=1):
            n = int(row["n"])
            print(f"[start] row={ordinal}/{len(rows)} n={n}", flush=True)
            future = executor.submit(_catalog_row_records, row, args.alphas)
            while True:
                try:
                    records = future.result(timeout=3)
                    break
                except FutureTimeoutError:
                    progress = {
                        "status": "running",
                        "rows_completed": ordinal - 1,
                        "rows_total": len(rows),
                        "records_completed": records_completed,
                        "records_expected": total_records,
                        "current_n": n,
                        "comparison_counts": comparison_counts,
                        "quarter_deficit_min": min(quarter_deficits, default=None),
                        "quarter_deficit_max": max(quarter_deficits, default=None),
                        "elapsed_seconds": time.monotonic() - started,
                        "arguments": vars_for_json(args),
                    }
                    _write_json(args.progress, progress)
                    _write_summary(
                        args.summary,
                        status="running",
                        rows_completed=ordinal - 1,
                        rows_total=len(rows),
                        records_completed=records_completed,
                        comparison_counts=comparison_counts,
                        quarter_deficit_min=min(quarter_deficits, default=None),
                        quarter_deficit_max=max(quarter_deficits, default=None),
                        quarter_log2_min=("" if not quarter_logs else _mp_string(min(quarter_logs))),
                        quarter_log2_max=("" if not quarter_logs else _mp_string(max(quarter_logs))),
                        args=args,
                    )
                    print(
                        f"[heartbeat] rows={ordinal - 1}/{len(rows)} "
                        f"current_n={n} records={records_completed} "
                        f"elapsed={time.monotonic() - started:.1f}s",
                        flush=True,
                    )
            for record in records:
                writer.writerow(record)
                handle.flush()
                records_completed += 1
                key = str(record["closure_comparison"])
                comparison_counts[key] = comparison_counts.get(key, 0) + 1
                if record["quarter_forced_odd_count_delta"] != "":
                    quarter_deficits.append(int(record["quarter_forced_odd_count_delta"]))
                    quarter_logs.append(mp.mpf(str(record["log2_closure_budget_over_epsilon"])))
            progress = {
                "status": "running",
                "rows_completed": ordinal,
                "rows_total": len(rows),
                "records_completed": records_completed,
                "records_expected": total_records,
                "current_n": n,
                "comparison_counts": comparison_counts,
                "quarter_deficit_min": min(quarter_deficits, default=None),
                "quarter_deficit_max": max(quarter_deficits, default=None),
                "arguments": vars_for_json(args),
            }
            _write_json(args.progress, progress)
            _write_summary(
                args.summary,
                status="running",
                rows_completed=ordinal,
                rows_total=len(rows),
                records_completed=records_completed,
                comparison_counts=comparison_counts,
                quarter_deficit_min=min(quarter_deficits, default=None),
                quarter_deficit_max=max(quarter_deficits, default=None),
                quarter_log2_min=("" if not quarter_logs else _mp_string(min(quarter_logs))),
                quarter_log2_max=("" if not quarter_logs else _mp_string(max(quarter_logs))),
                args=args,
            )
            print(
                f"[row] {ordinal}/{len(rows)} n={n} records={records_completed} "
                f"comparisons={comparison_counts} elapsed={time.monotonic() - started:.2f}s",
                flush=True,
            )

    final = {
        "status": "complete",
        "rows_completed": len(rows),
        "rows_total": len(rows),
        "records_completed": records_completed,
        "records_expected": total_records,
        "comparison_counts": comparison_counts,
        "quarter_deficit_min": min(quarter_deficits, default=None),
        "quarter_deficit_max": max(quarter_deficits, default=None),
        "elapsed_seconds": time.monotonic() - started,
        "arguments": vars_for_json(args),
    }
    _write_json(args.progress, final)
    _write_summary(
        args.summary,
        status="complete",
        rows_completed=len(rows),
        rows_total=len(rows),
        records_completed=records_completed,
        comparison_counts=comparison_counts,
        quarter_deficit_min=min(quarter_deficits, default=None),
        quarter_deficit_max=max(quarter_deficits, default=None),
        quarter_log2_min="" if not quarter_logs else _mp_string(min(quarter_logs)),
        quarter_log2_max="" if not quarter_logs else _mp_string(max(quarter_logs)),
        args=args,
    )
    print(f"[complete] records={records_completed} summary={args.summary}", flush=True)


def vars_for_json(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path("data/convergents_log2_3.csv"))
    parser.add_argument("--min-n", type=int, default=505)
    parser.add_argument("--max-n", type=int, default=1_000_000)
    parser.add_argument(
        "--alphas",
        type=float,
        nargs="+",
        default=(0.10, 0.15, 0.20, 0.25, 0.30),
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    args.alphas = tuple(args.alphas)
    return args


if __name__ == "__main__":
    run(parse_args())
