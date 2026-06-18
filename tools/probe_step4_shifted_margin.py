"""Probe the intrinsic shifted AB-ridge lower-hull margin for Step 4."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.certify_step4_lower_hull import Interval, suffix_min_band_interval
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import fraction_to_float, suffix_multiplier_prefixes
from tools.probe_low_entry_language_certificate import first_window_for_row
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class MarginRecord:
    """One shifted-margin probe row."""

    start: int
    suffix_min: float
    actual_margin: float
    interval_margin: float
    interval_witness: int
    candidates: int


def shifted_margin_lines(
    *,
    ab_profile,
    ab_floor: Fraction,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    suffix_stop: int,
    floor_gate: Fraction,
) -> tuple[tuple[Fraction, Fraction, int], ...]:
    """Return lines for ``f + h_A(j)/m_A - Y_j(A)/m_A`` in amplitude A."""
    lines: list[tuple[Fraction, Fraction, int]] = []
    for local_index, index in enumerate(range(suffix_start, suffix_stop)):
        h_a = (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        intercept = floor_gate + h_a - Fraction(q_values[local_index], 1) / ab_floor
        slope = -multipliers[local_index] / ab_floor
        lines.append((slope, intercept, index))
    return tuple(lines)


def max_line_at(lines: tuple[tuple[Fraction, Fraction, int], ...], value: Fraction) -> tuple[Fraction, int]:
    """Return the maximum line value and witness index at a point."""
    return max(((slope * value + intercept, index) for slope, intercept, index in lines), key=lambda item: item[0])


def min_shifted_margin_over_interval(
    *,
    lines: tuple[tuple[Fraction, Fraction, int], ...],
    interval: Interval,
) -> tuple[Fraction, Fraction, int, int] | None:
    """Minimize the convex max of shifted margin lines over an interval."""
    if not interval.feasible or interval.lower is None or interval.upper is None:
        return None
    candidates = {interval.lower, interval.upper}
    for first, (slope_a, intercept_a, _index_a) in enumerate(lines):
        for slope_b, intercept_b, _index_b in lines[first + 1 :]:
            if slope_a == slope_b:
                continue
            value = (intercept_b - intercept_a) / (slope_a - slope_b)
            if interval.lower <= value <= interval.upper:
                candidates.add(value)
    best_value: Fraction | None = None
    best_point: Fraction | None = None
    best_witness = -1
    for value in candidates:
        margin, witness = max_line_at(lines, value)
        if best_value is None or margin < best_value:
            best_value = margin
            best_point = value
            best_witness = witness
    if best_value is None or best_point is None:
        return None
    return best_value, best_point, best_witness, len(candidates)


def read_margin_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    band_upper: float,
) -> tuple[MarginRecord, ...]:
    """Read gated records and compute shifted margins."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_fraction = Fraction(str(floor_gate))
    records: list[MarginRecord] = []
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
            q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
                :suffix_length
            ]
            multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
            lines = shifted_margin_lines(
                ab_profile=ab_profile,
                ab_floor=ab_floor,
                q_values=q_values,
                multipliers=multipliers,
                suffix_start=cap_bits,
                suffix_stop=suffix_stop,
                floor_gate=floor_fraction,
            )
            amplitude = profile.fixed_points[cap_bits] - q_values[0]
            actual_margin, _actual_witness = max_line_at(lines, amplitude)
            interval = suffix_min_band_interval(
                q_values=q_values,
                multipliers=multipliers,
                lower_threshold=floor_fraction * ab_floor,
                upper_threshold=Fraction(str(band_upper)) * ab_floor,
            )
            interval_result = min_shifted_margin_over_interval(lines=lines, interval=interval)
            if interval_result is None:
                continue
            interval_margin, _point, witness, candidates = interval_result
            records.append(
                MarginRecord(
                    start=start,
                    suffix_min=floor + float(item.get("suffix_min_word_height", "0")),
                    actual_margin=fraction_to_float(actual_margin),
                    interval_margin=fraction_to_float(interval_margin),
                    interval_witness=witness,
                    candidates=candidates,
                )
            )
    return tuple(records)


def fmt(value: float) -> str:
    """Format a compact float."""
    return f"{value:.3f}"


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{fmt(ordered[0])}/{fmt(median(ordered))}/{fmt(ordered[-1])}"


def main() -> None:
    """Run the shifted-margin probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--top-k", type=int, default=8)
    args = parser.parse_args()

    records = read_margin_records(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
        band_upper=args.band_upper,
    )
    print(f"records: `{len(records)}`")
    print(f"actual mu min/median/max: `{profile_text(tuple(item.actual_margin for item in records))}`")
    print(f"interval mu min/median/max: `{profile_text(tuple(item.interval_margin for item in records))}`")
    witness_counts = Counter(item.interval_witness for item in records)
    witness_text = ", ".join(f"{index}:{count}" for index, count in witness_counts.most_common(8))
    print(f"interval witness counts: `{witness_text}`")
    print()
    print("| start | suffix min | actual mu | interval min mu | witness | candidates |")
    print("|---:|---:|---:|---:|---:|---:|")
    for item in sorted(records, key=lambda record: record.interval_margin)[: args.top_k]:
        print(
            f"| `{item.start}` | `{fmt(item.suffix_min)}` | `{fmt(item.actual_margin)}` | "
            f"`{fmt(item.interval_margin)}` | `{item.interval_witness}` | `{item.candidates}` |"
        )


if __name__ == "__main__":
    main()
