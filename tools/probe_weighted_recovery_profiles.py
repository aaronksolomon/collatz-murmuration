"""Compare rooted weighted-recovery profiles for fixed-row parity words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import ceil, log2
from pathlib import Path
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import (
    centered_log_walk_range,
    reciprocal_prefix_weights,
    rooted_reciprocal_prefix_contributions,
)
from collatz.cycles import boundary_run_pairs, uniform_ab_parity_vector
from tools.survey_integer_near_cycles import summarize_seed


@dataclass(frozen=True)
class RecoveryProfile:
    """A compact weighted-recovery summary at the minimum-weight root."""

    word: tuple[int, ...]
    weighted_loss_bits: float
    centered_range_bits: float
    minimum_root: int
    lead_zero_steps: int
    q10_step: int
    q25_step: int
    q50_step: int
    q90_step: int
    ab_q01_step: int
    ab_q05_step: int
    ab_q10_step: int
    ab_deficit_depth: float
    ab_deficit_area: float
    early_share_8: float
    early_share_16: float
    early_share_32: float
    max_zero_run: int
    max_one_run: int


def parse_row(text: str) -> tuple[int, int]:
    """Parse one row written as ``N,U``."""
    try:
        length_text, odd_steps_text = text.split(",", maxsplit=1)
        length, odd_steps = int(length_text), int(odd_steps_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form N,U") from exc
    if length <= 0 or not 0 <= odd_steps <= length:
        raise argparse.ArgumentTypeError("rows require N > 0 and 0 <= U <= N")
    return length, odd_steps


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return the cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def first_share_step(contributions: tuple[float, ...], fraction: float) -> int:
    """Return one-based step where cumulative contribution reaches a share."""
    total = sum(contributions)
    cumulative = 0.0
    for step, contribution in enumerate(contributions, start=1):
        cumulative += contribution
        if cumulative >= fraction * total:
            return step
    return len(contributions)


def contribution_share(contributions: tuple[float, ...], horizon: int) -> float:
    """Return the rooted contribution share through ``horizon`` steps."""
    return sum(contributions[:horizon]) / sum(contributions)


def cumulative_masses(contributions: tuple[float, ...]) -> tuple[float, ...]:
    """Return cumulative reciprocal-prefix mass through every rooted step."""
    total = 0.0
    masses = []
    for contribution in contributions:
        total += contribution
        masses.append(total)
    return tuple(masses)


def first_absolute_mass_step(contributions: tuple[float, ...], threshold: float) -> int:
    """Return the first step reaching an absolute mass threshold, or ``n + 1``."""
    for step, mass in enumerate(cumulative_masses(contributions), start=1):
        if mass >= threshold:
            return step
    return len(contributions) + 1


def ab_prefix_deficiency(
    contributions: tuple[float, ...],
    ab_prefixes: tuple[float, ...],
    *,
    ab_weight: float,
) -> tuple[float, float]:
    """Return AB-relative prefix-deficiency depth and area."""
    deficits = [
        max(0.0, ab_prefix - mass) / ab_weight
        for ab_prefix, mass in zip(ab_prefixes, cumulative_masses(contributions), strict=True)
    ]
    return max(deficits), sum(deficits) / len(deficits)


def lead_zero_steps(word: tuple[int, ...]) -> int:
    """Return the number of initial zero bits before the first rooted one."""
    return next((index for index, bit in enumerate(word) if bit), len(word))


def run_extrema(word: tuple[int, ...]) -> tuple[int, int]:
    """Return maximum cyclic one-run and zero-run lengths."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return (len(word), 0) if word[0] else (0, len(word))
    return max(one_run for one_run, _ in pairs), max(zero_run for _, zero_run in pairs)


def profile_word(
    word: tuple[int, ...],
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> RecoveryProfile:
    """Summarize recovery timing at the minimum-weight cyclic root."""
    weights = reciprocal_prefix_weights(word)
    minimum_root = min(range(len(weights)), key=lambda root: (weights[root], root))
    rooted = rotate(word, minimum_root)
    contributions = rooted_reciprocal_prefix_contributions(rooted)
    ab_deficit_depth, ab_deficit_area = ab_prefix_deficiency(
        contributions,
        ab_prefixes,
        ab_weight=ab_weight,
    )
    max_one_run, max_zero_run = run_extrema(word)
    return RecoveryProfile(
        word=word,
        weighted_loss_bits=log2(ab_weight / weights[minimum_root]),
        centered_range_bits=centered_log_walk_range(word),
        minimum_root=minimum_root,
        lead_zero_steps=lead_zero_steps(rooted),
        q10_step=first_share_step(contributions, 0.1),
        q25_step=first_share_step(contributions, 0.25),
        q50_step=first_share_step(contributions, 0.5),
        q90_step=first_share_step(contributions, 0.9),
        ab_q01_step=first_absolute_mass_step(contributions, 0.01 * ab_weight),
        ab_q05_step=first_absolute_mass_step(contributions, 0.05 * ab_weight),
        ab_q10_step=first_absolute_mass_step(contributions, 0.10 * ab_weight),
        ab_deficit_depth=ab_deficit_depth,
        ab_deficit_area=ab_deficit_area,
        early_share_8=contribution_share(contributions, 8),
        early_share_16=contribution_share(contributions, 16),
        early_share_32=contribution_share(contributions, 32),
        max_zero_run=max_zero_run,
        max_one_run=max_one_run,
    )


def ab_profile_context(ab_word: tuple[int, ...]) -> tuple[float, tuple[float, ...]]:
    """Return AB minimum weight and rooted prefix masses at an AB floor root."""
    ab_weights = reciprocal_prefix_weights(ab_word)
    ab_root = min(range(len(ab_weights)), key=lambda root: (ab_weights[root], root))
    prefixes = cumulative_masses(
        rooted_reciprocal_prefix_contributions(rotate(ab_word, ab_root))
    )
    return ab_weights[ab_root], prefixes


def sorted_segment_words(
    ab_word: tuple[int, ...],
    *,
    segment_length: int,
    segment_count: int,
) -> Iterable[tuple[int, ...]]:
    """Yield evenly spaced zero-first sorted AB segment words over phase offsets."""
    if segment_count <= 0:
        raise ValueError("segment_count must be positive")
    spacing = len(ab_word) // segment_count
    if not 1 < segment_length <= spacing:
        raise ValueError("segments must have length in [2, floor(length / count)]")
    for phase in range(spacing):
        bits = list(ab_word)
        for segment_index in range(segment_count):
            start = (phase + segment_index * spacing) % len(ab_word)
            indices = tuple((start + offset) % len(ab_word) for offset in range(segment_length))
            segment = sorted(bits[index] for index in indices)
            for index, bit in zip(indices, segment, strict=True):
                bits[index] = bit
        yield tuple(bits)


def swap_bits(word: tuple[int, ...], first: int, second: int) -> tuple[int, ...]:
    """Return ``word`` after swapping unequal bits."""
    bits = list(word)
    bits[first], bits[second] = bits[second], bits[first]
    return tuple(bits)


def random_swaps(
    ab_word: tuple[int, ...],
    *,
    depth: int,
    samples: int,
    rng: random.Random,
) -> Iterable[tuple[int, ...]]:
    """Yield random words after fixed-depth one-zero swaps."""
    for _ in range(samples):
        word = ab_word
        for _ in range(depth):
            zeros = [index for index, bit in enumerate(word) if bit == 0]
            ones = [index for index, bit in enumerate(word) if bit == 1]
            word = swap_bits(word, rng.choice(zeros), rng.choice(ones))
        yield word


def nearest_rank(values: list[float | int], fraction: float) -> float | int:
    """Return a nearest-rank quantile."""
    ranked = sorted(values)
    if fraction == 0:
        return ranked[0]
    return ranked[ceil(fraction * len(ranked)) - 1]


def quantiles(values: list[float | int], *, digits: int = 4) -> str:
    """Return q0/q50/q90/q100 text for a numeric sample."""
    labels = ((0.0, "q0"), (0.5, "q50"), (0.9, "q90"), (1.0, "q100"))
    fields = []
    for fraction, label in labels:
        value = nearest_rank(values, fraction)
        text = f"{value:.{digits}f}" if isinstance(value, float) else str(value)
        fields.append(f"{label}={text}")
    return " ".join(fields)


def survivor_case(text: str) -> tuple[tuple[int, int], int | None, Path]:
    """Parse ``N,U=PATH`` or ``N,U@FLOOR_BITS=PATH`` survivor cases."""
    try:
        row_text, path_text = text.split("=", maxsplit=1)
        if "@" in row_text:
            row_text, floor_text = row_text.split("@", maxsplit=1)
            floor_bits = int(floor_text)
        else:
            floor_bits = None
        row = parse_row(row_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "survivor cases must have form N,U[@FLOOR_BITS]=PATH"
        ) from exc
    return row, floor_bits, Path(path_text)


def markdown_table_seeds(path: Path) -> tuple[int, ...]:
    """Read printed survey-table seeds from one markdown report."""
    seeds = []
    for line in path.read_text().splitlines():
        if line.startswith("| ") and line[2:3].isdigit():
            seeds.append(int(line.split("|")[1]))
    return tuple(seeds)


def survivor_words(
    path: Path,
    *,
    row: tuple[int, int],
    floor_bits: int | None,
) -> list[tuple[int, ...]]:
    """Reconstruct full AB-ranked survivor words from one survey report table."""
    words = []
    for seed in markdown_table_seeds(path):
        summary, _ = summarize_seed(
            seed,
            max_steps=2_000,
            min_separation=32,
            positive_denominator_only=True,
            target_rows=(row,),
            rank_by="ab",
            floor_bits=floor_bits,
        )
        if summary is None:
            raise RuntimeError(f"could not reconstruct row {row} survivor for seed {seed}")
        words.append(summary.word)
    return words


def print_profiles(label: str, profiles: list[RecoveryProfile], *, top: int) -> None:
    """Print profile quantiles and strongest weighted-loss witnesses."""
    print()
    print(f"### {label}")
    print("count", len(profiles))
    for name, values in (
        ("loss", [profile.weighted_loss_bits for profile in profiles]),
        ("range", [profile.centered_range_bits for profile in profiles]),
        ("lead-zero", [profile.lead_zero_steps for profile in profiles]),
        ("q10-step", [profile.q10_step for profile in profiles]),
        ("q25-step", [profile.q25_step for profile in profiles]),
        ("q50-step", [profile.q50_step for profile in profiles]),
        ("AB-q01-step", [profile.ab_q01_step for profile in profiles]),
        ("AB-q05-step", [profile.ab_q05_step for profile in profiles]),
        ("AB-q10-step", [profile.ab_q10_step for profile in profiles]),
        ("AB-def-depth", [profile.ab_deficit_depth for profile in profiles]),
        ("AB-def-area", [profile.ab_deficit_area for profile in profiles]),
        ("share-8", [profile.early_share_8 for profile in profiles]),
        ("share-16", [profile.early_share_16 for profile in profiles]),
        ("share-32", [profile.early_share_32 for profile in profiles]),
    ):
        print(name, quantiles(values))
    print("| loss | AB T1 | AB T5 | AB T10 | deficit depth | deficit area | rel q50 | runs |")
    print("|---:|---:|---:|---:|---:|---:|---:|---|")
    for profile in sorted(profiles, key=lambda row: -row.weighted_loss_bits)[:top]:
        print(
            f"| {profile.weighted_loss_bits:.4f} | {profile.ab_q01_step} | "
            f"{profile.ab_q05_step} | {profile.ab_q10_step} | "
            f"{profile.ab_deficit_depth:.4f} | {profile.ab_deficit_area:.4f} | "
            f"{profile.q50_step} | "
            f"{profile.max_zero_run}:{profile.max_one_run} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.random_depth <= 0:
        raise SystemExit("--random-depth must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--samples", type=int, default=2_000)
    parser.add_argument("--random-depth", type=int, default=8)
    parser.add_argument("--segment-length", action="append", type=int)
    parser.add_argument("--segment-count", action="append", type=int)
    parser.add_argument("--random-seed", type=int, default=20260522)
    parser.add_argument("--top", type=int, default=6)
    parser.add_argument(
        "--survivor-case",
        action="append",
        type=survivor_case,
        help="Reconstruct AB-ranked survivors using N,U[@FLOOR_BITS]=PATH.",
    )
    args = parser.parse_args()
    validate_args(args)

    rng = random.Random(args.random_seed)
    rows = args.row or [(65, 41), (485, 306), (4096, 2584)]
    print("weighted recovery profile probe")
    for length, odd_steps in rows:
        ab_word = uniform_ab_parity_vector(length, odd_steps)
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        print()
        print(f"## row ({length},{odd_steps})")
        print_profiles(
            "AB",
            [profile_word(ab_word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)],
            top=args.top,
        )
        print_profiles(
            f"random swaps depth={args.random_depth}",
            [
                profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
                for word in random_swaps(
                    ab_word,
                    depth=args.random_depth,
                    samples=args.samples,
                    rng=rng,
                )
            ],
            top=args.top,
        )
        for segment_length in args.segment_length or (24, 48):
            for segment_count in args.segment_count or (1, 4):
                if segment_length > length // segment_count:
                    continue
                print_profiles(
                    f"sorted segments length={segment_length} count={segment_count}",
                    [
                        profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
                        for word in sorted_segment_words(
                            ab_word,
                            segment_length=segment_length,
                            segment_count=segment_count,
                        )
                    ],
                    top=args.top,
                )
    for row, floor_bits, path in args.survivor_case or ():
        length, odd_steps = row
        ab_word = uniform_ab_parity_vector(length, odd_steps)
        ab_weight, ab_prefixes = ab_profile_context(ab_word)
        print()
        print(f"## survivor report row ({length},{odd_steps})")
        print("report", path, "floor_bits", floor_bits if floor_bits is not None else "seed")
        print_profiles(
            "AB-ranked survivor table",
            [
                profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
                for word in survivor_words(path, row=row, floor_bits=floor_bits)
            ],
            top=args.top,
        )


if __name__ == "__main__":
    main()
