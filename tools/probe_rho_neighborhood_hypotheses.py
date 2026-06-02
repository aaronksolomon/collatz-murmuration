"""Compare neighborhood hypotheses for high-rho diffuse-cone structure."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    boundary_run_pairs,
    canonical_parity_vector,
    cyclic_rotations,
    min_rho,
    uniform_ab_parity_vector,
)
from tools.probe_floor_cokernel import exact_necklaces, parse_row
from tools.probe_rho_bridge_frontier import (
    ab_swap_shell_necklaces,
    adjacent_swap_neighbors,
    block_term_shares,
    record_for_word,
    sampled_necklaces,
)
from tools.probe_rho_divisibility_tree import records_for_row


@dataclass(frozen=True)
class NeighborhoodRecord:
    """One word with high-rho target, structural metrics, and neighborhood features."""

    word: tuple[int, ...]
    r_ratio: float
    high_r: bool
    block_eff_ratio: float
    block_entropy: float
    block_top1_scaled: float
    block_top2_scaled: float
    ab_swap_distance: float
    cyclic_discrepancy: int
    max_one_run: int
    max_zero_run: int
    ascent_depth: int | None
    greedy_ascent_depth: int | None
    greedy_terminal_ratio: float | None
    greedy_terminal_is_ab: bool | None


@dataclass(frozen=True)
class ShellSummary:
    """Summary of high-R diffuse constants in one shell source."""

    label: str
    count: int
    high_count: int
    eff_ratio: str
    entropy: str
    top1_scaled: str
    top2_scaled: str
    max_shell_distance: str


def entropy(shares: tuple[float, ...]) -> float:
    """Return normalized entropy."""
    if len(shares) <= 1:
        return 0.0
    import math

    return -sum(share * math.log(share) for share in shares if share > 0) / math.log(len(shares))


def min_cyclic_hamming(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Return minimum cyclic Hamming distance."""
    return min(
        sum(a != b for a, b in zip(left, rotation, strict=True))
        for rotation in cyclic_rotations(right)
    )


def cyclic_interval_discrepancy(word: tuple[int, ...]) -> int:
    """Return max spread of one-counts over equal-length cyclic intervals."""
    length = len(word)
    doubled = word + word
    prefix = [0]
    for bit in doubled:
        prefix.append(prefix[-1] + bit)
    worst = 0
    for width in range(1, length):
        counts = [prefix[start + width] - prefix[start] for start in range(length)]
        worst = max(worst, max(counts) - min(counts))
    return worst


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return max cyclic run length for one bit."""
    best = 0
    current = 0
    for value in word + word:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def make_record(
    word: tuple[int, ...],
    *,
    ab_word: tuple[int, ...],
    ab_min_rho: int,
    threshold: float,
    ascent_depth: int | None,
    greedy_ascent: tuple[int, tuple[int, ...], int] | None,
) -> NeighborhoodRecord:
    """Build one neighborhood record."""
    bridge = record_for_word(word, ab_min_rho=ab_min_rho)
    shares = block_term_shares(word)
    m = len(boundary_run_pairs(word))
    greedy_depth = None
    greedy_terminal_ratio = None
    greedy_terminal_is_ab = None
    if greedy_ascent is not None:
        greedy_depth, terminal_word, terminal_rho = greedy_ascent
        greedy_terminal_ratio = terminal_rho / ab_min_rho
        greedy_terminal_is_ab = terminal_word == ab_word
    return NeighborhoodRecord(
        word=word,
        r_ratio=bridge.min_rho_ratio,
        high_r=bridge.min_rho_ratio >= threshold,
        block_eff_ratio=bridge.effective_block_terms / m,
        block_entropy=entropy(shares),
        block_top1_scaled=m * bridge.largest_block_term_share,
        block_top2_scaled=m * bridge.top_two_block_term_share,
        ab_swap_distance=min_cyclic_hamming(word, ab_word) / 2,
        cyclic_discrepancy=cyclic_interval_discrepancy(word),
        max_one_run=max_run(word, 1),
        max_zero_run=max_run(word, 0),
        ascent_depth=ascent_depth,
        greedy_ascent_depth=greedy_depth,
        greedy_terminal_ratio=greedy_terminal_ratio,
        greedy_terminal_is_ab=greedy_terminal_is_ab,
    )


def precision_recall(
    records: list[NeighborhoodRecord],
    selected: list[bool],
) -> tuple[float, float]:
    """Return precision and recall for high-R classification."""
    true_positive = sum(
        record.high_r and keep
        for record, keep in zip(records, selected, strict=True)
    )
    predicted = sum(selected)
    actual = sum(record.high_r for record in records)
    precision = true_positive / predicted if predicted else 0.0
    recall = true_positive / actual if actual else 0.0
    return precision, recall


def best_gate(
    records: list[NeighborhoodRecord],
    *,
    base_selected: list[bool],
    feature: str,
    direction: str,
) -> tuple[float, float, float, int]:
    """Return best one-threshold gate layered over base selection."""
    values = sorted({float(getattr(record, feature)) for record in records})
    thresholds = [(left + right) / 2 for left, right in zip(values, values[1:])]
    best = (0.0, 0.0, 0.0, 0)
    for threshold in thresholds:
        if direction == "<=":
            selected = [
                keep and float(getattr(record, feature)) <= threshold
                for record, keep in zip(records, base_selected, strict=True)
            ]
        elif direction == ">":
            selected = [
                keep and float(getattr(record, feature)) > threshold
                for record, keep in zip(records, base_selected, strict=True)
            ]
        else:
            raise ValueError("direction must be <= or >")
        precision, recall = precision_recall(records, selected)
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        if f1 > best[2]:
            best = (precision, recall, f1, threshold)
    return best


def print_hypothesis_report(records: list[NeighborhoodRecord]) -> None:
    """Print side-by-side neighborhood hypothesis report."""
    base_selected = [
        record.block_eff_ratio > 0.85 and record.block_top2_scaled <= 3.4
        for record in records
    ]
    base_precision, base_recall = precision_recall(records, base_selected)
    print()
    print("## Neighborhood Hypotheses")
    print()
    print(f"records={len(records)}, high_R={sum(record.high_r for record in records)}")
    print(
        "base diffuse gate: "
        f"precision={base_precision:.3f}, recall={base_recall:.3f}, "
        f"selected={sum(base_selected)}"
    )
    print()
    print("| hypothesis | feature | direction | threshold | precision | recall | F1 |")
    print("|---|---|---:|---:|---:|---:|---:|")
    specs = [
        ("AB shell", "ab_swap_distance", "<="),
        ("Christoffel proxy", "cyclic_discrepancy", "<="),
        ("run proxy", "max_one_run", "<="),
        ("run proxy", "max_zero_run", "<="),
    ]
    if any(record.ascent_depth is not None for record in records):
        specs.append(("local ascent", "ascent_depth", "<="))
    if any(record.greedy_ascent_depth is not None for record in records):
        specs.append(("greedy ascent", "greedy_ascent_depth", "<="))
    for label, feature, direction in specs:
        usable = [record for record in records if getattr(record, feature) is not None]
        if len(usable) != len(records):
            selected = [
                record in usable and keep
                for record, keep in zip(records, base_selected, strict=True)
            ]
            precision, recall = precision_recall(records, selected)
            f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
            print(
                f"| {label} | `{feature}` | present | - | "
                f"{precision:.3f} | {recall:.3f} | {f1:.3f} |"
            )
            continue
        precision, recall, f1, threshold = best_gate(
            records,
            base_selected=base_selected,
            feature=feature,
            direction=direction,
        )
        print(
            f"| {label} | `{feature}` | {direction} | {threshold:.3g} | "
            f"{precision:.3f} | {recall:.3f} | {f1:.3f} |"
        )


def summarize_feature(records: list[NeighborhoodRecord], feature: str) -> str:
    """Return low/median/high summary for high-R records."""
    values = sorted(
        float(value)
        for record in records
        if record.high_r and (value := getattr(record, feature)) is not None
    )
    if not values:
        return "-"
    return f"{values[0]:.3g}/{median(values):.3g}/{values[-1]:.3g}"


def print_high_r_summary(records: list[NeighborhoodRecord]) -> None:
    """Print high-R feature ranges."""
    print()
    print("## High-R Feature Ranges")
    print()
    print("| feature | min/median/max among high-R |")
    print("|---|---:|")
    for feature in (
        "block_eff_ratio",
        "block_entropy",
        "block_top1_scaled",
        "block_top2_scaled",
        "ab_swap_distance",
        "cyclic_discrepancy",
        "max_one_run",
        "max_zero_run",
        "greedy_ascent_depth",
        "greedy_terminal_ratio",
    ):
        print(f"| `{feature}` | {summarize_feature(records, feature)} |")

    terminals = [
        record.greedy_terminal_is_ab
        for record in records
        if record.high_r and record.greedy_terminal_is_ab is not None
    ]
    if terminals:
        print(
            f"| `greedy_terminal_is_ab` | {sum(terminals)}/{len(terminals)} high-R true |"
        )


def shell_summary(label: str, records: list[NeighborhoodRecord]) -> ShellSummary:
    """Return high-R summary for one source."""
    return ShellSummary(
        label=label,
        count=len(records),
        high_count=sum(record.high_r for record in records),
        eff_ratio=summarize_feature(records, "block_eff_ratio"),
        entropy=summarize_feature(records, "block_entropy"),
        top1_scaled=summarize_feature(records, "block_top1_scaled"),
        top2_scaled=summarize_feature(records, "block_top2_scaled"),
        max_shell_distance=summarize_feature(records, "ab_swap_distance"),
    )


def print_shell_summaries(summaries: list[ShellSummary]) -> None:
    """Print shell/row progression summaries."""
    print()
    print("## Progression Summary")
    print()
    print(
        "| source | count | high-R | eff/m | entropy | top1 scaled | "
        "top2 scaled | AB distance |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| {summary.label} | {summary.count} | {summary.high_count} | "
            f"{summary.eff_ratio} | {summary.entropy} | {summary.top1_scaled} | "
            f"{summary.top2_scaled} | {summary.max_shell_distance} |"
        )


def print_distance_bucket_summary(records: list[NeighborhoodRecord]) -> None:
    """Print summaries by observed AB swap distance."""
    summaries = []
    for distance in sorted({record.ab_swap_distance for record in records}):
        bucket = [record for record in records if record.ab_swap_distance <= distance]
        summaries.append(shell_summary(f"distance<={distance:g}", bucket))
    print_shell_summaries(summaries)


def summarize_values(values: list[float], *, digits: int = 3) -> str:
    """Return min/median/max summary for values."""
    if not values:
        return "-"
    return f"{min(values):.{digits}f}/{median(values):.{digits}f}/{max(values):.{digits}f}"


def ascent_coordinate(record: NeighborhoodRecord, feature: str) -> int | None:
    """Return requested ascent coordinate."""
    value = getattr(record, feature)
    return None if value is None else int(value)


def print_ascent_layer_report(records: list[NeighborhoodRecord]) -> None:
    """Print high-R diffuse constants by exact or greedy ascent layer."""
    feature = None
    if any(record.ascent_depth is not None for record in records):
        feature = "ascent_depth"
    elif any(record.greedy_ascent_depth is not None for record in records):
        feature = "greedy_ascent_depth"
    if feature is None:
        return

    depths = sorted(
        {
            depth
            for record in records
            if (depth := ascent_coordinate(record, feature)) is not None
        }
    )
    print()
    print("## Ascent Layer Filter")
    print()
    print(f"coordinate: `{feature}`")
    print()
    print(
        "| depth <= d | selected | high-R | min eff/m | min entropy | "
        "max top2 scaled | R range |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|")
    for depth in depths:
        selected = [
            record
            for record in records
            if (record_depth := ascent_coordinate(record, feature)) is not None
            and record_depth <= depth
        ]
        high = [record for record in selected if record.high_r]
        if high:
            min_eff = f"{min(record.block_eff_ratio for record in high):.3f}"
            min_entropy = f"{min(record.block_entropy for record in high):.3f}"
            max_top2 = f"{max(record.block_top2_scaled for record in high):.3f}"
            r_range = summarize_values([record.r_ratio for record in high], digits=3)
        else:
            min_eff = "-"
            min_entropy = "-"
            max_top2 = "-"
            r_range = "-"
        print(
            f"| {depth} | {len(selected)} | {len(high)} | {min_eff} | "
            f"{min_entropy} | {max_top2} | {r_range} |"
        )


def print_high_r_greedy_report(
    records: list[NeighborhoodRecord],
    *,
    ab_word: tuple[int, ...],
    ab_min_rho: int,
    max_steps: int,
) -> None:
    """Print greedy ascent diagnostics for high-R records only."""
    high = [record for record in records if record.high_r]
    if not high:
        return

    greedy_cache: dict[tuple[int, ...], tuple[int, tuple[int, ...], int]] = {}
    rho_cache = {ab_word: ab_min_rho}
    ascents = [
        greedy_ascent(
            record.word,
            max_steps=max_steps,
            cache=greedy_cache,
            rho_cache=rho_cache,
        )
        for record in high
    ]
    depths = [float(depth) for depth, _, _ in ascents]
    terminal_ratios = [terminal_rho / ab_min_rho for _, _, terminal_rho in ascents]
    terminal_ab = sum(terminal_word == ab_word for _, terminal_word, _ in ascents)
    capped = sum(
        depth >= max_steps and terminal_word != ab_word
        for depth, terminal_word, _ in ascents
    )
    print()
    print("## High-R Greedy Ascent")
    print()
    print(f"high-R records: {len(high)}")
    print(f"step cap: {max_steps}")
    print(f"terminal AB: {terminal_ab}/{len(high)}")
    print(f"possibly capped away from AB: {capped}/{len(high)}")
    print(f"depth range: {summarize_values(depths, digits=1)}")
    print(f"terminal R range: {summarize_values(terminal_ratios, digits=3)}")


def defect_signature(word: tuple[int, ...], ab_word: tuple[int, ...]) -> tuple[int, int, int]:
    """Return coarse defect signature relative to the closest AB rotation."""
    best_rotation = min(
        cyclic_rotations(ab_word),
        key=lambda rotation: sum(a != b for a, b in zip(word, rotation, strict=True)),
    )
    mismatches = tuple(
        index
        for index, (a, b) in enumerate(zip(word, best_rotation, strict=True))
        if a != b
    )
    if not mismatches:
        return (0, 0, 0)
    gaps = []
    for left, right in zip(mismatches, (*mismatches[1:], mismatches[0] + len(word)), strict=True):
        gaps.append(right - left)
    return (len(mismatches) // 2, min(gaps), max(gaps))


def greedy_ascent(
    word: tuple[int, ...],
    *,
    max_steps: int,
    cache: dict[tuple[int, ...], tuple[int, tuple[int, ...], int]],
    rho_cache: dict[tuple[int, ...], int],
) -> tuple[int, tuple[int, ...], int]:
    """Follow steepest adjacent rho ascent until no improvement or step cap."""
    if word in cache:
        return cache[word]

    def cached_min_rho(candidate: tuple[int, ...]) -> int:
        value = rho_cache.get(candidate)
        if value is None:
            value = min_rho(candidate)
            rho_cache[candidate] = value
        return value

    path: list[tuple[int, ...]] = []
    current = word
    current_rho = cached_min_rho(current)
    for step in range(max_steps + 1):
        path.append(current)
        neighbors = adjacent_swap_neighbors(current)
        best_word = current
        best_rho = current_rho
        for neighbor in neighbors:
            neighbor_rho = cached_min_rho(neighbor)
            if neighbor_rho > best_rho or (neighbor_rho == best_rho and neighbor < best_word):
                best_word = neighbor
                best_rho = neighbor_rho
        if best_word == current or step == max_steps:
            result = (step, current, current_rho)
            break
        current = best_word
        current_rho = best_rho

    terminal_depth, terminal_word, terminal_rho = result
    for index, seen_word in enumerate(path):
        cache.setdefault(
            seen_word,
            (terminal_depth - index, terminal_word, terminal_rho),
        )
    return cache[word]


def print_defect_pattern_summary(
    records: list[NeighborhoodRecord],
    ab_word: tuple[int, ...],
) -> None:
    """Print worst high-R diffuse constants by coarse defect signature."""
    groups: dict[tuple[int, int, int], list[NeighborhoodRecord]] = {}
    for record in records:
        if not record.high_r:
            continue
        groups.setdefault(defect_signature(record.word, ab_word), []).append(record)
    print()
    print("## Defect Pattern Summary")
    print()
    print("| signature (swaps,min gap,max gap) | count | min eff/m | max top2 scaled |")
    print("|---|---:|---:|---:|")
    for signature, group in sorted(
        groups.items(),
        key=lambda item: max(record.block_top2_scaled for record in item[1]),
        reverse=True,
    )[:12]:
        print(
            f"| `{signature}` | {len(group)} | "
            f"{min(record.block_eff_ratio for record in group):.3f} | "
            f"{max(record.block_top2_scaled for record in group):.3f} |"
        )


def build_records(
    row: tuple[int, int],
    *,
    samples: int,
    seed: int,
    ab_shell_radius: int,
    threshold: float,
    exact_depth: bool,
    greedy_depth: bool,
    greedy_max_steps: int,
) -> list[NeighborhoodRecord]:
    """Build records for one row/source."""
    length, odd_steps = row
    rng = random.Random(seed)
    if ab_shell_radius >= 0:
        words = ab_swap_shell_necklaces(
            length,
            odd_steps,
            radius=ab_shell_radius,
            samples=samples,
            rng=rng,
        )
    elif samples:
        words = sampled_necklaces(length, odd_steps, samples=samples, rng=rng)
    else:
        words = exact_necklaces(length, odd_steps, primitive_only=False)

    depths = {}
    if exact_depth:
        depths = {
            record.word: record.monotone_depth_to_top
            for record in records_for_row(length, odd_steps, primitive_only=False)
        }

    ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
    ab_min_rho = min_rho(ab_word)
    greedy_cache: dict[tuple[int, ...], tuple[int, tuple[int, ...], int]] = {}
    rho_cache = {ab_word: ab_min_rho}
    return [
        make_record(
            word,
            ab_word=ab_word,
            ab_min_rho=ab_min_rho,
            threshold=threshold,
            ascent_depth=depths.get(word),
            greedy_ascent=(
                greedy_ascent(
                    word,
                    max_steps=greedy_max_steps,
                    cache=greedy_cache,
                    rho_cache=rho_cache,
                )
                if greedy_depth
                else None
            ),
        )
        for word in words
    ]


def main() -> None:
    """Run neighborhood hypothesis probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(40, 25))
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260531)
    parser.add_argument("--ab-shell-radius", type=int, default=-1)
    parser.add_argument("--threshold", type=float, default=0.9)
    parser.add_argument("--exact-depth", action="store_true")
    parser.add_argument(
        "--greedy-depth",
        action="store_true",
        help="Approximate ascent depth by steepest adjacent rho ascent.",
    )
    parser.add_argument("--greedy-max-steps", type=int, default=200)
    parser.add_argument(
        "--shell-progression",
        action="store_true",
        help="Compare shells from radius 0 through --ab-shell-radius.",
    )
    parser.add_argument(
        "--defect-summary",
        action="store_true",
        help="Group high-R words by coarse defect signature relative to AB.",
    )
    parser.add_argument(
        "--ascent-layer-report",
        action="store_true",
        help="Summarize high-R constants cumulatively by exact/greedy ascent depth.",
    )
    parser.add_argument(
        "--high-r-greedy-report",
        action="store_true",
        help="Run greedy ascent only on high-R records after the main report.",
    )
    args = parser.parse_args()

    if args.shell_progression:
        records = build_records(
            args.row,
            samples=args.samples,
            seed=args.seed,
            ab_shell_radius=args.ab_shell_radius,
            threshold=args.threshold,
            exact_depth=False,
            greedy_depth=args.greedy_depth,
            greedy_max_steps=args.greedy_max_steps,
        )
        print(
            f"# Rho Neighborhood Shell Progression: row={args.row}, "
            f"threshold={args.threshold}"
        )
        print_distance_bucket_summary(records)
        return

    records = build_records(
        args.row,
        samples=args.samples,
        seed=args.seed,
        ab_shell_radius=args.ab_shell_radius,
        threshold=args.threshold,
        exact_depth=args.exact_depth,
        greedy_depth=args.greedy_depth,
        greedy_max_steps=args.greedy_max_steps,
    )
    print(
        f"# Rho Neighborhood Hypothesis Probe: row={args.row}, "
        f"count={len(records)}, threshold={args.threshold}"
    )
    print_hypothesis_report(records)
    print_high_r_summary(records)
    if args.ascent_layer_report:
        print_ascent_layer_report(records)
    if args.high_r_greedy_report:
        length, odd_steps = args.row
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
        print_high_r_greedy_report(
            records,
            ab_word=ab_word,
            ab_min_rho=min_rho(ab_word),
            max_steps=args.greedy_max_steps,
        )
    if args.defect_summary:
        length, odd_steps = args.row
        ab_word = canonical_parity_vector(uniform_ab_parity_vector(length, odd_steps))
        print_defect_pattern_summary(records, ab_word)


if __name__ == "__main__":
    main()
