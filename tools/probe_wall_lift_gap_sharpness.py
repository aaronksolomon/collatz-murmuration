#!/usr/bin/env python3
"""Census the exact nonintegral lift gap on primitive positive-D necklaces."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import time
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import carry_profile, lift_gap
from tools.probe_wall_gap_carry_geometry import word_from_gaps

FIELDS = (
    "ordinal",
    "n",
    "u",
    "gap_numerator",
    "gap_denominator",
    "equals_one_fifth",
    "rooted_g",
    "carries",
    "scaled_errors",
    "lifts",
)


def score_record(source: dict[str, str]) -> dict[str, object] | None:
    """Return one primitive nonintegral lift-gap record."""
    if source["primitive"].lower() != "true":
        return None
    gaps = tuple(int(value) for value in json.loads(source["rooted_g"]))
    profile = carry_profile(word_from_gaps(gaps))
    integral = all(value.denominator == 1 and value >= 0 for value in profile.lifts)
    if integral:
        return None
    gap = lift_gap(profile)
    return {
        "ordinal": source["ordinal"],
        "n": source["n"],
        "u": source["u"],
        "gap_numerator": gap.numerator,
        "gap_denominator": gap.denominator,
        "equals_one_fifth": int(gap == Fraction(1, 5)),
        "rooted_g": json.dumps(gaps, separators=(",", ":")),
        "carries": json.dumps(profile.carries, separators=(",", ":")),
        "scaled_errors": json.dumps(profile.scaled_errors, separators=(",", ":")),
        "lifts": json.dumps(
            [[value.numerator, value.denominator] for value in profile.lifts],
            separators=(",", ":"),
        ),
    }


def gap_of(row: dict[str, object]) -> Fraction:
    """Reconstruct a row's exact gap."""
    return Fraction(int(row["gap_numerator"]), int(row["gap_denominator"]))


def write_progress(
    path: Path,
    *,
    status: str,
    processed: int,
    emitted: int,
    current_minimum: Fraction | None,
    started: float,
) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "processed": processed,
                "emitted_primitive_nonintegral": emitted,
                "current_minimum": (
                    [current_minimum.numerator, current_minimum.denominator] if current_minimum else None
                ),
                "elapsed_seconds": time.monotonic() - started,
            },
            indent=2,
        )
        + "\n"
    )


def write_summary(path: Path, *, rows: list[dict[str, object]], input_path: Path) -> None:
    ordered = sorted(rows, key=lambda row: (gap_of(row), int(row["n"]), int(row["ordinal"])))
    minimum = gap_of(ordered[0]) if ordered else None
    equality = [row for row in ordered if int(row["equals_one_fifth"])]
    below_half = [row for row in ordered if gap_of(row) < Fraction(1, 2)]
    equal_half = [row for row in ordered if gap_of(row) == Fraction(1, 2)]
    above = [row for row in ordered if gap_of(row) > Fraction(1, 5)]
    nearest_above = above[0] if above else None
    nearest_witness = (nearest_above["ordinal"], nearest_above["n"], nearest_above["u"]) if nearest_above else None
    lines = [
        "# Wall-Unification Lift-Gap Sharpness Census",
        "",
        "Status: exact finite primitive-necklace census",
        "",
        f"- source: `{input_path}`",
        f"- primitive nonintegral records: `{len(rows)}`",
        f"- minimum exact lift gap: `{minimum}`",
        f"- one-fifth equality records: `{len(equality)}`",
        f"- equality ordinals: `{[row['ordinal'] for row in equality]}`",
        f"- records strictly below one-half: `{len(below_half)}`",
        f"- records equal to one-half: `{len(equal_half)}`",
        f"- nearest-above exact gap: `{gap_of(nearest_above) if nearest_above else None}`",
        f"- nearest-above `(ordinal,n,u)`: `{nearest_witness}`",
        "",
        "Every gap and displayed witness is computed in exact rational arithmetic.",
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
    current_minimum: Fraction | None = None
    processed = 0
    write_progress(
        progress_path,
        status="running",
        processed=0,
        emitted=0,
        current_minimum=None,
        started=started,
    )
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
                gap = gap_of(row)
                current_minimum = gap if current_minimum is None else min(current_minimum, gap)
            if processed % args.flush_every == 0:
                output_handle.flush()
                write_progress(
                    progress_path,
                    status="running",
                    processed=processed,
                    emitted=len(rows),
                    current_minimum=current_minimum,
                    started=started,
                )
            now = time.monotonic()
            if now - last_heartbeat >= args.heartbeat_seconds:
                print(
                    f"[heartbeat] processed={processed} primitive_nonintegral={len(rows)} "
                    f"minimum={current_minimum} elapsed={now - started:.2f}s",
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
        current_minimum=current_minimum,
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
    parser.add_argument("--output", default="working_data/wall_unification/lift_gap_sharpness_n18_20260717.csv")
    parser.add_argument("--progress", default="working_data/wall_unification/lift_gap_sharpness_n18_20260717.json")
    parser.add_argument("--summary", default="working_data/wall_unification/lift_gap_sharpness_n18_20260717.md")
    parser.add_argument("--flush-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
