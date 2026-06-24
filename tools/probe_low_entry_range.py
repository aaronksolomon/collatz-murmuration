"""Scan a bounded low-entry start range and score exact matches."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.probe_low_entry_language_certificate import (
    L5GateConfig,
    first_window_for_row,
    format_float,
    score_word,
    write_records_csv,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


def scan_range(
    *,
    row: tuple[int, int],
    cap_bits: int,
    start_min: int,
    start_max: int,
    progress_every: int,
    l5_config: L5GateConfig | None,
) -> tuple:
    """Return scored exact low-entry records in ``[start_min, start_max]``."""
    length, odd_steps = row
    if cap_bits >= length:
        raise ValueError("cap_bits must be smaller than row length")
    if start_min < 1 or start_max < start_min:
        raise ValueError("invalid start range")
    start_limit = (1 << cap_bits) - 1
    if start_max > start_limit:
        raise ValueError("start_max exceeds cap range")
    ab_word = uniform_ab_parity_vector(*row)
    if cycle_denominator(ab_word) <= 0:
        raise ValueError("row must have positive cycle denominator")
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records = []
    started = time.monotonic()
    total = start_max - start_min + 1
    for offset, start in enumerate(range(start_min, start_max + 1), start=1):
        window = first_window_for_row(start, length=length, odd_steps=odd_steps)
        if window is not None:
            word, terminal = window
            records.append(
                score_word(
                    row=row,
                    cap_bits=cap_bits,
                    start=start,
                    terminal=terminal,
                    word=word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                    ab_profile=ab_profile,
                    l5_config=l5_config,
                )
            )
        if progress_every and offset % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = offset / elapsed
            eta = (total - offset) / rate if rate else float("inf")
            print(
                f"[progress range] seen={offset}/{total} start={start} "
                f"matched={len(records)} rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def print_summary(records: tuple, *, row: tuple[int, int], cap_bits: int, start_min: int, start_max: int) -> None:
    """Print markdown summary."""
    print("# Low-Entry Range Probe")
    print()
    print(f"Row: `({row[0]},{row[1]})`, cap B: `{cap_bits}`")
    print(f"Range: `{start_min}..{start_max}`")
    print(f"Matches: `{len(records)}`")
    print()
    print("| rank | start | terminal | floor | nG | Green | delay | return bits | local minima | l5 gate | hard band |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(
        sorted(records, key=lambda item: (item.floor_ratio, item.return_bits), reverse=True),
        start=1,
    ):
        print(
            f"| {rank} | {record.start} | {record.terminal} | "
            f"{format_float(record.floor_ratio)} | "
            f"{format_float(record.centered_green_scaled_n or float('nan'))} | "
            f"{format_float(record.green_floor_loss_bits)} | "
            f"{format_float(record.mass_delay)} | "
            f"{format_float(record.return_bits)} | {record.local_minima} | "
            f"{int(record.l5_theorem_gate_pass)} | {int(record.l5_hard_band_pass)} |"
        )


def main() -> None:
    """Run range scan."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--start-min", type=int, required=True)
    parser.add_argument("--start-max", type=int, required=True)
    parser.add_argument("--progress-every", type=int, default=1_000_000)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--l5-progress", action="store_true")
    parser.add_argument("--l5-floor-gate", type=float, default=0.15)
    parser.add_argument("--l5-centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--l5-hard-band-width-factor", type=float, default=3.0)
    args = parser.parse_args()
    l5_config = (
        L5GateConfig(
            floor_gate=args.l5_floor_gate,
            centered_scaled_gate=args.l5_centered_scaled_gate,
            hard_band_width_factor=args.l5_hard_band_width_factor,
        )
        if args.l5_progress
        else None
    )
    records = scan_range(
        row=args.row,
        cap_bits=args.cap_bits,
        start_min=args.start_min,
        start_max=args.start_max,
        progress_every=args.progress_every,
        l5_config=l5_config,
    )
    print_summary(
        records,
        row=args.row,
        cap_bits=args.cap_bits,
        start_min=args.start_min,
        start_max=args.start_max,
    )
    if args.record_csv is not None:
        write_records_csv(args.record_csv, records)


if __name__ == "__main__":
    main()
