#!/usr/bin/env python3
"""Probe zero-return residue coverage for terminal-full all-active cases."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import defaultdict
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    build_record,
    iter_exhaustive,
    iter_sampled,
)
from tools.probe_return_equality_matrix import build_equality_record  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "source",
    "mode",
    "ordinal",
    "u",
    "z",
    "q",
    "r",
    "tau",
    "m",
    "rank",
    "predicted_rank",
    "rank_matches_prediction",
    "zero_returns",
    "zero_return_residues",
    "distinct_residues",
    "distinct_nonzero_residues",
    "covers_all_residues",
    "covers_all_nonzero_residues",
    "duplicate_rhs_consistent",
    "q_r_rhs_consistent",
    "rhs_by_residue",
]


def _fraction_to_string(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _iter_records(args: argparse.Namespace):
    if args.mode == "exhaustive":
        yield from (
            ("exhaustive", mode, g, ordinal, ordinal)
            for mode, g, ordinal in iter_exhaustive(args.max_uz)
        )
    else:
        yield from iter_sampled(
            samples=args.samples,
            seed=args.seed,
            min_u=args.min_u,
            max_u=args.max_u,
            max_z_ratio=args.max_z_ratio,
            max_attempts_factor=args.max_attempts_factor,
        )


def residue_record(
    *,
    case_id: int,
    source: str,
    mode: str,
    ordinal: int,
    record,
    max_simplex_size: int,
) -> dict[str, object]:
    equality = build_equality_record(
        case_id=case_id,
        source=source,
        mode=mode,
        ordinal=ordinal,
        record=record,
        max_simplex_size=max_simplex_size,
    )
    residues = tuple(a % record.tau_gcd for a in record.zero_returns[:-1])
    distinct = tuple(sorted(set(residues)))
    distinct_nonzero = tuple(value for value in distinct if value != 0)
    predicted_rank = len(distinct_nonzero)
    rhs_by_label = dict(zip(equality.labels, equality.rhs, strict=True))
    residue_rhs: dict[int, list[Fraction]] = defaultdict(list)
    q_r_consistent = True
    for a in record.zero_returns[1:-1]:
        q_rhs = rhs_by_label[f"q+a={a}"]
        r_rhs = rhs_by_label[f"r+a={a}"]
        q_r_consistent = q_r_consistent and q_rhs == r_rhs
        residue_rhs[a % record.tau_gcd].append(q_rhs)
        residue_rhs[a % record.tau_gcd].append(r_rhs)
    duplicate_consistent = all(len(set(values)) <= 1 for values in residue_rhs.values())
    rhs_json = {
        str(residue): [_fraction_to_string(value) for value in values]
        for residue, values in sorted(residue_rhs.items())
    }
    return {
        "case_id": case_id,
        "source": source,
        "mode": mode,
        "ordinal": ordinal,
        "u": record.u,
        "z": record.z,
        "q": record.q,
        "r": record.r,
        "tau": record.tau,
        "m": record.tau_gcd,
        "rank": equality.rank,
        "predicted_rank": predicted_rank,
        "rank_matches_prediction": equality.rank == predicted_rank,
        "zero_returns": json.dumps(record.zero_returns),
        "zero_return_residues": json.dumps(residues),
        "distinct_residues": json.dumps(distinct),
        "distinct_nonzero_residues": json.dumps(distinct_nonzero),
        "covers_all_residues": len(distinct) == record.tau_gcd,
        "covers_all_nonzero_residues": len(distinct_nonzero) == record.tau_gcd - 1,
        "duplicate_rhs_consistent": duplicate_consistent,
        "q_r_rhs_consistent": q_r_consistent,
        "rhs_by_residue": json.dumps(rhs_json),
    }


def write_summary(
    *,
    rows: list[dict[str, object]],
    path: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
) -> None:
    failures = [row for row in rows if not row["covers_all_residues"]]
    rank_mismatches = [row for row in rows if not row["rank_matches_prediction"]]
    rhs_failures = [row for row in rows if not row["duplicate_rhs_consistent"] or not row["q_r_rhs_consistent"]]
    lines = [
        "# Return Residue Coverage Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- mode: `{args.mode}`",
        f"- max_uz: `{args.max_uz}`",
        f"- samples: `{args.samples}`",
        f"- seed: `{args.seed}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{args.output_csv}`",
        "",
        "## Summary",
        "",
        f"- accepted mixed records scanned: `{scanned}`",
        f"- terminal-full all-active cases: `{len(rows)}`",
        f"- residue coverage failures: `{len(failures)}`",
        f"- rank prediction mismatches: `{len(rank_mismatches)}`",
        f"- RHS consistency failures: `{len(rhs_failures)}`",
        "",
        "## Cases",
        "",
        "| case | row | m | rank | predicted | residues | covers | rhs ok | g |",
        "|---:|---|---:|---:|---:|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['case_id']} | ({row['u']},{row['z']}) | {row['m']} | {row['rank']} | "
            f"{row['predicted_rank']} | `{row['distinct_residues']}` | "
            f"{row['covers_all_residues']} | "
            f"{row['duplicate_rhs_consistent'] and row['q_r_rhs_consistent']} | "
            f"`{row['zero_returns']}` |"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    case_id = 0
    rows: list[dict[str, object]] = []
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, mode, g, ordinal, attempt in _iter_records(args):
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            scanned += 1
            if not record.terminal_full_all_active:
                continue
            case_id += 1
            row = residue_record(
                case_id=case_id,
                source=source,
                mode=mode,
                ordinal=ordinal,
                record=record,
                max_simplex_size=args.max_simplex_size,
            )
            rows.append(row)
            writer.writerow(row)
            handle.flush()
            now = time.monotonic()
            if case_id % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                print(
                    f"PROGRESS mode={args.mode} scanned={scanned} cases={case_id} "
                    f"elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    write_summary(rows=rows, path=args.output_md, args=args, elapsed=elapsed, scanned=scanned)
    print("=" * 72, file=output, flush=True)
    print(f"Accepted records scanned: {scanned}", file=output, flush=True)
    print(f"Terminal-full cases:      {len(rows)}", file=output, flush=True)
    print(f"Elapsed seconds:          {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:                {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:           {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Probe terminal-full zero-return residue coverage")
    parser.add_argument("--mode", choices=["exhaustive", "sample"], default="exhaustive")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260710)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=160)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--max-simplex-size", type=int, default=200_000)
    parser.add_argument("--progress-interval", type=int, default=1)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/return_residue_coverage_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/return_residue_coverage_{today}.md"),
    )
    args = parser.parse_args()
    print(
        f"Return residue coverage probe: mode={args.mode} max_uz={args.max_uz} "
        f"samples={args.samples} seed={args.seed}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args, None)


if __name__ == "__main__":
    main()
