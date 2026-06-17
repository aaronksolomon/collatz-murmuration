"""Diagnose damage mechanisms in the forced integer-itinerary language.

This is a Step 3 / step-2 spike probe.  It enumerates the exact low-entry
language using ``probe_low_entry_language_certificate`` and adds diagnostics
for the current bridge:

    zero high address tail -> integer itinerary suffix -> AB/Green damage

The diagnostics are deliberately theorem-coordinate oriented:

- suffix odd-count discrepancy against the row density;
- maximum centered suffix-prefix excursion;
- quotient scale range along the forced integer itinerary;
- AB-relative prefix-mass displacement and Green/floor loss from the existing
  scorer.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite, log2, sqrt
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_low_entry_language_certificate import (
    LanguageRecord,
    scan_row_cap,
)
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class ItineraryDiagnostic:
    """One exact low-entry record with suffix-itinerary diagnostics."""

    record: LanguageRecord
    suffix_start: int
    suffix_stop: int
    suffix_length: int
    suffix_ones: int
    suffix_density_error: float
    max_arc_density_error: float
    max_arc_sigma_error: float
    min_arc_length: int
    max_prefix_excess: float
    min_prefix_excess: float
    quotient_start_bits: float
    quotient_min_bits: float
    quotient_max_bits: float
    quotient_spread_bits: float
    quotient_terminal_bits: float


def int_log2(value: int) -> float:
    """Return a stable approximate log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def accelerated_step(value: int, bit: int) -> int:
    """Apply one accelerated Collatz branch for an already matching parity bit."""
    return (3 * value + 1) // 2 if bit else value // 2


def quotient_values(
    start: int,
    word: tuple[int, ...],
    *,
    suffix_start: int,
    suffix_stop: int,
) -> tuple[int, ...]:
    """Return integer quotient values q_j along a forced zero-address suffix."""
    value = start
    for bit in word[:suffix_start]:
        value = accelerated_step(value, bit)
    values = [value]
    for bit in word[suffix_start:suffix_stop]:
        value = accelerated_step(value, bit)
        values.append(value)
    return tuple(values)


def prefix_excesses(bits: tuple[int, ...], *, density: float) -> tuple[float, ...]:
    """Return centered prefix excesses over one bit string."""
    total = 0.0
    excesses = []
    for index, bit in enumerate(bits, start=1):
        total += bit - density
        excesses.append(total / index)
    return tuple(excesses)


def max_arc_errors(
    bits: tuple[int, ...],
    *,
    density: float,
    min_length: int,
) -> tuple[float, float]:
    """Return maximum arc density error and sqrt-normalized discrepancy."""
    if not bits:
        return 0.0, 0.0
    if min_length <= 0:
        raise ValueError("min_length must be positive")
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    max_density = 0.0
    max_sigma = 0.0
    for start in range(len(bits)):
        for stop in range(start + min_length, len(bits) + 1):
            length = stop - start
            ones = prefix[stop] - prefix[start]
            discrepancy = abs(ones - density * length)
            max_density = max(max_density, discrepancy / length)
            max_sigma = max(max_sigma, discrepancy / sqrt(length))
    return max_density, max_sigma


def diagnostic_for_record(
    record: LanguageRecord,
    *,
    suffix_start: int,
    suffix_stop: int,
    min_arc_length: int,
) -> ItineraryDiagnostic:
    """Attach suffix-itinerary diagnostics to one low-entry record."""
    length, odd_steps = record.row
    if not 0 <= suffix_start < suffix_stop <= length:
        raise ValueError("suffix interval must satisfy 0 <= start < stop <= n")
    density = odd_steps / length
    suffix = record.word[suffix_start:suffix_stop]
    suffix_ones = sum(suffix)
    suffix_length = len(suffix)
    suffix_density_error = suffix_ones / suffix_length - density
    arc_density, arc_sigma = max_arc_errors(
        suffix,
        density=density,
        min_length=min_arc_length,
    )
    excesses = prefix_excesses(suffix, density=density)
    quotients = quotient_values(
        record.start,
        record.word,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
    )
    quotient_bits = tuple(int_log2(value) for value in quotients)
    return ItineraryDiagnostic(
        record=record,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        suffix_length=suffix_length,
        suffix_ones=suffix_ones,
        suffix_density_error=suffix_density_error,
        max_arc_density_error=arc_density,
        max_arc_sigma_error=arc_sigma,
        min_arc_length=min_arc_length,
        max_prefix_excess=max(excesses),
        min_prefix_excess=min(excesses),
        quotient_start_bits=quotient_bits[0],
        quotient_min_bits=min(quotient_bits),
        quotient_max_bits=max(quotient_bits),
        quotient_spread_bits=max(quotient_bits) - min(quotient_bits),
        quotient_terminal_bits=quotient_bits[-1],
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile over finite values."""
    finite = tuple(sorted(value for value in values if isfinite(value)))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top for finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), quantile(finite, 0.99), max(finite)


def fmt(value: float) -> str:
    """Format compact finite float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def fmt_profile(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join(fmt(value) for value in values)


def danger_score(item: ItineraryDiagnostic) -> float:
    """Return high-floor, low-cost diagnostic ordering."""
    record = item.record
    cost = (
        1.0
        + max(0.0, record.green_floor_loss_bits)
        + max(0.0, record.mass_delay)
        + max(0.0, record.mass_l1)
        + max(0.0, item.max_arc_sigma_error)
        + max(0.0, item.quotient_spread_bits)
    )
    return record.floor_ratio * (1.0 + max(0.0, record.return_bits)) / cost


def write_records(path: Path, diagnostics: tuple[ItineraryDiagnostic, ...]) -> None:
    """Write diagnostic records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "start",
        "terminal",
        "floor",
        "return_bits",
        "green_floor_loss_bits",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "suffix_length",
        "suffix_ones",
        "suffix_density_error",
        "max_arc_density_error",
        "max_arc_sigma_error",
        "min_arc_length",
        "max_prefix_excess",
        "min_prefix_excess",
        "quotient_start_bits",
        "quotient_min_bits",
        "quotient_max_bits",
        "quotient_spread_bits",
        "quotient_terminal_bits",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in diagnostics:
            record = item.record
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    item.suffix_start,
                    item.suffix_stop,
                    record.start,
                    record.terminal,
                    f"{record.floor_ratio:.17g}",
                    f"{record.return_bits:.17g}",
                    f"{record.green_floor_loss_bits:.17g}",
                    f"{record.green_well_distance_fraction:.17g}",
                    f"{record.mass_delay:.17g}",
                    f"{record.mass_l1:.17g}",
                    f"{record.mass_linf:.17g}",
                    item.suffix_length,
                    item.suffix_ones,
                    f"{item.suffix_density_error:.17g}",
                    f"{item.max_arc_density_error:.17g}",
                    f"{item.max_arc_sigma_error:.17g}",
                    item.min_arc_length,
                    f"{item.max_prefix_excess:.17g}",
                    f"{item.min_prefix_excess:.17g}",
                    f"{item.quotient_start_bits:.17g}",
                    f"{item.quotient_min_bits:.17g}",
                    f"{item.quotient_max_bits:.17g}",
                    f"{item.quotient_spread_bits:.17g}",
                    f"{item.quotient_terminal_bits:.17g}",
                )
            )


def print_report(
    diagnostics: tuple[ItineraryDiagnostic, ...],
    *,
    output: Path | None,
    floor_gate: float,
    green_gate: float,
    mass_delay_gate: float,
    quotient_spread_gate: float,
) -> None:
    """Print compact markdown report."""
    print("# Integer-Itinerary Diagnostic Probe")
    print()
    if not diagnostics:
        print("No matched low-entry records.")
        return
    row = diagnostics[0].record.row
    cap_bits = diagnostics[0].record.cap_bits
    suffix_start = diagnostics[0].suffix_start
    suffix_stop = diagnostics[0].suffix_stop
    print(
        f"Row `({row[0]},{row[1]})`, cap `B={cap_bits}`, "
        f"forced suffix interval `[{suffix_start},{suffix_stop})`."
    )
    print()
    print(f"Matched low-entry records: `{len(diagnostics)}`")
    print()
    well_distances = tuple(item.record.green_well_distance_fraction for item in diagnostics)
    print("| diagnostic | q50/q90/q99/top |")
    print("|---|---:|")
    print(
        "| floor | "
        f"{fmt_profile(profile(tuple(item.record.floor_ratio for item in diagnostics)))} |"
    )
    print(
        "| return bits | "
        f"{fmt_profile(profile(tuple(item.record.return_bits for item in diagnostics)))} |"
    )
    print(
        "| Green loss bits | "
        f"{fmt_profile(profile(tuple(item.record.green_floor_loss_bits for item in diagnostics)))} "
        "|"
    )
    print(f"| Green well distance | {fmt_profile(profile(well_distances))} |")
    print(
        "| mass delay | "
        f"{fmt_profile(profile(tuple(item.record.mass_delay for item in diagnostics)))} |"
    )
    print(
        "| max arc density error | "
        f"{fmt_profile(profile(tuple(item.max_arc_density_error for item in diagnostics)))} |"
    )
    print(
        "| max arc sigma error | "
        f"{fmt_profile(profile(tuple(item.max_arc_sigma_error for item in diagnostics)))} |"
    )
    print(
        "| max suffix-prefix excess | "
        f"{fmt_profile(profile(tuple(item.max_prefix_excess for item in diagnostics)))} |"
    )
    print(
        "| min suffix-prefix excess | "
        f"{fmt_profile(profile(tuple(-item.min_prefix_excess for item in diagnostics)))} |"
    )
    print(
        "| quotient spread bits | "
        f"{fmt_profile(profile(tuple(item.quotient_spread_bits for item in diagnostics)))} |"
    )
    print()
    top_floor = max(diagnostics, key=lambda item: item.record.floor_ratio)
    top_return = max(diagnostics, key=lambda item: item.record.return_bits)
    top_danger = max(diagnostics, key=danger_score)
    print(
        "| selected record | start | floor | Q | Green | well dist | delay | arc sigma | q spread |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, item in (
        ("top floor", top_floor),
        ("top Q", top_return),
        ("top danger", top_danger),
    ):
        record = item.record
        print(
            f"| {label} | {record.start} | {record.floor_ratio:.3f} | "
            f"{fmt(record.return_bits)} | {fmt(record.green_floor_loss_bits)} | "
            f"{fmt(record.green_well_distance_fraction)} | {fmt(record.mass_delay)} | "
            f"{fmt(item.max_arc_sigma_error)} | "
            f"{fmt(item.quotient_spread_bits)} |"
        )
    print()
    print("Pressure gates:")
    print()
    print(
        f"- floor >= `{floor_gate}`\n"
        f"- Green <= `{green_gate}`\n"
        f"- mass delay <= `{mass_delay_gate}`\n"
        f"- quotient spread <= `{quotient_spread_gate}`"
    )
    gate_sets = (
        (
            "high floor",
            lambda item: item.record.floor_ratio >= floor_gate,
        ),
        (
            "high floor + low Green",
            lambda item: (
                item.record.floor_ratio >= floor_gate
                and item.record.green_floor_loss_bits <= green_gate
            ),
        ),
        (
            "high floor + low mass delay",
            lambda item: (
                item.record.floor_ratio >= floor_gate and item.record.mass_delay <= mass_delay_gate
            ),
        ),
        (
            "high floor + low quotient spread",
            lambda item: (
                item.record.floor_ratio >= floor_gate
                and item.quotient_spread_bits <= quotient_spread_gate
            ),
        ),
        (
            "all gates",
            lambda item: (
                item.record.floor_ratio >= floor_gate
                and item.record.green_floor_loss_bits <= green_gate
                and item.record.mass_delay <= mass_delay_gate
                and item.quotient_spread_bits <= quotient_spread_gate
            ),
        ),
    )
    print()
    print("| gate | count | best floor | best Q | best Green | best delay | best q spread |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for label, predicate in gate_sets:
        selected = tuple(item for item in diagnostics if predicate(item))
        if not selected:
            print(f"| {label} | 0 | - | - | - | - | - |")
            continue
        best = max(selected, key=lambda item: (item.record.floor_ratio, item.record.return_bits))
        print(
            f"| {label} | {len(selected)} | {best.record.floor_ratio:.3f} | "
            f"{fmt(best.record.return_bits)} | {fmt(best.record.green_floor_loss_bits)} | "
            f"{fmt(best.record.mass_delay)} | {fmt(best.quotient_spread_bits)} |"
        )
    if output is not None:
        print()
        print(f"CSV: `{output}`")


def main() -> None:
    """Run the integer-itinerary diagnostic probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--suffix-stop-deficit", type=int, default=24)
    parser.add_argument("--min-arc-length", type=int, default=8)
    parser.add_argument("--floor-gate", type=float, default=0.8)
    parser.add_argument("--green-gate", type=float, default=1.0)
    parser.add_argument("--mass-delay-gate", type=float, default=0.25)
    parser.add_argument("--quotient-spread-gate", type=float, default=5.0)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    length, _odd_steps = args.row
    suffix_start = args.cap_bits
    suffix_stop = length - args.suffix_stop_deficit
    if suffix_stop <= suffix_start:
        raise SystemExit("suffix-stop-deficit leaves no forced suffix interval")

    _summary, records = scan_row_cap(
        args.row,
        cap_bits=args.cap_bits,
        return_thresholds=(0.0,),
        progress_every=args.progress_every,
    )
    diagnostics = tuple(
        diagnostic_for_record(
            record,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            min_arc_length=args.min_arc_length,
        )
        for record in records
    )
    if args.output is not None:
        write_records(args.output, diagnostics)
    print_report(
        diagnostics,
        output=args.output,
        floor_gate=args.floor_gate,
        green_gate=args.green_gate,
        mass_delay_gate=args.mass_delay_gate,
        quotient_spread_gate=args.quotient_spread_gate,
    )


if __name__ == "__main__":
    main()
