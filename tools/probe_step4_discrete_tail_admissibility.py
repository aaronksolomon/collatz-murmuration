"""Probe discrete admissibility of Step 4 hypothetical suffix tails."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.certify_step4_lower_hull import Interval, finite_width, suffix_min_band_interval
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import fraction_to_float, suffix_multiplier_prefixes
from tools.probe_low_entry_language_certificate import first_window_for_row
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class TailRecord:
    """One CSV record with reconstructed suffix amplitude."""

    start: int
    word: tuple[int, ...]
    suffix: tuple[int, ...]
    q_b: int
    x_b: Fraction
    amplitude: Fraction
    k_value: Fraction
    k_bits: float
    floor: float
    arc_sigma: float
    suffix_min: float
    green_loss: float


@dataclass(frozen=True)
class SuffixGroupSummary:
    """Summary of same-suffix grouping."""

    suffix_groups: int
    multi_groups: int
    multi_q_groups: int
    max_q_bits: int
    suffix_length: int


@dataclass(frozen=True)
class TailOccupancySummary:
    """Summary of discrete occupancy of a continuous tail interval."""

    checked: int
    occupied: int
    x_occupied: int
    distances: tuple[float, ...]
    x_distances: tuple[float, ...]
    x_lower_gaps: tuple[float, ...]
    x_below_tail: int
    x_above_tail: int
    x_inside_tail: int
    tail_widths: tuple[float, ...]
    same_suffix_group_sizes: tuple[int, ...]
    actual_k_bits: tuple[float, ...]
    tail_k_bits_low: tuple[float, ...]
    tail_k_bits_high: tuple[float, ...]
    examples: tuple[tuple[TailRecord, tuple[TailRecord, ...], Interval], ...]


def read_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
) -> tuple[TailRecord, ...]:
    """Read shadow-phase records and reconstruct amplitudes."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    modulus = 1 << length
    denominator = modulus - 3**odd_steps
    records: list[TailRecord] = []
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            start = int(item["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            profile = cyclic_cocycle_profile(word)
            q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)
            x_b = profile.fixed_points[cap_bits]
            amplitude = profile.fixed_points[cap_bits] - q_values[0]
            k_value = Fraction(-2) * denominator * amplitude / (modulus * modulus)
            records.append(
                TailRecord(
                    start=start,
                    word=word,
                    suffix=word[cap_bits:suffix_stop],
                    q_b=q_values[0],
                    x_b=x_b,
                    amplitude=amplitude,
                    k_value=k_value,
                    k_bits=bits_for_abs_fraction(k_value),
                    floor=float(item["floor"]),
                    arc_sigma=float(item["arc_sigma"]),
                    suffix_min=float(item["floor"]) + float(item.get("suffix_min_word_height", "0")),
                    green_loss=float(item["green_loss"]),
                )
            )
    return tuple(records)


def bits_for_abs_fraction(value: Fraction) -> float:
    """Return ``-log2(abs(value))`` for a nonzero fraction."""
    if value == 0:
        return float("inf")
    magnitude = abs(value)
    return log2(magnitude.denominator) - log2(magnitude.numerator)


def distance_to_interval(value: Fraction, interval: Interval) -> Fraction | None:
    """Return positive distance from value to interval, or zero if contained."""
    if not interval.feasible:
        return None
    if interval.lower is not None and value < interval.lower:
        return interval.lower - value
    if interval.upper is not None and value > interval.upper:
        return value - interval.upper
    return Fraction(0)


def amplitude_to_k_interval(interval: Interval, *, denominator: int, modulus: int) -> Interval:
    """Map an amplitude interval to the corresponding K interval."""
    if not interval.feasible:
        return Interval(None, None, feasible=False)
    scale = Fraction(-2 * denominator, modulus * modulus)
    lower = None if interval.upper is None else scale * interval.upper
    upper = None if interval.lower is None else scale * interval.lower
    return Interval(lower, upper)


def amplitude_to_x_interval(interval: Interval, *, q_b: int) -> Interval:
    """Map an amplitude interval to the corresponding X_B interval for fixed q_B."""
    if not interval.feasible:
        return Interval(None, None, feasible=False)
    lower = None if interval.lower is None else interval.lower + q_b
    upper = None if interval.upper is None else interval.upper + q_b
    return Interval(lower, upper)


def fmt(value: float) -> str:
    """Format a compact float."""
    return f"{value:.6g}"


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{fmt(ordered[0])}/{fmt(ordered[len(ordered) // 2])}/{fmt(ordered[-1])}"


def tail_interval_for_record(
    record: TailRecord,
    *,
    cap_bits: int,
    suffix_stop: int,
    ab_floor: Fraction,
    tail_lower: float,
    tail_upper: float,
) -> Interval:
    """Return the suffix-min tail interval for one record."""
    suffix_length = suffix_stop - cap_bits
    q_values = quotient_values(record.start, record.word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
        :suffix_length
    ]
    multipliers = suffix_multiplier_prefixes(record.word[cap_bits:suffix_stop])[:suffix_length]
    return suffix_min_band_interval(
        q_values=q_values,
        multipliers=multipliers,
        lower_threshold=Fraction(str(tail_lower)) * ab_floor,
        upper_threshold=Fraction(str(tail_upper)) * ab_floor,
    )


def is_checked_record(
    record: TailRecord,
    *,
    arc_sigma_gate: float,
    floor_gate: float,
    actual_suffix_upper: float,
) -> bool:
    """Return whether a record belongs to the narrow actual-amplitude gate."""
    return (
        record.arc_sigma <= arc_sigma_gate
        and record.floor >= floor_gate
        and record.suffix_min <= actual_suffix_upper
    )


def summarize_suffix_groups(records: tuple[TailRecord, ...]) -> SuffixGroupSummary:
    """Summarize whether a forced suffix determines q_B in observed records."""
    by_suffix: dict[tuple[int, ...], list[TailRecord]] = defaultdict(list)
    for record in records:
        by_suffix[record.suffix].append(record)
    multi_groups = 0
    multi_q_groups = 0
    for group in by_suffix.values():
        if len(group) <= 1:
            continue
        multi_groups += 1
        if len({record.q_b for record in group}) > 1:
            multi_q_groups += 1
    max_q = max((record.q_b for record in records), default=0)
    suffix_length = len(records[0].suffix) if records else 0
    return SuffixGroupSummary(
        suffix_groups=len(by_suffix),
        multi_groups=multi_groups,
        multi_q_groups=multi_q_groups,
        max_q_bits=max_q.bit_length(),
        suffix_length=suffix_length,
    )


def analyze_tail_occupancy(  # noqa: C901
    records: tuple[TailRecord, ...],
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    actual_suffix_upper: float,
    tail_lower: float,
    tail_upper: float,
) -> TailOccupancySummary:
    """Analyze whether discrete same-suffix amplitudes occupy a continuous tail band."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    by_suffix: dict[tuple[int, ...], list[TailRecord]] = defaultdict(list)
    for record in records:
        by_suffix[record.suffix].append(record)

    checked = 0
    occupied = 0
    x_occupied = 0
    x_below_tail = 0
    x_above_tail = 0
    x_inside_tail = 0
    distances: list[float] = []
    x_distances: list[float] = []
    x_lower_gaps: list[float] = []
    tail_widths: list[float] = []
    same_suffix_group_sizes: list[int] = []
    actual_k_bits: list[float] = []
    tail_k_bits_low: list[float] = []
    tail_k_bits_high: list[float] = []
    examples: list[tuple[TailRecord, tuple[TailRecord, ...], Interval]] = []
    for record in records:
        if not is_checked_record(
            record,
            arc_sigma_gate=arc_sigma_gate,
            floor_gate=floor_gate,
            actual_suffix_upper=actual_suffix_upper,
        ):
            continue
        tail_interval = tail_interval_for_record(
            record,
            cap_bits=cap_bits,
            suffix_stop=suffix_stop,
            ab_floor=ab_floor,
            tail_lower=tail_lower,
            tail_upper=tail_upper,
        )
        x_interval = amplitude_to_x_interval(tail_interval, q_b=record.q_b)
        k_interval = amplitude_to_k_interval(tail_interval, denominator=ab_profile.denominator, modulus=1 << length)
        hits = tuple(item for item in by_suffix[record.suffix] if tail_interval.contains(item.amplitude))
        x_hits = tuple(item for item in by_suffix[record.suffix] if x_interval.contains(item.x_b))
        checked += 1
        same_suffix_group_sizes.append(len(by_suffix[record.suffix]))
        actual_k_bits.append(record.k_bits)
        width = finite_width(tail_interval)
        if width is not None:
            tail_widths.append(fraction_to_float(width / ab_floor))
        if k_interval.lower is not None:
            tail_k_bits_low.append(bits_for_abs_fraction(k_interval.lower))
        if k_interval.upper is not None:
            tail_k_bits_high.append(bits_for_abs_fraction(k_interval.upper))
        if hits:
            occupied += 1
            examples.append((record, hits, tail_interval))
        if x_hits:
            x_occupied += 1
        distance = distance_to_interval(record.amplitude, tail_interval)
        if distance is not None:
            distances.append(fraction_to_float(distance / ab_floor))
        x_distance = distance_to_interval(record.x_b, x_interval)
        if x_distance is not None:
            x_distances.append(fraction_to_float(x_distance / ab_floor))
        if x_interval.lower is not None and record.x_b < x_interval.lower:
            x_below_tail += 1
            x_lower_gaps.append(fraction_to_float((x_interval.lower - record.x_b) / ab_floor))
        elif x_interval.upper is not None and record.x_b > x_interval.upper:
            x_above_tail += 1
        else:
            x_inside_tail += 1
    return TailOccupancySummary(
        checked=checked,
        occupied=occupied,
        x_occupied=x_occupied,
        distances=tuple(distances),
        x_distances=tuple(x_distances),
        x_lower_gaps=tuple(x_lower_gaps),
        x_below_tail=x_below_tail,
        x_above_tail=x_above_tail,
        x_inside_tail=x_inside_tail,
        tail_widths=tuple(tail_widths),
        same_suffix_group_sizes=tuple(same_suffix_group_sizes),
        actual_k_bits=tuple(actual_k_bits),
        tail_k_bits_low=tuple(tail_k_bits_low),
        tail_k_bits_high=tuple(tail_k_bits_high),
        examples=tuple(examples),
    )


def main() -> None:
    """Run the discrete tail admissibility probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--actual-suffix-upper", type=float, default=0.20)
    parser.add_argument("--tail-lower", type=float, default=0.20)
    parser.add_argument("--tail-upper", type=float, default=0.25)
    parser.add_argument("--top-k", type=int, default=8)
    args = parser.parse_args()

    records = read_records(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
    )
    by_suffix: dict[tuple[int, ...], list[TailRecord]] = defaultdict(list)
    for record in records:
        by_suffix[record.suffix].append(record)
    group_summary = summarize_suffix_groups(records)
    summary = analyze_tail_occupancy(
        records,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
        actual_suffix_upper=args.actual_suffix_upper,
        tail_lower=args.tail_lower,
        tail_upper=args.tail_upper,
    )

    print(f"records: `{len(records)}`")
    print(f"suffix groups: `{len(by_suffix)}`")
    print(f"same-suffix groups with multiple q_B values: `{group_summary.multi_q_groups}`")
    print(f"max q_B bits / suffix length: `{group_summary.max_q_bits}/{group_summary.suffix_length}`")
    print(f"narrow records checked: `{summary.checked}`")
    print(f"tail occupied by same-suffix observed amplitudes: `{summary.occupied}`")
    print(f"tail occupied by same-suffix observed X_B values: `{summary.x_occupied}`")
    print(
        "actual X_B position relative to tail below/inside/above: "
        f"`{summary.x_below_tail}/{summary.x_inside_tail}/{summary.x_above_tail}`"
    )
    if summary.distances:
        ordered = sorted(summary.distances)
        print(
            "distance from actual A to tail interval, normalized by m_A "
            f"min/median/max: `{fmt(ordered[0])}/{fmt(ordered[len(ordered) // 2])}/{fmt(ordered[-1])}`"
        )
    if summary.x_distances:
        ordered = sorted(summary.x_distances)
        print(
            "distance from actual X_B to tail interval, normalized by m_A "
            f"min/median/max: `{fmt(ordered[0])}/{fmt(ordered[len(ordered) // 2])}/{fmt(ordered[-1])}`"
        )
    print(f"tail lower endpoint minus actual X_B, normalized by m_A: `{profile_text(summary.x_lower_gaps)}`")
    print(f"tail interval width, normalized by m_A min/median/max: `{profile_text(summary.tail_widths)}`")
    group_sizes = tuple(map(float, summary.same_suffix_group_sizes))
    print(f"same-suffix observed group size min/median/max: `{profile_text(group_sizes)}`")
    print(f"actual closure precision c_B min/median/max: `{profile_text(summary.actual_k_bits)}`")
    print(f"tail lower-end closure precision c_B min/median/max: `{profile_text(summary.tail_k_bits_low)}`")
    print(f"tail upper-end closure precision c_B min/median/max: `{profile_text(summary.tail_k_bits_high)}`")
    if summary.examples:
        print()
        print("| start | suffix min | tail interval | same-suffix hits |")
        print("|---:|---:|---|---|")
        for record, hits, interval in summary.examples[: args.top_k]:
            lower = "-" if interval.lower is None else fmt(fraction_to_float(interval.lower))
            upper = "-" if interval.upper is None else fmt(fraction_to_float(interval.upper))
            hit_text = ", ".join(f"{item.start}:{fmt(item.suffix_min)}" for item in hits)
            print(f"| `{record.start}` | `{fmt(record.suffix_min)}` | `[{lower}, {upper}]` | `{hit_text}` |")


if __name__ == "__main__":
    main()
