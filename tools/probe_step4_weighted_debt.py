"""Probe exact weighted mismatch debt in the Step 4 coupled-gap recurrence."""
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
class DebtRecord:
    """Exact weighted-debt identity on the endpoint/witness interval."""

    start: int
    endpoint: int
    witness: int
    side: str
    lo: int
    hi: int
    p_ab: float
    g_lo: float
    g_hi: float
    cert_lo: float
    cert_hi: float
    positive_weight: float
    negative_weight: float
    shield_surplus: float
    residual: float
    pos_mismatches: int
    neg_mismatches: int
    min_balance: int
    final_balance: int


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.3f}/{median(ordered):.3f}/{ordered[-1]:.3f}"


def weighted_debt_record(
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
) -> DebtRecord:
    """Return weighted debt identity for the endpoint-to-witness span."""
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
    endpoint_pullback = omega_values[endpoint_local]

    c_values: list[Fraction] = []
    g_values: list[Fraction] = []
    best_local = -1
    best_gap: Fraction | None = None
    for local_index, (z_value, multiplier) in enumerate(zip(z_values, multipliers, strict=True)):
        ceiling = z_value + multiplier * endpoint_pullback
        ab_height = Fraction(ab_profile.fixed_points[cap_bits + local_index], ab_floor)
        gap = ab_height - ceiling
        c_values.append(ceiling)
        g_values.append(gap)
        if best_gap is None or gap > best_gap:
            best_gap = gap
            best_local = local_index
    if best_gap is None:
        raise ValueError("empty suffix")

    endpoint = cap_bits + endpoint_local
    witness = cap_bits + best_local
    lo_abs = min(endpoint, witness)
    hi_abs = max(endpoint, witness)
    lo = lo_abs - cap_bits
    hi = hi_abs - cap_bits

    p_ab = Fraction(1)
    suffix_products: list[Fraction] = [Fraction(1)] * max(1, hi - lo)
    running = Fraction(1)
    for local_index in range(hi - 1, lo - 1, -1):
        suffix_products[local_index - lo] = running
        ab_bit = ab_word[cap_bits + local_index]
        running *= Fraction(3, 2) if ab_bit else Fraction(1, 2)
    p_ab = running

    epsilon = Fraction(1, 2 * ab_floor)
    positive_weight = Fraction(0)
    negative_weight = Fraction(0)
    pos_mismatches = 0
    neg_mismatches = 0
    balance = 0
    min_balance = 0
    for index in range(lo_abs, hi_abs):
        local = index - cap_bits
        ab_bit = ab_word[index]
        suffix_bit = word[index]
        weighted_injection = suffix_products[local - lo] * (c_values[local] + epsilon)
        if ab_bit == 1 and suffix_bit == 0:
            positive_weight += weighted_injection
            pos_mismatches += 1
            balance += 1
        elif ab_bit == 0 and suffix_bit == 1:
            negative_weight += weighted_injection
            neg_mismatches += 1
            balance -= 1
        min_balance = min(min_balance, balance)

    predicted = p_ab * g_values[lo] + positive_weight - negative_weight
    residual = predicted - g_values[hi]
    barrier = Fraction(1) + eta - floor_gate
    required_negative = p_ab * g_values[lo] + positive_weight - barrier
    shield_surplus = negative_weight - required_negative

    return DebtRecord(
        start=start,
        endpoint=endpoint,
        witness=witness,
        side="front" if witness > endpoint else "back" if witness < endpoint else "same",
        lo=lo_abs,
        hi=hi_abs,
        p_ab=fraction_to_float(p_ab),
        g_lo=fraction_to_float(g_values[lo]),
        g_hi=fraction_to_float(g_values[hi]),
        cert_lo=fraction_to_float(g_values[lo] - barrier),
        cert_hi=fraction_to_float(g_values[hi] - barrier),
        positive_weight=fraction_to_float(positive_weight),
        negative_weight=fraction_to_float(negative_weight),
        shield_surplus=fraction_to_float(shield_surplus),
        residual=abs(fraction_to_float(residual)),
        pos_mismatches=pos_mismatches,
        neg_mismatches=neg_mismatches,
        min_balance=min_balance,
        final_balance=balance,
    )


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
) -> tuple[DebtRecord, ...]:
    """Read gated records and compute weighted-debt identities."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records: list[DebtRecord] = []
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            if float(item["arc_sigma"]) > arc_sigma_gate or float(item["floor"]) < floor_gate:
                continue
            start = int(item["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            records.append(
                weighted_debt_record(
                    start=start,
                    word=word,
                    ab_word=ab_word,
                    ab_profile=ab_profile,
                    cap_bits=cap_bits,
                    suffix_stop=suffix_stop,
                    floor_gate=Fraction(str(floor_gate)),
                    band_upper=Fraction(str(band_upper)),
                    eta=Fraction(str(eta)),
                )
            )
    return tuple(records)


def main() -> None:
    """Run the weighted-debt probe."""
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
    back_records = tuple(item for item in records if item.side == "back")
    front_records = tuple(item for item in records if item.side == "front")
    same_records = tuple(item for item in records if item.side == "same")
    print(f"records: `{len(records)}`")
    print(f"front/back/same: `{len(front_records)}/{len(back_records)}/{len(same_records)}`")
    print(f"shield surplus min/median/max: `{profile_text(tuple(r.shield_surplus for r in records))}`")
    print(
        "front shield surplus min/median/max: "
        f"`{profile_text(tuple(r.shield_surplus for r in front_records))}`"
    )
    print(
        "back shield surplus min/median/max: "
        f"`{profile_text(tuple(r.shield_surplus for r in back_records))}`"
    )
    print(f"residual max: `{max((record.residual for record in records), default=0):.3e}`")
    print()
    print(
        "| start | endpoint | witness | side | lo->hi | P_AB | G_lo | G_hi | "
        "cert lo/hi | W+ | W- | shield surplus | +/- | bal min/final | residual |"
    )
    print(
        "|---:|---:|---:|:---|:---|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---:|---:|---:|"
    )
    for item in sorted(records, key=lambda record: min(record.cert_lo, record.cert_hi))[: args.top_k]:
        print(
            f"| `{item.start}` | `{item.endpoint}` | `{item.witness}` | `{item.side}` | "
            f"`{item.lo}->{item.hi}` | `{item.p_ab:.3f}` | `{item.g_lo:.3f}` | "
            f"`{item.g_hi:.3f}` | `{item.cert_lo:.3f}/{item.cert_hi:.3f}` | "
            f"`{item.positive_weight:.3f}` | `{item.negative_weight:.3f}` | "
            f"`{item.shield_surplus:.3f}` | `{item.pos_mismatches}/{item.neg_mismatches}` | "
            f"`{item.min_balance}/{item.final_balance}` | `{item.residual:.3e}` |"
        )


if __name__ == "__main__":
    main()
