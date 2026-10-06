"""Survey integer Collatz excursions for numerically near-closing windows."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from math import ceil, log2
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import (
    PairwiseNearReturn,
    accelerated_integer_excursion,
    centered_log_walk_range,
    closest_pairwise_near_return,
    minimum_reciprocal_prefix_weight,
    parity_window,
)
from collatz.cycles import (
    boundary_run_pairs,
    cycle_denominator,
    has_consecutive_zeros,
    max_one_run_length,
    one_count,
    uniform_ab_parity_vector,
)


@dataclass(frozen=True)
class BitScan:
    """One exhaustive or sampled starting-value bit range."""

    min_bits: int
    max_bits: int
    samples: int | None = None


@dataclass(frozen=True)
class NearReturnSummary:
    """Survey row for one near-return window."""

    seed: int
    excursion_steps: int
    returned_below_floor: bool
    near_return: PairwiseNearReturn
    word: tuple[int, ...]
    ab_floor_ratio: float | None
    ab_hamming_distance: int | None

    @property
    def odd_steps(self) -> int:
        return one_count(self.word)

    @property
    def denominator(self) -> int:
        return cycle_denominator(self.word)


@dataclass(frozen=True)
class SurveyConfig:
    """Runtime options shared with serial and process-worker scans."""

    max_steps: int
    min_separation: int
    top: int
    rank_by: str
    positive_denominator_only: bool
    target_rows: tuple[tuple[int, int], ...]
    floor_bits: int | None


@dataclass
class RowProfile:
    """Distribution samples kept for one targeted row survey."""

    target_row_eligible_seeds: int
    ab_floor_ratios: list[float]
    relative_distances: list[float]


def parse_bit_scan(text: str) -> BitScan:
    """Parse ``MIN:MAX`` or ``MIN:MAX:SAMPLES`` bit-scan arguments."""
    fields = text.split(":")
    if len(fields) not in {2, 3}:
        raise argparse.ArgumentTypeError("bit scans must have form MIN:MAX[:SAMPLES]")
    try:
        min_bits, max_bits = (int(fields[0]), int(fields[1]))
        samples = int(fields[2]) if len(fields) == 3 else None
    except ValueError as exc:
        raise argparse.ArgumentTypeError("bit scan values must be integers") from exc
    if min_bits < 1 or max_bits < min_bits:
        raise argparse.ArgumentTypeError("bit scan requires 1 <= MIN <= MAX")
    if samples is not None and samples <= 0:
        raise argparse.ArgumentTypeError("sample count must be positive")
    return BitScan(min_bits=min_bits, max_bits=max_bits, samples=samples)


def parse_row(text: str) -> tuple[int, int]:
    """Parse one target row written as ``N,U``."""
    try:
        length_text, odd_steps_text = text.split(",", maxsplit=1)
        length, odd_steps = int(length_text), int(odd_steps_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form N,U") from exc
    if length <= 0 or not 0 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("rows require N > 0 and 0 <= U <= N")
    return length, odd_steps


def hamming_distance_to_ab(word: tuple[int, ...]) -> tuple[float | None, int | None]:
    """Return same-row AB floor ratio and best rotation Hamming distance."""
    if cycle_denominator(word) <= 0:
        return None, None
    try:
        ab_word = uniform_ab_parity_vector(len(word), one_count(word))
    except ValueError:
        return None, None

    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    word_weight = minimum_reciprocal_prefix_weight(word)
    distances = []
    for shift in range(len(ab_word)):
        rotated = ab_word[shift:] + ab_word[:shift]
        distances.append(sum(bit != ab_bit for bit, ab_bit in zip(word, rotated, strict=True)))
    return word_weight / ab_weight, min(distances)


def structure_label(word: tuple[int, ...]) -> str:
    """Return the coarse AB-boundary class of a parity window."""
    if has_consecutive_zeros(word):
        return "has_00"
    if max_one_run_length(word) > 2:
        return "long_1_run"
    return "AB_band"


def seeds_for_scan(scan: BitScan, *, odd_only: bool, rng: random.Random) -> list[int] | range:
    lower = 1 << (scan.min_bits - 1)
    upper = 1 << scan.max_bits
    if scan.samples is None:
        start = lower | 1 if odd_only else lower
        step = 2 if odd_only else 1
        return range(start, upper, step)

    if scan.max_bits < 60:
        candidates = range(lower | 1, upper, 2) if odd_only else range(lower, upper)
        sample_count = min(scan.samples, len(candidates))
        return rng.sample(candidates, sample_count)

    samples = set()
    while len(samples) < scan.samples:
        bit_length = rng.randint(scan.min_bits, scan.max_bits)
        value = (1 << (bit_length - 1)) | rng.getrandbits(bit_length - 1)
        if odd_only:
            value |= 1
        samples.add(value)
    return list(samples)


def summarize_seed(
    seed: int,
    *,
    max_steps: int,
    min_separation: int,
    positive_denominator_only: bool,
    target_rows: tuple[tuple[int, int], ...],
    rank_by: str,
    floor_bits: int | None,
) -> tuple[NearReturnSummary | None, bool]:
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    values, returned_below_floor = accelerated_integer_excursion(
        seed,
        max_steps,
        stop_below=stop_below,
    )
    candidate_values = values[:-1] if returned_below_floor else values
    if len(candidate_values) <= min_separation:
        return None, False
    target_row_eligible = any(length < len(candidate_values) for length, _ in target_rows)
    if target_rows:
        near_return_and_word = best_target_row_window(
            candidate_values,
            target_rows=target_rows,
            rank_by=rank_by,
        )
        if near_return_and_word is None:
            return None, target_row_eligible
        near_return, word = near_return_and_word
    else:
        near_return = closest_pairwise_near_return(
            candidate_values,
            min_separation=min_separation,
        )
        word = parity_window(candidate_values, near_return.left_index, near_return.right_index)
    if positive_denominator_only and cycle_denominator(word) <= 0:
        return None, target_row_eligible
    ab_floor_ratio, ab_hamming_distance = hamming_distance_to_ab(word)
    return (
        NearReturnSummary(
            seed=seed,
            excursion_steps=len(values) - 1,
            returned_below_floor=returned_below_floor,
            near_return=near_return,
            word=word,
            ab_floor_ratio=ab_floor_ratio,
            ab_hamming_distance=ab_hamming_distance,
        ),
        target_row_eligible,
    )


def best_target_row_window(
    values: tuple[int, ...],
    *,
    target_rows: tuple[tuple[int, int], ...],
    rank_by: str,
) -> tuple[PairwiseNearReturn, tuple[int, ...]] | None:
    """Return the best realized parity window among requested fixed rows."""
    bits = tuple(value & 1 for value in values[:-1])
    prefix_ones = [0]
    for bit in bits:
        prefix_ones.append(prefix_ones[-1] + bit)

    best: tuple[PairwiseNearReturn, tuple[int, ...]] | None = None
    for length, odd_steps in target_rows:
        if length >= len(values):
            continue
        for left_index in range(len(values) - length):
            right_index = left_index + length
            if prefix_ones[right_index] - prefix_ones[left_index] != odd_steps:
                continue
            candidate = PairwiseNearReturn(
                left_index=left_index,
                right_index=right_index,
                left_value=values[left_index],
                right_value=values[right_index],
            )
            word = bits[left_index:right_index]
            if best is None or target_pair_key(candidate, word, rank_by) < target_pair_key(
                best[0],
                best[1],
                rank_by,
            ):
                best = candidate, word
    return best


def ab_rank_value(word: tuple[int, ...]) -> float:
    """Return a sortable AB floor ratio, with non-AB rows ranked last."""
    ab_floor_ratio, _ = hamming_distance_to_ab(word)
    return ab_floor_ratio if ab_floor_ratio is not None else float("-inf")


def target_pair_key(near_return: PairwiseNearReturn, word: tuple[int, ...], rank_by: str):
    """Return the within-trajectory row-target sort key."""
    if rank_by == "absolute":
        return (
            near_return.distance,
            near_return.relative_distance,
            -near_return.separation,
            near_return.left_index,
        )
    if rank_by == "return":
        return (
            -near_return.return_bits,
            near_return.distance,
            -near_return.separation,
            near_return.left_index,
        )
    if rank_by == "ab":
        return (
            -ab_rank_value(word),
            -near_return.length_weighted_return_bits,
            near_return.distance,
            near_return.left_index,
        )
    return (
        -near_return.length_weighted_return_bits,
        near_return.distance,
        -near_return.separation,
        near_return.left_index,
    )


def ranking_key(row: NearReturnSummary, rank_by: str):
    """Return the requested near-return sort key."""
    if rank_by == "absolute":
        return (
            row.near_return.distance,
            row.near_return.relative_distance,
            -row.near_return.separation,
            row.seed,
        )
    if rank_by == "return":
        return (
            -row.near_return.return_bits,
            row.near_return.distance,
            -row.near_return.separation,
            row.seed,
        )
    if rank_by == "ab":
        ab_floor_ratio = row.ab_floor_ratio if row.ab_floor_ratio is not None else float("-inf")
        return (
            -ab_floor_ratio,
            -row.near_return.length_weighted_return_bits,
            row.near_return.distance,
            row.seed,
        )
    return (
        -row.near_return.length_weighted_return_bits,
        row.near_return.distance,
        -row.near_return.separation,
        row.seed,
    )


def window_key(summary: NearReturnSummary) -> tuple[int, int, tuple[int, ...]]:
    """Return a duplicate key shared by the same realized near-return window."""
    endpoint_key = tuple(sorted((summary.near_return.left_value, summary.near_return.right_value)))
    return (*endpoint_key, summary.word)


def retain_summary(
    summaries: dict[tuple[int, int, tuple[int, ...]], NearReturnSummary],
    summary: NearReturnSummary,
    *,
    rank_by: str,
    limit: int,
) -> None:
    """Keep a bounded deduplicated set of strong summaries."""
    summaries.setdefault(window_key(summary), summary)
    if len(summaries) <= limit * 2:
        return

    retained = sorted(summaries.values(), key=lambda row: ranking_key(row, rank_by))[:limit]
    summaries.clear()
    summaries.update((window_key(row), row) for row in retained)


def chunked(values: range | list[int], size: int) -> Iterable[range | list[int]]:
    """Yield bounded chunks without materializing exhaustive seed ranges."""
    if isinstance(values, range):
        for start_index in range(0, len(values), size):
            end_index = min(start_index + size, len(values))
            yield values[start_index:end_index]
        return

    for start_index in range(0, len(values), size):
        yield values[start_index : start_index + size]


def top_summaries(
    scans: list[BitScan],
    *,
    max_steps: int,
    min_separation: int,
    top: int,
    odd_only: bool,
    rank_by: str,
    positive_denominator_only: bool,
    target_rows: tuple[tuple[int, int], ...],
    floor_bits: int | None,
    rng: random.Random,
) -> tuple[int, int, list[NearReturnSummary], RowProfile]:
    seen = 0
    matched = 0
    profile = RowProfile(target_row_eligible_seeds=0, ab_floor_ratios=[], relative_distances=[])
    summaries_by_window: dict[tuple[int, int, tuple[int, ...]], NearReturnSummary] = {}
    for scan in scans:
        for seed in seeds_for_scan(scan, odd_only=odd_only, rng=rng):
            seen += 1
            summary, target_row_eligible = summarize_seed(
                seed,
                max_steps=max_steps,
                min_separation=min_separation,
                positive_denominator_only=positive_denominator_only,
                target_rows=target_rows,
                rank_by=rank_by,
                floor_bits=floor_bits,
            )
            profile.target_row_eligible_seeds += int(target_row_eligible)
            if summary is not None:
                matched += 1
                profile = append_profile_summary(profile, summary)
                retain_summary(
                    summaries_by_window,
                    summary,
                    rank_by=rank_by,
                    limit=top,
                )

    ranked = sorted(summaries_by_window.values(), key=lambda row: ranking_key(row, rank_by))
    return seen, matched, ranked[:top], profile


def scan_seed_chunk(
    task: tuple[range | list[int], SurveyConfig],
) -> tuple[int, int, list[NearReturnSummary], RowProfile]:
    """Scan one worker chunk and return a local deduplicated top set."""
    seeds, config = task
    matched = 0
    profile = RowProfile(target_row_eligible_seeds=0, ab_floor_ratios=[], relative_distances=[])
    summaries: dict[tuple[int, int, tuple[int, ...]], NearReturnSummary] = {}
    local_limit = config.top * 4
    for seed in seeds:
        summary, target_row_eligible = summarize_seed(
            seed,
            max_steps=config.max_steps,
            min_separation=config.min_separation,
            positive_denominator_only=config.positive_denominator_only,
            target_rows=config.target_rows,
            rank_by=config.rank_by,
            floor_bits=config.floor_bits,
        )
        profile.target_row_eligible_seeds += int(target_row_eligible)
        if summary is not None:
            matched += 1
            profile = append_profile_summary(profile, summary)
            retain_summary(
                summaries,
                summary,
                rank_by=config.rank_by,
                limit=local_limit,
            )
    ranked = sorted(summaries.values(), key=lambda row: ranking_key(row, config.rank_by))
    return len(seeds), matched, ranked[:local_limit], profile


def seed_chunk_tasks(
    scans: list[BitScan],
    *,
    chunk_size: int,
    odd_only: bool,
    config: SurveyConfig,
    rng: random.Random,
) -> Iterable[tuple[range | list[int], SurveyConfig]]:
    """Yield process-worker tasks for exhaustive and sampled bit scans."""
    for scan in scans:
        for seeds in chunked(seeds_for_scan(scan, odd_only=odd_only, rng=rng), chunk_size):
            yield seeds, config


def parallel_top_summaries(
    scans: list[BitScan],
    *,
    chunk_size: int,
    workers: int,
    odd_only: bool,
    config: SurveyConfig,
    rng: random.Random,
) -> tuple[int, int, list[NearReturnSummary], RowProfile]:
    """Merge bounded local top sets from process-worker seed chunks."""
    seen = 0
    matched = 0
    profile = RowProfile(target_row_eligible_seeds=0, ab_floor_ratios=[], relative_distances=[])
    summaries: dict[tuple[int, int, tuple[int, ...]], NearReturnSummary] = {}
    tasks = tuple(
        seed_chunk_tasks(
            scans,
            chunk_size=chunk_size,
            odd_only=odd_only,
            config=config,
            rng=rng,
        )
    )
    total_chunks = len(tasks)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        for chunk_index, (chunk_seen, chunk_matched, rows, chunk_profile) in enumerate(
            executor.map(
                scan_seed_chunk,
                tasks,
            ),
            start=1,
        ):
            seen += chunk_seen
            matched += chunk_matched
            profile = merge_profiles(profile, chunk_profile)
            for row in rows:
                retain_summary(
                    summaries,
                    row,
                    rank_by=config.rank_by,
                    limit=config.top * 4,
                )
            print(f"PROGRESS {chunk_index}/{total_chunks}", flush=True)
    ranked = sorted(summaries.values(), key=lambda row: ranking_key(row, config.rank_by))
    return seen, matched, ranked[: config.top], profile


def append_profile_summary(profile: RowProfile, summary: NearReturnSummary) -> RowProfile:
    """Append one seed-excursion sample to a lightweight row profile."""
    if summary.ab_floor_ratio is not None:
        profile.ab_floor_ratios.append(summary.ab_floor_ratio)
    profile.relative_distances.append(summary.near_return.relative_distance)
    return profile


def merge_profiles(first: RowProfile, second: RowProfile) -> RowProfile:
    """Merge distribution samples from two worker profile accumulators."""
    first.ab_floor_ratios.extend(second.ab_floor_ratios)
    first.relative_distances.extend(second.relative_distances)
    first.target_row_eligible_seeds += second.target_row_eligible_seeds
    return first


def nearest_rank_quantile(values: list[float], fraction: float) -> float | None:
    """Return a nearest-rank quantile for a non-negative sample fraction."""
    if not values:
        return None
    if not 0 <= fraction <= 1:
        raise ValueError("fraction must lie in [0, 1]")
    ranked = sorted(values)
    if fraction == 0:
        return ranked[0]
    return ranked[ceil(fraction * len(ranked)) - 1]


def formatted_quantiles(values: list[float]) -> str:
    """Return compact q0/q10/q50/q90/q100 text for a profile sample."""
    labels = ((0.0, "q0"), (0.1, "q10"), (0.5, "q50"), (0.9, "q90"), (1.0, "q100"))
    if not values:
        return "none"
    return " ".join(
        f"{label}={nearest_rank_quantile(values, fraction):.6g}" for fraction, label in labels
    )


def word_text(word: tuple[int, ...], *, limit: int = 48) -> str:
    bits = "".join(str(bit) for bit in word)
    if len(bits) <= limit:
        return bits
    return f"{bits[:limit]}..."


def print_markdown_table(rows: list[NearReturnSummary]) -> None:
    print(
        "| seed | pair | gap | rel gap | return bits | weighted bits | len | u | "
        "D sign | log range | class | AB ratio | AB Hamming | word |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|---:|---:|---|")
    for row in rows:
        near = row.near_return
        denominator_sign = "+" if row.denominator > 0 else "-"
        ab_ratio = f"{row.ab_floor_ratio:.3f}" if row.ab_floor_ratio is not None else "-"
        ab_distance = str(row.ab_hamming_distance) if row.ab_hamming_distance is not None else "-"
        print(
            f"| {row.seed} | {near.left_value}:{near.right_value} | {near.distance} | "
            f"{near.relative_distance:.3g} | {near.return_bits:.3f} | "
            f"{near.length_weighted_return_bits:.3f} | {len(row.word)} | "
            f"{row.odd_steps} | {denominator_sign} | "
            f"{centered_log_walk_range(row.word):.3f} | {structure_label(row.word)} | "
            f"{ab_ratio} | {ab_distance} | "
            f"`{word_text(row.word)}` |"
        )


def print_detail(rows: list[NearReturnSummary]) -> None:
    for row in rows:
        near = row.near_return
        runs = boundary_run_pairs(row.word)
        print(
            f"seed={row.seed} excursion_steps={row.excursion_steps} "
            f"returned_below_floor={row.returned_below_floor}"
        )
        print(
            f"  pair indices={near.left_index}:{near.right_index} "
            f"values={near.left_value}:{near.right_value} gap={near.distance} "
            f"relative={near.relative_distance:.6g}"
        )
        print(
            f"  row=({len(row.word)},{row.odd_steps}) D={row.denominator} "
            f"height_bits={log2(max(near.left_value, near.right_value)):.3f} "
            f"run_pairs={runs[:12]}"
        )


def print_profile(profile: RowProfile) -> None:
    """Print distribution summaries over every matched seed excursion."""
    print("profile sample unit: best retained window per matched seed excursion")
    print("target-row eligible seed excursions", profile.target_row_eligible_seeds)
    print(
        "AB ratio profile",
        len(profile.ab_floor_ratios),
        formatted_quantiles(profile.ab_floor_ratios),
    )
    print(
        "relative gap profile",
        len(profile.relative_distances),
        formatted_quantiles(profile.relative_distances),
    )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI option combinations."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.min_separation <= 0:
        raise SystemExit("--min-separation must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.workers <= 0:
        raise SystemExit("--workers must be positive")
    if args.chunk_size <= 0:
        raise SystemExit("--chunk-size must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")
    if args.rank_by == "ab" and len(args.row or ()) > 1:
        raise SystemExit("--rank-by ab profiles one --row at a time")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--scan",
        action="append",
        type=parse_bit_scan,
        help="Bit range MIN:MAX for exhaustive scan or MIN:MAX:SAMPLES for sampling.",
    )
    parser.add_argument("--max-steps", type=int, default=2_000)
    parser.add_argument("--min-separation", type=int, default=32)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--include-even", action="store_true")
    parser.add_argument("--positive-denominator-only", action="store_true")
    parser.add_argument("--random-seed", type=int, default=20260521)
    parser.add_argument(
        "--rank-by",
        choices=["weighted", "absolute", "return", "ab"],
        default="weighted",
    )
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--chunk-size", type=int, default=50_000)
    parser.add_argument(
        "--floor-bits",
        type=int,
        help="Stop below 2**BITS instead of stopping below each starting seed.",
    )
    parser.add_argument("--detail", action="store_true")
    parser.add_argument("--profile", action="store_true")
    args = parser.parse_args()
    validate_args(args)

    scans = args.scan or [BitScan(10, 15), BitScan(20, 24, samples=2_000)]
    rng = random.Random(args.random_seed)
    config = SurveyConfig(
        max_steps=args.max_steps,
        min_separation=args.min_separation,
        top=args.top,
        rank_by=args.rank_by,
        positive_denominator_only=args.positive_denominator_only,
        target_rows=tuple(args.row or ()),
        floor_bits=args.floor_bits,
    )
    if args.workers == 1:
        seen, matched, rows, profile = top_summaries(
            scans,
            max_steps=config.max_steps,
            min_separation=config.min_separation,
            top=config.top,
            odd_only=not args.include_even,
            rank_by=config.rank_by,
            positive_denominator_only=config.positive_denominator_only,
            target_rows=config.target_rows,
            floor_bits=config.floor_bits,
            rng=rng,
        )
    else:
        seen, matched, rows, profile = parallel_top_summaries(
            scans,
            chunk_size=args.chunk_size,
            workers=args.workers,
            odd_only=not args.include_even,
            config=config,
            rng=rng,
        )
    print("integer accelerated near-return survey")
    scan_specs = ", ".join(
        f"{scan.min_bits}:{scan.max_bits}:{scan.samples or 'all'}" for scan in scans
    )
    print("scan specs", scan_specs)
    print("seeds", seen, "min_separation", args.min_separation, "max_steps", args.max_steps)
    print("matched seed excursions", matched)
    print("rank_by", args.rank_by)
    print("workers", args.workers, "chunk_size", args.chunk_size)
    print("target_rows", config.target_rows or "any")
    if args.floor_bits is None:
        print("excursion rule: stop at the first step below the seed")
        print("candidate rule: rank windows whose endpoints stay in the above-seed excursion core")
    else:
        print(f"excursion rule: stop at the first step below 2**{args.floor_bits}")
        print("candidate rule: rank windows whose endpoints stay in the above-floor core")
    print(
        "denominator rule:",
        "positive only" if args.positive_denominator_only else "any",
    )
    print_markdown_table(rows)
    if args.profile:
        print()
        print_profile(profile)
    if args.detail:
        print()
        print_detail(rows)


if __name__ == "__main__":
    main()
