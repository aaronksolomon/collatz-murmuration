"""Join Step 4 bad intervals to observed same-suffix admissible amplitudes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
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
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.certify_step4_lower_hull import Interval, finite_width
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import fraction_to_float, suffix_multiplier_prefixes
from tools.probe_low_entry_language_certificate import first_window_for_row
from tools.probe_step4_bad_interval import (
    active_face_count,
    bad_interval_certificate,
    lower_face_kind,
    transition_summary,
)
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class SourceRecord:
    """One reconstructed low-prefix record from a shadow-phase CSV."""

    start: int
    word: tuple[int, ...]
    suffix: tuple[int, ...]
    q_b: int
    amplitude: Fraction
    x_b: Fraction
    floor: float
    arc_sigma: float
    suffix_min: float
    green_loss: float
    centered_scaled_n: float
    return_bits: float


@dataclass(frozen=True)
class JoinedBadCell:
    """One bad interval joined to same-suffix observed amplitudes."""

    row: str
    cap_bits: int
    eta: float
    start: int
    suffix_hash: str
    suffix_length: int
    suffix_group_size: int
    same_suffix_hits: int
    same_suffix_other_hits: int
    same_suffix_gated_hits: int
    actual_in_bad_interval: bool
    nearest_start: int
    nearest_distance_over_m_a: float
    nearest_other_start: int
    nearest_other_distance_over_m_a: float
    actual_distance_over_m_a: float
    interval_width_over_m_a: float
    lower_over_m_a: float
    upper_over_m_a: float
    actual_amplitude_over_m_a: float
    lower_witness: int
    upper_witness: int
    lower_kind: str
    active_lower_faces: int
    active_upper_faces: int
    upper_ridge_height: float
    endpoint_centered_lower_bound: float
    endpoint_scaled_damage: float
    endpoint_class: str
    worst_candidate: int
    best_witness: int
    best_margin: float
    best_floor_margin: float
    best_ridge_margin: float
    floor: float
    suffix_min: float
    arc_sigma: float
    centered_scaled_n: float
    return_bits: float


def distance_to_interval(value: Fraction, interval: Interval) -> Fraction:
    """Return distance from a finite value to a feasible finite interval."""
    if not interval.feasible or interval.lower is None or interval.upper is None:
        raise ValueError("bad interval must be finite and feasible")
    if value < interval.lower:
        return interval.lower - value
    if value > interval.upper:
        return value - interval.upper
    return Fraction(0)


def fmt(value: float) -> str:
    """Format a compact float."""
    return f"{value:.6g}"


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{fmt(ordered[0])}/{fmt(median(ordered))}/{fmt(ordered[-1])}"


def read_source_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
) -> tuple[SourceRecord, ...]:
    """Read CSV rows and reconstruct observed suffix amplitudes."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    records: list[SourceRecord] = []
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
            q_b = q_values[0]
            records.append(
                SourceRecord(
                    start=start,
                    word=word,
                    suffix=word[cap_bits:suffix_stop],
                    q_b=q_b,
                    amplitude=x_b - q_b,
                    x_b=x_b,
                    floor=float(item["floor"]),
                    arc_sigma=float(item["arc_sigma"]),
                    suffix_min=float(item["floor"]) + float(item.get("suffix_min_word_height", "0")),
                    green_loss=float(item["green_loss"]),
                    centered_scaled_n=float(item.get("centered_green_scaled_n", "nan")),
                    return_bits=float(item.get("x_minus_q_log2_abs", "nan")),
                )
            )
    return tuple(records)


def passes_gate(
    record: SourceRecord,
    *,
    arc_sigma_gate: float,
    floor_gate: float,
    max_green_loss: float | None,
    max_centered_green_scaled_n: float | None,
    min_return_bits: float | None,
) -> bool:
    """Return whether a source record belongs to the same gate as the bad-cell scan."""
    if record.arc_sigma > arc_sigma_gate or record.floor < floor_gate:
        return False
    if max_green_loss is not None and record.green_loss > max_green_loss:
        return False
    if max_centered_green_scaled_n is not None and record.centered_scaled_n > max_centered_green_scaled_n:
        return False
    if min_return_bits is not None and record.return_bits < min_return_bits:
        return False
    return True


def nearest_record(
    records: tuple[SourceRecord, ...],
    interval: Interval,
) -> tuple[SourceRecord | None, Fraction | None]:
    """Return nearest observed record to an interval."""
    best_record: SourceRecord | None = None
    best_distance: Fraction | None = None
    for record in records:
        distance = distance_to_interval(record.amplitude, interval)
        if best_distance is None or distance < best_distance:
            best_record = record
            best_distance = distance
    return best_record, best_distance


def make_joined_records(  # noqa: C901
    records: tuple[SourceRecord, ...],
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    max_green_loss: float | None,
    max_centered_green_scaled_n: float | None,
    min_return_bits: float | None,
    band_upper: float,
    eta: float,
    c0: float,
    max_endpoint_ridge: float | None,
) -> tuple[JoinedBadCell, ...]:
    """Return bad intervals with same-suffix observed occupancy diagnostics."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    suffix_length = suffix_stop - cap_bits
    row_text = f"{length},{odd_steps}"
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_fraction = Fraction(str(floor_gate))
    upper_fraction = Fraction(str(band_upper))
    eta_fraction = Fraction(str(eta))
    endpoint_threshold = band_upper - floor_gate + c0

    by_suffix: dict[tuple[int, ...], list[SourceRecord]] = defaultdict(list)
    for record in records:
        by_suffix[record.suffix].append(record)

    joined: list[JoinedBadCell] = []
    for record in records:
        if not passes_gate(
            record,
            arc_sigma_gate=arc_sigma_gate,
            floor_gate=floor_gate,
            max_green_loss=max_green_loss,
            max_centered_green_scaled_n=max_centered_green_scaled_n,
            min_return_bits=min_return_bits,
        ):
            continue

        q_values = quotient_values(
            record.start,
            record.word,
            suffix_start=cap_bits,
            suffix_stop=suffix_stop,
        )[:suffix_length]
        multipliers = suffix_multiplier_prefixes(record.word[cap_bits:suffix_stop])[:suffix_length]
        bad_exists, _gap, lower_witness, upper_witness, lower, upper = bad_interval_certificate(
            ab_profile=ab_profile,
            q_values=q_values,
            multipliers=multipliers,
            suffix_start=cap_bits,
            floor_gate=floor_fraction,
            band_upper=upper_fraction,
            eta=eta_fraction,
        )
        if not bad_exists:
            continue

        lower_bounds: list[Fraction] = []
        upper_bounds: list[Fraction] = []
        lower_kinds: list[str] = []
        for local_index, (q_value, multiplier) in enumerate(zip(q_values, multipliers, strict=True)):
            index = cap_bits + local_index
            h_a = ab_profile.fixed_points[index] - ab_floor
            floor_threshold = floor_fraction * ab_floor
            ridge_threshold = h_a + (floor_fraction - eta_fraction) * ab_floor
            threshold = max(floor_threshold, ridge_threshold)
            lower_bounds.append((threshold - q_value) / multiplier)
            upper_bounds.append((upper_fraction * ab_floor - q_value) / multiplier)
            lower_kinds.append(
                lower_face_kind(
                    ab_profile=ab_profile,
                    index=index,
                    floor_gate=floor_fraction,
                    eta=eta_fraction,
                )
            )

        upper_ridge = (ab_profile.fixed_points[upper_witness] - ab_floor) / ab_floor
        upper_ridge_float = fraction_to_float(upper_ridge)
        if max_endpoint_ridge is not None and upper_ridge_float > max_endpoint_ridge:
            continue

        interval = Interval(lower, upper)
        group = tuple(by_suffix[record.suffix])
        gated_group = tuple(
            item
            for item in group
            if passes_gate(
                item,
                arc_sigma_gate=arc_sigma_gate,
                floor_gate=floor_gate,
                max_green_loss=max_green_loss,
                max_centered_green_scaled_n=max_centered_green_scaled_n,
                min_return_bits=min_return_bits,
            )
        )
        hits = tuple(item for item in group if interval.contains(item.amplitude))
        gated_hits = tuple(item for item in gated_group if interval.contains(item.amplitude))
        other_group = tuple(item for item in group if item.start != record.start)
        other_hits = tuple(item for item in other_group if interval.contains(item.amplitude))
        nearest, nearest_distance = nearest_record(group, interval)
        nearest_other, nearest_other_distance = nearest_record(other_group, interval)
        actual_distance = distance_to_interval(record.amplitude, interval)
        width = finite_width(interval)
        if width is None or nearest_distance is None:
            raise ValueError("bad interval should be finite")

        transition = transition_summary(
            ab_profile=ab_profile,
            q_values=q_values,
            multipliers=multipliers,
            suffix_start=cap_bits,
            floor_gate=floor_fraction,
            band_upper=upper_fraction,
            eta=eta_fraction,
        )
        endpoint_centered = upper_ridge_float + floor_gate - band_upper
        if upper_ridge_float >= endpoint_threshold:
            endpoint_class = "high-final"
        else:
            endpoint_class = "low-residual"
        lower_local = lower_witness - cap_bits
        joined.append(
            JoinedBadCell(
                row=row_text,
                cap_bits=cap_bits,
                eta=eta,
                start=record.start,
                suffix_hash=f"{suffix_length}:{parity_vector_to_int(record.suffix):x}",
                suffix_length=suffix_length,
                suffix_group_size=len(group),
                same_suffix_hits=len(hits),
                same_suffix_other_hits=len(other_hits),
                same_suffix_gated_hits=len(gated_hits),
                actual_in_bad_interval=interval.contains(record.amplitude),
                nearest_start=-1 if nearest is None else nearest.start,
                nearest_distance_over_m_a=fraction_to_float(nearest_distance / ab_floor),
                nearest_other_start=-1 if nearest_other is None else nearest_other.start,
                nearest_other_distance_over_m_a=(
                    float("nan")
                    if nearest_other_distance is None
                    else fraction_to_float(nearest_other_distance / ab_floor)
                ),
                actual_distance_over_m_a=fraction_to_float(actual_distance / ab_floor),
                interval_width_over_m_a=fraction_to_float(width / ab_floor),
                lower_over_m_a=fraction_to_float(lower / ab_floor),
                upper_over_m_a=fraction_to_float(upper / ab_floor),
                actual_amplitude_over_m_a=fraction_to_float(record.amplitude / ab_floor),
                lower_witness=lower_witness,
                upper_witness=upper_witness,
                lower_kind=lower_kinds[lower_local],
                active_lower_faces=active_face_count(tuple(lower_bounds), lower),
                active_upper_faces=active_face_count(tuple(upper_bounds), upper),
                upper_ridge_height=upper_ridge_float,
                endpoint_centered_lower_bound=endpoint_centered,
                endpoint_scaled_damage=length * endpoint_centered,
                endpoint_class=endpoint_class,
                worst_candidate=transition.worst_candidate,
                best_witness=transition.best_witness,
                best_margin=fraction_to_float(transition.best_margin),
                best_floor_margin=fraction_to_float(transition.best_floor_margin),
                best_ridge_margin=fraction_to_float(transition.best_ridge_margin),
                floor=record.floor,
                suffix_min=record.suffix_min,
                arc_sigma=record.arc_sigma,
                centered_scaled_n=record.centered_scaled_n,
                return_bits=record.return_bits,
            )
        )
    return tuple(joined)


def write_dump(path: Path, records: tuple[JoinedBadCell, ...]) -> None:
    """Write joined bad-cell records."""
    fieldnames = tuple(JoinedBadCell.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fieldnames})


def print_summary(records: tuple[JoinedBadCell, ...], *, top_k: int) -> None:
    """Print a compact joined-record summary."""
    high = tuple(item for item in records if item.endpoint_class == "high-final")
    low = tuple(item for item in records if item.endpoint_class == "low-residual")
    actual_hits = tuple(item for item in records if item.actual_in_bad_interval)
    observed_hits = tuple(item for item in records if item.same_suffix_hits)
    other_hits = tuple(item for item in records if item.same_suffix_other_hits)
    print(f"bad intervals joined: `{len(records)}`")
    print(f"endpoint class high-final/low-residual: `{len(high)}/{len(low)}`")
    print(f"actual amplitudes inside bad interval: `{len(actual_hits)}`")
    print(f"same-suffix observed interval hits any/other-start: `{len(observed_hits)}/{len(other_hits)}`")
    print(
        "endpoint centered lower bound min/median/max: "
        f"`{profile_text(tuple(item.endpoint_centered_lower_bound for item in records))}`"
    )
    print(
        "endpoint scaled damage n*(r_i+f-M) min/median/max: "
        f"`{profile_text(tuple(item.endpoint_scaled_damage for item in records))}`"
    )
    print(
        "bad interval width / m_A min/median/max: "
        f"`{profile_text(tuple(item.interval_width_over_m_a for item in records))}`"
    )
    print(
        "actual distance to bad interval / m_A min/median/max: "
        f"`{profile_text(tuple(item.actual_distance_over_m_a for item in records))}`"
    )
    print(
        "nearest same-suffix distance / m_A min/median/max: "
        f"`{profile_text(tuple(item.nearest_distance_over_m_a for item in records))}`"
    )
    print()
    print(
        "| start | class | endpoint r | endpoint damage | n*damage | bad A/mA | "
        "actual A/mA | actual dist | hits/other/gated | lower->upper | best margin | "
        "centered nG |"
    )
    print("|---:|:---|---:|---:|---:|:---|---:|---:|---:|:---|---:|---:|")
    for item in sorted(records, key=lambda record: record.endpoint_centered_lower_bound)[:top_k]:
        print(
            f"| `{item.start}` | `{item.endpoint_class}` | `{fmt(item.upper_ridge_height)}` | "
            f"`{fmt(item.endpoint_centered_lower_bound)}` | `{fmt(item.endpoint_scaled_damage)}` | "
            f"`[{fmt(item.lower_over_m_a)}, {fmt(item.upper_over_m_a)}]` | "
            f"`{fmt(item.actual_amplitude_over_m_a)}` | `{fmt(item.actual_distance_over_m_a)}` | "
            f"`{item.same_suffix_hits}/{item.same_suffix_other_hits}/{item.same_suffix_gated_hits}` | "
            f"`{item.lower_witness}->{item.upper_witness}` | `{fmt(item.best_margin)}` | "
            f"`{fmt(item.centered_scaled_n)}` |"
        )


def main() -> None:
    """Run the exact bad-interval admissibility join."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--max-green-loss", type=float)
    parser.add_argument("--max-centered-green-scaled-n", type=float)
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--eta", type=float, default=1.0)
    parser.add_argument("--c0", type=float, default=0.01)
    parser.add_argument("--max-endpoint-ridge", type=float)
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument("--dump-csv", type=Path)
    args = parser.parse_args()

    source_records = read_source_records(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
    )
    joined = make_joined_records(
        source_records,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
        max_green_loss=args.max_green_loss,
        max_centered_green_scaled_n=args.max_centered_green_scaled_n,
        min_return_bits=args.min_return_bits,
        band_upper=args.band_upper,
        eta=args.eta,
        c0=args.c0,
        max_endpoint_ridge=args.max_endpoint_ridge,
    )
    print(f"source records: `{len(source_records)}`")
    print(f"bad interval: `eta={args.eta:g}, f={args.floor_gate:g}, M={args.band_upper:g}`")
    print(f"final endpoint threshold R0=M-f+c0: `{args.band_upper - args.floor_gate + args.c0:.6g}`")
    if args.dump_csv is not None:
        write_dump(args.dump_csv, joined)
        print(f"joined dump: `{args.dump_csv}`")
    print_summary(joined, top_k=args.top_k)


if __name__ == "__main__":
    main()
