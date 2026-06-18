"""Probe endpoint-excursion shielding in the Lemma 5B low-residual case."""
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
class ShieldRecord:
    """Endpoint-excursion shield diagnostics for one suffix and one target."""

    start: int
    delta: float
    endpoint: int
    endpoint_ridge: float
    threshold: float
    margin: float
    witness: int
    witness_ridge: float
    witness_excursion: float
    witness_ceiling: float
    witness_distance: int
    self_margin: float
    high_ridges: int
    unshielded_high_ridges: int
    min_high_excursion: float
    median_high_excursion: float
    max_high_excursion: float
    floor: float
    suffix_min: float
    centered_scaled_n: float


def fmt(value: float) -> str:
    """Format a compact float."""
    return f"{value:.6g}"


def profile_text(values: tuple[float, ...]) -> str:
    """Return min/median/max text."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{fmt(ordered[0])}/{fmt(median(ordered))}/{fmt(ordered[-1])}"


def endpoint_shield_record(
    *,
    start: int,
    word: tuple[int, ...],
    ab_profile,
    cap_bits: int,
    suffix_stop: int,
    floor: float,
    suffix_min: float,
    centered_scaled_n: float,
    band_upper: Fraction,
    delta: Fraction,
    floor_gate: Fraction,
) -> ShieldRecord:
    """Return endpoint-excursion shielding diagnostics for one suffix."""
    suffix_length = suffix_stop - cap_bits
    ab_floor = ab_profile.floor_coordinate
    q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[:suffix_length]
    multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
    omega_values = tuple(
        (band_upper * ab_floor - q_value) / multiplier
        for q_value, multiplier in zip(q_values, multipliers, strict=True)
    )
    endpoint_local = max(range(suffix_length), key=lambda index: omega_values[index])
    endpoint_pullback = omega_values[endpoint_local]
    threshold = delta + band_upper - floor_gate

    best_local = -1
    best_margin: Fraction | None = None
    ridges: list[Fraction] = []
    excursions: list[Fraction] = []
    unshielded_high = 0
    high_excursions: list[Fraction] = []
    for local_index, (q_value, multiplier) in enumerate(zip(q_values, multipliers, strict=True)):
        index = cap_bits + local_index
        ceiling = Fraction(q_value, ab_floor) + multiplier * endpoint_pullback / ab_floor
        excursion = ceiling - band_upper
        ridge = Fraction(ab_profile.fixed_points[index] - ab_floor, ab_floor)
        margin = ridge - excursion - threshold
        ridges.append(ridge)
        excursions.append(excursion)
        if best_margin is None or margin > best_margin:
            best_margin = margin
            best_local = local_index
        if ridge > threshold:
            high_excursions.append(excursion)
            if margin > 0:
                unshielded_high += 1
    if best_margin is None:
        raise ValueError("empty suffix")
    endpoint_ridge = ridges[endpoint_local]
    endpoint_excursion = excursions[endpoint_local]
    self_margin = endpoint_ridge - endpoint_excursion - threshold
    witness = cap_bits + best_local
    high_excursion_values = tuple(fraction_to_float(item) for item in high_excursions)
    return ShieldRecord(
        start=start,
        delta=fraction_to_float(delta),
        endpoint=cap_bits + endpoint_local,
        endpoint_ridge=fraction_to_float(endpoint_ridge),
        threshold=fraction_to_float(threshold),
        margin=fraction_to_float(best_margin),
        witness=witness,
        witness_ridge=fraction_to_float(ridges[best_local]),
        witness_excursion=fraction_to_float(excursions[best_local]),
        witness_ceiling=fraction_to_float(excursions[best_local] + band_upper),
        witness_distance=abs(witness - (cap_bits + endpoint_local)),
        self_margin=fraction_to_float(self_margin),
        high_ridges=len(high_excursions),
        unshielded_high_ridges=unshielded_high,
        min_high_excursion=min(high_excursion_values, default=float("nan")),
        median_high_excursion=median(high_excursion_values) if high_excursion_values else float("nan"),
        max_high_excursion=max(high_excursion_values, default=float("nan")),
        floor=floor,
        suffix_min=suffix_min,
        centered_scaled_n=centered_scaled_n,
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
    deltas: tuple[float, ...],
    max_endpoint_ridge: float | None,
) -> tuple[ShieldRecord, ...]:
    """Read gated records and compute low-residual shield diagnostics."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    results: list[ShieldRecord] = []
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
            for delta in deltas:
                record = endpoint_shield_record(
                    start=start,
                    word=word,
                    ab_profile=ab_profile,
                    cap_bits=cap_bits,
                    suffix_stop=suffix_stop,
                    floor=floor,
                    suffix_min=floor + float(item.get("suffix_min_word_height", "0")),
                    centered_scaled_n=float(item.get("centered_green_scaled_n", "nan")),
                    band_upper=Fraction(str(band_upper)),
                    delta=Fraction(str(delta)),
                    floor_gate=Fraction(str(floor_gate)),
                )
                if max_endpoint_ridge is not None and record.endpoint_ridge > max_endpoint_ridge:
                    continue
                results.append(record)
    return tuple(results)


def main() -> None:
    """Run the low-residual shielding probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--row", required=True, type=parse_row)
    parser.add_argument("--cap-bits", required=True, type=int)
    parser.add_argument("--suffix-stop-deficit", type=int, default=32)
    parser.add_argument("--arc-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--delta", action="append", type=float, default=None)
    parser.add_argument("--max-endpoint-ridge", type=float, default=None)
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
        deltas=tuple(args.delta or (1.0,)),
        max_endpoint_ridge=args.max_endpoint_ridge,
    )
    print(f"records: `{len(records)}`")
    print(f"margin min/median/max: `{profile_text(tuple(item.margin for item in records))}`")
    print(f"self margin min/median/max: `{profile_text(tuple(item.self_margin for item in records))}`")
    print(f"endpoint ridge min/median/max: `{profile_text(tuple(item.endpoint_ridge for item in records))}`")
    print(f"witness distance min/median/max: `{profile_text(tuple(float(item.witness_distance) for item in records))}`")
    print(
        "unshielded/high ridges min/median/max: "
        f"`{profile_text(tuple(float(item.unshielded_high_ridges) for item in records))}` / "
        f"`{profile_text(tuple(float(item.high_ridges) for item in records))}`"
    )
    print()
    print(
        "| start | delta | endpoint | r_i | threshold | margin | witness | r_j | e_j | "
        "C_j | dist | self | unshield/high | e_high min/med/max | nG |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in sorted(records, key=lambda record: record.margin)[: args.top_k]:
        print(
            f"| `{item.start}` | `{fmt(item.delta)}` | `{item.endpoint}` | "
            f"`{fmt(item.endpoint_ridge)}` | `{fmt(item.threshold)}` | `{fmt(item.margin)}` | "
            f"`{item.witness}` | `{fmt(item.witness_ridge)}` | `{fmt(item.witness_excursion)}` | "
            f"`{fmt(item.witness_ceiling)}` | `{item.witness_distance}` | "
            f"`{fmt(item.self_margin)}` | `{item.unshielded_high_ridges}/{item.high_ridges}` | "
            f"`{fmt(item.min_high_excursion)}/{fmt(item.median_high_excursion)}/"
            f"{fmt(item.max_high_excursion)}` | `{fmt(item.centered_scaled_n)}` |"
        )


if __name__ == "__main__":
    main()
