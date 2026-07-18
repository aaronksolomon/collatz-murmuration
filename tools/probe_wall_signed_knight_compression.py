#!/usr/bin/env python3
"""Compare signed gap-carry and unsigned Knight endpoint compression."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import carry_profile, gap_carry_profile
from tools.probe_wall_gap_carry_geometry import knight_plateau_count, word_from_gaps

FIELDS = (
    "ordinal",
    "n",
    "u",
    "bridge_support",
    "bridge_max_height",
    "knight_plateau_count",
    "unsigned_polynomial_support",
    "unsigned_derivative_support",
    "signed_polynomial_support",
    "signed_derivative_support",
    "signed_over_unsigned_derivative",
    "signed_strictly_smaller",
)


def derivative_support(coefficients: tuple[int, ...], heights: tuple[int, ...]) -> int:
    """Return collected support of ``(1-Y^-1) sum c_r Y^(-r-uH_r)``."""
    u = len(coefficients)
    collected: dict[int, int] = defaultdict(int)
    for residue, (coefficient, height) in enumerate(zip(coefficients, heights, strict=True)):
        if coefficient == 0:
            continue
        exponent = -residue - u * height
        collected[exponent] += coefficient
        collected[exponent - 1] -= coefficient
    return sum(value != 0 for value in collected.values())


def score_record(source: dict[str, str]) -> dict[str, object] | None:
    """Return signed and unsigned Knight-order support metrics."""
    n = int(source["n"])
    u = int(source["u"])
    if math.gcd(n, u) != 1:
        return None
    gaps = tuple(int(value) for value in json.loads(source["rooted_g"]))
    bridge = tuple(int(value) for value in json.loads(source["bridge_L"]))
    profile = carry_profile(word_from_gaps(gaps))
    gap_profile = gap_carry_profile(profile)
    z = n - u

    signed_by_residue = [0] * u
    height_by_residue = [0] * u
    for phase, (digit, height) in enumerate(
        zip(gap_profile.compressed_carries, gap_profile.bridge_heights, strict=True)
    ):
        residue = (phase * z) % u
        signed_by_residue[residue] = digit
        height_by_residue[residue] = height

    signed = tuple(signed_by_residue)
    heights = tuple(height_by_residue)
    unsigned = (1,) * u
    signed_derivative = derivative_support(signed, heights)
    unsigned_derivative = derivative_support(unsigned, heights)
    return {
        "ordinal": source["ordinal"],
        "n": n,
        "u": u,
        "bridge_support": source["bridge_support"],
        "bridge_max_height": source["bridge_max_height"],
        "knight_plateau_count": knight_plateau_count(bridge, n=n, u=u),
        "unsigned_polynomial_support": u,
        "unsigned_derivative_support": unsigned_derivative,
        "signed_polynomial_support": sum(value != 0 for value in signed),
        "signed_derivative_support": signed_derivative,
        "signed_over_unsigned_derivative": f"{signed_derivative / unsigned_derivative:.17g}",
        "signed_strictly_smaller": int(signed_derivative < unsigned_derivative),
    }


def write_progress(path: Path, *, status: str, processed: int, emitted: int, started: float) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "processed": processed,
                "emitted_coprime": emitted,
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )


def write_summary(path: Path, *, rows: list[dict[str, object]], input_path: Path) -> None:
    smaller = sum(int(row["signed_strictly_smaller"]) for row in rows)
    equal = sum(int(row["signed_derivative_support"]) == int(row["unsigned_derivative_support"]) for row in rows)
    larger = len(rows) - smaller - equal
    ratios = [float(row["signed_over_unsigned_derivative"]) for row in rows]
    minimum_ratio_row = min(rows, key=lambda row: float(row["signed_over_unsigned_derivative"]), default=None)
    maximum_ratio_row = max(rows, key=lambda row: float(row["signed_over_unsigned_derivative"]), default=None)
    minimum_witness = (
        (minimum_ratio_row["ordinal"], minimum_ratio_row["n"], minimum_ratio_row["u"]) if minimum_ratio_row else None
    )
    maximum_witness = (
        (maximum_ratio_row["ordinal"], maximum_ratio_row["n"], maximum_ratio_row["u"]) if maximum_ratio_row else None
    )
    max_fixed_one = max(
        (int(row["signed_derivative_support"]) for row in rows if int(row["bridge_support"]) == 1),
        default=0,
    )
    lines = [
        "# Wall-Unification Signed Knight Compression Census",
        "",
        "Status: exact finite coprime-row support census",
        "",
        f"- source: `{input_path}`",
        f"- coprime records: `{len(rows)}`",
        f"- signed derivative strictly smaller: `{smaller}`",
        f"- signed derivative equal: `{equal}`",
        f"- signed derivative strictly larger: `{larger}`",
        f"- minimum signed/unsigned derivative ratio: `{min(ratios) if ratios else 0:.17g}`",
        f"- maximum signed/unsigned derivative ratio: `{max(ratios) if ratios else 0:.17g}`",
        f"- maximum signed derivative support at bridge support one: `{max_fixed_one}`",
        f"- minimum-ratio witness `(ordinal,n,u)`: `{minimum_witness}`",
        f"- maximum-ratio witness `(ordinal,n,u)`: `{maximum_witness}`",
        "",
        "Supports are collected exactly as integer Laurent coefficients.",
        "",
    ]
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    input_path = Path(args.input)
    output_path = Path(args.output)
    progress_path = Path(args.progress)
    summary_path = Path(args.summary)
    for target in (output_path, progress_path, summary_path):
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and not args.overwrite:
            raise FileExistsError(f"refusing to overwrite existing output: {target}")

    started = time.monotonic()
    rows: list[dict[str, object]] = []
    processed = 0
    write_progress(progress_path, status="running", processed=0, emitted=0, started=started)
    last_heartbeat = started
    with input_path.open(newline="") as input_handle, output_path.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
        writer.writeheader()
        output_handle.flush()
        for processed, source in enumerate(reader, start=1):
            row = score_record(source)
            if row is not None:
                rows.append(row)
                writer.writerow(row)
            if processed % args.flush_every == 0:
                output_handle.flush()
                write_progress(
                    progress_path,
                    status="running",
                    processed=processed,
                    emitted=len(rows),
                    started=started,
                )
            now = time.monotonic()
            if now - last_heartbeat >= args.heartbeat_seconds:
                print(
                    f"[heartbeat] processed={processed} coprime={len(rows)} elapsed={now - started:.2f}s",
                    flush=True,
                )
                write_summary(summary_path, rows=rows, input_path=input_path)
                last_heartbeat = now
        output_handle.flush()

    write_progress(
        progress_path,
        status="complete",
        processed=processed,
        emitted=len(rows),
        started=started,
    )
    write_summary(summary_path, rows=rows, input_path=input_path)
    print(f"[complete] records={len(rows)} output={output_path} summary={summary_path}", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        default="working_data/constrained_rho_families/canonical_floor_loss_records_n18_20260714.csv",
    )
    parser.add_argument("--output", default="working_data/wall_unification/signed_knight_compression_n18_20260717.csv")
    parser.add_argument(
        "--progress", default="working_data/wall_unification/signed_knight_compression_n18_20260717.json"
    )
    parser.add_argument("--summary", default="working_data/wall_unification/signed_knight_compression_n18_20260717.md")
    parser.add_argument("--flush-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
