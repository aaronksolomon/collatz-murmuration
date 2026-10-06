#!/usr/bin/env python3
"""Stream gap-compressed carry geometry on a canonical bridge census."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import carry_profile, gap_carry_profile, gap_source_sum, phase_source_sum

FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "primitive",
    "bridge_support",
    "bridge_area",
    "bridge_max_height",
    "first_positive_phase",
    "gap_digit_support",
    "negative_gap_count",
    "positive_gap_count",
    "zero_gap_count",
    "negative_pi_mass",
    "positive_pi_mass",
    "negative_digit_pi_mass",
    "positive_digit_pi_mass",
    "low_height_pi_mass",
    "negative_low_height_pi_mass",
    "positive_low_height_pi_mass",
    "source_over_F",
    "abs_source_over_F",
    "lift_zero",
    "knight_plateau_count",
    "source_identity_match",
    "local_bridge_match",
)


def word_from_gaps(gaps: tuple[int, ...]) -> tuple[int, ...]:
    """Return an odd-rooted parity word from following-zero gap lengths."""
    if not gaps or any(gap < 0 for gap in gaps):
        raise ValueError("gap word must be a nonempty tuple of nonnegative integers")
    return tuple(bit for gap in gaps for bit in (1, *(0 for _ in range(gap))))


def knight_plateau_count(bridge: tuple[int, ...], *, n: int, u: int) -> int:
    """Return the number of linear constant-height runs in Knight order."""
    heights = bridge[:-1]
    ordered = [0] * u
    z = n - u
    for phase, height in enumerate(heights):
        ordered[(phase * z) % u] = height
    return 1 + sum(current != previous for previous, current in zip(ordered, ordered[1:]))


def score_record(source: dict[str, str]) -> dict[str, object]:
    """Return exact compressed-carry and bridge-contact metrics for one row."""
    gaps = tuple(int(value) for value in json.loads(source["rooted_g"]))
    bridge = tuple(int(value) for value in json.loads(source["bridge_L"]))
    word = word_from_gaps(gaps)
    profile = carry_profile(word)
    compressed = gap_carry_profile(profile)
    if compressed.zero_gaps != gaps:
        raise ArithmeticError("reconstructed zero gaps disagree with source")
    if compressed.bridge_heights != bridge[:-1]:
        raise ArithmeticError("computed bridge heights disagree with source")

    digits = compressed.compressed_carries
    weights = compressed.bridge_weights
    total_weight = sum(weights)
    negative = tuple(index for index, digit in enumerate(digits) if digit < 0)
    positive = tuple(index for index, digit in enumerate(digits) if digit > 0)
    low_height = tuple(index for index, height in enumerate(compressed.bridge_heights) if height <= 1)

    def mass(indices: tuple[int, ...]) -> str:
        return f"{sum(weights[index] for index in indices) / total_weight:.17g}"

    negative_digit_mass = sum(-digits[index] * weights[index] for index in negative)
    positive_digit_mass = sum(digits[index] * weights[index] for index in positive)
    phase_source = phase_source_sum(profile)
    gap_source = gap_source_sum(compressed)
    modulus = 1 << len(word)
    local_match = all(
        (1 << (gap + 1)) * profile.residues[compressed.odd_positions[(index + 1) % len(gaps)]]
        == 3 * profile.residues[position] + 1 + modulus * digits[index]
        for index, (position, gap) in enumerate(zip(compressed.odd_positions, gaps, strict=True))
    )
    return {
        "ordinal": source["ordinal"],
        "n": source["n"],
        "u": source["u"],
        "z": source["z"],
        "primitive": source["primitive"],
        "bridge_support": source["bridge_support"],
        "bridge_area": source["bridge_area"],
        "bridge_max_height": source["bridge_max_height"],
        "first_positive_phase": source["first_positive_phase"],
        "gap_digit_support": sum(digit != 0 for digit in digits),
        "negative_gap_count": len(negative),
        "positive_gap_count": len(positive),
        "zero_gap_count": len(digits) - len(negative) - len(positive),
        "negative_pi_mass": mass(negative),
        "positive_pi_mass": mass(positive),
        "negative_digit_pi_mass": f"{negative_digit_mass / total_weight:.17g}",
        "positive_digit_pi_mass": f"{positive_digit_mass / total_weight:.17g}",
        "low_height_pi_mass": mass(low_height),
        "negative_low_height_pi_mass": mass(tuple(index for index in negative if index in low_height)),
        "positive_low_height_pi_mass": mass(tuple(index for index in positive if index in low_height)),
        "source_over_F": f"{gap_source / total_weight:.17g}",
        "abs_source_over_F": f"{abs(gap_source) / total_weight:.17g}",
        "lift_zero": int(gap_source == 0),
        "knight_plateau_count": knight_plateau_count(bridge, n=len(word), u=len(gaps)),
        "source_identity_match": int(phase_source == gap_source == profile.scaled_errors[0]),
        "local_bridge_match": int(local_match),
    }


def write_progress(path: Path, *, status: str, processed: int, started: float, extrema: dict[str, object]) -> None:
    """Write a durable progress checkpoint."""
    payload = {
        "status": status,
        "processed": processed,
        "elapsed_seconds": time.monotonic() - started,
        **extrema,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def write_summary(path: Path, *, rows: list[dict[str, object]], input_path: Path) -> None:
    """Write one factual census summary."""
    lift_zero = sum(int(row["lift_zero"]) for row in rows)
    negative_free = sum(int(row["negative_gap_count"]) == 0 for row in rows)
    max_support = max((int(row["gap_digit_support"]) for row in rows), default=0)
    nearest = min(rows, key=lambda row: float(row["abs_source_over_F"])) if rows else None
    lines = [
        "# Wall-Unification Gap-Carry Geometry Census",
        "",
        "Status: exact finite census derived from canonical bridge records",
        "",
        f"- source: `{input_path}`",
        f"- processed records: `{len(rows)}`",
        f"- lift-zero records: `{lift_zero}`",
        f"- records with no negative gap digit: `{negative_free}`",
        f"- maximum compressed-carry support: `{max_support}`",
    ]
    if nearest:
        lines.append(
            "- smallest observed $|e_0|/F(L)$: "
            f"`{nearest['abs_source_over_F']}` at ordinal `{nearest['ordinal']}` "
            f"in row `({nearest['n']},{nearest['u']})`"
        )
    lines.extend(
        [
            "",
            "All identities use exact integers. Reported normalized masses are",
            "double-precision renderings of exact integer ratios.",
            "",
        ]
    )
    path.write_text("\n".join(lines))


def run(args: argparse.Namespace) -> None:
    """Run the streaming carry-geometry census."""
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
    extrema: dict[str, object] = {"min_abs_source_over_F": None, "min_ordinal": None}
    write_progress(progress_path, status="running", processed=0, started=started, extrema=extrema)
    last_report = started
    with input_path.open(newline="") as input_handle, output_path.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
        writer.writeheader()
        output_handle.flush()
        for processed, source in enumerate(reader, start=1):
            row = score_record(source)
            writer.writerow(row)
            rows.append(row)
            current = float(row["abs_source_over_F"])
            if extrema["min_abs_source_over_F"] is None or current < float(extrema["min_abs_source_over_F"]):
                extrema = {"min_abs_source_over_F": current, "min_ordinal": int(row["ordinal"])}
            if processed % args.flush_every == 0:
                output_handle.flush()
                write_progress(
                    progress_path,
                    status="running",
                    processed=processed,
                    started=started,
                    extrema=extrema,
                )
            now = time.monotonic()
            if now - last_report >= args.heartbeat_seconds:
                print(
                    f"[heartbeat] processed={processed} elapsed={now - started:.2f}s "
                    f"min_abs_source={extrema['min_abs_source_over_F']}",
                    flush=True,
                )
                write_summary(summary_path, rows=rows, input_path=input_path)
                last_report = now
        output_handle.flush()

    write_progress(
        progress_path,
        status="complete",
        processed=len(rows),
        started=started,
        extrema=extrema,
    )
    write_summary(summary_path, rows=rows, input_path=input_path)
    print(f"[complete] records={len(rows)} output={output_path} summary={summary_path}", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        default="working_data/constrained_rho_families/canonical_floor_loss_records_n18_20260714.csv",
    )
    parser.add_argument("--output", default="working_data/wall_unification/gap_carry_geometry_n18_20260717.csv")
    parser.add_argument("--progress", default="working_data/wall_unification/gap_carry_geometry_n18_20260717.json")
    parser.add_argument("--summary", default="working_data/wall_unification/gap_carry_geometry_n18_20260717.md")
    parser.add_argument("--flush-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args()


if __name__ == "__main__":
    run(parse_args())
