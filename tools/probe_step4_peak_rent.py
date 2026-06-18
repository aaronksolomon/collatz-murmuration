"""Probe peak-rent shielding across useful AB ridge intervals."""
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
class PeakRentRecord:
    """Peak-rent ledger for one useful AB ridge interval."""

    start: int
    q: int
    r: int
    interval_length: int
    p_ab: float
    s_q: float
    s_r: float
    rent_required: float
    rent_paid: float
    rent_surplus: float
    d_plus: float
    d_minus: float
    dominant_borrow: int
    borrow_age: int
    dominant_borrow_weight: float
    kappa: float
    min_balance: int
    final_balance: int
    first_recovery: int
    pos_mismatches: int
    neg_mismatches: int
    q_ridge: float
    r_ridge: float
    q_ceiling: float
    r_ceiling: float
    q_phase: int
    r_phase: int


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.3f}/{median(ordered):.3f}/{ordered[-1]:.3f}"


def suffix_products_to_r(
    *,
    ab_word: tuple[int, ...],
    cap_bits: int,
    q: int,
    r: int,
) -> tuple[Fraction, Fraction]:
    """Return ``P^A_{q,r}`` and products ``P^A_{k+1,r}`` for ``q<=k<r``."""
    products: list[Fraction] = [Fraction(1)] * max(0, r - q)
    running = Fraction(1)
    for local_index in range(r - 1, q - 1, -1):
        products[local_index - q] = running
        ab_bit = ab_word[cap_bits + local_index]
        running *= Fraction(3, 2) if ab_bit else Fraction(1, 2)
    return running, tuple(products)


def first_recovery_offset(balances: list[int]) -> int:
    """Return the first offset after a negative minimum that recovers to zero."""
    if not balances:
        return 0
    min_balance = min(balances)
    if min_balance >= 0:
        return 0
    min_offset = balances.index(min_balance) + 1
    return next(
        (
            offset
            for offset, value in enumerate(balances[min_offset:], start=min_offset + 1)
            if value == 0
        ),
        -1,
    )


def peak_rent_records_for_suffix(  # noqa: PLR0913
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
) -> tuple[PeakRentRecord, ...]:
    """Return peak-rent records for all consecutive useful ridge intervals."""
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
    endpoint_pullback = max(omega_values)
    c_values: list[Fraction] = []
    g_values: list[Fraction] = []
    ridge_values: list[Fraction] = []
    for local_index, (z_value, multiplier) in enumerate(zip(z_values, multipliers, strict=True)):
        index = cap_bits + local_index
        ceiling = z_value + multiplier * endpoint_pullback
        ridge = Fraction(ab_profile.fixed_points[index] - ab_floor, ab_floor)
        c_values.append(ceiling)
        g_values.append(Fraction(ab_profile.fixed_points[index], ab_floor) - ceiling)
        ridge_values.append(ridge)

    barrier = Fraction(1) + eta - floor_gate
    ridge_threshold = eta + band_upper - floor_gate
    useful = tuple(index for index, ridge in enumerate(ridge_values) if ridge >= ridge_threshold)
    epsilon = Fraction(1, 2 * ab_floor)
    records: list[PeakRentRecord] = []
    for q, r in zip(useful, useful[1:], strict=False):
        if q >= r:
            continue
        p_ab, products = suffix_products_to_r(ab_word=ab_word, cap_bits=cap_bits, q=q, r=r)
        d_plus = Fraction(0)
        d_minus = Fraction(0)
        dominant_borrow = -1
        dominant_borrow_weight = Fraction(0)
        pos_mismatches = 0
        neg_mismatches = 0
        balance = 0
        balances: list[int] = []
        for local_index in range(q, r):
            ab_bit = ab_word[cap_bits + local_index]
            suffix_bit = word[cap_bits + local_index]
            weighted_injection = products[local_index - q] * (c_values[local_index] + epsilon)
            if ab_bit == 1 and suffix_bit == 0:
                d_plus += weighted_injection
                pos_mismatches += 1
                balance += 1
            elif ab_bit == 0 and suffix_bit == 1:
                d_minus += weighted_injection
                neg_mismatches += 1
                balance -= 1
                if weighted_injection > dominant_borrow_weight:
                    dominant_borrow = local_index
                    dominant_borrow_weight = weighted_injection
            balances.append(balance)

        s_q = barrier - g_values[q]
        s_r = barrier - g_values[r]
        rent_required = (p_ab - 1) * barrier - p_ab * s_q
        rent_paid = d_minus - d_plus
        rent_surplus = rent_paid - rent_required
        kappa = Fraction(0) if d_minus == 0 else dominant_borrow_weight / d_minus
        records.append(
            PeakRentRecord(
                start=start,
                q=cap_bits + q,
                r=cap_bits + r,
                interval_length=r - q,
                p_ab=fraction_to_float(p_ab),
                s_q=fraction_to_float(s_q),
                s_r=fraction_to_float(s_r),
                rent_required=fraction_to_float(rent_required),
                rent_paid=fraction_to_float(rent_paid),
                rent_surplus=fraction_to_float(rent_surplus),
                d_plus=fraction_to_float(d_plus),
                d_minus=fraction_to_float(d_minus),
                dominant_borrow=cap_bits + dominant_borrow if dominant_borrow >= 0 else -1,
                borrow_age=r - dominant_borrow if dominant_borrow >= 0 else -1,
                dominant_borrow_weight=fraction_to_float(dominant_borrow_weight),
                kappa=fraction_to_float(kappa),
                min_balance=min(balances, default=0),
                final_balance=balance,
                first_recovery=first_recovery_offset(balances),
                pos_mismatches=pos_mismatches,
                neg_mismatches=neg_mismatches,
                q_ridge=fraction_to_float(ridge_values[q]),
                r_ridge=fraction_to_float(ridge_values[r]),
                q_ceiling=fraction_to_float(c_values[q]),
                r_ceiling=fraction_to_float(c_values[r]),
                q_phase=(cap_bits + q) % len(ab_word),
                r_phase=(cap_bits + r) % len(ab_word),
            )
        )
    return tuple(records)


def read_records(
    path: Path,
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
) -> tuple[PeakRentRecord, ...]:
    """Read gated records and compute peak-rent ledgers."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records: list[PeakRentRecord] = []
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            if float(item["arc_sigma"]) > arc_sigma_gate or float(item["floor"]) < floor_gate:
                continue
            if max_green_loss is not None and float(item["green_loss"]) > max_green_loss:
                continue
            if (
                max_centered_green_scaled_n is not None
                and float(item["centered_green_scaled_n"]) > max_centered_green_scaled_n
            ):
                continue
            if min_return_bits is not None and float(item["x_minus_q_log2_abs"]) < min_return_bits:
                continue
            start = int(item["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            records.extend(
                peak_rent_records_for_suffix(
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


def write_records(path: Path, records: tuple[PeakRentRecord, ...]) -> None:
    """Write peak-rent ledger records."""
    fieldnames = tuple(PeakRentRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fieldnames})


def main() -> None:
    """Run the peak-rent probe."""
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
    parser.add_argument("--dump", type=Path)
    parser.add_argument(
        "--only-shielded-positive",
        action="store_true",
        help="Print only intervals with S_r>=0 and positive required rent.",
    )
    parser.add_argument("--top-k", type=int, default=12)
    args = parser.parse_args()

    records = read_records(
        args.csv_path,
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
    )
    if args.dump is not None:
        write_records(args.dump, records)
        print(f"peak-rent dump: `{args.dump}`")

    positive_rent = tuple(record for record in records if record.rent_required > 0)
    shielded_positive = tuple(
        record for record in records if record.rent_required > 0 and record.s_r >= 0
    )
    concentrated = tuple(record for record in records if record.kappa >= 0.75)
    display_records = shielded_positive if args.only_shielded_positive else records
    print(f"intervals: `{len(records)}`")
    print(f"positive-rent intervals: `{len(positive_rent)}`")
    print(f"shielded positive-rent intervals: `{len(shielded_positive)}`")
    print(f"dominant-borrow kappa>=0.75: `{len(concentrated)}`")
    print(f"rent required min/median/max: `{profile_text(tuple(r.rent_required for r in records))}`")
    print(f"rent paid min/median/max: `{profile_text(tuple(r.rent_paid for r in records))}`")
    print(f"rent surplus min/median/max: `{profile_text(tuple(r.rent_surplus for r in records))}`")
    print(f"kappa min/median/max: `{profile_text(tuple(r.kappa for r in records))}`")
    print()
    print(
        "| start | q->r | P_AB | S_q/S_r | rent req/paid/surplus | D+/D- | "
        "borrow age/kappa | bal min/final | rec | +/- |"
    )
    print("|---:|:---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in sorted(display_records, key=lambda record: record.rent_surplus)[: args.top_k]:
        print(
            f"| `{item.start}` | `{item.q}->{item.r}` | `{item.p_ab:.3f}` | "
            f"`{item.s_q:.3f}/{item.s_r:.3f}` | "
            f"`{item.rent_required:.3f}/{item.rent_paid:.3f}/{item.rent_surplus:.3f}` | "
            f"`{item.d_plus:.3f}/{item.d_minus:.3f}` | "
            f"`{item.borrow_age}/{item.kappa:.3f}` | `{item.min_balance}/{item.final_balance}` | "
            f"`{item.first_recovery}` | `{item.pos_mismatches}/{item.neg_mismatches}` |"
        )


if __name__ == "__main__":
    main()
