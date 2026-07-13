#!/usr/bin/env python3
"""All-edge monodromy profile diagnostics for selected abstract rows."""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter
from datetime import date
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abstract_monodromy_profiles import (  # noqa: E402
    _abstract_g,
    _baseline_tail_exponents,
    _block_values,
    _column_floor_decomposition,
    _json_fraction,
    _parse_zeta,
    _sign,
    _translation_terms,
)
from tools.probe_terminal_full_transversal_census import _fraction_string  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "edge_id",
    "source",
    "source_stage",
    "m",
    "N",
    "d",
    "u",
    "tau",
    "zeta",
    "q",
    "r",
    "S_q",
    "S_r",
    "H",
    "q_is_global_min",
    "r_is_global_max",
    "plateau_edge",
    "q_is_lower_optimizer",
    "r_is_upper_optimizer",
    "optimized_pair_edge",
    "opt_q",
    "opt_r",
    "q_log_A",
    "r_log_A",
    "lower_best_log_A",
    "upper_best_log_A",
    "lower_A_gap",
    "upper_A_gap",
    "C_predecessor",
    "C_distinguished",
    "C_difference",
    "predecessor_ratio",
    "block_slope_a",
    "green_R",
    "green_Theta",
    "green_margin",
    "green_strong_positive",
    "gamma",
    "gamma_positive",
    "height_delta_word",
    "baseline_tail_delta_word",
    "baseline_tail_all_zero",
    "term_delta_sign_word",
    "min_prefix_delta",
    "min_tail_delta",
    "debt",
    "recovery",
    "recovery_ratio",
    "g_word",
]


def _stage(row: dict[str, str]) -> str:
    return row.get("stage") or row.get("source_stage") or "missing_stage"


def _centered_levels(g: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    u = len(g)
    mean = sum(g, Fraction(0)) / u
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += value - mean
        levels.append(current)
    return tuple(levels)


def _logsumexp(values: list[float]) -> float:
    largest = max(values)
    return largest + math.log(sum(math.exp(value - largest) for value in values))


def _all_log_a_values(g: tuple[Fraction, ...]) -> tuple[float, ...]:
    u = len(g)
    log2 = math.log(2.0)
    log3 = math.log(3.0)
    values: list[float] = []
    for root in range(u):
        prefix = Fraction(0)
        terms: list[float] = []
        for offset in range(u - 1):
            prefix += g[(root + offset) % u]
            terms.append((offset + 1 + float(prefix)) * log2 + (u - 2 - offset) * log3)
        values.append(_logsumexp(terms))
    return tuple(values)


def _selector_data(levels: tuple[Fraction, ...], log_a_values: tuple[float, ...]) -> dict[str, object]:
    min_level = min(levels)
    max_level = max(levels)
    lower = [index for index, value in enumerate(levels) if value == min_level]
    upper = [index for index, value in enumerate(levels) if value == max_level]
    opt_q = max(lower, key=lambda index: log_a_values[index])
    opt_r = min(upper, key=lambda index: log_a_values[index])
    return {
        "opt_q": opt_q,
        "opt_r": opt_r,
        "lower_best_log_A": log_a_values[opt_q],
        "upper_best_log_A": log_a_values[opt_r],
    }


def _block_translation(
    b: tuple[Fraction, ...],
    h: tuple[Fraction, ...],
    start: int,
    tau: int,
) -> float:
    return sum(_translation_terms(_block_values(b, start, tau), _block_values(h, start, tau)))


def _block_slope_a(b_block: tuple[Fraction, ...]) -> float:
    tau = len(b_block)
    exponent = sum((value + 1 for value in b_block), Fraction(0))
    return math.exp(tau * math.log(3.0) - float(exponent) * math.log(2.0))


def _edge_row(
    *,
    case_id: int,
    edge_id: int,
    source: str,
    stage: str,
    m: int,
    n: int,
    d: int,
    zeta: tuple[int, ...],
    g: tuple[Fraction, ...],
    q: int,
) -> dict[str, object]:
    u = m * n
    tau = m * d
    r = (q + tau) % u
    b, h, _baseline_range = _column_floor_decomposition(g, tau=tau, m=m, n=n)
    b_pre = _block_values(b, (q - tau) % u, tau)
    h_pre = _block_values(h, (q - tau) % u, tau)
    b_dist = _block_values(b, q, tau)
    h_dist = _block_values(h, q, tau)
    terms_pre = _translation_terms(b_pre, h_pre)
    terms_dist = _translation_terms(b_dist, h_dist)
    deltas = tuple(left - right for left, right in zip(terms_pre, terms_dist, strict=True))
    prefix: list[float] = []
    running = 0.0
    for delta in deltas:
        running += delta
        prefix.append(running)
    tail: list[float] = []
    running_tail = 0.0
    for delta in reversed(deltas):
        running_tail += delta
        tail.append(running_tail)
    tail = list(reversed(tail))
    debt = -sum(delta for delta in deltas if delta < 0)
    recovery = sum(delta for delta in deltas if delta > 0)
    baseline_tail_pre = _baseline_tail_exponents(b_pre)
    baseline_tail_dist = _baseline_tail_exponents(b_dist)
    baseline_tail_delta = tuple(
        left - right for left, right in zip(baseline_tail_pre, baseline_tail_dist, strict=True)
    )
    height_delta = tuple(left - right for left, right in zip(h_pre, h_dist, strict=True))
    levels = _centered_levels(g)
    log_a_values = _all_log_a_values(g)
    selector = _selector_data(levels, log_a_values)
    min_level = min(levels)
    max_level = max(levels)
    c_pre = sum(terms_pre)
    c_dist = sum(terms_dist)
    orbit_c = tuple(_block_translation(b, h, (q + step * tau) % u, tau) for step in range(n))
    a_slope = _block_slope_a(b_dist)
    green_e = sum((a_slope ** (n - 1 - step)) * orbit_c[step] for step in range(1, n))
    green_r = green_e / c_dist if c_dist else math.inf
    h_jump = float(levels[r] - levels[q])
    denominator = (2.0**h_jump) - 2.0 * a_slope
    numerator = 2.0 - (2.0**h_jump) * (a_slope ** (n - 1))
    green_theta = numerator / denominator if denominator else math.inf
    green_margin = green_r - green_theta
    gamma = (2.0**float(h[q])) - 2.0 * a_slope * (2.0**float(h[r]))
    opt_q = int(selector["opt_q"])
    opt_r = int(selector["opt_r"])
    lower_best_log_a = float(selector["lower_best_log_A"])
    upper_best_log_a = float(selector["upper_best_log_A"])
    return {
        "case_id": case_id,
        "edge_id": edge_id,
        "source": source,
        "source_stage": stage,
        "m": m,
        "N": n,
        "d": d,
        "u": u,
        "tau": tau,
        "zeta": json.dumps(zeta),
        "q": q,
        "r": r,
        "S_q": _fraction_string(levels[q]),
        "S_r": _fraction_string(levels[r]),
        "H": _fraction_string(levels[r] - levels[q]),
        "q_is_global_min": levels[q] == min_level,
        "r_is_global_max": levels[r] == max_level,
        "plateau_edge": levels[q] == min_level and levels[r] == max_level,
        "q_is_lower_optimizer": q == opt_q,
        "r_is_upper_optimizer": r == opt_r,
        "optimized_pair_edge": q == opt_q and r == opt_r,
        "opt_q": opt_q,
        "opt_r": opt_r,
        "q_log_A": f"{log_a_values[q]:.17g}",
        "r_log_A": f"{log_a_values[r]:.17g}",
        "lower_best_log_A": f"{lower_best_log_a:.17g}",
        "upper_best_log_A": f"{upper_best_log_a:.17g}",
        "lower_A_gap": f"{(lower_best_log_a - log_a_values[q]):.17g}",
        "upper_A_gap": f"{(log_a_values[r] - upper_best_log_a):.17g}",
        "C_predecessor": f"{c_pre:.17g}",
        "C_distinguished": f"{c_dist:.17g}",
        "C_difference": f"{(c_pre - c_dist):.17g}",
        "predecessor_ratio": f"{(c_pre / c_dist):.17g}" if c_dist else "inf",
        "block_slope_a": f"{a_slope:.17g}",
        "green_R": f"{green_r:.17g}",
        "green_Theta": f"{green_theta:.17g}",
        "green_margin": f"{green_margin:.17g}",
        "green_strong_positive": green_margin > 0.0,
        "gamma": f"{gamma:.17g}",
        "gamma_positive": gamma > 0.0,
        "height_delta_word": _json_fraction(height_delta),
        "baseline_tail_delta_word": _json_fraction(baseline_tail_delta),
        "baseline_tail_all_zero": all(value == 0 for value in baseline_tail_delta),
        "term_delta_sign_word": "".join(_sign(delta) for delta in deltas),
        "min_prefix_delta": f"{min(prefix):.17g}",
        "min_tail_delta": f"{min(tail):.17g}",
        "debt": f"{debt:.17g}",
        "recovery": f"{recovery:.17g}",
        "recovery_ratio": f"{(recovery / debt):.17g}" if debt else "inf",
        "g_word": _json_fraction(g),
    }


def _iter_selected(args: argparse.Namespace):
    counts: Counter[tuple[str, str]] = Counter()
    seen: set[tuple[str, int, int, int, tuple[int, ...]]] = set()
    for path in args.input_csv:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                stage = _stage(row)
                if args.stage and stage not in args.stage:
                    continue
                if not row.get("m") or not row.get("N") or not row.get("d"):
                    continue
                zeta = _parse_zeta(row.get("zeta", ""))
                if zeta is None:
                    continue
                m = int(row["m"])
                n = int(row["N"])
                d = int(row["d"])
                key = (path.name, m, n, d, zeta)
                if args.unique and key in seen:
                    continue
                seen.add(key)
                stage_key = (path.name, stage)
                if args.max_per_source_stage is not None and counts[stage_key] >= args.max_per_source_stage:
                    continue
                counts[stage_key] += 1
                yield path.name, stage, m, n, d, zeta


def _write_summary(
    output_md: Path,
    output_csv: Path,
    scanned: int,
    rows: list[dict[str, object]],
    elapsed: float,
) -> None:
    n_counts = Counter(str(row["N"]) for row in rows)
    plateau_rows = [row for row in rows if str(row["plateau_edge"]) == "True"]
    lower_optimizer_rows = [row for row in plateau_rows if str(row["q_is_lower_optimizer"]) == "True"]
    upper_optimizer_rows = [row for row in plateau_rows if str(row["r_is_upper_optimizer"]) == "True"]
    optimized_rows = [row for row in rows if str(row["optimized_pair_edge"]) == "True"]
    optimized_gamma_rows = [row for row in optimized_rows if str(row["gamma_positive"]) == "True"]
    plateau_positive = sum(float(row["C_difference"]) > 0 for row in plateau_rows)
    plateau_green_positive = sum(str(row["green_strong_positive"]) == "True" for row in plateau_rows)
    lower_positive = sum(float(row["C_difference"]) > 0 for row in lower_optimizer_rows)
    lower_green_positive = sum(str(row["green_strong_positive"]) == "True" for row in lower_optimizer_rows)
    upper_positive = sum(float(row["C_difference"]) > 0 for row in upper_optimizer_rows)
    upper_green_positive = sum(str(row["green_strong_positive"]) == "True" for row in upper_optimizer_rows)
    optimized_positive = sum(float(row["C_difference"]) > 0 for row in optimized_rows)
    optimized_green_positive = sum(str(row["green_strong_positive"]) == "True" for row in optimized_rows)
    optimized_gamma_positive = sum(float(row["C_difference"]) > 0 for row in optimized_gamma_rows)
    optimized_gamma_green_positive = sum(
        str(row["green_strong_positive"]) == "True" for row in optimized_gamma_rows
    )
    all_positive = sum(float(row["C_difference"]) > 0 for row in rows)
    all_green_positive = sum(str(row["green_strong_positive"]) == "True" for row in rows)
    baseline_tail_zero = sum(str(row["baseline_tail_all_zero"]) == "True" for row in rows)
    lines = [
        "# Abstract Monodromy Edge Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- selected abstract rows: `{scanned}`",
        f"- emitted edge rows: `{len(rows)}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Counts",
        "",
        "```text",
        f"N counts by edge rows: {dict(sorted(n_counts.items()))}",
        f"C_predecessor > C_distinguished: {all_positive}/{len(rows)}",
        f"Green R > Theta: {all_green_positive}/{len(rows)}",
        f"baseline-tail delta all zero: {baseline_tail_zero}/{len(rows)}",
        f"plateau edges: {len(plateau_rows)}",
        f"plateau edge C_predecessor > C_distinguished: {plateau_positive}/{len(plateau_rows)}",
        f"plateau edge Green R > Theta: {plateau_green_positive}/{len(plateau_rows)}",
        f"lower-optimized plateau edges: {len(lower_optimizer_rows)}",
        f"lower-optimized C_predecessor > C_distinguished: {lower_positive}/{len(lower_optimizer_rows)}",
        f"lower-optimized Green R > Theta: {lower_green_positive}/{len(lower_optimizer_rows)}",
        f"upper-optimized plateau edges: {len(upper_optimizer_rows)}",
        f"upper-optimized C_predecessor > C_distinguished: {upper_positive}/{len(upper_optimizer_rows)}",
        f"upper-optimized Green R > Theta: {upper_green_positive}/{len(upper_optimizer_rows)}",
        f"optimized pair edges: {len(optimized_rows)}",
        f"optimized pair C_predecessor > C_distinguished: {optimized_positive}/{len(optimized_rows)}",
        f"optimized pair Green R > Theta: {optimized_green_positive}/{len(optimized_rows)}",
        f"optimized pair edges with Gamma > 0: {len(optimized_gamma_rows)}",
        (
            "optimized Gamma-positive C_predecessor > C_distinguished: "
            f"{optimized_gamma_positive}/{len(optimized_gamma_rows)}"
        ),
        f"optimized Gamma-positive Green R > Theta: {optimized_gamma_green_positive}/{len(optimized_gamma_rows)}",
        "```",
        "",
        "## Plateau Edges",
        "",
        (
            "| case | edge | source | stage | m | N | d | q | r | opt q | opt r | "
            "opt | H | Cdiff | ratio | Green margin | sign word |"
        ),
        "|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|",
    ]
    for row in plateau_rows[:80]:
        lines.append(
            f"| {row['case_id']} | {row['edge_id']} | `{row['source']}` | `{row['source_stage']}` | "
            f"{row['m']} | {row['N']} | {row['d']} | {row['q']} | {row['r']} | "
            f"{row['opt_q']} | {row['opt_r']} | {row['optimized_pair_edge']} | {row['H']} | "
            f"{row['C_difference']} | {row['predecessor_ratio']} | {row['green_margin']} | "
            f"`{row['term_delta_sign_word']}` |"
        )
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    selected = 0
    rows: list[dict[str, object]] = []
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, stage, m, n, d, zeta in _iter_selected(args):
            status, g, _shift = _abstract_g(m, n, d, zeta)
            if status != "rational_profile":
                continue
            selected += 1
            u = m * n
            q_values = range(u) if args.all_q else range(0, u, m)
            for edge_id, q in enumerate(q_values):
                row = _edge_row(
                    case_id=selected,
                    edge_id=edge_id,
                    source=source,
                    stage=stage,
                    m=m,
                    n=n,
                    d=d,
                    zeta=zeta,
                    g=g,
                    q=q,
                )
                rows.append(row)
                writer.writerow(row)
                handle.flush()
            if selected % args.progress_interval == 0:
                print(f"PROGRESS selected={selected} edge_rows={len(rows)}", flush=True)
    elapsed = time.monotonic() - start
    _write_summary(args.output_md, args.output_csv, selected, rows, elapsed)
    print("=" * 72, flush=True)
    print(f"Selected abstract rows: {selected}", flush=True)
    print(f"Emitted edge rows:      {len(rows)}", flush=True)
    print(f"Wrote CSV:             {args.output_csv}", flush=True)
    print(f"Wrote markdown:        {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, action="append", required=True)
    parser.add_argument("--stage", action="append", default=[])
    parser.add_argument("--max-per-source-stage", type=int, default=20)
    parser.add_argument("--unique", action="store_true")
    parser.add_argument("--all-q", action="store_true")
    parser.add_argument("--progress-interval", type=int, default=10)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/abstract_monodromy_edges_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/abstract_monodromy_edges_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print("Abstract monodromy edge probe", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run(args)


if __name__ == "__main__":
    main()
