"""Probe Step 4 shifted-margin bad-interval infeasibility."""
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
class BadIntervalRecord:
    """One bad-interval certificate record."""

    row: str
    cap_bits: int
    eta: float
    start: int
    suffix_min: float
    bad_exists: bool
    gap: float
    lower_witness: int
    upper_witness: int
    lower_value: float
    upper_value: float
    cell_width: float
    lower_phase: int
    upper_phase: int
    lower_kind: str
    active_lower_faces: int
    active_upper_faces: int
    lower_q_over_m_a: float
    upper_q_over_m_a: float
    lower_multiplier: float
    upper_multiplier: float
    lower_ab_height: float
    upper_ab_height: float
    upper_ridge_height: float
    worst_candidate: int
    best_witness: int
    best_margin: float
    best_floor_margin: float
    best_ridge_margin: float
    offset_witnesses: int
    ridge_witnesses: int


@dataclass(frozen=True)
class TransitionSummary:
    """One-witness transition diagnostics for a suffix."""

    worst_candidate: int
    best_witness: int
    best_margin: Fraction
    best_floor_margin: Fraction
    best_ridge_margin: Fraction
    offset_witnesses: int
    ridge_witnesses: int


@dataclass(frozen=True)
class CandidateSummary:
    """Best transition witnesses for one upper-band candidate."""

    candidate: int
    best_witness: int
    best_margin: Fraction
    best_floor_margin: Fraction
    best_ridge_margin: Fraction
    offset_witnesses: int
    ridge_witnesses: int


def bad_interval_certificate(
    *,
    ab_profile,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
) -> tuple[bool, Fraction, int, int, Fraction, Fraction]:
    """Return whether the shifted-margin bad interval is nonempty."""
    ab_floor = ab_profile.floor_coordinate
    lower: Fraction | None = None
    lower_witness = -1
    upper: Fraction | None = None
    upper_witness = -1
    for local_index, (q_value, multiplier) in enumerate(zip(q_values, multipliers, strict=True)):
        index = suffix_start + local_index
        h_a = ab_profile.fixed_points[index] - ab_floor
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
    gap = lower - upper
    return lower <= upper, gap, lower_witness, upper_witness, lower, upper


def lower_face_kind(
    *,
    ab_profile,
    index: int,
    floor_gate: Fraction,
    eta: Fraction,
) -> str:
    """Return whether the lower face is floor- or ridge-driven."""
    ab_floor = ab_profile.floor_coordinate
    h_a = ab_profile.fixed_points[index] - ab_floor
    floor_threshold = floor_gate * ab_floor
    ridge_threshold = h_a + (floor_gate - eta) * ab_floor
    if ridge_threshold > floor_threshold:
        return "ridge"
    if ridge_threshold < floor_threshold:
        return "floor"
    return "tie"


def active_face_count(values: tuple[Fraction, ...], target: Fraction) -> int:
    """Return the number of exact active faces at a scalar envelope boundary."""
    return sum(1 for value in values if value == target)


def candidate_transition_summary(
    *,
    ab_profile,
    normalized_q: tuple[Fraction, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    candidate: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
) -> CandidateSummary:
    """Return the strongest one-witness certificate for one candidate."""
    ab_floor = ab_profile.floor_coordinate
    q_i = normalized_q[candidate]
    multiplier_i = multipliers[candidate]
    best_witness = -1
    best_margin: Fraction | None = None
    best_floor_margin: Fraction | None = None
    best_ridge_margin: Fraction | None = None
    offset_witnesses = 0
    ridge_witnesses = 0
    for witness, (q_j, multiplier_j) in enumerate(zip(normalized_q, multipliers, strict=True)):
        index = suffix_start + witness
        h_a = ab_profile.fixed_points[index] - ab_floor
        ridge_height = Fraction(h_a, ab_floor)
        ceiling = multiplier_j / multiplier_i * (band_upper - q_i) + q_j
        floor_margin = floor_gate - ceiling
        ridge_margin = ridge_height + floor_gate - eta - ceiling
        margin = max(floor_margin, ridge_margin)
        if floor_margin > 0:
            offset_witnesses += 1
        if ridge_margin > 0:
            ridge_witnesses += 1
        if best_margin is None or margin > best_margin:
            best_margin = margin
            best_witness = index
        if best_floor_margin is None or floor_margin > best_floor_margin:
            best_floor_margin = floor_margin
        if best_ridge_margin is None or ridge_margin > best_ridge_margin:
            best_ridge_margin = ridge_margin
    if best_margin is None or best_floor_margin is None or best_ridge_margin is None:
        raise ValueError("empty suffix")
    return CandidateSummary(
        candidate=suffix_start + candidate,
        best_witness=best_witness,
        best_margin=best_margin,
        best_floor_margin=best_floor_margin,
        best_ridge_margin=best_ridge_margin,
        offset_witnesses=offset_witnesses,
        ridge_witnesses=ridge_witnesses,
    )


def transition_summary(
    *,
    ab_profile,
    q_values: tuple[int, ...],
    multipliers: tuple[Fraction, ...],
    suffix_start: int,
    floor_gate: Fraction,
    band_upper: Fraction,
    eta: Fraction,
) -> TransitionSummary:
    """Return the weakest one-witness transition certificate."""
    ab_floor = ab_profile.floor_coordinate
    worst_candidate = -1
    best_witness_for_worst = -1
    worst_best_margin: Fraction | None = None
    worst_floor_margin: Fraction | None = None
    worst_ridge_margin: Fraction | None = None
    offset_witnesses_for_worst = 0
    ridge_witnesses_for_worst = 0
    normalized_q = tuple(Fraction(q_value, ab_floor) for q_value in q_values)

    for candidate in range(len(normalized_q)):
        summary = candidate_transition_summary(
            ab_profile=ab_profile,
            normalized_q=normalized_q,
            multipliers=multipliers,
            suffix_start=suffix_start,
            candidate=candidate,
            floor_gate=floor_gate,
            band_upper=band_upper,
            eta=eta,
        )
        if worst_best_margin is None or summary.best_margin < worst_best_margin:
            worst_candidate = summary.candidate
            best_witness_for_worst = summary.best_witness
            worst_best_margin = summary.best_margin
            worst_floor_margin = summary.best_floor_margin
            worst_ridge_margin = summary.best_ridge_margin
            offset_witnesses_for_worst = summary.offset_witnesses
            ridge_witnesses_for_worst = summary.ridge_witnesses

    if (
        worst_best_margin is None
        or worst_floor_margin is None
        or worst_ridge_margin is None
    ):
        raise ValueError("empty suffix")
    return TransitionSummary(
        worst_candidate=worst_candidate,
        best_witness=best_witness_for_worst,
        best_margin=worst_best_margin,
        best_floor_margin=worst_floor_margin,
        best_ridge_margin=worst_ridge_margin,
        offset_witnesses=offset_witnesses_for_worst,
        ridge_witnesses=ridge_witnesses_for_worst,
    )


def read_bad_interval_records(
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
) -> tuple[BadIntervalRecord, ...]:
    """Read gated records and test bad-interval infeasibility."""
    length, odd_steps = row
    suffix_stop = length - suffix_stop_deficit
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_fraction = Fraction(str(floor_gate))
    upper_fraction = Fraction(str(band_upper))
    eta_fraction = Fraction(str(eta))
    records: list[BadIntervalRecord] = []
    row_text = f"{length},{odd_steps}"
    with path.open(newline="") as handle:
        for item in csv.DictReader(handle):
            floor = float(item["floor"])
            if float(item["arc_sigma"]) > arc_sigma_gate or floor < floor_gate:
                continue
            if max_green_loss is not None and float(item["green_loss"]) > max_green_loss:
                continue
            if (
                max_centered_green_scaled_n is not None
                and float(item["centered_green_scaled_n"]) > max_centered_green_scaled_n
            ):
                continue
            if min_return_bits is not None:
                # x_minus_q_log2_abs is the available return-quality proxy in
                # shadow-phase CSVs; exact start-terminal return is not stored.
                if float(item["x_minus_q_log2_abs"]) < min_return_bits:
                    continue
            start = int(item["start"])
            window = first_window_for_row(start, length=length, odd_steps=odd_steps)
            if window is None:
                continue
            word, _terminal = window
            suffix_length = suffix_stop - cap_bits
            q_values = quotient_values(start, word, suffix_start=cap_bits, suffix_stop=suffix_stop)[
                :suffix_length
            ]
            multipliers = suffix_multiplier_prefixes(word[cap_bits:suffix_stop])[:suffix_length]
            bad_exists, gap, lower_witness, upper_witness, lower, upper = bad_interval_certificate(
                ab_profile=ab_profile,
                q_values=q_values,
                multipliers=multipliers,
                suffix_start=cap_bits,
                floor_gate=floor_fraction,
                band_upper=upper_fraction,
                eta=eta_fraction,
            )
            lower_bounds: list[Fraction] = []
            upper_bounds: list[Fraction] = []
            lower_kinds: list[str] = []
            for local_index, (q_value, multiplier) in enumerate(
                zip(q_values, multipliers, strict=True)
            ):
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
            lower_local = lower_witness - cap_bits
            upper_local = upper_witness - cap_bits
            transition = transition_summary(
                ab_profile=ab_profile,
                q_values=q_values,
                multipliers=multipliers,
                suffix_start=cap_bits,
                floor_gate=floor_fraction,
                band_upper=upper_fraction,
                eta=eta_fraction,
            )
            records.append(
                BadIntervalRecord(
                    row=row_text,
                    cap_bits=cap_bits,
                    eta=eta,
                    start=start,
                    suffix_min=floor + float(item.get("suffix_min_word_height", "0")),
                    bad_exists=bad_exists,
                    gap=fraction_to_float(gap),
                    lower_witness=lower_witness,
                    upper_witness=upper_witness,
                    lower_value=fraction_to_float(lower),
                    upper_value=fraction_to_float(upper),
                    cell_width=fraction_to_float(upper - lower),
                    lower_phase=lower_witness % length,
                    upper_phase=upper_witness % length,
                    lower_kind=lower_kinds[lower_local],
                    active_lower_faces=active_face_count(tuple(lower_bounds), lower),
                    active_upper_faces=active_face_count(tuple(upper_bounds), upper),
                    lower_q_over_m_a=fraction_to_float(Fraction(q_values[lower_local], ab_floor)),
                    upper_q_over_m_a=fraction_to_float(Fraction(q_values[upper_local], ab_floor)),
                    lower_multiplier=fraction_to_float(multipliers[lower_local]),
                    upper_multiplier=fraction_to_float(multipliers[upper_local]),
                    lower_ab_height=fraction_to_float(
                        ab_profile.fixed_points[lower_witness] / ab_floor
                    ),
                    upper_ab_height=fraction_to_float(
                        ab_profile.fixed_points[upper_witness] / ab_floor
                    ),
                    upper_ridge_height=fraction_to_float(
                        (ab_profile.fixed_points[upper_witness] - ab_floor) / ab_floor
                    ),
                    worst_candidate=transition.worst_candidate,
                    best_witness=transition.best_witness,
                    best_margin=fraction_to_float(transition.best_margin),
                    best_floor_margin=fraction_to_float(transition.best_floor_margin),
                    best_ridge_margin=fraction_to_float(transition.best_ridge_margin),
                    offset_witnesses=transition.offset_witnesses,
                    ridge_witnesses=transition.ridge_witnesses,
                )
            )
    return tuple(records)


def write_cell_dump(path: Path, records: tuple[BadIntervalRecord, ...]) -> None:
    """Write active low-envelope cell diagnostics."""
    fieldnames = tuple(BadIntervalRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow({field: getattr(record, field) for field in fieldnames})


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
    """Run the bad-interval probe."""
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
    parser.add_argument(
        "--max-endpoint-ridge",
        type=float,
        help="Optional filter for residual endpoint-near-well cells.",
    )
    parser.add_argument("--band-upper", type=float, default=0.25)
    parser.add_argument("--eta", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument(
        "--dump-cells",
        type=Path,
        help="Optional CSV path for active low-envelope cell diagnostics.",
    )
    args = parser.parse_args()

    records = read_bad_interval_records(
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
    if args.dump_cells is not None:
        write_cell_dump(args.dump_cells, records)
        print(f"cell dump: `{args.dump_cells}`")
    if args.max_endpoint_ridge is not None:
        records = tuple(
            record for record in records if record.upper_ridge_height <= args.max_endpoint_ridge
        )
    bad = tuple(record for record in records if record.bad_exists)
    gaps = tuple(record.gap for record in records)
    transition_margins = tuple(record.best_margin for record in records)
    floor_margins = tuple(record.best_floor_margin for record in records)
    ridge_margins = tuple(record.best_ridge_margin for record in records)
    print(f"records: `{len(records)}`")
    print(f"bad intervals: `{len(bad)}`")
    print(f"gap lower-upper min/median/max: `{profile_text(gaps)}`")
    print(f"worst one-witness margin min/median/max: `{profile_text(transition_margins)}`")
    print(f"worst floor margin min/median/max: `{profile_text(floor_margins)}`")
    print(f"worst ridge margin min/median/max: `{profile_text(ridge_margins)}`")
    print()
    print(
        "| start | suffix min | bad | gap | lower witness | upper witness | "
        "candidate | best witness | margin | floor | ridge | offset/ridge witnesses |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for item in sorted(records, key=lambda record: record.gap)[: args.top_k]:
        print(
            f"| `{item.start}` | `{fmt(item.suffix_min)}` | `{int(item.bad_exists)}` | "
            f"`{fmt(item.gap)}` | `{item.lower_witness}` | `{item.upper_witness}` | "
            f"`{item.worst_candidate}` | `{item.best_witness}` | `{fmt(item.best_margin)}` | "
            f"`{fmt(item.best_floor_margin)}` | `{fmt(item.best_ridge_margin)}` | "
            f"`{item.offset_witnesses}/{item.ridge_witnesses}` |"
        )


if __name__ == "__main__":
    main()
