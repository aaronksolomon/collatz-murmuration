"""Probe endpoint coupled-gap mismatch pressure for Step 4."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import log2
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
class PressureRecord:
    """Endpoint gap certificate with ordered mismatch diagnostics."""

    start: int
    endpoint: int
    witness: int
    direction: str
    margin: float
    self_margin: float
    nonlocal_gain: float
    gap: float
    ceiling: float
    ab_height: float
    ceiling_excursion: float
    arc_length: int
    pos_mismatches: int
    neg_mismatches: int
    min_balance: int
    max_balance: int
    final_balance: int
    negative_area: int
    min_balance_offset: int
    recovery_offset: int
    neg_before_min: int
    pos_after_min: int
    ab_ones: int
    suffix_ones: int
    multiplier_bits: float
    quotient_endpoint: float
    quotient_witness: float
    quotient_drift: float


def int_log2(value: int) -> float:
    """Return a stable log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    shift = max(0, value.bit_length() - 53)
    return shift + log2(value >> shift)


def endpoint_certificate(
    *,
    start: int,
    word: tuple[int, ...],
    ab_word: tuple[int, ...],
    ab_profile,
    cap_bits: int,
    suffix_stop: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
) -> PressureRecord:
    """Return endpoint-maximizer certificate and mismatch-pressure diagnostics."""
    suffix_length = suffix_stop - cap_bits
    ab_floor = ab_profile.floor_coordinate
    q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
        :suffix_length
    ]
    multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
    z_values = tuple(
        (Fraction(q_value, 1) - multiplier * Fraction(q_values[0], 1)) / ab_floor
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    omega_values = tuple(
        (band_upper - z_value) / multiplier
        for z_value, multiplier in zip(z_values, multipliers, strict=True)
    )
    endpoint_local = max(range(suffix_length), key=lambda index: omega_values[index])
    endpoint = cap_bits + endpoint_local
    endpoint_pullback = omega_values[endpoint_local]
    best_local = -1
    best_gap: Fraction | None = None
    best_ceiling = Fraction(0)
    best_ab = Fraction(0)
    for local_index, (z_value, multiplier) in enumerate(zip(z_values, multipliers, strict=True)):
        ceiling = z_value + multiplier * endpoint_pullback
        ab_height = ab_profile.fixed_points[cap_bits + local_index] / ab_floor
        gap = ab_height - ceiling
        if best_gap is None or gap > best_gap:
            best_gap = gap
            best_local = local_index
            best_ceiling = ceiling
            best_ab = ab_height
    if best_gap is None:
        raise ValueError("empty suffix")
    witness = cap_bits + best_local
    barrier = Fraction(1) + eta - floor_gate
    margin = best_gap - barrier
    endpoint_ab = ab_profile.fixed_points[endpoint] / ab_floor
    self_margin = endpoint_ab - band_upper - barrier
    lo = min(endpoint, witness)
    hi = max(endpoint, witness)
    balance = 0
    min_balance = 0
    max_balance = 0
    pos_mismatches = 0
    neg_mismatches = 0
    ab_ones = 0
    suffix_ones = 0
    balances: list[int] = []
    signed_mismatches: list[int] = []
    for index in range(lo, hi):
        ab_bit = ab_word[index]
        suffix_bit = word[index]
        ab_ones += ab_bit
        suffix_ones += suffix_bit
        signed = 0
        if ab_bit == 1 and suffix_bit == 0:
            pos_mismatches += 1
            balance += 1
            signed = 1
        elif ab_bit == 0 and suffix_bit == 1:
            neg_mismatches += 1
            balance -= 1
            signed = -1
        signed_mismatches.append(signed)
        balances.append(balance)
        min_balance = min(min_balance, balance)
        max_balance = max(max_balance, balance)
    if balances and min_balance < 0:
        min_balance_offset = balances.index(min_balance) + 1
        recovery_offset = next(
            (
                offset
                for offset, value in enumerate(balances[min_balance_offset:], start=min_balance_offset + 1)
                if value == 0
            ),
            -1,
        )
    else:
        min_balance_offset = 0
        recovery_offset = 0
    negative_area = sum(-value for value in balances if value < 0)
    neg_before_min = sum(1 for signed in signed_mismatches[:min_balance_offset] if signed < 0)
    pos_after_min = sum(1 for signed in signed_mismatches[min_balance_offset:] if signed > 0)
    p_lo = multipliers[lo - cap_bits]
    p_hi = multipliers[hi - cap_bits]
    multiplier = p_hi / p_lo if hi > lo else Fraction(1)
    multiplier_bits = fraction_to_float_log2(multiplier)
    return PressureRecord(
        start=start,
        endpoint=endpoint,
        witness=witness,
        direction="front" if witness > endpoint else "back" if witness < endpoint else "same",
        margin=fraction_to_float(margin),
        self_margin=fraction_to_float(self_margin),
        nonlocal_gain=fraction_to_float(margin - self_margin),
        gap=fraction_to_float(best_gap),
        ceiling=fraction_to_float(best_ceiling),
        ab_height=fraction_to_float(best_ab),
        ceiling_excursion=fraction_to_float(best_ceiling - band_upper),
        arc_length=hi - lo,
        pos_mismatches=pos_mismatches,
        neg_mismatches=neg_mismatches,
        min_balance=min_balance,
        max_balance=max_balance,
        final_balance=balance,
        negative_area=negative_area,
        min_balance_offset=min_balance_offset,
        recovery_offset=recovery_offset,
        neg_before_min=neg_before_min,
        pos_after_min=pos_after_min,
        ab_ones=ab_ones,
        suffix_ones=suffix_ones,
        multiplier_bits=multiplier_bits,
        quotient_endpoint=fraction_to_float(Fraction(q_values[endpoint_local], 1) / ab_floor),
        quotient_witness=fraction_to_float(Fraction(q_values[best_local], 1) / ab_floor),
        quotient_drift=fraction_to_float(
            Fraction(q_values[best_local] - q_values[endpoint_local], 1) / ab_floor
        ),
    )


def fraction_to_float_log2(value: Fraction) -> float:
    """Return approximate log2 of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return int_log2(value.numerator) - int_log2(value.denominator)


def read_records(
    path: Path,
    *,
    row: tuple[int, int],
    cap_bits: int,
    suffix_stop_deficit: int,
    arc_sigma_gate: float,
    floor_gate: float,
    band_upper: float,
    eta: float,
) -> tuple[PressureRecord, ...]:
    """Read gated records and compute endpoint mismatch pressure."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    floor_fraction = Fraction(str(floor_gate))
    upper_fraction = Fraction(str(band_upper))
    eta_fraction = Fraction(str(eta))
    records: list[PressureRecord] = []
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
            records.append(
                endpoint_certificate(
                    start=start,
                    word=word,
                    ab_word=ab_word,
                    ab_profile=ab_profile,
                    cap_bits=cap_bits,
                    suffix_stop=suffix_stop,
                    floor_gate=floor_fraction,
                    band_upper=upper_fraction,
                    eta=eta_fraction,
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
    """Run the mismatch-pressure probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--eta", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=8)
    args = parser.parse_args()

    records = read_records(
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
    self_records = tuple(item for item in records if item.arc_length == 0)
    nonlocal_records = tuple(item for item in records if item.arc_length > 0)
    print(f"self/nonlocal records: `{len(self_records)}/{len(nonlocal_records)}`")
    print(f"margin min/median/max: `{profile_text(tuple(item.margin for item in records))}`")
    print(
        "self margin min/median/max: "
        f"`{profile_text(tuple(item.self_margin for item in records))}`"
    )
    print(
        "nonlocal gain min/median/max: "
        f"`{profile_text(tuple(item.nonlocal_gain for item in nonlocal_records))}`"
    )
    print(f"arc length min/median/max: `{profile_text(tuple(float(item.arc_length) for item in records))}`")
    print(
        "mismatch balance min/median/max: "
        f"`{profile_text(tuple(float(item.final_balance) for item in records))}`"
    )
    print(
        "borrow depth min/median/max: "
        f"`{profile_text(tuple(float(-item.min_balance) for item in nonlocal_records))}`"
    )
    print(
        "nonlocal margin min/median/max: "
        f"`{profile_text(tuple(item.margin for item in nonlocal_records))}`"
    )
    print()
    print(
        "| start | endpoint | witness | dir | margin | self | gain | G | C | A | E | arc | "
        "+mis | -mis | bal min/max/final | area | min@ | rec@ | neg<min | pos>min | "
        "ones AB/suffix | log2 P | q_i/mA | q_j/mA | dq/mA |"
    )
    print(
        "|---:|---:|---:|:---|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
    )
    for item in sorted(records, key=lambda record: record.margin)[: args.top_k]:
        print(
            f"| `{item.start}` | `{item.endpoint}` | `{item.witness}` | `{item.direction}` | "
            f"`{fmt(item.margin)}` | `{fmt(item.self_margin)}` | "
            f"`{fmt(item.nonlocal_gain)}` | `{fmt(item.gap)}` | `{fmt(item.ceiling)}` | "
            f"`{fmt(item.ab_height)}` | `{fmt(item.ceiling_excursion)}` | `{item.arc_length}` | "
            f"`{item.pos_mismatches}` | `{item.neg_mismatches}` | "
            f"`{item.min_balance}/{item.max_balance}/{item.final_balance}` | "
            f"`{item.negative_area}` | `{item.min_balance_offset}` | `{item.recovery_offset}` | "
            f"`{item.neg_before_min}` | `{item.pos_after_min}` | "
            f"`{item.ab_ones}/{item.suffix_ones}` | `{fmt(item.multiplier_bits)}` | "
            f"`{fmt(item.quotient_endpoint)}` | `{fmt(item.quotient_witness)}` | "
            f"`{fmt(item.quotient_drift)}` |"
        )


if __name__ == "__main__":
    main()
