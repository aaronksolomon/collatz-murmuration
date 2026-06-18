"""Probe Step 4 one-witness ceiling-field certificates."""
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
class CeilingCertificate:
    """Best one-witness certificate for one candidate upper-band coordinate."""

    index: int
    witness: int
    side: str
    mechanism: str
    surplus: Fraction
    floor_surplus: Fraction
    ridge_surplus: Fraction
    ceiling: Fraction
    ridge_height: Fraction


@dataclass(frozen=True)
class CeilingRecord:
    """Ceiling-field summary for one low-entry record."""

    start: int
    suffix_min: float
    worst_index: int
    witness: int
    side: str
    mechanism: str
    surplus: float
    floor_surplus: float
    ridge_surplus: float
    ceiling: float
    ridge_height: float
    distance: int
    floor_neutral_longest_run: int
    certificates: int
    endpoint_count: int
    endpoint_surplus: float
    endpoint_index: int
    endpoint_witness: int


@dataclass(frozen=True)
class LevelRecord:
    """Fixed ridge-level barrier summary for one low-entry record."""

    start: int
    level: float
    checked: int
    failures: int
    worst_margin: float
    worst_index: int
    witness: int
    witness_height: float
    ceiling: float


def local_ceiling(
    *,
    q_i: int,
    p_i: Fraction,
    q_j: int,
    p_j: Fraction,
    band_upper: Fraction,
    ab_floor: Fraction,
) -> Fraction:
    """Return normalized ceiling C_i(j) from Y_i <= M m_A."""
    return Fraction(q_j, 1) / ab_floor + (p_j / p_i) * (band_upper - Fraction(q_i, 1) / ab_floor)


def best_certificate_for_index(
    *,
    index: int,
    ab_heights: tuple[Fraction, ...],
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> CeilingCertificate:
    """Return the strongest one-witness certificate for candidate index."""
    local_i = index - suffix_start
    q_i = q_values[local_i]
    p_i = multipliers[local_i]
    best: CeilingCertificate | None = None
    for local_j, (q_j, p_j, ridge_height) in enumerate(
        zip(q_values, multipliers, ab_heights, strict=True)
    ):
        witness = suffix_start + local_j
        ceiling = local_ceiling(
            q_i=q_i,
            p_i=p_i,
            q_j=q_j,
            p_j=p_j,
            band_upper=band_upper,
            ab_floor=ab_floor,
        )
        floor_surplus = floor_gate - ceiling
        ridge_surplus = ridge_height + floor_gate - eta - ceiling
        if floor_surplus >= ridge_surplus:
            mechanism = "floor"
            surplus = floor_surplus
        else:
            mechanism = "ridge"
            surplus = ridge_surplus
        item = CeilingCertificate(
            index=index,
            witness=witness,
            side="back" if witness < index else "front" if witness > index else "same",
            mechanism=mechanism,
            surplus=surplus,
            floor_surplus=floor_surplus,
            ridge_surplus=ridge_surplus,
            ceiling=ceiling,
            ridge_height=ridge_height,
        )
        if best is None or item.surplus > best.surplus:
            best = item
    if best is None:
        raise ValueError("empty suffix")
    return best


def level_barrier_for_record(
    *,
    start: int,
    level: Fraction,
    ab_heights: tuple[Fraction, ...],
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
    ab_floor: Fraction,
) -> LevelRecord:
    """Return fixed ridge-level barrier stats for one record."""
    self_threshold = eta + band_upper - floor_gate
    ridge_locals = tuple(index for index, height in enumerate(ab_heights) if height >= level)
    if not ridge_locals:
        return LevelRecord(
            start=start,
            level=fraction_to_float(level),
            checked=0,
            failures=0,
            worst_margin=float("inf"),
            worst_index=-1,
            witness=-1,
            witness_height=float("nan"),
            ceiling=float("nan"),
        )
    checked = 0
    failures = 0
    worst_margin: Fraction | None = None
    worst_index = -1
    worst_witness = -1
    worst_height = Fraction(0)
    worst_ceiling = Fraction(0)
    threshold = level + floor_gate - eta
    for local_i, ridge_height_i in enumerate(ab_heights):
        if ridge_height_i > self_threshold:
            continue
        checked += 1
        q_i = q_values[local_i]
        p_i = multipliers[local_i]
        best_margin: Fraction | None = None
        best_witness = -1
        best_height = Fraction(0)
        best_ceiling = Fraction(0)
        for local_j in ridge_locals:
            ceiling = local_ceiling(
                q_i=q_i,
                p_i=p_i,
                q_j=q_values[local_j],
                p_j=multipliers[local_j],
                band_upper=band_upper,
                ab_floor=ab_floor,
            )
            margin = threshold - ceiling
            if best_margin is None or margin > best_margin:
                best_margin = margin
                best_witness = suffix_start + local_j
                best_height = ab_heights[local_j]
                best_ceiling = ceiling
        if best_margin is None:
            raise ValueError("nonempty ridge_locals produced no margin")
        if best_margin <= 0:
            failures += 1
        if worst_margin is None or best_margin < worst_margin:
            worst_margin = best_margin
            worst_index = suffix_start + local_i
            worst_witness = best_witness
            worst_height = best_height
            worst_ceiling = best_ceiling
    if worst_margin is None:
        worst_margin = Fraction(0)
    return LevelRecord(
        start=start,
        level=fraction_to_float(level),
        checked=checked,
        failures=failures,
        worst_margin=fraction_to_float(worst_margin),
        worst_index=worst_index,
        witness=worst_witness,
        witness_height=fraction_to_float(worst_height),
        ceiling=fraction_to_float(worst_ceiling),
    )


def longest_floor_neutral_run(
    *,
    certificate: CeilingCertificate,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    ab_floor: Fraction,
) -> int:
    """Return longest consecutive run where floor alone does not certify."""
    local_i = certificate.index - suffix_start
    q_i = q_values[local_i]
    p_i = multipliers[local_i]
    longest = 0
    current = 0
    for q_j, p_j in zip(q_values, multipliers, strict=True):
        ceiling = local_ceiling(
            q_i=q_i,
            p_i=p_i,
            q_j=q_j,
            p_j=p_j,
            band_upper=band_upper,
            ab_floor=ab_floor,
        )
        if ceiling >= floor_gate:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def read_ceiling_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    band_upper: float,
    eta: float,
) -> tuple[CeilingRecord, ...]:
    """Read gated records and summarize one-witness ceiling certificates."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    suffix_length = suffix_stop - cap_bits
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    ab_heights = tuple(
        (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        for index in range(cap_bits, suffix_stop)
    )
    floor_fraction = Fraction(str(floor_gate))
    upper_fraction = Fraction(str(band_upper))
    eta_fraction = Fraction(str(eta))
    records: list[CeilingRecord] = []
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
            q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
                :suffix_length
            ]
            multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
            certificates = tuple(
                best_certificate_for_index(
                    index=index,
                    ab_heights=ab_heights,
                    q_values=q_values,
                    multipliers=multipliers,
                    suffix_start=cap_bits,
                    floor_gate=floor_fraction,
                    band_upper=upper_fraction,
                    eta=eta_fraction,
                    ab_floor=ab_floor,
                )
                for index in range(cap_bits, suffix_stop)
            )
            worst = min(certificates, key=lambda candidate: candidate.surplus)
            z_values = tuple(
                (Fraction(q_value, 1) - multiplier * Fraction(q_values[0], 1)) / ab_floor
                for q_value, multiplier in zip(q_values, multipliers, strict=True)
            )
            omega_values = tuple(
                (upper_fraction - z_value) / multiplier
                for z_value, multiplier in zip(z_values, multipliers, strict=True)
            )
            omega_max = max(omega_values)
            endpoint_locals = tuple(
                local_index for local_index, value in enumerate(omega_values) if value == omega_max
            )
            endpoint_certificates = tuple(certificates[local_index] for local_index in endpoint_locals)
            endpoint_worst = min(endpoint_certificates, key=lambda candidate: candidate.surplus)
            records.append(
                CeilingRecord(
                    start=start,
                    suffix_min=floor + float(item.get("suffix_min_word_height", "0")),
                    worst_index=worst.index,
                    witness=worst.witness,
                    side=worst.side,
                    mechanism=worst.mechanism,
                    surplus=fraction_to_float(worst.surplus),
                    floor_surplus=fraction_to_float(worst.floor_surplus),
                    ridge_surplus=fraction_to_float(worst.ridge_surplus),
                    ceiling=fraction_to_float(worst.ceiling),
                    ridge_height=fraction_to_float(worst.ridge_height),
                    distance=abs(worst.witness - worst.index),
                    floor_neutral_longest_run=longest_floor_neutral_run(
                        certificate=worst,
                        q_values=q_values,
                        multipliers=multipliers,
                        suffix_start=cap_bits,
                        floor_gate=floor_fraction,
                        band_upper=upper_fraction,
                        ab_floor=ab_floor,
                    ),
                    certificates=sum(1 for candidate in certificates if candidate.surplus > 0),
                    endpoint_count=len(endpoint_certificates),
                    endpoint_surplus=fraction_to_float(endpoint_worst.surplus),
                    endpoint_index=endpoint_worst.index,
                    endpoint_witness=endpoint_worst.witness,
                )
            )
    return tuple(records)


def read_level_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    band_upper: float,
    eta: float,
    levels: tuple[float, ...],
) -> tuple[LevelRecord, ...]:
    """Read gated records and summarize fixed-level ridge barriers."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    suffix_length = suffix_stop - cap_bits
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    ab_heights = tuple(
        (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        for index in range(cap_bits, suffix_stop)
    )
    floor_fraction = Fraction(str(floor_gate))
    upper_fraction = Fraction(str(band_upper))
    eta_fraction = Fraction(str(eta))
    level_fractions = tuple(Fraction(str(level)) for level in levels)
    records: list[LevelRecord] = []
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
            q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
                :suffix_length
            ]
            multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
            for level in level_fractions:
                records.append(
                    level_barrier_for_record(
                        start=start,
                        level=level,
                        ab_heights=ab_heights,
                        q_values=q_values,
                        multipliers=multipliers,
                        suffix_start=cap_bits,
                        floor_gate=floor_fraction,
                        band_upper=upper_fraction,
                        eta=eta_fraction,
                        ab_floor=ab_floor,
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
    """Run the ceiling-field probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--eta", type=float, default=1.0)
    parser.add_argument("--ridge-level", action="append", type=float, default=None)
    parser.add_argument("--top-k", type=int, default=8)
    args = parser.parse_args()

    records = read_ceiling_records(
        args.csv_path,
        row=args.row,
        cap_bits=args.cap_bits,
        suffix_stop_deficit=args.suffix_stop_deficit,
        arc_sigma_gate=args.arc_sigma_gate,
        floor_gate=args.floor_gate,
        band_upper=args.band_upper,
        eta=args.eta,
    )
    print(f"records: `{len(records)}`")
    print(f"worst surplus min/median/max: `{profile_text(tuple(item.surplus for item in records))}`")
    print(
        "endpoint surplus min/median/max: "
        f"`{profile_text(tuple(item.endpoint_surplus for item in records))}`"
    )
    print(
        "worst floor-neutral run min/median/max: "
        f"`{profile_text(tuple(float(item.floor_neutral_longest_run) for item in records))}`"
    )
    floor_count = sum(1 for item in records if item.mechanism == "floor")
    ridge_count = sum(1 for item in records if item.mechanism == "ridge")
    print(f"worst mechanism counts: `floor:{floor_count}, ridge:{ridge_count}`")
    print()
    print(
        "| start | worst i | witness j | side | mech | surplus | floor surplus | "
        "ridge surplus | C_i(j) | r_j | dist | neutral run | cert i count | "
        "endpoint i | endpoint witness | endpoint surplus |"
    )
    print(
        "|---:|---:|---:|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|"
    )
    for item in sorted(records, key=lambda record: record.surplus)[: args.top_k]:
        print(
            f"| `{item.start}` | `{item.worst_index}` | `{item.witness}` | `{item.side}` | "
            f"`{item.mechanism}` | `{fmt(item.surplus)}` | `{fmt(item.floor_surplus)}` | "
            f"`{fmt(item.ridge_surplus)}` | `{fmt(item.ceiling)}` | "
            f"`{fmt(item.ridge_height)}` | `{item.distance}` | "
            f"`{item.floor_neutral_longest_run}` | `{item.certificates}` | "
            f"`{item.endpoint_index}` | `{item.endpoint_witness}` | `{fmt(item.endpoint_surplus)}` |"
        )
    if args.ridge_level:
        level_records = read_level_records(
            args.csv_path,
            row=args.row,
            cap_bits=args.cap_bits,
            suffix_stop_deficit=args.suffix_stop_deficit,
            arc_sigma_gate=args.arc_sigma_gate,
            floor_gate=args.floor_gate,
            band_upper=args.band_upper,
            eta=args.eta,
            levels=tuple(args.ridge_level),
        )
        print()
        print(
            "| ridge level | records | checked i | failures | worst margin | "
            "worst start | worst i | witness | r_j | C_i(j) |"
        )
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for level in args.ridge_level:
            selected = tuple(item for item in level_records if item.level == level)
            checked = sum(item.checked for item in selected)
            failures = sum(item.failures for item in selected)
            finite = tuple(item for item in selected if item.checked)
            worst = min(finite, key=lambda item: item.worst_margin) if finite else None
            print(
                f"| `{fmt(level)}` | `{len(selected)}` | `{checked}` | `{failures}` | "
                f"`{fmt(worst.worst_margin) if worst else '-'}` | "
                f"`{worst.start if worst else '-'}` | `{worst.worst_index if worst else '-'}` | "
                f"`{worst.witness if worst else '-'}` | "
                f"`{fmt(worst.witness_height) if worst else '-'}` | "
                f"`{fmt(worst.ceiling) if worst else '-'}` |"
            )


if __name__ == "__main__":
    main()
