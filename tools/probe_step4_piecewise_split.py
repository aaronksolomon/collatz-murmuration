"""Probe calibrated Step 4 piecewise lower-hull split certificates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import CocycleProfile, cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.certify_step4_lower_hull import interval_coverage, ridge_certificates, suffix_min_band_interval
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import suffix_multiplier_prefixes
from tools.probe_low_entry_language_certificate import first_window_for_row
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class SplitRecord:
    """One gated record with exact lower-hull inputs."""

    start: int
    suffix_min: float
    green_loss: float
    profile: CocycleProfile
    q_values: tuple[int, ...]
    multipliers: tuple[Fraction, ...]


@dataclass(frozen=True)
class SplitResult:
    """One record's result under one split."""

    start: int
    suffix_min: float
    band: str
    lower: float
    upper: float
    tau: float
    margin: float


def read_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
) -> tuple[SplitRecord, ...]:
    """Read gated records from a shadow-phase CSV."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    records: list[SplitRecord] = []
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            floor = float(item["floor"])
            if float(item["arc_sigma"]) > arc_sigma_gate or floor < floor_gate:
                continue
            start = int(item["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            profile = cyclic_cocycle_profile(word)
            suffix_length = suffix_stop - cap_bits
            records.append(
                SplitRecord(
                    start=start,
                    suffix_min=floor + float(item.get("suffix_min_word_height", "0")),
                    green_loss=float(item["green_loss"]),
                    profile=profile,
                    q_values=quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
                        :suffix_length
                    ],
                    multipliers=suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length],
                )
            )
    return tuple(records)


def cover_tau(
    record: SplitRecord,
    *,
    ab_profile,
    ab_floor: Fraction,
    suffix_start: int,
    suffix_stop: int,
    ridge_height: float,
    lower: float,
    upper: float,
    tau_max: float,
    tau_step: float,
) -> float | None:
    """Return least tau whose high-ridge intervals cover one band."""
    target = suffix_min_band_interval(
        q_values=record.q_values,
        multipliers=record.multipliers,
        lower_threshold=Fraction(str(lower)) * ab_floor,
        upper_threshold=Fraction(str(upper)) * ab_floor,
    )
    steps = int(round(tau_max / tau_step))
    for index in range(steps + 1):
        tau = Fraction(str(index * tau_step))
        certificates = ridge_certificates(
            profile=record.profile,
            ab_profile=ab_profile,
            q_values=record.q_values,
            multipliers=record.multipliers,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            ridge_height=ridge_height,
            interval_tau=tau,
        )
        if interval_coverage(target, [item.interval for item in certificates]).covered:
            return float(tau)
    return None


def split_results(
    records: tuple[SplitRecord, ...],
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    floor_gate: float,
    tail_upper: float,
    split: float,
    ridge_height: float,
    tau_max: float,
    tau_step: float,
) -> tuple[SplitResult, ...]:
    """Return all record results for one split."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    results: list[SplitResult] = []
    for record in records:
        if record.suffix_min < split:
            band = "narrow"
            lower = floor_gate
            upper = split
        else:
            band = "tail"
            lower = split
            upper = tail_upper
        tau = cover_tau(
            record,
            ab_profile=ab_profile,
            ab_floor=ab_floor,
            suffix_start=cap_bits,
            suffix_stop=suffix_stop,
            ridge_height=ridge_height,
            lower=lower,
            upper=upper,
            tau_max=tau_max,
            tau_step=tau_step,
        )
        if tau is None:
            continue
        results.append(
            SplitResult(
                start=record.start,
                suffix_min=record.suffix_min,
                band=band,
                lower=lower,
                upper=upper,
                tau=tau,
                margin=ridge_height - tau - (upper - lower),
            )
        )
    return tuple(results)


def fmt(value: float) -> str:
    """Format a compact float."""
    return f"{value:.3f}"


def main() -> None:
    """Run the split sweep."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--tail-upper", type=float, default=0.25)
    parser.add_argument("--ridge-height", type=float, default=1.9)
    parser.add_argument("--splits", type=float, nargs="+", default=(0.18, 0.19, 0.20, 0.21, 0.22))
    parser.add_argument("--tau-max", type=float, default=4.0)
    parser.add_argument("--tau-step", type=float, default=0.05)
    parser.add_argument("--top-k", type=int, default=4)
    args = parser.parse_args()

    records = read_records(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
    )
    print(f"records: `{len(records)}`")
    print("| split | narrow/tail | tau min/median/max | worst margin | worst starts |")
    print("|---:|---:|---:|---:|---|")
    for split in args.splits:
        results = split_results(
            records,
            row=args.row,
            cap_bits=args.cap_bits,
            suffix_stop_deficit=args.suffix_stop_deficit,
            floor_gate=args.floor_gate,
            tail_upper=args.tail_upper,
            split=split,
            ridge_height=args.ridge_height,
            tau_max=args.tau_max,
            tau_step=args.tau_step,
        )
        if not results:
            print(f"| `{split:g}` | `-` | `-` | `-` | `-` |")
            continue
        taus = sorted(item.tau for item in results)
        narrow = sum(1 for item in results if item.band == "narrow")
        tail = len(results) - narrow
        worst = sorted(results, key=lambda item: item.margin)[: args.top_k]
        worst_text = ", ".join(
            f"{item.start}:{item.band}:tau={fmt(item.tau)}:m={fmt(item.margin)}" for item in worst
        )
        print(
            f"| `{split:g}` | `{narrow}/{tail}` | "
            f"`{fmt(taus[0])}/{fmt(median(taus))}/{fmt(taus[-1])}` | "
            f"`{fmt(min(item.margin for item in results))}` | `{worst_text}` |"
        )


if __name__ == "__main__":
    main()
