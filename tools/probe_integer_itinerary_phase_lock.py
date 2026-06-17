"""Probe the algebraic phase-lock mechanism for forced integer itineraries.

For exact low-entry records, compare the forced suffix against the finite
mechanical phase family of the row slope.  The goal is to test the proposed
Step 3.2 algebraic mechanism:

    zero high address tail -> suffix parity cylinder selects a non-AB phase

The output records the nearest mechanical phase for each suffix, the phase of
the AB suffix, and the 2-adic parity-cylinder residue of both suffixes.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_closure_entry_certificate import triangular_address_bits
from tools.probe_low_entry_language_certificate import LanguageRecord, scan_row_cap
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class MechanicalPhase:
    """One finite mechanical phase word."""

    phase_index: int
    word: tuple[int, ...]
    residue: int


@dataclass(frozen=True)
class PhaseLockRecord:
    """One exact low-entry record with mechanical phase-lock diagnostics."""

    record: LanguageRecord
    suffix_start: int
    suffix_stop: int
    suffix: tuple[int, ...]
    suffix_residue: int
    nearest_phase: int
    nearest_hamming: int
    ab_phase: int
    ab_hamming: int
    phase_distance: int
    phase_distance_fraction: float
    residue_distance_bits: int
    suffix_strip_range_fraction: float
    ab_strip_range_fraction: float
    strip_center_distance_fraction: float


def finite_mechanical_word(
    *,
    length: int,
    density_num: int,
    density_den: int,
    phase_index: int,
) -> tuple[int, ...]:
    """Return ceil-mechanical word for rational density and discrete phase."""
    # v(t)=ceil(((t+1)u + phase)/n)-ceil((tu + phase)/n).
    values = []
    for step in range(length):
        left = (step * density_num + phase_index + density_den - 1) // density_den
        right = ((step + 1) * density_num + phase_index + density_den - 1) // density_den
        values.append(right - left)
    return tuple(values)


def parity_cylinder_residue(word: tuple[int, ...]) -> int:
    """Return ordinary parity-cylinder residue modulo ``2^len(word)``."""
    bits = triangular_address_bits(word)
    return sum(bit << index for index, bit in enumerate(bits))


def cyclic_distance(first: int, second: int, modulus: int) -> int:
    """Return cyclic distance between phase indices."""
    gap = (first - second) % modulus
    return min(gap, modulus - gap)


def hamming(first: tuple[int, ...], second: tuple[int, ...]) -> int:
    """Return Hamming distance between equal-length words."""
    if len(first) != len(second):
        raise ValueError("Hamming distance requires equal lengths")
    return sum(a != b for a, b in zip(first, second, strict=True))


def int_distance_bits(first: int, second: int) -> int:
    """Return bit length of an integer residue difference."""
    return abs(first - second).bit_length()


def discrepancy_bounds(
    word: tuple[int, ...],
    *,
    density_num: int,
    density_den: int,
) -> tuple[int, int]:
    """Return min/max cleared prefix discrepancy for one finite word."""
    value = 0
    low = 0
    high = 0
    for bit in word:
        value += density_den * bit - density_num
        low = min(low, value)
        high = max(high, value)
    return low, high


def center_distance_fraction(
    first: tuple[int, int],
    second: tuple[int, int],
    *,
    modulus: int,
) -> float:
    """Return cyclic distance between discrepancy-strip centers, normalized."""
    first_center_twice = first[0] + first[1]
    second_center_twice = second[0] + second[1]
    doubled_modulus = 2 * modulus
    gap = (first_center_twice - second_center_twice) % doubled_modulus
    return min(gap, doubled_modulus - gap) / doubled_modulus


def mechanical_phases(
    *,
    length: int,
    density_num: int,
    density_den: int,
) -> tuple[MechanicalPhase, ...]:
    """Return distinct finite mechanical phase words for a rational slope."""
    phases = []
    seen: set[tuple[int, ...]] = set()
    for phase_index in range(density_den):
        word = finite_mechanical_word(
            length=length,
            density_num=density_num,
            density_den=density_den,
            phase_index=phase_index,
        )
        if word in seen:
            continue
        seen.add(word)
        phases.append(
            MechanicalPhase(
                phase_index=phase_index,
                word=word,
                residue=parity_cylinder_residue(word),
            )
        )
    return tuple(phases)


def nearest_phase(
    suffix: tuple[int, ...],
    phases: tuple[MechanicalPhase, ...],
) -> tuple[MechanicalPhase, int]:
    """Return nearest mechanical phase by Hamming distance."""
    return min(
        ((phase, hamming(suffix, phase.word)) for phase in phases),
        key=lambda item: (item[1], item[0].phase_index),
    )


def phase_lock_record(
    record: LanguageRecord,
    *,
    suffix_start: int,
    suffix_stop: int,
    phases: tuple[MechanicalPhase, ...],
    ab_phase: MechanicalPhase,
    ab_suffix: tuple[int, ...],
    phase_modulus: int,
) -> PhaseLockRecord:
    """Return phase-lock diagnostics for one record."""
    suffix = record.word[suffix_start:suffix_stop]
    suffix_residue = parity_cylinder_residue(suffix)
    nearest, nearest_dist = nearest_phase(suffix, phases)
    ab_dist = hamming(suffix, ab_phase.word)
    phase_dist = cyclic_distance(nearest.phase_index, ab_phase.phase_index, phase_modulus)
    suffix_bounds = discrepancy_bounds(
        suffix,
        density_num=record.row[1],
        density_den=record.row[0],
    )
    ab_bounds = discrepancy_bounds(
        ab_suffix,
        density_num=record.row[1],
        density_den=record.row[0],
    )
    return PhaseLockRecord(
        record=record,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        suffix=suffix,
        suffix_residue=suffix_residue,
        nearest_phase=nearest.phase_index,
        nearest_hamming=nearest_dist,
        ab_phase=ab_phase.phase_index,
        ab_hamming=ab_dist,
        phase_distance=phase_dist,
        phase_distance_fraction=phase_dist / phase_modulus,
        residue_distance_bits=int_distance_bits(suffix_residue, ab_phase.residue),
        suffix_strip_range_fraction=(suffix_bounds[1] - suffix_bounds[0]) / record.row[0],
        ab_strip_range_fraction=(ab_bounds[1] - ab_bounds[0]) / record.row[0],
        strip_center_distance_fraction=center_distance_fraction(
            suffix_bounds,
            ab_bounds,
            modulus=record.row[0],
        ),
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile over finite values."""
    finite = tuple(sorted(value for value in values if isfinite(value)))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), quantile(finite, 0.99), max(finite)


def fmt(value: float) -> str:
    """Format compact float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def fmt_profile(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join(fmt(value) for value in values)


def write_records(path: Path, records: tuple[PhaseLockRecord, ...]) -> None:
    """Write phase-lock records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "cap_bits",
        "start",
        "floor",
        "green_loss",
        "green_well_distance_fraction",
        "suffix_start",
        "suffix_stop",
        "nearest_phase",
        "nearest_hamming",
        "ab_phase",
        "ab_hamming",
        "phase_distance",
        "phase_distance_fraction",
        "residue_distance_bits",
        "suffix_strip_range_fraction",
        "ab_strip_range_fraction",
        "strip_center_distance_fraction",
        "suffix",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in records:
            record = item.record
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.start,
                    f"{record.floor_ratio:.17g}",
                    f"{record.green_floor_loss_bits:.17g}",
                    f"{record.green_well_distance_fraction:.17g}",
                    item.suffix_start,
                    item.suffix_stop,
                    item.nearest_phase,
                    item.nearest_hamming,
                    item.ab_phase,
                    item.ab_hamming,
                    item.phase_distance,
                    f"{item.phase_distance_fraction:.17g}",
                    item.residue_distance_bits,
                    f"{item.suffix_strip_range_fraction:.17g}",
                    f"{item.ab_strip_range_fraction:.17g}",
                    f"{item.strip_center_distance_fraction:.17g}",
                    word_to_text(item.suffix),
                )
            )


def print_report(records: tuple[PhaseLockRecord, ...], *, output: Path | None) -> None:
    """Print compact phase-lock report."""
    print("# Integer-Itinerary Phase-Lock Probe")
    print()
    if not records:
        print("No matched low-entry records.")
        return
    row = records[0].record.row
    cap_bits = records[0].record.cap_bits
    print(
        f"Row `({row[0]},{row[1]})`, cap `B={cap_bits}`, suffix `[{records[0].suffix_start},{records[0].suffix_stop})`."
    )
    print()
    print(f"Records: `{len(records)}`")
    print()
    well_distances = tuple(item.record.green_well_distance_fraction for item in records)
    print("| diagnostic | q50/q90/q99/top |")
    print("|---|---:|")
    print(
        "| nearest mechanical Hamming | "
        f"{fmt_profile(profile(tuple(float(item.nearest_hamming) for item in records)))} |"
    )
    print(f"| AB suffix Hamming | {fmt_profile(profile(tuple(float(item.ab_hamming) for item in records)))} |")
    print(
        f"| phase distance fraction | {fmt_profile(profile(tuple(item.phase_distance_fraction for item in records)))} |"
    )
    print(
        "| residue distance bits | "
        f"{fmt_profile(profile(tuple(float(item.residue_distance_bits) for item in records)))} |"
    )
    print(
        f"| suffix strip range | {fmt_profile(profile(tuple(item.suffix_strip_range_fraction for item in records)))} |"
    )
    print(
        "| strip center distance | "
        f"{fmt_profile(profile(tuple(item.strip_center_distance_fraction for item in records)))} |"
    )
    print(f"| Green well distance | {fmt_profile(profile(well_distances))} |")
    print()
    top_floor = max(records, key=lambda item: item.record.floor_ratio)
    top_danger = max(
        records,
        key=lambda item: (
            item.record.floor_ratio / (1.0 + item.record.green_floor_loss_bits),
            -item.phase_distance_fraction,
        ),
    )
    print("| selected | start | floor | Green | well dist | strip dist | phase dist | near H | AB H |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, item in (("top floor", top_floor), ("top danger", top_danger)):
        record = item.record
        print(
            f"| {label} | {record.start} | {record.floor_ratio:.3f} | "
            f"{record.green_floor_loss_bits:.3f} | "
            f"{record.green_well_distance_fraction:.3f} | "
            f"{item.strip_center_distance_fraction:.3f} | "
            f"{item.phase_distance_fraction:.3f} | {item.nearest_hamming} | "
            f"{item.ab_hamming} |"
        )
    if output is not None:
        print()
        print(f"CSV: `{output}`")


def main() -> None:
    """Run the phase-lock probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--cap-bits", type=int, required=True)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    length, odd_steps = args.row
    suffix_start = args.cap_bits
    suffix_stop = length - args.suffix_stop_deficit
    if suffix_stop <= suffix_start:
        raise SystemExit("suffix-stop-deficit leaves no suffix interval")
    suffix_length = suffix_stop - suffix_start

    phases = mechanical_phases(
        length=suffix_length,
        density_num=odd_steps,
        density_den=length,
    )
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_suffix = ab_word[suffix_start:suffix_stop]
    ab_phase, _ab_phase_hamming = nearest_phase(ab_suffix, phases)

    _summary, language_records = scan_row_cap(
        args.row,
        cap_bits=args.cap_bits,
        return_thresholds=(0.0,),
        progress_every=args.progress_every,
    )
    records = tuple(
        phase_lock_record(
            record,
            suffix_start=suffix_start,
            suffix_stop=suffix_stop,
            phases=phases,
            ab_phase=ab_phase,
            ab_suffix=ab_suffix,
            phase_modulus=length,
        )
        for record in language_records
    )
    if args.output is not None:
        write_records(args.output, records)
    print_report(records, output=args.output)


if __name__ == "__main__":
    main()
