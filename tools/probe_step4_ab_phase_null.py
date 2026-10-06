"""Cyclically shift AB ridge phases in the Step 4 bad-interval test."""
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

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import fraction_to_float, suffix_multiplier_prefixes
from tools.probe_low_entry_language_certificate import first_window_for_row
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class SuffixData:
    """Forced suffix affine data independent of the AB phase shift."""

    start: int
    q_values: tuple[int, ...]
    multipliers: tuple[Fraction, ...]


@dataclass(frozen=True)
class ShiftSummary:
    """Bad-interval summary for one cyclic AB phase shift."""

    shift: int
    bad_count: int
    min_gap: float
    median_gap: float
    max_gap: float
    worst_start: int
    worst_lower_witness: int
    worst_upper_witness: int


@dataclass(frozen=True)
class BadShiftRecord:
    """One bad interval under one cyclic AB phase shift."""

    row: str
    cap_bits: int
    eta: float
    shift: int
    start: int
    gap: float
    endpoint: int
    lower_witness: int
    upper_witness: int
    endpoint_phase: int
    lower_phase: int
    upper_phase: int
    endpoint_q_over_m_a: float
    lower_q_over_m_a: float
    upper_q_over_m_a: float
    endpoint_multiplier: float
    lower_multiplier: float
    upper_multiplier: float
    endpoint_ab_height: float
    lower_ab_height: float
    upper_ab_height: float
    suffix_endpoint_bit: int
    ab_endpoint_bit: int
    suffix_witness_bits: str
    ab_witness_bits: str


def bad_interval_gap_for_shift(
    *,
    item: SuffixData,
    shifted_heights: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> tuple[bool, Fraction, int, int]:
    """Return bad-interval status and gap for one shifted AB height profile."""
    lower: Fraction | None = None
    upper: Fraction | None = None
    lower_witness = -1
    upper_witness = -1
    for local_index, (q_value, multiplier) in enumerate(
        zip(item.q_values, item.multipliers, strict=True)
    ):
        index = suffix_start + local_index
        h_a = shifted_heights[index] - ab_floor
        threshold = max(floor_gate * ab_floor, h_a + (floor_gate - eta) * ab_floor)
        lower_bound = (threshold - q_value) / multiplier
        if lower is None or lower_bound > lower:
            lower = lower_bound
            lower_witness = index
        upper_bound = (band_upper * ab_floor - q_value) / multiplier
        if upper is None or upper_bound > upper:
            upper = upper_bound
            upper_witness = index
    if lower is None or upper is None:
        raise ValueError("empty suffix")
    return lower <= upper, lower - upper, lower_witness, upper_witness


def bit_window(bits: tuple[int, ...], *, center: int, radius: int = 6) -> str:
    """Return a compact local bit window around an absolute index."""
    lo = max(0, center - radius)
    hi = min(len(bits), center + radius + 1)
    return "".join(str(bit) for bit in bits[lo:hi])


def shifted_profile(
    fixed_points: tuple[Fraction, ...],
    *,
    shift: int,
) -> tuple[Fraction, ...]:
    """Return fixed points shifted by a cyclic phase."""
    length = len(fixed_points)
    return tuple(fixed_points[(index + shift) % length] for index in range(length))


def shifted_word(bits: tuple[int, ...], *, shift: int) -> tuple[int, ...]:
    """Return a cyclic phase shift of a bit word."""
    length = len(bits)
    return tuple(bits[(index + shift) % length] for index in range(length))


def read_suffix_data(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
) -> tuple[SuffixData, ...]:
    """Read gated forced suffix data."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    records: list[SuffixData] = []
    with path.open(newline="") as handle:
        for raw in csv.DictReader(handle):
            if float(raw["arc_sigma"]) > arc_sigma_gate or float(raw["floor"]) < floor_gate:
                continue
            start = int(raw["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            suffix_length = suffix_stop - cap_bits
            records.append(
                SuffixData(
                    start=start,
                    q_values=quotient_values(
                        start,
                        word,
                        suffix_start=cap_bits,
                        suffix_stop=suffix_stop,
                    )[:suffix_length],
                    multipliers=suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[
                        :suffix_length
                    ],
                )
            )
    return tuple(records)


def collect_bad_shift_records(
    *,
    row: tuple[int, int],
    cap_bits: int,
    eta_float: float,
    shift: int,
    records: tuple[SuffixData, ...],
    suffix_words: dict[int, tuple[int, ...]],
    shifted_heights: tuple[Fraction, ...],
    shifted_ab_word: tuple[int, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> tuple[BadShiftRecord, ...]:
    """Return per-record bad interval diagnostics for a shifted AB phase."""
    output: list[BadShiftRecord] = []
    row_text = f"{row[0]},{row[1]}"
    for item in records:
        bad_exists, gap, lower_witness, upper_witness = bad_interval_gap_for_shift(
            item=item,
            shifted_heights=shifted_heights,
            suffix_start=suffix_start,
            floor_gate=floor_gate,
            band_upper=band_upper,
            eta=eta,
            ab_floor=ab_floor,
        )
        if not bad_exists:
            continue
        endpoint = upper_witness
        endpoint_local = endpoint - suffix_start
        lower_local = lower_witness - suffix_start
        upper_local = upper_witness - suffix_start
        suffix_word = suffix_words[item.start]
        output.append(
            BadShiftRecord(
                row=row_text,
                cap_bits=cap_bits,
                eta=eta_float,
                shift=shift,
                start=item.start,
                gap=fraction_to_float(gap),
                endpoint=endpoint,
                lower_witness=lower_witness,
                upper_witness=upper_witness,
                endpoint_phase=(endpoint + shift) % row[0],
                lower_phase=(lower_witness + shift) % row[0],
                upper_phase=(upper_witness + shift) % row[0],
                endpoint_q_over_m_a=fraction_to_float(Fraction(item.q_values[endpoint_local], ab_floor)),
                lower_q_over_m_a=fraction_to_float(Fraction(item.q_values[lower_local], ab_floor)),
                upper_q_over_m_a=fraction_to_float(Fraction(item.q_values[upper_local], ab_floor)),
                endpoint_multiplier=fraction_to_float(item.multipliers[endpoint_local]),
                lower_multiplier=fraction_to_float(item.multipliers[lower_local]),
                upper_multiplier=fraction_to_float(item.multipliers[upper_local]),
                endpoint_ab_height=fraction_to_float(shifted_heights[endpoint] / ab_floor),
                lower_ab_height=fraction_to_float(shifted_heights[lower_witness] / ab_floor),
                upper_ab_height=fraction_to_float(shifted_heights[upper_witness] / ab_floor),
                suffix_endpoint_bit=suffix_word[endpoint],
                ab_endpoint_bit=shifted_ab_word[endpoint],
                suffix_witness_bits=bit_window(suffix_word, center=lower_witness),
                ab_witness_bits=bit_window(shifted_ab_word, center=lower_witness),
            )
        )
    return tuple(output)


def write_bad_shift_records(path: Path, records: tuple[BadShiftRecord, ...]) -> None:
    """Write per-bad-record phase diagnostics."""
    fieldnames = tuple(BadShiftRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for item in records:
            writer.writerow({field: getattr(item, field) for field in fieldnames})


def summarize_shift(
    *,
    shift: int,
    records: tuple[SuffixData, ...],
    fixed_points: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> ShiftSummary:
    """Return aggregate bad-interval data for one AB phase shift."""
    heights = shifted_profile(fixed_points, shift=shift)
    gaps: list[float] = []
    bad_count = 0
    worst_gap: Fraction | None = None
    worst_start = -1
    worst_lower = -1
    worst_upper = -1
    for item in records:
        bad_exists, gap, lower_witness, upper_witness = bad_interval_gap_for_shift(
            item=item,
            shifted_heights=heights,
            suffix_start=suffix_start,
            floor_gate=floor_gate,
            band_upper=band_upper,
            eta=eta,
            ab_floor=ab_floor,
        )
        if bad_exists:
            bad_count += 1
        gaps.append(fraction_to_float(gap))
        if worst_gap is None or gap < worst_gap:
            worst_gap = gap
            worst_start = item.start
            worst_lower = lower_witness
            worst_upper = upper_witness
    if not gaps:
        return ShiftSummary(
            shift=shift,
            bad_count=0,
            min_gap=float("nan"),
            median_gap=float("nan"),
            max_gap=float("nan"),
            worst_start=-1,
            worst_lower_witness=-1,
            worst_upper_witness=-1,
        )
    ordered = sorted(gaps)
    return ShiftSummary(
        shift=shift,
        bad_count=bad_count,
        min_gap=ordered[0],
        median_gap=median(ordered),
        max_gap=ordered[-1],
        worst_start=worst_start,
        worst_lower_witness=worst_lower,
        worst_upper_witness=worst_upper,
    )


def main() -> None:
    """Run the AB phase-null probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--eta", type=float, default=1.0)
    parser.add_argument("--shifts", default="all", help="'all' or comma-separated shifts")
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument(
        "--dump-bad-records",
        type=Path,
        help="Optional CSV path for one row per bad (shift,start) record.",
    )
    args = parser.parse_args()

    length, odd_steps = args.row
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records = read_suffix_data(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
    )
    if args.shifts == "all":
        shifts = tuple(range(length))
    else:
        shifts = tuple(int(value) for value in args.shifts.split(",") if value)

    suffix_words: dict[int, tuple[int, ...]] = {}
    if args.dump_bad_records is not None:
        with args.csv_path.open(newline="") as handle:
            for raw in csv.DictReader(handle):
                if float(raw["arc_sigma"]) > args.arc_sigma_gate or float(raw["floor"]) < args.floor_gate:
                    continue
                start = int(raw["start"])
                window = first_window_for_row(start, length=length, odd_steps=odd_steps)
                if window is None:
                    continue
                suffix_words[start] = window[0]

    summaries = tuple(
        summarize_shift(
            shift=shift,
            records=records,
            fixed_points=ab_profile.fixed_points,
            suffix_start=args.cap_bits,
            floor_gate=Fraction(str(args.floor_gate)),
            band_upper=Fraction(str(args.band_upper)),
            eta=Fraction(str(args.eta)),
            ab_floor=ab_profile.floor_coordinate,
        )
        for shift in shifts
    )
    if args.dump_bad_records is not None:
        bad_records: list[BadShiftRecord] = []
        for shift in shifts:
            bad_records.extend(
                collect_bad_shift_records(
                    row=args.row,
                    cap_bits=args.cap_bits,
                    eta_float=args.eta,
                    shift=shift,
                    records=records,
                    suffix_words=suffix_words,
                    shifted_heights=shifted_profile(ab_profile.fixed_points, shift=shift),
                    shifted_ab_word=shifted_word(ab_word, shift=shift),
                    suffix_start=args.cap_bits,
                    floor_gate=Fraction(str(args.floor_gate)),
                    band_upper=Fraction(str(args.band_upper)),
                    eta=Fraction(str(args.eta)),
                    ab_floor=ab_profile.floor_coordinate,
                )
            )
        write_bad_shift_records(args.dump_bad_records, tuple(bad_records))
        print(f"bad-record dump: `{args.dump_bad_records}`")

    bad_shifts = tuple(item for item in summaries if item.bad_count > 0)
    actual = next((item for item in summaries if item.shift == 0), None)
    print(f"records: `{len(records)}`")
    print(f"shifts: `{len(summaries)}`")
    print(f"bad shifts: `{len(bad_shifts)}`")
    if actual is not None:
        print(
            "actual shift: "
            f"`bad={actual.bad_count}, gap={actual.min_gap:.3f}/"
            f"{actual.median_gap:.3f}/{actual.max_gap:.3f}`"
        )
    print(
        "shift min-gap profile: "
        f"`{min((s.min_gap for s in summaries), default=float('nan')):.3f}/"
        f"{median(tuple(s.min_gap for s in summaries)) if summaries else float('nan'):.3f}/"
        f"{max((s.min_gap for s in summaries), default=float('nan')):.3f}`"
    )
    print()
    print(
        "| shift | bad records | min gap | median gap | max gap | "
        "worst start | lower witness | upper witness |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in sorted(summaries, key=lambda summary: summary.min_gap)[: args.top_k]:
        print(
            f"| `{item.shift}` | `{item.bad_count}` | `{item.min_gap:.3f}` | "
            f"`{item.median_gap:.3f}` | `{item.max_gap:.3f}` | "
            f"`{item.worst_start}` | `{item.worst_lower_witness}` | "
            f"`{item.worst_upper_witness}` |"
        )


if __name__ == "__main__":
    main()
