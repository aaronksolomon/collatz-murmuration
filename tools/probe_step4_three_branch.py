"""Probe the Step 4 self-ridge / nonlocal envelope / delayed-compensation split."""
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
class BranchRecord:
    """Three-branch endpoint certificate diagnostics for one suffix."""

    start: int
    endpoint: int
    witness: int
    branch: str
    self_margin: float
    nonlocal_margin: float
    envelope_margin: float
    arc_length: int
    min_balance: int
    min_offset: int
    recovery_offset: int
    first_ridge_after_min: int
    recovery_minus_ridge: int
    pos_mismatches: int
    neg_mismatches: int
    final_balance: int


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.3f}/{median(ordered):.3f}/{ordered[-1]:.3f}"


def delay_text(value: int) -> str:
    """Format a delayed-compensation offset."""
    return "NA" if value == 999999 else str(value)


def branch_record(  # noqa: C901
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
) -> BranchRecord:
    """Return three-branch diagnostics for one forced suffix."""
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
    barrier = Fraction(1) + eta - floor_gate
    ridge_threshold = eta + band_upper - floor_gate

    g_values: list[Fraction] = []
    nonlocal_best: Fraction | None = None
    nonlocal_witness_local = -1
    best: Fraction | None = None
    best_witness_local = -1
    for local_index, (z_value, multiplier) in enumerate(zip(z_values, multipliers, strict=True)):
        ceiling = z_value + multiplier * endpoint_pullback
        ab_height = Fraction(ab_profile.fixed_points[cap_bits + local_index], ab_floor)
        gap = ab_height - ceiling
        g_values.append(gap)
        if best is None or gap > best:
            best = gap
            best_witness_local = local_index
        if local_index != endpoint_local and (nonlocal_best is None or gap > nonlocal_best):
            nonlocal_best = gap
            nonlocal_witness_local = local_index
    if best is None:
        raise ValueError("empty suffix")
    self_margin = g_values[endpoint_local] - barrier
    envelope_margin = best - barrier
    nonlocal_margin = (
        nonlocal_best - barrier if nonlocal_best is not None else Fraction(-10**9)
    )
    witness_local = best_witness_local
    if self_margin > 0:
        branch = "self"
    elif nonlocal_margin > 0:
        branch = "nonlocal"
        witness_local = nonlocal_witness_local
    else:
        branch = "fail"
    witness = cap_bits + witness_local

    lo_abs = min(endpoint, witness)
    hi_abs = max(endpoint, witness)
    balance = 0
    min_balance = 0
    pos_mismatches = 0
    neg_mismatches = 0
    balances: list[int] = []
    for index in range(lo_abs, hi_abs):
        ab_bit = ab_word[index]
        suffix_bit = word[index]
        if ab_bit == 1 and suffix_bit == 0:
            pos_mismatches += 1
            balance += 1
        elif ab_bit == 0 and suffix_bit == 1:
            neg_mismatches += 1
            balance -= 1
        balances.append(balance)
        min_balance = min(min_balance, balance)

    if balances and min_balance < 0:
        min_offset = balances.index(min_balance) + 1
        recovery_offset = next(
            (
                offset
                for offset, value in enumerate(balances[min_offset:], start=min_offset + 1)
                if value == 0
            ),
            -1,
        )
    else:
        min_offset = 0
        recovery_offset = 0

    first_ridge_after_min = -1
    for offset in range(min_offset, hi_abs - lo_abs + 1):
        index = lo_abs + offset
        if index >= suffix_stop:
            break
        ridge_height = (ab_profile.fixed_points[index] - ab_floor) / ab_floor
        if ridge_height >= ridge_threshold:
            first_ridge_after_min = offset
            break
    recovery_minus_ridge = (
        recovery_offset - first_ridge_after_min
        if recovery_offset >= 0 and first_ridge_after_min >= 0
        else 999999
    )

    return BranchRecord(
        start=start,
        endpoint=endpoint,
        witness=witness,
        branch=branch,
        self_margin=fraction_to_float(self_margin),
        nonlocal_margin=fraction_to_float(nonlocal_margin),
        envelope_margin=fraction_to_float(envelope_margin),
        arc_length=hi_abs - lo_abs,
        min_balance=min_balance,
        min_offset=min_offset,
        recovery_offset=recovery_offset,
        first_ridge_after_min=first_ridge_after_min,
        recovery_minus_ridge=recovery_minus_ridge,
        pos_mismatches=pos_mismatches,
        neg_mismatches=neg_mismatches,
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
) -> tuple[BranchRecord, ...]:
    """Read gated records and compute branch diagnostics."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records: list[BranchRecord] = []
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
                branch_record(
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
    """Run the three-branch probe."""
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
    self_records = tuple(item for item in records if item.branch == "self")
    nonlocal_records = tuple(item for item in records if item.branch == "nonlocal")
    fail_records = tuple(item for item in records if item.branch == "fail")
    print(f"records: `{len(records)}`")
    print(f"self/nonlocal/fail: `{len(self_records)}/{len(nonlocal_records)}/{len(fail_records)}`")
    print(f"self margin min/median/max: `{profile_text(tuple(r.self_margin for r in records))}`")
    print(
        "nonlocal margin min/median/max: "
        f"`{profile_text(tuple(r.nonlocal_margin for r in records))}`"
    )
    print(
        "envelope margin min/median/max: "
        f"`{profile_text(tuple(r.envelope_margin for r in records))}`"
    )
    print(
        "nonlocal recovery-minus-ridge min/median/max: "
        f"`{profile_text(tuple(
            float(r.recovery_minus_ridge)
            for r in nonlocal_records
            if r.recovery_minus_ridge != 999999
        ))}`"
    )
    print(
        "nonlocal no-later-ridge records: "
        f"`{sum(1 for record in nonlocal_records if record.recovery_minus_ridge == 999999)}`"
    )
    print()
    print(
        "| start | branch | endpoint | witness | self | nonlocal | envelope | arc | "
        "bal min/final | min@ | rec@ | ridge@ | rec-ridge | +/- |"
    )
    print("|---:|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in sorted(records, key=lambda record: record.envelope_margin)[: args.top_k]:
        print(
            f"| `{item.start}` | `{item.branch}` | `{item.endpoint}` | `{item.witness}` | "
            f"`{item.self_margin:.3f}` | `{item.nonlocal_margin:.3f}` | "
            f"`{item.envelope_margin:.3f}` | `{item.arc_length}` | "
            f"`{item.min_balance}/{item.final_balance}` | `{item.min_offset}` | "
            f"`{item.recovery_offset}` | `{item.first_ridge_after_min}` | "
            f"`{delay_text(item.recovery_minus_ridge)}` | `{item.pos_mismatches}/{item.neg_mismatches}` |"
        )


if __name__ == "__main__":
    main()
