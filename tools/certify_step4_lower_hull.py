"""Certify Step 4 lower-hull ridge hits for selected low-entry records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import CocycleProfile, cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_integer_itinerary_diagnostics import quotient_values
from tools.probe_integer_itinerary_shadow_phase import (
    fraction_log2_abs,
    fraction_to_float,
    suffix_multiplier_prefixes,
)
from tools.probe_low_entry_language_certificate import first_window_for_row, score_word
from tools.probe_weighted_recovery_profiles import ab_profile_context
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class Interval:
    """Closed interval with optional infinite endpoints."""

    lower: Fraction | None
    upper: Fraction | None
    feasible: bool = True

    def contains(self, value: Fraction) -> bool:
        """Return whether the interval contains a finite value."""
        if not self.feasible:
            return False
        if self.lower is not None and value < self.lower:
            return False
        return not (self.upper is not None and value > self.upper)


@dataclass(frozen=True)
class RidgeCertificate:
    """One high-AB ridge coordinate and its near-hull interval."""

    index: int
    local_index: int
    ab_height: Fraction
    word_height: Fraction
    tau: Fraction
    interval: Interval


@dataclass(frozen=True)
class IntervalCoverage:
    """Coverage summary for a finite target interval."""

    target: Interval
    pieces: tuple[Interval, ...]
    gaps: tuple[Interval, ...]

    @property
    def covered(self) -> bool:
        """Return whether the pieces cover the target interval."""
        return self.target.feasible and not self.gaps


def intersect(first: Interval, second: Interval) -> Interval:
    """Return the intersection of two intervals."""
    if not first.feasible or not second.feasible:
        return Interval(None, None, feasible=False)
    lower = first.lower
    if second.lower is not None:
        lower = second.lower if lower is None else max(lower, second.lower)
    upper = first.upper
    if second.upper is not None:
        upper = second.upper if upper is None else min(upper, second.upper)
    return Interval(lower, upper, feasible=not (lower is not None and upper is not None and lower > upper))


def merge_finite_intervals(intervals: list[Interval]) -> tuple[Interval, ...]:
    """Merge feasible finite intervals."""
    finite = [item for item in intervals if item.feasible and item.lower is not None and item.upper is not None]
    finite.sort(key=lambda item: (item.lower, item.upper))
    merged: list[Interval] = []
    for item in finite:
        if not merged or item.lower > merged[-1].upper:
            merged.append(item)
            continue
        merged[-1] = Interval(merged[-1].lower, max(merged[-1].upper, item.upper))
    return tuple(merged)


def interval_coverage(target: Interval, pieces: list[Interval]) -> IntervalCoverage:
    """Return finite coverage of a target interval by pieces."""
    if not target.feasible or target.lower is None or target.upper is None:
        return IntervalCoverage(target=target, pieces=tuple(), gaps=(target,))
    merged = merge_finite_intervals([intersect(target, item) for item in pieces])
    cursor = target.lower
    gaps: list[Interval] = []
    for item in merged:
        if item.lower > cursor:
            gaps.append(Interval(cursor, item.lower))
        cursor = max(cursor, item.upper)
    if cursor < target.upper:
        gaps.append(Interval(cursor, target.upper))
    return IntervalCoverage(target=target, pieces=merged, gaps=tuple(gaps))


def format_float(value: float) -> str:
    """Format finite floats compactly."""
    return "-" if not isfinite(value) else f"{value:.6g}"


def format_fraction(value: Fraction | None) -> str:
    """Format an interval endpoint."""
    if value is None:
        return "inf"
    return format_float(fraction_to_float(value))


def interval_text(interval: Interval) -> str:
    """Return compact interval text."""
    if not interval.feasible:
        return "empty"
    lower = "-inf" if interval.lower is None else format_fraction(interval.lower)
    upper = "inf" if interval.upper is None else format_fraction(interval.upper)
    return f"[{lower}, {upper}]"


def finite_width(interval: Interval) -> Fraction | None:
    """Return finite interval width when available."""
    if not interval.feasible or interval.lower is None or interval.upper is None:
        return None
    return interval.upper - interval.lower


def near_min_interval(
    *,
    ridge_local_index: int,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    tolerance: Fraction,
) -> Interval:
    """Return amplitudes A for which ridge line is within tolerance of all lines."""
    lower: Fraction | None = None
    upper: Fraction | None = None
    q_j = q_values[ridge_local_index]
    p_j = multipliers[ridge_local_index]
    for q_i, p_i in zip(q_values, multipliers, strict=True):
        coefficient = p_j - p_i
        rhs = Fraction(q_i - q_j) + tolerance
        if coefficient == 0:
            if rhs < 0:
                return Interval(None, None, feasible=False)
            continue
        bound = rhs / coefficient
        if coefficient > 0:
            upper = bound if upper is None else min(upper, bound)
        else:
            lower = bound if lower is None else max(lower, bound)
        if lower is not None and upper is not None and lower > upper:
            return Interval(lower, upper, feasible=False)
    return Interval(lower, upper)


def suffix_floor_interval(
    *,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    floor_threshold: Fraction,
) -> Interval:
    """Return amplitudes making every suffix coordinate at least threshold."""
    interval = Interval(None, None)
    for q_value, multiplier in zip(q_values, multipliers, strict=True):
        interval = intersect(interval, Interval((floor_threshold - q_value) / multiplier, None))
    return interval


def suffix_min_band_interval(
    *,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    lower_threshold: Fraction,
    upper_threshold: Fraction,
) -> Interval:
    """Return amplitudes making suffix minimum lie in a threshold band."""
    lower_interval = suffix_floor_interval(
        q_values=q_values,
        multipliers=multipliers,
        floor_threshold=lower_threshold,
    )
    upper: Fraction | None = None
    for q_value, multiplier in zip(q_values, multipliers, strict=True):
        bound = (upper_threshold - q_value) / multiplier
        upper = bound if upper is None else max(upper, bound)
    return intersect(lower_interval, Interval(None, upper))


def ridge_certificates(
    *,
    profile: CocycleProfile,
    ab_profile: CocycleProfile,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    suffix_stop: int,
    ridge_height: float,
    interval_tau: Fraction,
) -> tuple[RidgeCertificate, ...]:
    """Return interval certificates for suffix coordinates above the AB ridge height."""
    ab_floor = ab_profile.floor_coordinate
    word_floor = profile.floor_coordinate
    certificates: list[RidgeCertificate] = []
    suffix_floor = min(profile.fixed_points[suffix_start:suffix_stop])
    for index in range(suffix_start, suffix_stop):
        ab_height = (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        if fraction_to_float(ab_height) < ridge_height:
            continue
        local_index = index - suffix_start
        word_height = (profile.fixed_points[index] - word_floor) / ab_floor
        tau = (profile.fixed_points[index] - suffix_floor) / ab_floor
        certificates.append(
            RidgeCertificate(
                index=index,
                local_index=local_index,
                ab_height=ab_height,
                word_height=word_height,
                tau=tau,
                interval=near_min_interval(
                    ridge_local_index=local_index,
                    q_values=q_values,
                    multipliers=multipliers,
                    tolerance=interval_tau * ab_floor,
                ),
            )
        )
    return tuple(sorted(certificates, key=lambda item: item.tau))


def print_record_certificate(
    *,
    row: tuple[int, int],
    cap_bits: int,
    start: int,
    suffix_stop_deficit: int,
    ridge_height: float,
    interval_tau: float,
    floor_gate: float,
    suffix_upper_gate: float,
    top_k: int,
) -> None:
    """Print one lower-hull certificate for a selected start."""
    length, odd_steps = row
    window = first_window_for_row(start, length=length, odd_steps=odd_steps)
    if window is None:
        print(f"Start `{start}` does not match row `({length},{odd_steps})`.")
        return
    word, terminal = window
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    record = score_word(
        row=row,
        cap_bits=cap_bits,
        start=start,
        terminal=terminal,
        word=word,
        ab_weight=ab_weight,
        ab_prefixes=ab_prefixes,
        ab_profile=ab_profile,
    )
    suffix_start = cap_bits
    suffix_stop = length - suffix_stop_deficit
    profile = cyclic_cocycle_profile(word)
    suffix_length = suffix_stop - suffix_start
    q_values = quotient_values(start, word, suffix_start=suffix_start, suffix_stop=suffix_stop)[
        :suffix_length
    ]
    multipliers = suffix_multiplier_prefixes(word[suffix_start:suffix_stop])[:suffix_length]
    x_b = profile.fixed_points[suffix_start]
    q_b = Fraction(q_values[0])
    amplitude = x_b - q_b
    ab_floor = ab_profile.floor_coordinate
    word_floor = profile.floor_coordinate
    suffix_floor = min(profile.fixed_points[suffix_start:suffix_stop])
    delta_j = (suffix_floor - word_floor) / ab_floor
    interval_tau_fraction = Fraction(str(interval_tau))
    floor_interval = suffix_floor_interval(
        q_values=q_values,
        multipliers=multipliers,
        floor_threshold=Fraction(str(floor_gate)) * ab_floor,
    )
    suffix_band_interval = suffix_min_band_interval(
        q_values=q_values,
        multipliers=multipliers,
        lower_threshold=Fraction(str(floor_gate)) * ab_floor,
        upper_threshold=Fraction(str(suffix_upper_gate)) * ab_floor,
    )
    certificates = ridge_certificates(
        profile=profile,
        ab_profile=ab_profile,
        q_values=q_values,
        multipliers=multipliers,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        ridge_height=ridge_height,
        interval_tau=interval_tau_fraction,
    )
    band_coverage = interval_coverage(suffix_band_interval, [item.interval for item in certificates])
    best = certificates[0] if certificates else None
    print(f"## Start `{start}`")
    print()
    print(f"Row: `({length},{odd_steps})`, cap `B={cap_bits}`, suffix `[{suffix_start},{suffix_stop})`")
    print(f"floor: `{record.floor_ratio:.6g}`, Green: `{record.green_floor_loss_bits:.6g}`")
    print(f"log2 X_B: `{fraction_log2_abs(x_b):.6g}`, log2 |A|: `{fraction_log2_abs(amplitude):.6g}`")
    print(f"q_B: `{q_values[0]}`, sign A: `{1 if amplitude > 0 else -1 if amplitude < 0 else 0}`")
    print(f"Delta_J/m_A: `{format_float(fraction_to_float(delta_j))}`")
    print(f"suffix floor interval I_floor(f={floor_gate:g}): `{interval_text(floor_interval)}`")
    print(f"A in I_floor: `{int(floor_interval.contains(amplitude))}`")
    print(
        f"suffix min band I_band([{floor_gate:g},{suffix_upper_gate:g}] m_A): "
        f"`{interval_text(suffix_band_interval)}`"
    )
    print(f"A in I_band: `{int(suffix_band_interval.contains(amplitude))}`")
    print(
        f"ridge interval cover of I_band: `{int(band_coverage.covered)}` "
        f"using `{len(band_coverage.pieces)}` merged pieces"
    )
    if band_coverage.gaps:
        gap_text = ", ".join(interval_text(gap) for gap in band_coverage.gaps[:4])
        suffix = "" if len(band_coverage.gaps) <= 4 else ", ..."
        print(f"I_band uncovered gaps: `{gap_text}{suffix}`")
        largest_gap = max(
            (finite_width(gap) for gap in band_coverage.gaps),
            default=None,
        )
        if largest_gap is not None:
            print(f"largest uncovered gap / m_A: `{format_float(fraction_to_float(largest_gap / ab_floor))}`")
    if best is not None:
        print(f"best ridge index: `{best.index}`, local `{best.local_index}`")
        print(f"best h_A/m_A: `{format_float(fraction_to_float(best.ab_height))}`")
        print(f"best h_w/m_A: `{format_float(fraction_to_float(best.word_height))}`")
        print(f"best tau_R: `{format_float(fraction_to_float(best.tau))}`")
    print()
    print(f"Near-min interval certificates for ridge `h_A >= {ridge_height:g} m_A`, tau `{interval_tau:g}`:")
    print()
    print(
        "| index | local | h_A/m_A | h_w/m_A | tau_R | interval C_j(tau) | "
        "C_j ∩ I_floor | C_j ∩ I_band | contains A |"
    )
    print("|---:|---:|---:|---:|---:|---|---|---|---:|")
    for item in certificates[:top_k]:
        floor_intersection = intersect(item.interval, floor_interval)
        band_intersection = intersect(item.interval, suffix_band_interval)
        print(
            f"| `{item.index}` | `{item.local_index}` | "
            f"`{format_float(fraction_to_float(item.ab_height))}` | "
            f"`{format_float(fraction_to_float(item.word_height))}` | "
            f"`{format_float(fraction_to_float(item.tau))}` | "
            f"`{interval_text(item.interval)}` | `{interval_text(floor_intersection)}` | "
            f"`{interval_text(band_intersection)}` | "
            f"`{int(item.interval.contains(amplitude))}` |"
        )
    print()


def main() -> None:
    """Run selected-start Step 4 lower-hull certificates."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--starts", required=True, type=int, nargs="+")
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--ridge-height", type=float, default=1.9)
    parser.add_argument("--interval-tau", type=float, default=1.3)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--suffix-upper-gate", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=8)
    args = parser.parse_args()

    for start in args.starts:
        print_record_certificate(
            row=args.row,
            cap_bits=args.cap_bits,
            start=start,
            suffix_stop_deficit=args.suffix_stop_deficit,
            ridge_height=args.ridge_height,
            interval_tau=args.interval_tau,
            floor_gate=args.floor_gate,
            suffix_upper_gate=args.suffix_upper_gate,
            top_k=args.top_k,
        )


if __name__ == "__main__":
    main()
