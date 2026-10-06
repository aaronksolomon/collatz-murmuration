"""Probe weighted-loss defects around fixed-row AB parity words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from math import ceil, log2
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import centered_log_walk_range, minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, one_count, uniform_ab_parity_vector


@dataclass(frozen=True)
class DefectSample:
    """One perturbed fixed-row word compared with its row AB word."""

    word: tuple[int, ...]
    weighted_loss_bits: float
    centered_range_bits: float
    hamming_distance: int
    max_one_run: int
    max_zero_run: int
    swap_span: int | None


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


def swap_bits(word: tuple[int, ...], first: int, second: int) -> tuple[int, ...]:
    """Return ``word`` after swapping unequal bits at two indices."""
    if not 0 <= first < len(word) or not 0 <= second < len(word):
        raise IndexError("swap indices must lie inside the word")
    if first == second or word[first] == word[second]:
        raise ValueError("swap indices must reference unequal bits")
    bits = list(word)
    bits[first], bits[second] = bits[second], bits[first]
    return tuple(bits)


def cyclic_span(length: int, first: int, second: int) -> int:
    """Return the shorter cyclic index distance."""
    direct = abs(second - first)
    return min(direct, length - direct)


def run_extrema(word: tuple[int, ...]) -> tuple[int, int]:
    """Return maximum cyclic one-run and zero-run lengths."""
    pairs = boundary_run_pairs(word)
    if not pairs:
        return (len(word), 0) if word[0] else (0, len(word))
    return max(one_run for one_run, _ in pairs), max(zero_run for _, zero_run in pairs)


def defect_sample(
    ab_word: tuple[int, ...],
    word: tuple[int, ...],
    *,
    ab_weight: float,
    swap_span: int | None,
) -> DefectSample:
    """Summarize one perturbed row word."""
    max_one_run, max_zero_run = run_extrema(word)
    word_weight = minimum_reciprocal_prefix_weight(word)
    return DefectSample(
        word=word,
        weighted_loss_bits=log2(ab_weight / word_weight),
        centered_range_bits=centered_log_walk_range(word),
        hamming_distance=sum(bit != ab_bit for bit, ab_bit in zip(word, ab_word, strict=True)),
        max_one_run=max_one_run,
        max_zero_run=max_zero_run,
        swap_span=swap_span,
    )


def all_single_swaps(ab_word: tuple[int, ...]) -> Iterable[tuple[tuple[int, ...], int]]:
    """Yield every one-zero swap from an AB word."""
    zeros = [index for index, bit in enumerate(ab_word) if bit == 0]
    ones = [index for index, bit in enumerate(ab_word) if bit == 1]
    for zero_index in zeros:
        for one_index in ones:
            yield (
                swap_bits(ab_word, zero_index, one_index),
                cyclic_span(len(ab_word), zero_index, one_index),
            )


def bounded_swaps(
    word: tuple[int, ...],
    *,
    max_span: int,
) -> Iterable[tuple[tuple[int, ...], int]]:
    """Yield unequal-bit swaps whose shorter cyclic span is bounded."""
    if max_span <= 0:
        raise ValueError("max_span must be positive")
    seen: set[tuple[int, int]] = set()
    for first in range(len(word)):
        for direction in (-1, 1):
            for span in range(1, max_span + 1):
                second = (first + direction * span) % len(word)
                swap_key = tuple(sorted((first, second)))
                if swap_key in seen or word[first] == word[second]:
                    continue
                seen.add(swap_key)
                yield swap_bits(word, first, second), cyclic_span(len(word), first, second)


def random_swapped_words(
    ab_word: tuple[int, ...],
    *,
    depth: int,
    samples: int,
    rng: random.Random,
) -> Iterable[tuple[tuple[int, ...], int | None]]:
    """Yield random words after ``depth`` one-zero swaps from AB."""
    if depth <= 0:
        raise ValueError("depth must be positive")
    for _ in range(samples):
        word = ab_word
        first_span = None
        for swap_index in range(depth):
            zeros = [index for index, bit in enumerate(word) if bit == 0]
            ones = [index for index, bit in enumerate(word) if bit == 1]
            zero_index = rng.choice(zeros)
            one_index = rng.choice(ones)
            word = swap_bits(word, zero_index, one_index)
            if swap_index == 0:
                first_span = cyclic_span(len(word), zero_index, one_index)
        yield word, first_span


def local_beam_search(
    ab_word: tuple[int, ...],
    *,
    depth: int,
    beam_width: int,
    max_span: int,
    ab_weight: float,
) -> list[DefectSample]:
    """Search for strong weighted-loss words by stacking local swaps."""
    if beam_width <= 0:
        raise ValueError("beam_width must be positive")
    frontier = [defect_sample(ab_word, ab_word, ab_weight=ab_weight, swap_span=None)]
    retained: dict[tuple[int, ...], DefectSample] = {}
    for _ in range(depth):
        candidates: dict[tuple[int, ...], DefectSample] = {}
        for parent in frontier:
            for word, swap_span in bounded_swaps(parent.word, max_span=max_span):
                candidate = defect_sample(ab_word, word, ab_weight=ab_weight, swap_span=swap_span)
                existing = candidates.get(word)
                if existing is None or candidate.weighted_loss_bits > existing.weighted_loss_bits:
                    candidates[word] = candidate
        frontier = sorted(
            candidates.values(),
            key=lambda sample: (-sample.weighted_loss_bits, sample.word),
        )[:beam_width]
        retained.update((sample.word, sample) for sample in frontier)
    return sorted(
        retained.values(),
        key=lambda sample: (-sample.weighted_loss_bits, sample.word),
    )


def sorted_segment_words(
    ab_word: tuple[int, ...],
    *,
    segment_length: int,
    zeros_first: bool,
) -> Iterable[tuple[int, ...]]:
    """Yield words formed by sorting one cyclic AB segment by parity."""
    if not 1 < segment_length <= len(ab_word):
        raise ValueError("segment_length must lie in [2, len(word)]")
    for start in range(len(ab_word)):
        indices = tuple((start + offset) % len(ab_word) for offset in range(segment_length))
        segment = [ab_word[index] for index in indices]
        segment.sort(reverse=not zeros_first)
        bits = list(ab_word)
        for index, bit in zip(indices, segment, strict=True):
            bits[index] = bit
        yield tuple(bits)


def repeated_sorted_segment_words(
    ab_word: tuple[int, ...],
    *,
    segment_length: int,
    segment_count: int,
    zeros_first: bool,
) -> Iterable[tuple[int, ...]]:
    """Yield evenly spaced sorted AB segments over cyclic phase offsets."""
    if segment_count <= 0:
        raise ValueError("segment_count must be positive")
    if segment_count == 1:
        yield from sorted_segment_words(
            ab_word,
            segment_length=segment_length,
            zeros_first=zeros_first,
        )
        return
    spacing = len(ab_word) // segment_count
    if segment_length > spacing:
        raise ValueError("repeated sorted segments must not overlap")
    for phase in range(spacing):
        bits = list(ab_word)
        for segment_index in range(segment_count):
            start = (phase + segment_index * spacing) % len(ab_word)
            indices = tuple((start + offset) % len(ab_word) for offset in range(segment_length))
            segment = [bits[index] for index in indices]
            segment.sort(reverse=not zeros_first)
            for index, bit in zip(indices, segment, strict=True):
                bits[index] = bit
        yield tuple(bits)


def nearest_rank_quantile(values: list[float], fraction: float) -> float:
    """Return one nearest-rank quantile from a nonempty sample."""
    ranked = sorted(values)
    if fraction == 0:
        return ranked[0]
    return ranked[ceil(fraction * len(ranked)) - 1]


def quantile_text(values: list[float]) -> str:
    """Return compact q0/q50/q90/q100 text."""
    labels = ((0.0, "q0"), (0.5, "q50"), (0.9, "q90"), (1.0, "q100"))
    return " ".join(
        f"{label}={nearest_rank_quantile(values, fraction):.4f}"
        for fraction, label in labels
    )


def summarize_groups(samples: list[DefectSample]) -> None:
    """Print loss summaries by coarse cyclic run defect shape."""
    groups: dict[tuple[int, int], list[DefectSample]] = {}
    for sample in samples:
        groups.setdefault((sample.max_zero_run, sample.max_one_run), []).append(sample)

    print("| max zero run | max one run | count | weighted loss bits | centered range bits |")
    print("|---:|---:|---:|---|---|")
    for (max_zero_run, max_one_run), rows in sorted(
        groups.items(),
        key=lambda item: (-len(item[1]), item[0]),
    )[:12]:
        losses = [row.weighted_loss_bits for row in rows]
        ranges = [row.centered_range_bits for row in rows]
        print(
            f"| {max_zero_run} | {max_one_run} | {len(rows)} | "
            f"{quantile_text(losses)} | {quantile_text(ranges)} |"
        )


def summarize_span(samples: list[DefectSample]) -> None:
    """Print loss summaries by first-swap cyclic distance."""
    groups: dict[str, list[DefectSample]] = {}
    for sample in samples:
        if sample.swap_span is None:
            label = "-"
        elif sample.swap_span <= 2:
            label = "1-2"
        elif sample.swap_span <= 8:
            label = "3-8"
        elif sample.swap_span <= 32:
            label = "9-32"
        else:
            label = "33+"
        groups.setdefault(label, []).append(sample)

    print("| first swap span | count | weighted loss bits | centered range bits |")
    print("|---|---:|---|---|")
    for label in ("1-2", "3-8", "9-32", "33+", "-"):
        rows = groups.get(label)
        if not rows:
            continue
        losses = [row.weighted_loss_bits for row in rows]
        ranges = [row.centered_range_bits for row in rows]
        print(f"| {label} | {len(rows)} | {quantile_text(losses)} | {quantile_text(ranges)} |")


def format_word(word: tuple[int, ...], *, limit: int = 72) -> str:
    """Return a compact binary word prefix."""
    text = "".join(str(bit) for bit in word)
    if len(text) <= limit:
        return text
    return f"{text[:limit]}..."


def summarize_extremes(samples: list[DefectSample], *, top: int) -> None:
    """Print strongest and weakest weighted-loss perturbations."""
    for title, rows in (
        ("largest weighted losses", sorted(samples, key=lambda row: -row.weighted_loss_bits)),
        ("smallest weighted losses", sorted(samples, key=lambda row: row.weighted_loss_bits)),
    ):
        print()
        print(title)
        print("| loss | range | hamming | max zero | max one | span | word |")
        print("|---:|---:|---:|---:|---:|---:|---|")
        for row in rows[:top]:
            span = row.swap_span if row.swap_span is not None else "-"
            print(
                f"| {row.weighted_loss_bits:.4f} | {row.centered_range_bits:.4f} | "
                f"{row.hamming_distance} | {row.max_zero_run} | {row.max_one_run} | "
                f"{span} | `{format_word(row.word)}` |"
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI combinations."""
    if args.depth <= 0:
        raise SystemExit("--depth must be positive")
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.beam_width < 0:
        raise SystemExit("--beam-width must be non-negative")
    if args.max_span <= 0:
        raise SystemExit("--max-span must be positive")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--row", action="append", type=parse_row)
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--samples", type=int, default=20_000)
    parser.add_argument("--random-seed", type=int, default=20260522)
    parser.add_argument("--top", type=int, default=6)
    parser.add_argument(
        "--beam-width",
        type=int,
        default=0,
        help="Use a local weighted-loss beam search instead of random swaps.",
    )
    parser.add_argument("--max-span", type=int, default=8)
    parser.add_argument(
        "--sorted-segment",
        action="append",
        type=int,
        help="Sort each cyclic AB segment of this length into one zero block then one one block.",
    )
    parser.add_argument(
        "--segment-count",
        action="append",
        type=int,
        help="Repeat sorted segments this many times around the cycle; default is one.",
    )
    parser.add_argument(
        "--sample-single-swaps",
        action="store_true",
        help="Sample single swaps instead of enumerating them.",
    )
    args = parser.parse_args()
    validate_args(args)

    rng = random.Random(args.random_seed)
    rows = args.row or [(65, 41), (149, 94), (233, 147), (485, 306)]
    print("weighted AB defect probe")
    print(
        "depth",
        args.depth,
        "samples",
        args.samples,
        "seed",
        args.random_seed,
        "beam_width",
        args.beam_width,
        "max_span",
        args.max_span,
    )
    for length, odd_steps in rows:
        ab_word = uniform_ab_parity_vector(length, odd_steps)
        if one_count(ab_word) != odd_steps:
            raise RuntimeError("AB word row mismatch")
        ab_weight = minimum_reciprocal_prefix_weight(ab_word)
        if args.beam_width:
            samples = local_beam_search(
                ab_word,
                depth=args.depth,
                beam_width=args.beam_width,
                max_span=args.max_span,
                ab_weight=ab_weight,
            )
        elif args.depth == 1 and not args.sample_single_swaps:
            candidates = list(all_single_swaps(ab_word))
            samples = [
                defect_sample(ab_word, word, ab_weight=ab_weight, swap_span=swap_span)
                for word, swap_span in candidates
            ]
        else:
            candidates = list(
                random_swapped_words(
                    ab_word,
                    depth=args.depth,
                    samples=args.samples,
                    rng=rng,
                )
            )
            samples = [
                defect_sample(ab_word, word, ab_weight=ab_weight, swap_span=swap_span)
                for word, swap_span in candidates
            ]
        ab_max_one_run, ab_max_zero_run = run_extrema(ab_word)
        print()
        print(f"## row ({length},{odd_steps})")
        print(
            "AB baseline",
            f"range={centered_log_walk_range(ab_word):.4f}",
            f"max_zero_run={ab_max_zero_run}",
            f"max_one_run={ab_max_one_run}",
        )
        print("sample count", len(samples))
        print("weighted loss", quantile_text([sample.weighted_loss_bits for sample in samples]))
        print("centered range", quantile_text([sample.centered_range_bits for sample in samples]))
        summarize_groups(samples)
        print()
        summarize_span(samples)
        summarize_extremes(samples, top=args.top)
        for segment_length in args.sorted_segment or ():
            for segment_count in args.segment_count or (1,):
                segment_samples = [
                    defect_sample(ab_word, word, ab_weight=ab_weight, swap_span=None)
                    for word in repeated_sorted_segment_words(
                        ab_word,
                        segment_length=segment_length,
                        segment_count=segment_count,
                        zeros_first=True,
                    )
                ]
                print()
                print(
                    "sorted delayed-recovery segments",
                    f"length={segment_length}",
                    f"count={segment_count}",
                )
                print(
                    "weighted loss",
                    quantile_text([sample.weighted_loss_bits for sample in segment_samples]),
                )
                print(
                    "centered range",
                    quantile_text([sample.centered_range_bits for sample in segment_samples]),
                )
                summarize_groups(segment_samples)
                summarize_extremes(segment_samples, top=min(args.top, 4))


if __name__ == "__main__":
    main()
