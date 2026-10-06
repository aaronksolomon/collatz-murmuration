#!/usr/bin/env python3
"""Probe exact zero-return block compression for the rho local ladder.

This is the theorem-facing block audit for
``rho-local-ladder-proof-work.md`` section "Zero-return block compression".
For each nonbalanced positive-multiplier gap necklace, it computes the
plateau-optimized extremal pair, forms the exact zero-return blocks, and checks

    A_q - 2 A_r = sum_j C_j.

The tool streams row and periodic necklace progress to stdout.  Outputs are
durable by default:

    working_data/zero_return_blocks_<date>.csv
    working_data/zero_return_blocks_<date>.md
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_chain_charging import (  # noqa: E402
    all_A_values,
    all_necklaces,
    balanced_canonical,
    centered_walk,
    compute_profile,
    find_extremal_pair_naive,
    find_extremal_pair_plateau,
    global_weighted_sum,
)


@dataclass(frozen=True)
class ZeroBlock:
    index: int
    start: int
    end: int
    width: int
    weight_start: int
    internal_surplus: int
    debt: int
    c_value: int
    e_value: Fraction
    min_delta: int | None
    max_delta: int | None
    n_surplus_terms: int
    n_neutral_terms: int


@dataclass(frozen=True)
class ShiftedPair:
    index: int
    shift: int
    q_shift: int
    r_shift: int
    a_q_shift: int
    a_r_shift: int
    d_value: int
    a_q_drop: int
    a_r_raise: int
    prefix_c_before: int
    d0_minus_d: int
    d_minus_next: int
    c_value: int
    candidate_a_sign_match: bool
    candidate_b_sign_match: bool


@dataclass(frozen=True)
class NecklaceAudit:
    g: tuple[int, ...]
    q: int
    r: int
    q_naive: int
    r_naive: int
    plateau_changed: bool
    gsum: int
    sum_c: int
    identity_ok: bool
    zero_returns: tuple[int, ...]
    n_blocks: int
    n_underfunded: int
    n_negative_c: int
    min_c: int
    min_prefix_c: int
    cycle_average_margin: Fraction
    total_surplus: int
    total_debt: int
    delta_hist: dict[int, int]
    blocks: tuple[ZeroBlock, ...]
    shifted_pairs: tuple[ShiftedPair, ...]
    candidate_a_matches: int
    candidate_a_total: int
    candidate_b_matches: int
    candidate_b_total: int
    plateau_shift_violations: int


def _sign(value: int) -> int:
    return (value > 0) - (value < 0)


def _fmt_fraction(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _delta_hist(delta: list[int]) -> dict[int, int]:
    hist: dict[int, int] = {}
    for value in delta:
        hist[value] = hist.get(value, 0) + 1
    return hist


def _weight_at(t: int, u: int, pr: list[int]) -> int:
    return (2**t) * (3 ** (u - 1 - t)) * (2 ** pr[t])


def compute_zero_blocks(delta: list[int], weights: list[int], pr: list[int]) -> tuple[ZeroBlock, ...]:
    """Return exact zero-return block decomposition.

    ``delta[t - 1]`` and ``weights[t - 1]`` represent the theorem's
    ``Delta_t`` and ``W_t`` for ``1 <= t < u``.  The artificial endpoint
    ``a_0 = 0`` uses ``W_0 = 3^(u-1)``.
    """
    u = len(delta) + 1
    zero_returns = [0]
    zero_returns.extend(t for t in range(1, u) if delta[t - 1] == 0)
    zero_returns.append(u)

    blocks: list[ZeroBlock] = []
    for j in range(len(zero_returns) - 1):
        a_j = zero_returns[j]
        a_next = zero_returns[j + 1]
        internal_ts = range(a_j + 1, a_next)
        internal_terms = [weights[t - 1] * (2 ** delta[t - 1] - 2) for t in internal_ts]
        internal_surplus = sum(internal_terms)
        weight_start = _weight_at(a_j, u, pr)
        debt = 0 if j == 0 else weight_start
        c_value = internal_surplus - debt
        e_value = Fraction(internal_surplus, weight_start)
        internal_deltas = [delta[t - 1] for t in internal_ts]
        blocks.append(
            ZeroBlock(
                index=j,
                start=a_j,
                end=a_next,
                width=a_next - a_j,
                weight_start=weight_start,
                internal_surplus=internal_surplus,
                debt=debt,
                c_value=c_value,
                e_value=e_value,
                min_delta=min(internal_deltas) if internal_deltas else None,
                max_delta=max(internal_deltas) if internal_deltas else None,
                n_surplus_terms=sum(1 for value in internal_deltas if value >= 2),
                n_neutral_terms=sum(1 for value in internal_deltas if value == 1),
            )
        )
    return tuple(blocks)


def compute_shifted_pairs(
    *,
    blocks: tuple[ZeroBlock, ...],
    a_values: list[int],
    q: int,
    r: int,
) -> tuple[ShiftedPair, ...]:
    u = len(a_values)
    zero_starts = [block.start for block in blocks]
    d_values: list[int] = []
    shifted_indices: list[tuple[int, int]] = []
    for shift in zero_starts:
        q_shift = (q + shift) % u
        r_shift = (r + shift) % u
        shifted_indices.append((q_shift, r_shift))
        d_values.append(a_values[q_shift] - 2 * a_values[r_shift])

    prefix = 0
    records: list[ShiftedPair] = []
    d0 = d_values[0] if d_values else 0
    for index, block in enumerate(blocks):
        q_shift, r_shift = shifted_indices[index]
        d_value = d_values[index]
        d_next = d_values[(index + 1) % len(d_values)] if d_values else d_value
        d_minus_next = d_value - d_next
        d0_minus_d = d0 - d_value
        records.append(
            ShiftedPair(
                index=index,
                shift=block.start,
                q_shift=q_shift,
                r_shift=r_shift,
                a_q_shift=a_values[q_shift],
                a_r_shift=a_values[r_shift],
                d_value=d_value,
                a_q_drop=a_values[q] - a_values[q_shift],
                a_r_raise=a_values[r_shift] - a_values[r],
                prefix_c_before=prefix,
                d0_minus_d=d0_minus_d,
                d_minus_next=d_minus_next,
                c_value=block.c_value,
                candidate_a_sign_match=_sign(d_minus_next) == _sign(block.c_value),
                candidate_b_sign_match=_sign(d0_minus_d) == _sign(prefix),
            )
        )
        prefix += block.c_value
    return tuple(records)


def audit_necklace(g: tuple[int, ...]) -> NecklaceAudit:
    a_values = all_A_values(g)
    walk = centered_walk(g)
    q, r = find_extremal_pair_plateau(g, a_values, walk)
    q_naive, r_naive = find_extremal_pair_naive(g, a_values, walk)
    delta, weights, _pq, pr = compute_profile(g, q, r)
    gsum = global_weighted_sum(delta, weights)
    blocks = compute_zero_blocks(delta, weights, pr)
    sum_c = sum(block.c_value for block in blocks)
    prefix = 0
    min_prefix = None
    for block in blocks:
        prefix += block.c_value
        min_prefix = prefix if min_prefix is None else min(min_prefix, prefix)
    total_surplus = sum(block.internal_surplus for block in blocks)
    total_debt = sum(block.debt for block in blocks)
    total_weight = sum(block.weight_start for block in blocks)
    cycle_average_margin = (
        Fraction(total_surplus, total_weight) - Fraction(total_debt, total_weight) if total_weight else Fraction(0)
    )
    shifted_pairs = compute_shifted_pairs(blocks=blocks, a_values=a_values, q=q, r=r)
    candidate_a_total = len(shifted_pairs)
    candidate_b_total = len(shifted_pairs)
    candidate_a_matches = sum(1 for pair in shifted_pairs if pair.candidate_a_sign_match)
    candidate_b_matches = sum(1 for pair in shifted_pairs if pair.candidate_b_sign_match)
    plateau_shift_violations = sum(1 for pair in shifted_pairs if pair.a_q_drop < 0 or pair.a_r_raise < 0)
    return NecklaceAudit(
        g=g,
        q=q,
        r=r,
        q_naive=q_naive,
        r_naive=r_naive,
        plateau_changed=(q != q_naive or r != r_naive),
        gsum=gsum,
        sum_c=sum_c,
        identity_ok=(sum_c == gsum),
        zero_returns=tuple([block.start for block in blocks] + ([blocks[-1].end] if blocks else [])),
        n_blocks=len(blocks),
        n_underfunded=sum(1 for block in blocks[1:] if block.e_value < 1),
        n_negative_c=sum(1 for block in blocks if block.c_value < 0),
        min_c=min((block.c_value for block in blocks), default=0),
        min_prefix_c=min_prefix if min_prefix is not None else 0,
        cycle_average_margin=cycle_average_margin,
        total_surplus=total_surplus,
        total_debt=total_debt,
        delta_hist=_delta_hist(delta),
        blocks=blocks,
        shifted_pairs=shifted_pairs,
        candidate_a_matches=candidate_a_matches,
        candidate_a_total=candidate_a_total,
        candidate_b_matches=candidate_b_matches,
        candidate_b_total=candidate_b_total,
        plateau_shift_violations=plateau_shift_violations,
    )


def iter_rows(max_uz: int, include_primitive: bool) -> tuple[int, int, int, int, int]:
    for uz in range(4, max_uz + 1):
        for u in range(2, uz):
            z = uz - u
            if z <= 0 or 2 ** (u + z) <= 3**u:
                continue
            d = math.gcd(u, z)
            if d == 1 and not include_primitive:
                continue
            yield u, z, u // d, z // d, d


def probe_row(
    u: int,
    z: int,
    *,
    progress_interval: int,
    heartbeat_seconds: float,
    output: TextIO | None,
) -> list[NecklaceAudit]:
    balanced = balanced_canonical(u, z)
    audits: list[NecklaceAudit] = []
    row_start = time.monotonic()
    last_heartbeat = row_start
    seen = 0
    for g in all_necklaces(u, z):
        if g == balanced:
            continue
        seen += 1
        audit = audit_necklace(g)
        audits.append(audit)
        now = time.monotonic()
        if seen % progress_interval == 0 or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"PROGRESS row=({u},{z}) necklaces={seen} "
                f"elapsed={now - row_start:.2f}s min_G={min(a.gsum for a in audits)}",
                file=output,
                flush=True,
            )
            last_heartbeat = now
    return audits


CSV_FIELDS = [
    "u",
    "z",
    "U",
    "Z",
    "d",
    "g",
    "q",
    "r",
    "q_naive",
    "r_naive",
    "plateau_changed",
    "G",
    "sum_C",
    "identity_ok",
    "zero_returns",
    "n_blocks",
    "n_underfunded",
    "n_negative_C",
    "min_C",
    "min_prefix_C",
    "cycle_average_margin",
    "total_surplus",
    "total_debt",
    "delta_hist_json",
    "C_blocks",
    "E_blocks",
    "D_shifts",
    "Aq_drops",
    "Ar_raises",
    "D_minus_next",
    "prefix_C_before",
    "candidate_A_matches",
    "candidate_A_total",
    "candidate_B_matches",
    "candidate_B_total",
    "plateau_shift_violations",
]


def _row_to_csv(meta: tuple[int, int, int, int, int], audit: NecklaceAudit) -> dict[str, object]:
    u, z, U, Z, d = meta
    return {
        "u": u,
        "z": z,
        "U": U,
        "Z": Z,
        "d": d,
        "g": json.dumps(audit.g),
        "q": audit.q,
        "r": audit.r,
        "q_naive": audit.q_naive,
        "r_naive": audit.r_naive,
        "plateau_changed": int(audit.plateau_changed),
        "G": audit.gsum,
        "sum_C": audit.sum_c,
        "identity_ok": int(audit.identity_ok),
        "zero_returns": json.dumps(audit.zero_returns),
        "n_blocks": audit.n_blocks,
        "n_underfunded": audit.n_underfunded,
        "n_negative_C": audit.n_negative_c,
        "min_C": audit.min_c,
        "min_prefix_C": audit.min_prefix_c,
        "cycle_average_margin": _fmt_fraction(audit.cycle_average_margin),
        "total_surplus": audit.total_surplus,
        "total_debt": audit.total_debt,
        "delta_hist_json": json.dumps(audit.delta_hist, sort_keys=True),
        "C_blocks": json.dumps([block.c_value for block in audit.blocks]),
        "E_blocks": json.dumps([_fmt_fraction(block.e_value) for block in audit.blocks]),
        "D_shifts": json.dumps([pair.d_value for pair in audit.shifted_pairs]),
        "Aq_drops": json.dumps([pair.a_q_drop for pair in audit.shifted_pairs]),
        "Ar_raises": json.dumps([pair.a_r_raise for pair in audit.shifted_pairs]),
        "D_minus_next": json.dumps([pair.d_minus_next for pair in audit.shifted_pairs]),
        "prefix_C_before": json.dumps([pair.prefix_c_before for pair in audit.shifted_pairs]),
        "candidate_A_matches": audit.candidate_a_matches,
        "candidate_A_total": audit.candidate_a_total,
        "candidate_B_matches": audit.candidate_b_matches,
        "candidate_B_total": audit.candidate_b_total,
        "plateau_shift_violations": audit.plateau_shift_violations,
    }


def write_csv(rows: list[tuple[tuple[int, int, int, int, int], NecklaceAudit]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for meta, audit in rows:
            writer.writerow(_row_to_csv(meta, audit))


def write_markdown(
    rows: list[tuple[tuple[int, int, int, int, int], NecklaceAudit]],
    path: Path,
    *,
    elapsed: float,
    max_uz: int,
    include_primitive: bool,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    by_row: dict[tuple[int, int], tuple[tuple[int, int, int, int, int], list[NecklaceAudit]]] = {}
    for meta, audit in rows:
        key = (meta[0], meta[1])
        by_row.setdefault(key, (meta, []))[1].append(audit)

    identity_failures = [audit for _meta, audit in rows if not audit.identity_ok]
    nonpositive = [audit for _meta, audit in rows if audit.gsum <= 0]
    pointwise_failures = [audit for _meta, audit in rows if audit.n_negative_c > 0]
    prefix_failures = [audit for _meta, audit in rows if audit.min_prefix_c <= 0]
    plateau_shift_failures = [audit for _meta, audit in rows if audit.plateau_shift_violations > 0]
    candidate_a_failures = [audit for _meta, audit in rows if audit.candidate_a_matches < audit.candidate_a_total]
    candidate_b_failures = [audit for _meta, audit in rows if audit.candidate_b_matches < audit.candidate_b_total]
    worst = min(rows, key=lambda item: item[1].gsum) if rows else None

    lines = [
        "# Zero-Return Block Compression Probe",
        "",
        f"Generated: {date.today()}",
        "",
        "## Scope",
        "",
        f"- `max_uz`: `{max_uz}`",
        f"- Include primitive rows: `{include_primitive}`",
        f"- Elapsed seconds: `{elapsed:.3f}`",
        f"- Necklaces audited: `{len(rows)}`",
        "",
        "## Summary",
        "",
        f"- Identity failures `sum C == G`: `{len(identity_failures)}`",
        f"- Nonpositive global `G`: `{len(nonpositive)}`",
        f"- Necklaces with some negative `C_j`: `{len(pointwise_failures)}`",
        f"- Necklaces with nonpositive prefix margin: `{len(prefix_failures)}`",
        f"- Plateau shifted-pair violations: `{len(plateau_shift_failures)}`",
        f"- Candidate A sign-pattern failures: `{len(candidate_a_failures)}`",
        f"- Candidate B sign-pattern failures: `{len(candidate_b_failures)}`",
    ]
    if worst:
        meta, audit = worst
        lines.extend(
            [
                f"- Worst global `G`: `{audit.gsum}` on row `({meta[0]},{meta[1]})`, `g={list(audit.g)}`",
                f"- Worst zero returns: `{list(audit.zero_returns)}`",
                f"- Worst `C_j`: `{[block.c_value for block in audit.blocks]}`",
                f"- Worst `E_j`: `{[_fmt_fraction(block.e_value) for block in audit.blocks]}`",
                f"- Worst shifted `D_j`: `{[pair.d_value for pair in audit.shifted_pairs]}`",
            ]
        )

    lines.extend(
        [
            "",
            "## Per-Row Summary",
            "",
            "| row | U | Z | d | necklaces | min G | neg-C | underfunded | "
            "min prefix | plateau shift ok | Cand A ok | Cand B ok | identity ok |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|",
        ]
    )
    for (u, z), (meta, audits) in sorted(by_row.items()):
        min_g = min(audit.gsum for audit in audits)
        neg_c = sum(1 for audit in audits if audit.n_negative_c > 0)
        underfunded = sum(1 for audit in audits if audit.n_underfunded > 0)
        min_prefix = min(audit.min_prefix_c for audit in audits)
        plateau_ok = all(audit.plateau_shift_violations == 0 for audit in audits)
        candidate_a_ok = all(audit.candidate_a_matches == audit.candidate_a_total for audit in audits)
        candidate_b_ok = all(audit.candidate_b_matches == audit.candidate_b_total for audit in audits)
        identity_ok = all(audit.identity_ok for audit in audits)
        lines.append(
            f"| ({u},{z}) | {meta[2]} | {meta[3]} | {meta[4]} | {len(audits)} | "
            f"{min_g} | {neg_c} | {underfunded} | {min_prefix} | {plateau_ok} | "
            f"{candidate_a_ok} | {candidate_b_ok} | {identity_ok} |"
        )

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "This probe validates the exact zero-return block compression.  Negative "
            "`C_j` or nonpositive prefix margins are not theorem failures; they mark "
            "where pointwise or simple ordered domination is too strong.  A genuine "
            "failure would be `sum C != G`, plateau-optimized `G <= 0`, or a shifted "
            "zero-return pair violating the plateau inequalities.  Candidate A/B "
            "sign-pattern failures are not theorem failures; they are probes for "
            "possible exact identities or useful monotonicity statements.",
        ]
    )
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Zero-return block compression audit")
    parser.add_argument("--max-uz", type=int, default=14)
    parser.add_argument("--include-primitive", action="store_true")
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/zero_return_blocks_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/zero_return_blocks_{today}.md"),
    )
    args = parser.parse_args()

    start = time.monotonic()
    print(
        f"Zero-return block audit: max_uz={args.max_uz} include_primitive={args.include_primitive}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)

    all_rows: list[tuple[tuple[int, int, int, int, int], NecklaceAudit]] = []
    rows_processed = 0
    for meta in iter_rows(args.max_uz, args.include_primitive):
        u, z, U, Z, d = meta
        row_start = time.monotonic()
        print(f"ROW start ({u},{z}) U={U} Z={Z} d={d}", flush=True)
        audits = probe_row(
            u,
            z,
            progress_interval=args.progress_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            output=None,
        )
        rows_processed += 1
        all_rows.extend((meta, audit) for audit in audits)
        min_g = min((audit.gsum for audit in audits), default=None)
        neg_c = sum(1 for audit in audits if audit.n_negative_c > 0)
        print(
            f"ROW done ({u},{z}) necklaces={len(audits)} min_G={min_g} "
            f"neg_C={neg_c} elapsed={time.monotonic() - row_start:.3f}s",
            flush=True,
        )

    elapsed = time.monotonic() - start
    write_csv(all_rows, args.output_csv)
    write_markdown(
        all_rows,
        args.output_md,
        elapsed=elapsed,
        max_uz=args.max_uz,
        include_primitive=args.include_primitive,
    )
    identity_failures = sum(1 for _meta, audit in all_rows if not audit.identity_ok)
    nonpositive = sum(1 for _meta, audit in all_rows if audit.gsum <= 0)
    print("=" * 72, flush=True)
    print(f"Rows processed:        {rows_processed}", flush=True)
    print(f"Necklaces audited:     {len(all_rows)}", flush=True)
    print(f"Identity failures:     {identity_failures}", flush=True)
    print(f"Nonpositive G:         {nonpositive}", flush=True)
    print(f"Elapsed seconds:       {elapsed:.3f}", flush=True)
    print(f"Wrote CSV:             {args.output_csv}", flush=True)
    print(f"Wrote markdown:        {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
