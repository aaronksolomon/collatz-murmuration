"""Search supplied integer windows for high-floor / low-Green frontier records."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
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
from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import (
    cycle_denominator,
    one_count,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.adversarial_trace_floor import TraceFloorCandidate, candidate_for_window, candidate_key
from tools.probe_supply_mass_delay_frontier import iter_scan_seeds, scan_seed_count
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class SupplyGreenCandidate:
    """One supplied window with frontier-directed diagnostics."""

    candidate: TraceFloorCandidate
    green_floor_loss_bits: float
    green_active_loss_log2: float
    green_min_defect_log2_abs: float
    green_well_distance: int
    green_well_distance_fraction: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    mass_boost: float
    joint_score: float

    @property
    def frontier_key(self) -> tuple[float, float, float, float]:
        """Return high-floor / low-cost frontier ordering."""
        return (
            -self.candidate.ab_floor_ratio,
            self.green_floor_loss_bits,
            self.mass_delay,
            self.green_well_distance_fraction,
        )


@dataclass(frozen=True)
class RowResult:
    """Frontier-directed scan result for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    frontier: tuple[SupplyGreenCandidate, ...]
    top_floor: tuple[SupplyGreenCandidate, ...]
    top_joint: tuple[SupplyGreenCandidate, ...]
    counterexamples: tuple[SupplyGreenCandidate, ...]
    floor_profile: tuple[float, ...]
    green_profile: tuple[float, ...]
    delay_profile: tuple[float, ...]
    return_profile: tuple[float, ...]


def fraction_log2_or_zero(value: Fraction) -> float:
    """Return log2(value), mapping zero to zero."""
    if value == 0:
        return 0.0
    return log2(value.numerator) - log2(value.denominator)


def cyclic_distance(first: int, second: int, length: int) -> int:
    """Return undirected cyclic distance."""
    gap = (second - first) % length
    return min(gap, length - gap)


def well_distance(
    wells: tuple[int, ...],
    reference_wells: tuple[int, ...],
    *,
    length: int,
) -> int:
    """Return minimum cyclic distance between two well sets."""
    return min(
        cyclic_distance(well, reference, length) for well in wells for reference in reference_wells
    )


def green_features(
    word: tuple[int, ...],
    *,
    ab_profile,
) -> tuple[float, float, float, int, float]:
    """Return exact Green lower-envelope features."""
    profile = cyclic_cocycle_profile(word)
    defect = tuple(
        value - reference
        for value, reference in zip(
            profile.fixed_points,
            ab_profile.fixed_points,
            strict=True,
        )
    )
    min_defect_index = min(range(len(defect)), key=lambda index: defect[index])
    active_loss = max(
        Fraction(0),
        *(
            ab_profile.fixed_points[index] - profile.fixed_points[index]
            for index in ab_profile.active_wells
        ),
    )
    floor_loss = max(
        0.0,
        fraction_log2_or_zero(ab_profile.floor_coordinate)
        - fraction_log2_or_zero(profile.floor_coordinate),
    )
    distance = well_distance(
        profile.active_wells,
        ab_profile.active_wells,
        length=len(word),
    )
    return (
        floor_loss,
        fraction_log2_or_zero(active_loss),
        fraction_log2_or_zero(abs(defect[min_defect_index])),
        distance,
        distance / len(word),
    )


def joint_score(
    *,
    floor: float,
    green_loss: float,
    mass_delay: float,
    mass_l1: float,
    well_distance_fraction: float,
) -> float:
    """Return simple frontier score: high floor, low Green/mass/well costs."""
    cost = 1.0 + green_loss + mass_delay + mass_l1 + well_distance_fraction
    return floor / cost


def supply_green_candidate(
    candidate: TraceFloorCandidate,
    *,
    ab_profile,
    ab_prefixes: tuple[float, ...],
    ab_weight: float,
) -> SupplyGreenCandidate:
    """Attach frontier diagnostics to one integer-supplied candidate."""
    recovery = profile_word(candidate.word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(
        recovery,
        ab_prefixes=ab_prefixes,
        ab_weight=ab_weight,
    )
    (
        green_loss,
        active_loss,
        min_defect,
        green_well_distance,
        green_well_distance_fraction,
    ) = green_features(candidate.word, ab_profile=ab_profile)
    return SupplyGreenCandidate(
        candidate=candidate,
        green_floor_loss_bits=green_loss,
        green_active_loss_log2=active_loss,
        green_min_defect_log2_abs=min_defect,
        green_well_distance=green_well_distance,
        green_well_distance_fraction=green_well_distance_fraction,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        mass_boost=displacement.boost_area,
        joint_score=joint_score(
            floor=candidate.ab_floor_ratio,
            green_loss=green_loss,
            mass_delay=displacement.delay_area,
            mass_l1=displacement.l1_area,
            well_distance_fraction=green_well_distance_fraction,
        ),
    )


def frontier(records: tuple[SupplyGreenCandidate, ...]) -> tuple[SupplyGreenCandidate, ...]:
    """Return records not dominated in high-floor / low-cost coordinates."""
    kept = []
    for record in sorted(records, key=lambda item: item.frontier_key):
        dominated = any(
            other.candidate.ab_floor_ratio >= record.candidate.ab_floor_ratio
            and other.green_floor_loss_bits <= record.green_floor_loss_bits
            and other.mass_delay <= record.mass_delay
            and other.green_well_distance_fraction <= record.green_well_distance_fraction
            and (
                other.candidate.ab_floor_ratio > record.candidate.ab_floor_ratio
                or other.green_floor_loss_bits < record.green_floor_loss_bits
                or other.mass_delay < record.mass_delay
                or other.green_well_distance_fraction < record.green_well_distance_fraction
            )
            for other in kept
        )
        if not dominated:
            kept.append(record)
    return tuple(kept)


def scan_row(  # noqa: C901
    scans: tuple[BitScan, ...],
    *,
    row: tuple[int, int],
    max_steps: int,
    floor_bits: int | None,
    top: int,
    min_floor: float | None,
    max_green_loss: float | None,
    max_delay: float | None,
    min_return_bits: float | None,
    progress_every: int,
    rng: random.Random,
) -> RowResult:
    """Scan integer windows and retain frontier-directed records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    total_seeds = sum(scan_seed_count(scan, odd_only=True) for scan in scans)
    started = time.monotonic()
    seen = 0
    eligible = 0
    records: list[SupplyGreenCandidate] = []

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        rate = seen / elapsed
        eta = (total_seeds - seen) / rate if rate else float("inf")
        top_floor = max((record.candidate.ab_floor_ratio for record in records), default=0.0)
        top_joint = max((record.joint_score for record in records), default=0.0)
        print(
            f"[progress row=({row[0]},{row[1]})] "
            f"seen={seen}/{total_seeds} ({seen / total_seeds:.1%}) "
            f"eligible={eligible} matched={len(records)} "
            f"top_floor={top_floor:.6f} top_joint={top_joint:.6f} "
            f"rate={rate:.1f}/s eta={eta / 60:.1f}m",
            file=sys.stderr,
            flush=True,
        )

    for scan in scans:
        for seed in iter_scan_seeds(scan, odd_only=True, rng=rng):
            seen += 1
            values, _returned = accelerated_integer_excursion(
                seed,
                max_steps=max_steps,
                stop_below=stop_below,
            )
            if progress_every and seen % progress_every == 0:
                emit_progress()
            if len(values) <= row[0]:
                continue
            eligible += 1
            for left_index in range(len(values) - row[0]):
                word = tuple(value & 1 for value in values[left_index : left_index + row[0]])
                if one_count(word) != row[1] or cycle_denominator(word) <= 0:
                    continue
                candidate = candidate_for_window(
                    seed=seed,
                    values=values,
                    left_index=left_index,
                    row=row,
                    ab_word=ab_word,
                    ab_weight=ab_weight,
                )
                if candidate is None:
                    continue
                if min_return_bits is not None and candidate.return_bits < min_return_bits:
                    continue
                records.append(
                    supply_green_candidate(
                        candidate,
                        ab_profile=ab_profile,
                        ab_prefixes=ab_prefixes,
                        ab_weight=ab_weight,
                    )
                )
    if progress_every:
        emit_progress()

    selected = tuple(records)
    counterexamples = tuple(
        sorted(
            (
                record
                for record in selected
                if (min_floor is None or record.candidate.ab_floor_ratio >= min_floor)
                and (max_green_loss is None or record.green_floor_loss_bits <= max_green_loss)
                and (max_delay is None or record.mass_delay <= max_delay)
                and (min_return_bits is None or record.candidate.return_bits >= min_return_bits)
            ),
            key=lambda item: (
                item.candidate.ab_floor_ratio,
                -item.green_floor_loss_bits,
                -item.mass_delay,
                item.candidate.return_bits,
            ),
            reverse=True,
        )[:top]
    )
    return RowResult(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=len(selected),
        frontier=frontier(selected)[:top],
        top_floor=tuple(
            sorted(
                selected,
                key=lambda item: candidate_key(item.candidate),
                reverse=True,
            )
        )[:top],
        top_joint=tuple(sorted(selected, key=lambda item: item.joint_score, reverse=True))[:top],
        counterexamples=counterexamples,
        floor_profile=tuple(record.candidate.ab_floor_ratio for record in selected),
        green_profile=tuple(record.green_floor_loss_bits for record in selected),
        delay_profile=tuple(record.mass_delay for record in selected),
        return_profile=tuple(record.candidate.return_bits for record in selected),
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def profile_text(values: tuple[float, ...]) -> str:
    """Return q50/q90/q99/top text."""
    if not values:
        return "-"
    return (
        f"{median(values):.3f}/"
        f"{quantile(values, 0.9):.3f}/"
        f"{quantile(values, 0.99):.3f}/"
        f"{max(values):.3f}"
    )


def write_csv(path: Path, results: tuple[RowResult, ...]) -> None:
    """Write retained word-preserved frontier records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "set",
        "rank",
        "length",
        "odd_steps",
        "word_length",
        "word_int",
        "start",
        "terminal",
        "floor",
        "green_floor_loss_bits",
        "green_active_loss_log2",
        "green_min_defect_log2_abs",
        "green_well_distance",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "mass_boost",
        "joint_score",
        "return_bits",
        "height_bits",
        "local_minima",
        "hercher_load",
        "hercher_effective_ratio",
        "word",
    )
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            for label, records in (
                ("frontier", result.frontier),
                ("top_floor", result.top_floor),
                ("top_joint", result.top_joint),
                ("counterexample", result.counterexamples),
            ):
                for rank, record in enumerate(records, start=1):
                    candidate = record.candidate
                    writer.writerow(
                        (
                            label,
                            rank,
                            candidate.row[0],
                            candidate.row[1],
                            len(candidate.word),
                            parity_vector_to_int(candidate.word),
                            candidate.near_return.left_value,
                            candidate.near_return.right_value,
                            f"{candidate.ab_floor_ratio:.17g}",
                            f"{record.green_floor_loss_bits:.17g}",
                            f"{record.green_active_loss_log2:.17g}",
                            f"{record.green_min_defect_log2_abs:.17g}",
                            record.green_well_distance,
                            f"{record.green_well_distance_fraction:.17g}",
                            f"{record.mass_delay:.17g}",
                            f"{record.mass_l1:.17g}",
                            f"{record.mass_linf:.17g}",
                            f"{record.mass_boost:.17g}",
                            f"{record.joint_score:.17g}",
                            f"{candidate.return_bits:.17g}",
                            f"{candidate.height_bits:.17g}",
                            candidate.local_minima,
                            f"{candidate.local_load:.17g}",
                            f"{candidate.effective_ratio:.17g}",
                            word_to_text(candidate.word),
                        )
                    )


def write_summary_csv(path: Path, results: tuple[RowResult, ...]) -> None:
    """Write distribution summaries over all matched sliding windows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "length",
        "odd_steps",
        "seen",
        "eligible",
        "matched",
        "floor_q50",
        "floor_q90",
        "floor_q99",
        "floor_top",
        "green_q50",
        "green_q90",
        "green_q99",
        "green_top",
        "delay_q50",
        "delay_q90",
        "delay_q99",
        "delay_top",
        "return_q50",
        "return_q90",
        "return_q99",
        "return_top",
    )
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            writer.writerow(
                (
                    result.row[0],
                    result.row[1],
                    result.seen,
                    result.eligible,
                    result.matched,
                    f"{median(result.floor_profile):.17g}" if result.floor_profile else "nan",
                    f"{quantile(result.floor_profile, 0.9):.17g}",
                    f"{quantile(result.floor_profile, 0.99):.17g}",
                    f"{max(result.floor_profile):.17g}" if result.floor_profile else "nan",
                    f"{median(result.green_profile):.17g}" if result.green_profile else "nan",
                    f"{quantile(result.green_profile, 0.9):.17g}",
                    f"{quantile(result.green_profile, 0.99):.17g}",
                    f"{max(result.green_profile):.17g}" if result.green_profile else "nan",
                    f"{median(result.delay_profile):.17g}" if result.delay_profile else "nan",
                    f"{quantile(result.delay_profile, 0.9):.17g}",
                    f"{quantile(result.delay_profile, 0.99):.17g}",
                    f"{max(result.delay_profile):.17g}" if result.delay_profile else "nan",
                    f"{median(result.return_profile):.17g}" if result.return_profile else "nan",
                    f"{quantile(result.return_profile, 0.9):.17g}",
                    f"{quantile(result.return_profile, 0.99):.17g}",
                    f"{max(result.return_profile):.17g}" if result.return_profile else "nan",
                )
            )


def print_report(results: tuple[RowResult, ...]) -> None:
    """Print compact report."""
    print("# Supplied Green Frontier Probe")
    print()
    print(
        "| row | seen | eligible | matched | floor q50/q90/q99/top | "
        "Green q50/q90/q99/top | delay q50/q90/q99/top | return q50/q90/q99/top | "
        "frontier | top floor | top joint |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        top_floor = result.top_floor[0].candidate.ab_floor_ratio if result.top_floor else 0.0
        top_joint = result.top_joint[0].joint_score if result.top_joint else 0.0
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.seen} | "
            f"{result.eligible} | {result.matched} | "
            f"{profile_text(result.floor_profile)} | "
            f"{profile_text(result.green_profile)} | "
            f"{profile_text(result.delay_profile)} | "
            f"{profile_text(result.return_profile)} | "
            f"{len(result.frontier)} | "
            f"{top_floor:.6f} | {top_joint:.6f} |"
        )
    for result in results:
        print()
        print(f"## Row ({result.row[0]},{result.row[1]}) Top Joint")
        print()
        print("| rank | floor | green loss | delay | well dist | joint | Q | m | start |")
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(result.top_joint, start=1):
            candidate = record.candidate
            print(
                f"| {rank} | {candidate.ab_floor_ratio:.6f} | "
                f"{record.green_floor_loss_bits:.6f} | {record.mass_delay:.6f} | "
                f"{record.green_well_distance_fraction:.6f} | "
                f"{record.joint_score:.6f} | {candidate.return_bits:.3f} | "
                f"{candidate.local_minima} | {candidate.near_return.left_value} |"
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=2_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--min-floor", type=float)
    parser.add_argument("--max-green-loss", type=float)
    parser.add_argument("--max-delay", type=float)
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--top", type=int, default=40)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    args = parser.parse_args()
    validate_args(args)

    scans = tuple(args.scan or (BitScan(36, 42, samples=100_000),))
    rng = random.Random(args.seed)
    results = tuple(
        scan_row(
            scans,
            row=row,
            max_steps=args.max_steps,
            floor_bits=args.floor_bits,
            top=args.top,
            min_floor=args.min_floor,
            max_green_loss=args.max_green_loss,
            max_delay=args.max_delay,
            min_return_bits=args.min_return_bits,
            progress_every=args.progress_every,
            rng=rng,
        )
        for row in args.row
    )
    print_report(results)
    if args.csv is not None:
        write_csv(args.csv, results)
        print(f"\nwrote CSV: {args.csv}")
    if args.summary_csv is not None:
        write_summary_csv(args.summary_csv, results)
        print(f"wrote summary CSV: {args.summary_csv}")


if __name__ == "__main__":
    main()
