#!/usr/bin/env python3
"""Probe even-order affine monodromy slack for terminal-full records.

By default the probe uses the terminal-full column-floor decomposition

    g_i = b_i + h_i - h_{i+1}

and computes the scalar monodromy invariant

    S_j = Gamma_j Ccal_j - 2 w_{j+1} C_j (1 - Lambda)

for the optimized transition q -> r = q + tau.  Accepted rows stream to CSV
and progress prints periodically so interrupted runs leave usable data.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record, iter_exhaustive  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "source",
    "mode",
    "ordinal",
    "u",
    "z",
    "g",
    "q",
    "r",
    "tau",
    "m",
    "N",
    "d",
    "r_half",
    "baseline_mode",
    "lambda",
    "a_from_lambda",
    "z_over_u",
    "tau_z_over_u",
    "baseline_block_sum",
    "opposite_baseline_block_sum",
    "delta_B_optimized",
    "max_abs_delta_B",
    "opposite_slopes_all_equal",
    "A_block",
    "A_opp",
    "slope_ratio",
    "relative_coupling",
    "Lambda",
    "Lambda_from_lambda",
    "C_block",
    "C_predecessor",
    "C_word",
    "Ccal",
    "G_block",
    "G_word",
    "H_block",
    "H_word",
    "h_q",
    "h_r",
    "w_q",
    "w_r",
    "Gamma",
    "Gamma_positive",
    "threshold_T",
    "Y_q",
    "Y_minus_T",
    "S_monodromy",
    "T_exact_corrected",
    "S_normalized",
    "epsilon_exact",
    "R_forcing",
    "Theta_strong",
    "Theta_exact",
    "R_minus_Theta",
    "R_minus_Theta_exact",
    "predecessor_ratio",
    "predecessor_strong_sufficient",
    "predecessor_exact_sufficient",
    "min_repayment_k_strong",
    "min_repayment_k_exact",
    "easy_threshold_auto",
    "hard_regime",
    "Phi_from_S",
    "Phi_direct",
    "Phi_gap",
    "A_margin_exact",
    "terminal_full_all_active",
    "nearest_period",
    "nearest_period_distance",
    "branch_label",
]


@dataclass(frozen=True)
class MonodromyRow:
    row: dict[str, object]
    s_value: float
    phi_value: float


def _fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _pow2_fraction(value: Fraction) -> float:
    return math.exp(math.log(2.0) * float(value))


def _height_profile(g: tuple[int, ...]) -> tuple[Fraction, ...]:
    """Return h with h_0=0 and g_i = z/u + h_i - h_{i+1}."""
    u = len(g)
    mean = Fraction(sum(g), u)
    h = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += mean - value
        h.append(current)
    return tuple(h)


def _centered_levels(g: tuple[int, ...]) -> tuple[Fraction, ...]:
    u = len(g)
    mean = Fraction(sum(g), u)
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += Fraction(value) - mean
        levels.append(current)
    return tuple(levels)


def _orbit_indices(u: int, tau: int, residue: int, n_orbit: int) -> tuple[int, ...]:
    return tuple((residue + step * tau) % u for step in range(n_orbit))


def _baseline_and_height(
    g: tuple[int, ...],
    *,
    tau: int,
    m: int,
    n_orbit: int,
    mode: str,
) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
    u = len(g)
    mean = Fraction(sum(g), u)
    if mode == "canonical":
        return (tuple(mean for _ in range(u)), _height_profile(g))
    if mode != "column-floor":
        raise ValueError(f"unknown baseline mode {mode!r}")

    levels = _centered_levels(g)
    column_floors = [
        min(levels[index] for index in _orbit_indices(u, tau, residue, n_orbit))
        for residue in range(m)
    ]
    inner_heights = [levels[index] - column_floors[index % m] for index in range(u)]
    # With H_i=S_i-B_{i mod m}, the centered equation gives
    # g_i = z/u + B_{i+1}-B_i + H_{i+1}-H_i.  Use h_i=-H_i up to a common
    # shift so the affine conjugation has g_i=b_i+h_i-h_{i+1}.
    max_inner = max(inner_heights)
    h = tuple(max_inner - value for value in inner_heights)
    b = tuple(
        mean + column_floors[(index + 1) % m] - column_floors[index % m]
        for index in range(u)
    )
    for index, gap in enumerate(g):
        reconstructed = b[index] + h[index] - h[(index + 1) % u]
        if reconstructed != gap:
            raise ValueError(
                f"baseline decomposition failed at {index}: {reconstructed} != {gap}"
            )
    return b, h


def _x_profile(g: tuple[int, ...]) -> tuple[float, ...]:
    """Return the positive cyclic fixed point for X_{i+1}=(3X_i+1)/2^(g_i+1)."""
    alpha = 1.0
    beta = 0.0
    for value in g:
        divisor = float(2 ** (value + 1))
        alpha *= 3.0 / divisor
        beta = beta * 3.0 / divisor + 1.0 / divisor
    if not alpha < 1.0:
        raise ValueError("expected contracting X-cycle")
    x0 = beta / (1.0 - alpha)
    values = [x0]
    current = x0
    for value in g[:-1]:
        current = (3.0 * current + 1.0) / float(2 ** (value + 1))
        values.append(current)
    return tuple(values)


def _block_translation(
    *,
    start: int,
    length: int,
    u: int,
    alpha: tuple[float, ...],
    beta: tuple[float, ...],
) -> tuple[float, float]:
    multiplier = 1.0
    for offset in range(length):
        multiplier *= alpha[(start + offset) % u]
    total = 0.0
    for offset in range(length):
        index = (start + offset) % u
        tail = 1.0
        for later in range(offset + 1, length):
            tail *= alpha[(start + later) % u]
        total += tail * beta[index]
    return multiplier, total


def _full_translation_from(
    *,
    start: int,
    tau: int,
    n_orbit: int,
    u: int,
    a_blocks: dict[int, float],
    c_blocks: dict[int, float],
) -> float:
    total = 0.0
    for step in range(n_orbit):
        index = (start + step * tau) % u
        tail = 1.0
        for later in range(step + 1, n_orbit):
            tail *= a_blocks[(start + later * tau) % u]
        total += tail * c_blocks[index]
    return total


def _least_period(values: tuple[int, ...]) -> tuple[int | str, int | str]:
    u = len(values)
    candidates = [period for period in range(1, u) if u % period == 0]
    if not candidates:
        return "", ""
    best = min(
        candidates,
        key=lambda period: (sum(values[i] != values[i % period] for i in range(u)), period),
    )
    distance = sum(values[i] != values[i % best] for i in range(u))
    return best, distance


def _block_baseline_sum(b: tuple[Fraction, ...], start: int, length: int) -> Fraction:
    u = len(b)
    return sum((b[(start + offset) % u] for offset in range(length)), Fraction(0))


def _block_gap_sum(g: tuple[int, ...], start: int, length: int) -> int:
    u = len(g)
    return sum(g[(start + offset) % u] for offset in range(length))


def _json_float_list(values: list[float]) -> str:
    return json.dumps([f"{value:.17g}" for value in values])


def _json_fraction_list(values: list[Fraction]) -> str:
    return json.dumps([_fraction_text(value) for value in values])


def _build_row(  # noqa: C901
    case_id: int,
    source: str,
    mode: str,
    ordinal: int,
    record,
    *,
    baseline_mode: str = "column-floor",
) -> MonodromyRow | None:
    u = record.u
    z = record.z
    tau = record.tau
    m = record.tau_gcd
    if m == 0:
        return None
    n_orbit = u // m
    if n_orbit < 2:
        return None
    if not record.terminal_full_all_active:
        return None
    if record.r != (record.q + tau) % u:
        return None

    mean = Fraction(z, u)
    d_value = tau // m
    b, h = _baseline_and_height(
        record.g,
        tau=tau,
        m=m,
        n_orbit=n_orbit,
        mode=baseline_mode,
    )
    x = _x_profile(record.g)
    y = tuple(x_i / _pow2_fraction(h_i) for x_i, h_i in zip(x, h, strict=True))
    alpha = tuple(3.0 / _pow2_fraction(value + 1) for value in b)
    beta = tuple(_pow2_fraction(-h_i) / _pow2_fraction(b_i + 1) for b_i, h_i in zip(b, h, strict=True))
    r_half = n_orbit // 2
    a_blocks: dict[int, float] = {}
    c_blocks: dict[int, float] = {}
    block_sums: dict[int, Fraction] = {}
    gap_sums: dict[int, int] = {}
    for step in range(n_orbit):
        start = (record.q + step * tau) % u
        a_blocks[start], c_blocks[start] = _block_translation(
            start=start,
            length=tau,
            u=u,
            alpha=alpha,
            beta=beta,
        )
        block_sums[start] = _block_baseline_sum(b, start, tau)
        gap_sums[start] = _block_gap_sum(record.g, start, tau)
    a_block = a_blocks[record.q]
    a_opp = a_blocks[(record.q + r_half * tau) % u] if n_orbit % 2 == 0 else math.nan
    c_block = c_blocks[record.q]
    predecessor_start = (record.q + (n_orbit - 1) * tau) % u
    c_predecessor = c_blocks[predecessor_start]
    ccal = _full_translation_from(
        start=record.q,
        tau=tau,
        n_orbit=n_orbit,
        u=u,
        a_blocks=a_blocks,
        c_blocks=c_blocks,
    )
    lam = math.prod(a_blocks[(record.q + step * tau) % u] for step in range(n_orbit))
    lambda_row = (2.0 ** (u + z)) / (3.0**u)
    a_from_lambda = lambda_row ** (-tau / u)
    lambda_full = lambda_row ** (-d_value)
    w_q = _pow2_fraction(h[record.q])
    w_r = _pow2_fraction(h[record.r])
    gamma = w_q - 2.0 * w_r * a_block
    s_mono = gamma * ccal - 2.0 * w_r * c_block * (1.0 - lam)
    phi_from_s = s_mono / (1.0 - lam)
    phi_direct = x[record.q] - 2.0 * x[record.r]
    threshold = math.inf if gamma == 0 else (2.0 * w_r * c_block / gamma)
    period, distance = _least_period(record.g)
    block_sum = block_sums[record.q]
    if n_orbit % 2 == 0:
        opposite_start = (record.q + r_half * tau) % u
        opposite_block_sum = block_sums[opposite_start]
        delta_b = opposite_block_sum - block_sum
        all_delta_b = [
            block_sums[(record.q + (step + r_half) * tau) % u]
            - block_sums[(record.q + step * tau) % u]
            for step in range(r_half)
        ]
        max_abs_delta_b = max(abs(value) for value in all_delta_b)
        slopes_equal = max_abs_delta_b == 0
    else:
        opposite_block_sum = Fraction(0)
        delta_b = Fraction(0)
        max_abs_delta_b = Fraction(0)
        slopes_equal = ""
    relative_coupling = (
        (a_block - a_opp) / (a_block + a_opp)
        if n_orbit % 2 == 0 and (a_block + a_opp) != 0.0
        else math.nan
    )
    block_starts = [(record.q + step * tau) % u for step in range(n_orbit)]
    c_word = [c_blocks[start] for start in block_starts]
    g_word = [gap_sums[start] for start in block_starts]
    tau_z_over_u = Fraction(tau * z, u)
    h_word = [Fraction(value) - tau_z_over_u for value in g_word]
    h_block = h[record.q] - h[record.r]
    h_from_gap = Fraction(gap_sums[record.q]) - tau_z_over_u
    if h_block != h_from_gap:
        raise ValueError(f"height jump mismatch: {h_block} != {h_from_gap}")
    forcing_tail = sum((a_block ** (n_orbit - 1 - step)) * c_word[step] for step in range(1, n_orbit))
    r_forcing = forcing_tail / c_block if c_block != 0.0 else math.inf
    two_h = _pow2_fraction(h_block)
    denominator = two_h - 2.0 * a_block
    theta_strong = (
        (2.0 - two_h * (a_block ** (n_orbit - 1))) / denominator
        if denominator != 0.0
        else math.inf
    )
    d_denominator = (2 ** (u + z)) - (3**u)
    b_constant = 3 ** (u - 1)
    epsilon_exact = b_constant * (1.0 - lam) / (d_denominator * w_r * c_block)
    theta_exact = (
        theta_strong - (epsilon_exact / denominator)
        if denominator != 0.0
        else math.inf
    )
    t_exact = d_denominator * s_mono + b_constant * (1.0 - lam)
    s_normalized = s_mono / (w_r * c_block)
    predecessor_ratio = c_predecessor / c_block
    partial = 0.0
    min_k_strong: int | str = ""
    min_k_exact: int | str = ""
    for k in range(1, n_orbit):
        partial += (a_block ** (k - 1)) * c_blocks[(record.q - k * tau) % u] / c_block
        if min_k_strong == "" and partial > theta_strong:
            min_k_strong = k
        if min_k_exact == "" and partial > theta_exact:
            min_k_exact = k
    easy_auto = two_h * (a_block ** (n_orbit - 1)) >= 2.0
    hard_regime = (2.0 * a_block) < two_h < (2.0 * (a_block ** (1 - n_orbit)))
    row = {
        "case_id": case_id,
        "source": source,
        "mode": mode,
        "ordinal": ordinal,
        "u": u,
        "z": z,
        "g": json.dumps(record.g),
        "q": record.q,
        "r": record.r,
        "tau": tau,
        "m": m,
        "N": n_orbit,
        "d": d_value,
        "r_half": r_half,
        "baseline_mode": baseline_mode,
        "lambda": f"{lambda_row:.17g}",
        "a_from_lambda": f"{a_from_lambda:.17g}",
        "z_over_u": _fraction_text(mean),
        "tau_z_over_u": _fraction_text(tau_z_over_u),
        "baseline_block_sum": _fraction_text(block_sum),
        "opposite_baseline_block_sum": _fraction_text(opposite_block_sum),
        "delta_B_optimized": _fraction_text(delta_b),
        "max_abs_delta_B": _fraction_text(max_abs_delta_b),
        "opposite_slopes_all_equal": slopes_equal,
        "A_block": f"{a_block:.17g}",
        "A_opp": f"{a_opp:.17g}",
        "slope_ratio": f"{(a_opp / a_block):.17g}" if n_orbit % 2 == 0 else "",
        "relative_coupling": f"{relative_coupling:.17g}",
        "Lambda": f"{lam:.17g}",
        "Lambda_from_lambda": f"{lambda_full:.17g}",
        "C_block": f"{c_block:.17g}",
        "C_predecessor": f"{c_predecessor:.17g}",
        "C_word": _json_float_list(c_word),
        "Ccal": f"{ccal:.17g}",
        "G_block": gap_sums[record.q],
        "G_word": json.dumps(g_word),
        "H_block": _fraction_text(h_block),
        "H_word": _json_fraction_list(h_word),
        "h_q": _fraction_text(h[record.q]),
        "h_r": _fraction_text(h[record.r]),
        "w_q": f"{w_q:.17g}",
        "w_r": f"{w_r:.17g}",
        "Gamma": f"{gamma:.17g}",
        "Gamma_positive": gamma > 0.0,
        "threshold_T": f"{threshold:.17g}",
        "Y_q": f"{y[record.q]:.17g}",
        "Y_minus_T": f"{(y[record.q] - threshold):.17g}",
        "S_monodromy": f"{s_mono:.17g}",
        "T_exact_corrected": f"{t_exact:.17g}",
        "S_normalized": f"{s_normalized:.17g}",
        "epsilon_exact": f"{epsilon_exact:.17g}",
        "R_forcing": f"{r_forcing:.17g}",
        "Theta_strong": f"{theta_strong:.17g}",
        "Theta_exact": f"{theta_exact:.17g}",
        "R_minus_Theta": f"{(r_forcing - theta_strong):.17g}",
        "R_minus_Theta_exact": f"{(r_forcing - theta_exact):.17g}",
        "predecessor_ratio": f"{predecessor_ratio:.17g}",
        "predecessor_strong_sufficient": predecessor_ratio > theta_strong,
        "predecessor_exact_sufficient": predecessor_ratio > theta_exact,
        "min_repayment_k_strong": min_k_strong,
        "min_repayment_k_exact": min_k_exact,
        "easy_threshold_auto": easy_auto,
        "hard_regime": hard_regime,
        "Phi_from_S": f"{phi_from_s:.17g}",
        "Phi_direct": f"{phi_direct:.17g}",
        "Phi_gap": f"{(phi_from_s - phi_direct):.17g}",
        "A_margin_exact": f"{record.exact_margin:.17g}",
        "terminal_full_all_active": record.terminal_full_all_active,
        "nearest_period": period,
        "nearest_period_distance": distance,
        "branch_label": f"terminal_full_even_N{n_orbit}",
    }
    return MonodromyRow(row=row, s_value=s_mono, phi_value=phi_direct)


def _parse_word(text: str) -> tuple[int, ...]:
    value = json.loads(text)
    if not isinstance(value, list) or not all(isinstance(item, int) and item >= 0 for item in value):
        raise argparse.ArgumentTypeError("--include-word expects a JSON list of nonnegative integers")
    return tuple(value)


def _iter_source(args: argparse.Namespace):
    ordinal = 0
    for word in args.include_word:
        ordinal += 1
        yield "include_word", word, ordinal
    for path in args.input_csv:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                if row.get("stage") and args.stage and row["stage"] not in args.stage:
                    continue
                raw = row.get("candidate_g") or row.get("g")
                if not raw or raw == "[]":
                    continue
                ordinal += 1
                yield f"input_csv:{path.name}", tuple(int(value) for value in json.loads(raw)), ordinal
    if not args.skip_exhaustive:
        yield from iter_exhaustive(args.max_uz)


def _write_summary(
    *,
    output_md: Path,
    output_csv: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
    accepted: int,
    rows: list[MonodromyRow],
) -> None:
    n_counts = Counter(str(row.row["N"]) for row in rows)
    positive_s = sum(1 for row in rows if row.s_value > 0)
    positive_phi = sum(1 for row in rows if row.phi_value > 0)
    gamma_positive = sum(1 for row in rows if float(row.row["Gamma"]) > 0)
    opposite_equal = sum(1 for row in rows if bool(row.row["opposite_slopes_all_equal"]))
    strong_positive = sum(1 for row in rows if float(row.row["S_monodromy"]) > 0)
    exact_positive = sum(1 for row in rows if float(row.row["T_exact_corrected"]) > 0)
    predecessor_strong = sum(1 for row in rows if bool(row.row["predecessor_strong_sufficient"]))
    predecessor_exact = sum(1 for row in rows if bool(row.row["predecessor_exact_sufficient"]))
    hard_regime = sum(1 for row in rows if bool(row.row["hard_regime"]))
    worst_s = sorted(rows, key=lambda item: item.s_value)[: args.report_top]
    worst_phi = sorted(rows, key=lambda item: item.phi_value)[: args.report_top]
    lines = [
        "# Even Affine Monodromy Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- output CSV: `{output_csv}`",
        f"- max_uz: `{args.max_uz}`",
        f"- scanned candidates: `{scanned}`",
        f"- accepted terminal-full monodromy cases: `{accepted}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        "",
        "## Counts",
        "",
        "```text",
        f"S_monodromy > 0: {positive_s}/{accepted}",
        f"T_exact_corrected > 0: {exact_positive}/{accepted}",
        f"Phi_direct > 0: {positive_phi}/{accepted}",
        f"Gamma > 0: {gamma_positive}/{accepted}",
        f"strong normalized target > 0: {strong_positive}/{accepted}",
        f"predecessor strong sufficient: {predecessor_strong}/{accepted}",
        f"predecessor exact sufficient: {predecessor_exact}/{accepted}",
        f"hard regime: {hard_regime}/{accepted}",
        f"opposite slopes all equal: {opposite_equal}/{accepted}",
        f"N counts: {dict(sorted(n_counts.items()))}",
        "```",
        "",
        "## Smallest S_monodromy",
        "",
        "| case | u | z | N | q | r | S | Phi | Gamma | g |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for item in worst_s:
        row = item.row
        lines.append(
            f"| {row['case_id']} | {row['u']} | {row['z']} | {row['N']} | "
            f"{row['q']} | {row['r']} | {row['S_monodromy']} | "
            f"{row['Phi_direct']} | {row['Gamma']} | `{row['g']}` |"
        )
    lines.extend(
        [
            "",
            "## Forcing Ratio Diagnostics",
            "",
            "| case | N | H | R | Theta | R-Theta | Cprev/C | k strong | k exact |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for item in worst_s:
        row = item.row
        lines.append(
            f"| {row['case_id']} | {row['N']} | {row['H_block']} | "
            f"{row['R_forcing']} | {row['Theta_strong']} | {row['R_minus_Theta']} | "
            f"{row['predecessor_ratio']} | {row['min_repayment_k_strong']} | "
            f"{row['min_repayment_k_exact']} |"
        )
    lines.extend(
        [
            "",
            "## Smallest Phi Direct",
            "",
            "| case | u | z | N | q | r | Phi | S | Gamma | g |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
    )
    for item in worst_phi:
        row = item.row
        lines.append(
            f"| {row['case_id']} | {row['u']} | {row['z']} | {row['N']} | "
            f"{row['q']} | {row['r']} | {row['Phi_direct']} | "
            f"{row['S_monodromy']} | {row['Gamma']} | `{row['g']}` |"
        )
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    last = start
    scanned = 0
    accepted = 0
    rows: list[MonodromyRow] = []
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, g, ordinal in _iter_source(args):
            scanned += 1
            record = build_record(source=source, mode="exhaustive", ordinal=ordinal, attempts=ordinal, g=g)
            if record is None:
                continue
            row = _build_row(
                accepted + 1,
                source,
                "exhaustive",
                ordinal,
                record,
                baseline_mode=args.baseline_mode,
            )
            if row is None:
                continue
            accepted += 1
            rows.append(row)
            writer.writerow(row.row)
            handle.flush()
            now = time.monotonic()
            if accepted % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                best_s = min((item.s_value for item in rows), default=math.inf)
                print(
                    f"PROGRESS accepted={accepted} scanned={scanned} "
                    f"elapsed={now - start:.2f}s best_S={best_s:.6g}",
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    _write_summary(
        output_md=args.output_md,
        output_csv=args.output_csv,
        args=args,
        elapsed=elapsed,
        scanned=scanned,
        accepted=accepted,
        rows=rows,
    )
    print("=" * 72, flush=True)
    print(f"Scanned candidates: {scanned}", flush=True)
    print(f"Accepted rows:      {accepted}", flush=True)
    print(f"Elapsed seconds:    {elapsed:.3f}", flush=True)
    print(f"Wrote CSV:          {args.output_csv}", flush=True)
    print(f"Wrote markdown:     {args.output_md}", flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--skip-exhaustive", action="store_true")
    parser.add_argument("--include-word", type=_parse_word, action="append", default=[])
    parser.add_argument("--input-csv", type=Path, action="append", default=[])
    parser.add_argument("--stage", action="append", default=[])
    parser.add_argument("--baseline-mode", choices=["column-floor", "canonical"], default="column-floor")
    parser.add_argument("--report-top", type=int, default=20)
    parser.add_argument("--progress-interval", type=int, default=10)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/even_affine_monodromy_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/even_affine_monodromy_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(f"Even affine monodromy probe: max_uz={args.max_uz}", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run(args)


if __name__ == "__main__":
    main()
