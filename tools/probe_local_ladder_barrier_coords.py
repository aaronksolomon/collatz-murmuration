#!/usr/bin/env python3
"""Probe barrier-coordinate normalization for rho local-ladder profiles.

For a plateau-optimized extremal pair, write

    h_t = S_{q+t} - S_q,   k_t = S_r - S_{r+t},   Delta_t = h_t + k_t.

Then

    A_q - 2 A_r
      = B sum_t lambda^(t/u) (2^h_t - 2^(1-k_t)),

where B = 3^(u-1) and lambda = 2^(u+z) / 3^u.

This probe computes the normalized barrier margin

    sum_{Delta>=2} lambda^(t/u)(2^h_t - 2^(1-k_t))
      - sum_{Delta=0} lambda^(t/u)

and cross-checks it against the exact integer weighted sum divided by B.  It
also reports normalized zero-return block contributions and the plateau-shift
transport inequalities proposed by GPT-5.5.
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
    find_extremal_pair_plateau,
    global_weighted_sum,
)


@dataclass(frozen=True)
class BarrierBlock:
    start: int
    end: int
    normalized_c: float
    internal_sum: float
    debt: float


@dataclass(frozen=True)
class BarrierAudit:
    g: tuple[int, ...]
    q: int
    r: int
    exact_g: int
    normalized_exact: float
    barrier_sum: float
    positive_surplus: float
    debt: float
    margin: float
    abs_error: float
    zero_returns: tuple[int, ...]
    n_positive_terms: int
    n_negative_blocks: int
    min_block_c: float
    min_transport_margin: float | None
    transport_failures: int
    blocks: tuple[BarrierBlock, ...]


def _lambda_value(u: int, z: int) -> float:
    return (2 ** (u + z)) / (3**u)


def _pow2_fraction(value: Fraction) -> float:
    return math.exp(math.log(2.0) * float(value))


def _barrier_profiles(g: tuple[int, ...], q: int, r: int) -> tuple[list[Fraction], list[Fraction]]:
    u = len(g)
    z = sum(g)
    delta_level = Fraction(z, u)
    gq = tuple(g[(q + h) % u] for h in range(u))
    gr = tuple(g[(r + h) % u] for h in range(u))
    h_values: list[Fraction] = []
    k_values: list[Fraction] = []
    p_q = 0
    p_r = 0
    for t in range(1, u):
        p_q += gq[t - 1]
        p_r += gr[t - 1]
        quota = t * delta_level
        h_values.append(Fraction(p_q) - quota)
        k_values.append(quota - Fraction(p_r))
    return h_values, k_values


def _term(lambda_value: float, u: int, t: int, h: Fraction, k: Fraction) -> float:
    return (lambda_value ** (t / u)) * (_pow2_fraction(h) - _pow2_fraction(Fraction(1) - k))


def _z_term(lambda_value: float, u: int, t: int, h: Fraction, k: Fraction) -> float:
    return (lambda_value ** (t / u)) * (_pow2_fraction(h) - _pow2_fraction(-k))


def _zero_returns(delta: list[int]) -> tuple[int, ...]:
    return tuple([0] + [t for t in range(1, len(delta) + 1) if delta[t - 1] == 0] + [len(delta) + 1])


def _barrier_blocks(
    *,
    zero_returns: tuple[int, ...],
    lambda_value: float,
    u: int,
    h_values: list[Fraction],
    k_values: list[Fraction],
) -> tuple[BarrierBlock, ...]:
    blocks: list[BarrierBlock] = []
    for index, start in enumerate(zero_returns[:-1]):
        end = zero_returns[index + 1]
        internal = sum(_term(lambda_value, u, t, h_values[t - 1], k_values[t - 1]) for t in range(start + 1, end))
        debt = 0.0 if index == 0 else 1.0
        blocks.append(
            BarrierBlock(
                start=start,
                end=end,
                normalized_c=internal - debt,
                internal_sum=internal,
                debt=debt,
            )
        )
    return tuple(blocks)


def audit_necklace(g: tuple[int, ...]) -> BarrierAudit:
    u = len(g)
    z = sum(g)
    b_value = 3 ** (u - 1)
    a_values = all_A_values(g)
    walk = centered_walk(g)
    q, r = find_extremal_pair_plateau(g, a_values, walk)
    delta, weights, _pq, _pr = compute_profile(g, q, r)
    exact_g = global_weighted_sum(delta, weights)
    lambda_value = _lambda_value(u, z)
    h_values, k_values = _barrier_profiles(g, q, r)
    terms = [_term(lambda_value, u, t, h_values[t - 1], k_values[t - 1]) for t in range(1, u)]
    positive_surplus = sum(term for term, d in zip(terms, delta, strict=True) if d >= 2)
    debt = sum(lambda_value ** (t / u) for t in range(1, u) if delta[t - 1] == 0)
    margin = positive_surplus - debt
    barrier_sum = sum(terms)
    normalized_exact = exact_g / b_value
    zero_returns = _zero_returns(delta)
    blocks = _barrier_blocks(
        zero_returns=zero_returns,
        lambda_value=lambda_value,
        u=u,
        h_values=h_values,
        k_values=k_values,
    )

    z_terms = [_z_term(lambda_value, u, t, h_values[t - 1], k_values[t - 1]) for t in range(1, u)]
    transport_margins: list[float] = []
    for a in zero_returns[1:-1]:
        alpha = 1.0 - lambda_value ** (-a / u)
        beta = lambda_value ** (1.0 - a / u) - 1.0
        past = sum(z_terms[: a - 1])
        future = sum(z_terms[a:])
        transport_margins.append(alpha * future - beta * past)

    return BarrierAudit(
        g=g,
        q=q,
        r=r,
        exact_g=exact_g,
        normalized_exact=normalized_exact,
        barrier_sum=barrier_sum,
        positive_surplus=positive_surplus,
        debt=debt,
        margin=margin,
        abs_error=abs(barrier_sum - normalized_exact),
        zero_returns=zero_returns,
        n_positive_terms=sum(1 for d in delta if d >= 2),
        n_negative_blocks=sum(1 for block in blocks if block.normalized_c < -1e-10),
        min_block_c=min((block.normalized_c for block in blocks), default=0.0),
        min_transport_margin=min(transport_margins) if transport_margins else None,
        transport_failures=sum(1 for margin_value in transport_margins if margin_value < -1e-10),
        blocks=blocks,
    )


def iter_rows(max_uz: int) -> tuple[int, int, int, int, int]:
    for uz in range(4, max_uz + 1):
        for u in range(2, uz):
            z = uz - u
            if z <= 0 or 2 ** (u + z) <= 3**u:
                continue
            d = math.gcd(u, z)
            if d == 1:
                continue
            yield u, z, u // d, z // d, d


def probe_row(
    u: int,
    z: int,
    *,
    progress_interval: int,
    heartbeat_seconds: float,
    output: TextIO | None,
) -> list[BarrierAudit]:
    balanced = balanced_canonical(u, z)
    audits: list[BarrierAudit] = []
    start = time.monotonic()
    last = start
    seen = 0
    for g in all_necklaces(u, z):
        if g == balanced:
            continue
        seen += 1
        audit = audit_necklace(g)
        audits.append(audit)
        now = time.monotonic()
        if seen % progress_interval == 0 or now - last >= heartbeat_seconds:
            print(
                f"PROGRESS row=({u},{z}) necklaces={seen} "
                f"elapsed={now - start:.2f}s min_margin={min(a.margin for a in audits):.6g}",
                file=output,
                flush=True,
            )
            last = now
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
    "G",
    "G_over_B",
    "barrier_sum",
    "margin",
    "positive_surplus",
    "debt",
    "abs_error",
    "zero_returns",
    "n_positive_terms",
    "n_negative_blocks",
    "min_block_C_norm",
    "min_transport_margin",
    "transport_failures",
    "block_C_norm",
]


def write_csv(rows: list[tuple[tuple[int, int, int, int, int], BarrierAudit]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for meta, audit in rows:
            u, z, U, Z, d = meta
            writer.writerow(
                {
                    "u": u,
                    "z": z,
                    "U": U,
                    "Z": Z,
                    "d": d,
                    "g": json.dumps(audit.g),
                    "q": audit.q,
                    "r": audit.r,
                    "G": audit.exact_g,
                    "G_over_B": f"{audit.normalized_exact:.17g}",
                    "barrier_sum": f"{audit.barrier_sum:.17g}",
                    "margin": f"{audit.margin:.17g}",
                    "positive_surplus": f"{audit.positive_surplus:.17g}",
                    "debt": f"{audit.debt:.17g}",
                    "abs_error": f"{audit.abs_error:.6e}",
                    "zero_returns": json.dumps(audit.zero_returns),
                    "n_positive_terms": audit.n_positive_terms,
                    "n_negative_blocks": audit.n_negative_blocks,
                    "min_block_C_norm": f"{audit.min_block_c:.17g}",
                    "min_transport_margin": (
                        "" if audit.min_transport_margin is None else f"{audit.min_transport_margin:.17g}"
                    ),
                    "transport_failures": audit.transport_failures,
                    "block_C_norm": json.dumps([block.normalized_c for block in audit.blocks]),
                }
            )


def write_markdown(
    rows: list[tuple[tuple[int, int, int, int, int], BarrierAudit]],
    path: Path,
    *,
    max_uz: int,
    elapsed: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    by_row: dict[tuple[int, int], tuple[tuple[int, int, int, int, int], list[BarrierAudit]]] = {}
    for meta, audit in rows:
        by_row.setdefault((meta[0], meta[1]), (meta, []))[1].append(audit)

    bad_identity = [audit for _meta, audit in rows if audit.abs_error > 1e-7]
    nonpositive = [audit for _meta, audit in rows if audit.margin <= 1e-10]
    neg_blocks = [audit for _meta, audit in rows if audit.n_negative_blocks > 0]
    transport_failures = [audit for _meta, audit in rows if audit.transport_failures > 0]
    worst = min(rows, key=lambda item: item[1].margin) if rows else None

    lines = [
        "# Barrier-Coordinate Local Ladder Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- `max_uz`: `{max_uz}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- necklaces audited: `{len(rows)}`",
        "",
        "## Summary",
        "",
        f"- Barrier identity errors above tolerance: `{len(bad_identity)}`",
        f"- Nonpositive normalized margins: `{len(nonpositive)}`",
        f"- Necklaces with negative normalized block: `{len(neg_blocks)}`",
        f"- Necklaces with transport inequality failure: `{len(transport_failures)}`",
    ]
    if worst:
        meta, audit = worst
        lines.extend(
            [
                f"- Worst margin: `{audit.margin:.17g}` on row `({meta[0]},{meta[1]})`, `g={list(audit.g)}`",
                f"- Worst zero returns: `{list(audit.zero_returns)}`",
                f"- Worst normalized blocks: `{[block.normalized_c for block in audit.blocks]}`",
            ]
        )

    lines.extend(
        [
            "",
            "## Per-Row Summary",
            "",
            "| row | U | Z | d | necklaces | min margin | neg-block necklaces | "
            "transport failures | max identity err |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for (u, z), (meta, audits) in sorted(by_row.items()):
        lines.append(
            f"| ({u},{z}) | {meta[2]} | {meta[3]} | {meta[4]} | {len(audits)} | "
            f"{min(a.margin for a in audits):.6g} | "
            f"{sum(1 for a in audits if a.n_negative_blocks > 0)} | "
            f"{sum(1 for a in audits if a.transport_failures > 0)} | "
            f"{max(a.abs_error for a in audits):.3e} |"
        )

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "This probe checks the barrier-coordinate identity numerically against "
            "the exact integer value `A_q-2A_r`.  Negative normalized block "
            "values mean local excursion positivity is false; transport failures "
            "mean the proposed plateau-shift transport inequality needs revision "
            "or tighter hypotheses.",
        ]
    )
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Barrier-coordinate local ladder probe")
    parser.add_argument("--max-uz", type=int, default=14)
    parser.add_argument("--progress-interval", type=int, default=500)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/barrier_coords_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/barrier_coords_{today}.md"),
    )
    args = parser.parse_args()

    start = time.monotonic()
    print(f"Barrier-coordinate probe: max_uz={args.max_uz}", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    all_audits: list[tuple[tuple[int, int, int, int, int], BarrierAudit]] = []
    rows_processed = 0
    for meta in iter_rows(args.max_uz):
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
        all_audits.extend((meta, audit) for audit in audits)
        print(
            f"ROW done ({u},{z}) necklaces={len(audits)} "
            f"min_margin={min((audit.margin for audit in audits), default=float('nan')):.6g} "
            f"neg_blocks={sum(1 for audit in audits if audit.n_negative_blocks > 0)} "
            f"elapsed={time.monotonic() - row_start:.3f}s",
            flush=True,
        )

    elapsed = time.monotonic() - start
    write_csv(all_audits, args.output_csv)
    write_markdown(all_audits, args.output_md, max_uz=args.max_uz, elapsed=elapsed)
    print("=" * 72, flush=True)
    print(f"Rows processed:       {rows_processed}", flush=True)
    print(f"Necklaces audited:    {len(all_audits)}", flush=True)
    print(f"Elapsed seconds:      {elapsed:.3f}", flush=True)
    print(f"Wrote CSV:            {args.output_csv}", flush=True)
    print(f"Wrote markdown:       {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
