"""Probe floor-weighted Lorenz residuals in small AB Hamming neighborhoods."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import csv
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import LOG2_THREE
from collatz.cycles import (
    ab_counts,
    cycle_denominator,
    parity_vector_to_int,
    rho_vector,
    uniform_ab_parity_vector,
)
from tools.probe_candidate_lorenz_frontier import (
    RESIDUAL_TOLERANCE,
    LorenzRecord,
    low_rho_positions,
    record_low_counts,
    record_runs,
    score_word,
    selected_lorenz,
    tuple_delta,
)
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class NeighborhoodRecord:
    """One AB-neighborhood word scored against AB Lorenz products."""

    row: tuple[int, int]
    distance: int
    prefix_size: int
    residual: float
    word_int: int
    floor_ratio: float
    lorenz: float
    effective_support: float
    runs: tuple[int, int, int]
    run_delta: tuple[int, int, int]
    low_counts: tuple[int, int, int]
    low_count_delta: tuple[int, int, int]
    from_positions: tuple[int, ...]
    to_positions: tuple[int, ...]
    low_rho_positions: tuple[int, ...]
    weighted_loss_bits: float
    ab_deficit_depth: float
    ab_deficit_area: float
    ab_t10_step: int
    early_share_8: float
    transport_balance: float
    transport_gain: float
    transport_loss: float
    prefix_delta_min: int
    prefix_delta_max: int
    boost_steps: int
    delay_steps: int
    boost_area: float
    delay_area: float
    abs_arc_area: float
    signed_arc_area: float
    low_rho_displacement: tuple[int, ...]
    move_signature: str


def changed_positions(
    base: tuple[int, ...],
    word: tuple[int, ...],
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return one-to-zero and zero-to-one positions from base to word."""
    if len(base) != len(word):
        raise ValueError("words must have the same length")
    from_positions = []
    to_positions = []
    for index, (base_bit, word_bit) in enumerate(zip(base, word, strict=True)):
        if base_bit == word_bit:
            continue
        if base_bit == 1 and word_bit == 0:
            from_positions.append(index)
        elif base_bit == 0 and word_bit == 1:
            to_positions.append(index)
        else:  # pragma: no cover - bits are binary after construction.
            raise ValueError("unexpected non-binary transition")
    return tuple(from_positions), tuple(to_positions)


def relative_positions(positions: tuple[int, ...], *, root: int, length: int) -> tuple[int, ...]:
    """Return positions relative to a cyclic root."""
    return tuple(sorted((position - root) % length for position in positions))


def local_context(word: tuple[int, ...], position: int, *, radius: int) -> str:
    """Return a cyclic local bit context centered at position."""
    length = len(word)
    return "".join(str(word[(position + offset) % length]) for offset in range(-radius, radius + 1))


def move_signature(
    base: tuple[int, ...],
    *,
    from_positions: tuple[int, ...],
    to_positions: tuple[int, ...],
    root: int,
    radius: int,
) -> str:
    """Return a compact rooted local move signature."""
    length = len(base)
    from_parts = tuple(
        f"{(position - root) % length}:{local_context(base, position, radius=radius)}"
        for position in from_positions
    )
    to_parts = tuple(
        f"{(position - root) % length}:{local_context(base, position, radius=radius)}"
        for position in to_positions
    )
    return f"1->0[{','.join(from_parts)}];0->1[{','.join(to_parts)}]"


def rooted_one_potentials(word: tuple[int, ...], *, root: int) -> tuple[float, ...]:
    """Return AB-rooted direct contribution potential for a one at each position."""
    length = len(word)
    potentials = [0.0] * length
    log_product_before = 0.0
    for offset in range(length):
        position = (root + offset) % length
        one_log_product = log_product_before + LOG2_THREE - 1.0
        potentials[position] = 2.0 ** (-one_log_product)
        bit = word[position]
        log_product_before += (LOG2_THREE if bit else 0.0) - 1.0
    return tuple(potentials)


def transport_profile(
    *,
    potentials: tuple[float, ...],
    from_positions: tuple[int, ...],
    to_positions: tuple[int, ...],
    ab_weight: float,
) -> tuple[float, float, float]:
    """Return normalized direct transport balance, gain, and loss."""
    gain = sum(potentials[position] for position in to_positions) / ab_weight
    loss = sum(potentials[position] for position in from_positions) / ab_weight
    return gain - loss, gain, loss


def prefix_delta_levels(
    *,
    length: int,
    from_positions: tuple[int, ...],
    to_positions: tuple[int, ...],
    root: int,
) -> tuple[int, ...]:
    """Return rooted prefix one-count deltas after each step.

    The level is ``ones(word prefix) - ones(AB prefix)``. Negative levels are
    reciprocal-prefix boosts because the perturbed word has a lower prefix
    product than AB over that rooted arc.
    """
    from_set = set(from_positions)
    to_set = set(to_positions)
    level = 0
    levels = []
    for offset in range(length):
        position = (root + offset) % length
        if position in from_set:
            level -= 1
        if position in to_set:
            level += 1
        levels.append(level)
    return tuple(levels)


def arc_profile(levels: tuple[int, ...]) -> tuple[int, int, int, int, float, float, float, float]:
    """Return compact boost/delay profile from rooted prefix delta levels."""
    if not levels:
        raise ValueError("levels must not be empty")
    length = len(levels)
    boost_area_total = sum(-level for level in levels if level < 0)
    delay_area_total = sum(level for level in levels if level > 0)
    return (
        min(levels),
        max(levels),
        sum(level < 0 for level in levels),
        sum(level > 0 for level in levels),
        boost_area_total / length,
        delay_area_total / length,
        (boost_area_total + delay_area_total) / length,
        sum(levels) / length,
    )


def signed_cyclic_delta(value: int, target: int, length: int) -> int:
    """Return the shortest signed cyclic displacement from target to value."""
    delta = (value - target) % length
    if delta > length // 2:
        delta -= length
    return delta


def low_rho_displacement(
    word_positions: tuple[int, ...],
    ab_positions: tuple[int, ...],
    *,
    length: int,
) -> tuple[int, ...]:
    """Return rankwise signed displacement of low-rho positions from AB."""
    return tuple(
        signed_cyclic_delta(word_position, ab_position, length)
        for word_position, ab_position in zip(word_positions, ab_positions, strict=True)
    )


def ab_root_index(word: tuple[int, ...]) -> int:
    """Return the first minimum-rho index for an AB word."""
    rhos = rho_vector(word)
    return min(range(len(word)), key=lambda index: (rhos[index], index))


def generate_neighbors(base: tuple[int, ...], distance: int) -> tuple[tuple[int, ...], ...]:
    """Generate unique weight-preserving Hamming-distance neighbors of base."""
    if distance < 0 or distance % 2 != 0:
        raise ValueError("distance must be a non-negative even integer")
    if distance == 0:
        return (base,)
    swaps = distance // 2
    one_positions = tuple(index for index, bit in enumerate(base) if bit == 1)
    zero_positions = tuple(index for index, bit in enumerate(base) if bit == 0)
    if swaps > min(len(one_positions), len(zero_positions)):
        return ()
    seen: set[tuple[int, ...]] = set()
    for from_positions in combinations(one_positions, swaps):
        for to_positions in combinations(zero_positions, swaps):
            bits = list(base)
            for position in from_positions:
                bits[position] = 0
            for position in to_positions:
                bits[position] = 1
            word = tuple(bits)
            seen.add(word)
    return tuple(sorted(seen, key=parity_vector_to_int))


def score_neighborhood_word(
    *,
    row: tuple[int, int],
    ab_word: tuple[int, ...],
    ab_record: LorenzRecord,
    word: tuple[int, ...],
    distance: int,
    prefix_sizes: tuple[int, ...],
    root: int,
    context_radius: int,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_potentials: tuple[float, ...],
) -> tuple[NeighborhoodRecord, ...]:
    """Score one neighboring word for each requested Lorenz prefix."""
    if cycle_denominator(word) <= 0:
        return ()
    record = score_word(word, ab_word=ab_word, ab_weight=ab_weight)
    from_positions, to_positions = changed_positions(ab_word, word)
    transport_balance, transport_gain, transport_loss = transport_profile(
        potentials=ab_potentials,
        from_positions=from_positions,
        to_positions=to_positions,
        ab_weight=ab_weight,
    )
    prefix_profile = arc_profile(
        prefix_delta_levels(
            length=len(word),
            from_positions=from_positions,
            to_positions=to_positions,
            root=root,
        )
    )
    weighted_profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    relative_from = relative_positions(from_positions, root=root, length=len(word))
    relative_to = relative_positions(to_positions, root=root, length=len(word))
    signature = move_signature(
        ab_word,
        from_positions=from_positions,
        to_positions=to_positions,
        root=root,
        radius=context_radius,
    )
    runs = record_runs(record)
    low_counts = record_low_counts(record)
    return tuple(
        (
            word_low_positions := low_rho_positions(word, min(prefix_size, len(word))),
            ab_low_positions := low_rho_positions(ab_word, min(prefix_size, len(word))),
            NeighborhoodRecord(
                row=row,
                distance=distance,
                prefix_size=prefix_size,
                residual=record.floor_ratio * selected_lorenz(record, prefix_size)
                - selected_lorenz(ab_record, prefix_size),
                word_int=record.word_int,
                floor_ratio=record.floor_ratio,
                lorenz=selected_lorenz(record, prefix_size),
                effective_support=record.effective_support,
                runs=runs,
                run_delta=tuple_delta(runs, record_runs(ab_record)),
                low_counts=low_counts,
                low_count_delta=tuple_delta(low_counts, record_low_counts(ab_record)),
                from_positions=relative_from,
                to_positions=relative_to,
                low_rho_positions=word_low_positions,
                weighted_loss_bits=weighted_profile.weighted_loss_bits,
                ab_deficit_depth=weighted_profile.ab_deficit_depth,
                ab_deficit_area=weighted_profile.ab_deficit_area,
                ab_t10_step=weighted_profile.ab_q10_step,
                early_share_8=weighted_profile.early_share_8,
                transport_balance=transport_balance,
                transport_gain=transport_gain,
                transport_loss=transport_loss,
                prefix_delta_min=prefix_profile[0],
                prefix_delta_max=prefix_profile[1],
                boost_steps=prefix_profile[2],
                delay_steps=prefix_profile[3],
                boost_area=prefix_profile[4],
                delay_area=prefix_profile[5],
                abs_arc_area=prefix_profile[6],
                signed_arc_area=prefix_profile[7],
                low_rho_displacement=low_rho_displacement(
                    word_low_positions,
                    ab_low_positions,
                    length=len(word),
                ),
                move_signature=signature,
            ),
        )
        [-1]
        for prefix_size in prefix_sizes
    )


def neighborhood_records(
    *,
    row: tuple[int, int],
    distances: tuple[int, ...],
    prefix_sizes: tuple[int, ...],
    context_radius: int,
    progress: bool = False,
) -> tuple[NeighborhoodRecord, ...]:
    """Return all scored AB-neighborhood records."""
    ab_word = uniform_ab_parity_vector(*row)
    if cycle_denominator(ab_word) <= 0:
        raise ValueError(f"row {row} has non-positive cycle denominator")
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_record = score_word(ab_word, ab_word=ab_word, ab_weight=ab_weight)
    root = ab_root_index(ab_word)
    ab_potentials = rooted_one_potentials(ab_word, root=root)
    per_distance = {distance: generate_neighbors(ab_word, distance) for distance in distances}
    total = sum(len(words) for words in per_distance.values())
    seen = 0
    records: list[NeighborhoodRecord] = []
    for distance, words in per_distance.items():
        for word in words:
            records.extend(
                score_neighborhood_word(
                    row=row,
                    ab_word=ab_word,
                    ab_record=ab_record,
                    word=word,
                    distance=distance,
                    prefix_sizes=prefix_sizes,
                    root=root,
                    context_radius=context_radius,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                    ab_potentials=ab_potentials,
                )
            )
            seen += 1
            if progress and total and seen % max(1, total // 20) == 0:
                print(f"progress={100 * seen / total:.1f}% row={row} seen={seen}/{total}")
    if progress:
        print(f"progress=100.0% row={row} seen={seen}/{total}")
    return tuple(records)


def group_records(
    records: Iterable[NeighborhoodRecord],
    *,
    row: tuple[int, int],
    distance: int,
    prefix_size: int,
) -> tuple[NeighborhoodRecord, ...]:
    """Return records in one row/distance/prefix group."""
    return tuple(
        record
        for record in records
        if record.row == row and record.distance == distance and record.prefix_size == prefix_size
    )


def print_report(
    *,
    rows: tuple[tuple[int, int], ...],
    distances: tuple[int, ...],
    prefix_sizes: tuple[int, ...],
    records: tuple[NeighborhoodRecord, ...],
    top: int,
) -> None:
    """Print a Markdown report for the AB-neighborhood probe."""
    print("# AB Lorenz Neighborhood Probe")
    print()
    print(f"rows: {rows}")
    print(f"distances: {distances}")
    print(f"prefix sizes: {prefix_sizes}")
    print(f"records: {len(records)}")
    print()
    print(
        "| row | distance | k | count | positive | max residual | max word | "
        "max floor | max L_k | max loss | max deficit area | max transport | "
        "max boost area | max signed arc | max run delta | max low-count delta |"
    )
    print(
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
        "---:|---|---|"
    )
    for row in rows:
        for distance in distances:
            for prefix_size in prefix_sizes:
                group = group_records(records, row=row, distance=distance, prefix_size=prefix_size)
                positive = tuple(record for record in group if record.residual > RESIDUAL_TOLERANCE)
                if group:
                    best = max(group, key=lambda record: record.residual)
                    print(
                        f"| ({row[0]},{row[1]}) | {distance} | {prefix_size} | "
                        f"{len(group)} | {len(positive)} | {best.residual:.6g} | "
                        f"{best.word_int} | {best.floor_ratio:.6g} | {best.lorenz:.6g} | "
                        f"{best.weighted_loss_bits:.4g} | {best.ab_deficit_area:.4g} | "
                        f"{best.transport_balance:.4g} | {best.boost_area:.4g} | "
                        f"{best.signed_arc_area:.4g} | {best.run_delta} | "
                        f"{best.low_count_delta} |"
                    )
                else:
                    print(
                        f"| ({row[0]},{row[1]}) | {distance} | {prefix_size} | "
                        "0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | - | - |"
                    )
    print()
    print("## AB Block Counts")
    print()
    print("| row | A blocks | B blocks |")
    print("|---:|---:|---:|")
    for row in rows:
        a_count, b_count = ab_counts(*row)
        print(f"| ({row[0]},{row[1]}) | {a_count} | {b_count} |")
    print()
    print("## Top Positive Residuals")
    for row in rows:
        print()
        print(f"### Row ({row[0]},{row[1]})")
        for prefix_size in prefix_sizes:
            positive = sorted(
                (
                    record
                    for record in records
                    if record.row == row
                    and record.prefix_size == prefix_size
                    and record.residual > RESIDUAL_TOLERANCE
                ),
                key=lambda record: record.residual,
                reverse=True,
            )[:top]
            print()
            print(f"#### k={prefix_size}")
            if not positive:
                print()
                print("No positive residuals.")
                continue
            print()
            print(
                "| rank | distance | residual | word int | floor | L_k | eff | "
                "loss | deficit area | T10 | transport | boost area | signed arc | "
                "low disp | run delta | low-count delta | from | to | low-rho positions | "
                "signature |"
            )
            print(
                "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
                "---:|---:|---|---|---|---|---|---|---|"
            )
            for rank, record in enumerate(positive, start=1):
                print(
                    f"| {rank} | {record.distance} | {record.residual:.6g} | "
                    f"{record.word_int} | {record.floor_ratio:.6g} | {record.lorenz:.6g} | "
                    f"{record.effective_support:.4g} | {record.weighted_loss_bits:.4g} | "
                    f"{record.ab_deficit_area:.4g} | {record.ab_t10_step} | "
                    f"{record.transport_balance:.4g} | {record.boost_area:.4g} | "
                    f"{record.signed_arc_area:.4g} | {record.low_rho_displacement} | "
                    f"{record.run_delta} | {record.low_count_delta} | "
                    f"{record.from_positions} | {record.to_positions} | "
                    f"{record.low_rho_positions} | "
                    f"`{record.move_signature}` |"
                )


def write_csv(path: Path, records: tuple[NeighborhoodRecord, ...]) -> None:
    """Write all neighborhood records as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "row_n",
                "row_u",
                "distance",
                "prefix_size",
                "residual",
                "word_int",
                "floor_ratio",
                "lorenz",
                "effective_support",
                "runs",
                "run_delta",
                "low_counts",
                "low_count_delta",
                "from_positions",
                "to_positions",
                "low_rho_positions",
                "weighted_loss_bits",
                "ab_deficit_depth",
                "ab_deficit_area",
                "ab_t10_step",
                "early_share_8",
                "transport_balance",
                "transport_gain",
                "transport_loss",
                "prefix_delta_min",
                "prefix_delta_max",
                "boost_steps",
                "delay_steps",
                "boost_area",
                "delay_area",
                "abs_arc_area",
                "signed_arc_area",
                "low_rho_displacement",
                "move_signature",
            ),
        )
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "row_n": record.row[0],
                    "row_u": record.row[1],
                    "distance": record.distance,
                    "prefix_size": record.prefix_size,
                    "residual": f"{record.residual:.17g}",
                    "word_int": record.word_int,
                    "floor_ratio": f"{record.floor_ratio:.17g}",
                    "lorenz": f"{record.lorenz:.17g}",
                    "effective_support": f"{record.effective_support:.17g}",
                    "runs": record.runs,
                    "run_delta": record.run_delta,
                    "low_counts": record.low_counts,
                    "low_count_delta": record.low_count_delta,
                    "from_positions": record.from_positions,
                    "to_positions": record.to_positions,
                    "low_rho_positions": record.low_rho_positions,
                    "weighted_loss_bits": f"{record.weighted_loss_bits:.17g}",
                    "ab_deficit_depth": f"{record.ab_deficit_depth:.17g}",
                    "ab_deficit_area": f"{record.ab_deficit_area:.17g}",
                    "ab_t10_step": record.ab_t10_step,
                    "early_share_8": f"{record.early_share_8:.17g}",
                    "transport_balance": f"{record.transport_balance:.17g}",
                    "transport_gain": f"{record.transport_gain:.17g}",
                    "transport_loss": f"{record.transport_loss:.17g}",
                    "prefix_delta_min": record.prefix_delta_min,
                    "prefix_delta_max": record.prefix_delta_max,
                    "boost_steps": record.boost_steps,
                    "delay_steps": record.delay_steps,
                    "boost_area": f"{record.boost_area:.17g}",
                    "delay_area": f"{record.delay_area:.17g}",
                    "abs_arc_area": f"{record.abs_arc_area:.17g}",
                    "signed_arc_area": f"{record.signed_arc_area:.17g}",
                    "low_rho_displacement": record.low_rho_displacement,
                    "move_signature": record.move_signature,
                }
            )


def run_probe(
    *,
    rows: tuple[tuple[int, int], ...],
    distances: tuple[int, ...],
    prefix_sizes: tuple[int, ...],
    context_radius: int,
    top: int,
    output: Path | None,
    csv_output: Path | None,
    progress: bool,
) -> tuple[NeighborhoodRecord, ...]:
    """Run the AB-neighborhood probe."""
    all_records = []
    for row in rows:
        all_records.extend(
            neighborhood_records(
                row=row,
                distances=distances,
                prefix_sizes=prefix_sizes,
                context_radius=context_radius,
                progress=progress,
            )
        )
    records = tuple(all_records)
    if csv_output is not None:
        write_csv(csv_output, records)
    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                rows=rows,
                distances=distances,
                prefix_sizes=prefix_sizes,
                records=records,
                top=top,
            )
    else:
        print_report(
            rows=rows,
            distances=distances,
            prefix_sizes=prefix_sizes,
            records=records,
            top=top,
        )
    return records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, action="append", required=True)
    parser.add_argument("--distance", type=int, action="append", default=None)
    parser.add_argument("--prefix-size", type=int, action="append", default=None)
    parser.add_argument("--context-radius", type=int, default=2)
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument("--progress", action="store_true")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--csv-output", type=Path)
    args = parser.parse_args()
    distances = tuple(args.distance or (0, 2, 4))
    prefix_sizes = tuple(args.prefix_size or (1, 2, 3, 5, 8))
    if any(distance < 0 or distance % 2 != 0 for distance in distances):
        raise SystemExit("--distance values must be non-negative even integers")
    if any(prefix_size <= 0 for prefix_size in prefix_sizes):
        raise SystemExit("--prefix-size values must be positive")
    if args.context_radius < 0:
        raise SystemExit("--context-radius must be non-negative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    run_probe(
        rows=tuple(args.row),
        distances=distances,
        prefix_sizes=prefix_sizes,
        context_radius=args.context_radius,
        top=args.top,
        output=args.output,
        csv_output=args.csv_output,
        progress=args.progress,
    )


if __name__ == "__main__":
    main()
