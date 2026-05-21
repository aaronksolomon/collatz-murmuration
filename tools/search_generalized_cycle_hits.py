"""Search for long primitive parity cycles in low-offset mx+d systems."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
import random
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import cycle_coordinate_vector, cycle_denominator, cyclic_numerator
from tools.classify_primitive_cycles import binary_necklaces, is_primitive_word


@dataclass(frozen=True)
class CycleHit:
    """One primitive mx+d cycle hit at its minimal offset."""

    length: int
    odd_steps: int
    multiplier: int
    offset: int
    word: str
    sign: str
    coordinates: tuple[int, ...]


def as_word(word: tuple[int, ...]) -> str:
    return "".join(map(str, word))


def sign_kind(values: tuple[Fraction, ...]) -> str:
    if all(value > 0 for value in values):
        return "positive"
    if all(value < 0 for value in values):
        return "negative"
    if all(value == 0 for value in values):
        return "zero"
    return "mixed"


def minimal_offset_factor(word: tuple[int, ...], *, multiplier: int) -> int:
    denominator = abs(cycle_denominator(word, multiplier=multiplier))
    rho = cyclic_numerator(word, multiplier=multiplier)
    return denominator // gcd(denominator, rho)


def parity_correct(values: tuple[Fraction, ...], word: tuple[int, ...]) -> bool:
    return all(value.denominator == 1 and int(value) % 2 == bit for value, bit in zip(values, word))


def maybe_hit(
    word: tuple[int, ...],
    *,
    multiplier: int,
    max_offset: int,
    sign: str,
) -> CycleHit | None:
    """Return a verified low-offset cycle hit for a word, if one exists."""
    d_min = minimal_offset_factor(word, multiplier=multiplier)
    if d_min > max_offset:
        return None

    coordinates = cycle_coordinate_vector(word, multiplier=multiplier, offset=d_min)
    if not parity_correct(coordinates, word):
        return None

    kind = sign_kind(coordinates)
    if sign != "any" and kind != sign:
        return None

    return CycleHit(
        length=len(word),
        odd_steps=sum(word),
        multiplier=multiplier,
        offset=d_min,
        word=as_word(word),
        sign=kind,
        coordinates=tuple(int(value) for value in coordinates),
    )


def keep_top(
    heap: list[tuple[int, int, int, int, CycleHit]],
    hit: CycleHit,
    *,
    hit_number: int,
    top: int,
) -> None:
    """Keep the longest, then lowest-offset, hits in a bounded heap."""
    key = (hit.length, -hit.offset, hit.odd_steps, hit_number)
    entry = (*key, hit)
    if len(heap) < top:
        heapq.heappush(heap, entry)
    elif key > heap[0][:4]:
        heapq.heapreplace(heap, entry)


def print_summary(
    *,
    multiplier: int,
    max_length: int,
    max_offset: int,
    sign: str,
    tested: int,
    hits: int,
    heap: list[tuple[int, int, int, int, CycleHit]],
    start: float,
) -> None:
    """Print a shared search summary."""
    print(
        f"\nsearched m={multiplier}, max_length={max_length}, max_offset={max_offset}, sign={sign}"
    )
    print("tested primitive words", tested)
    print("total hits", hits)
    print("top long low-offset hits:")
    for _, _, _, _, hit in sorted(heap, reverse=True):
        coords = hit.coordinates[: min(12, len(hit.coordinates))]
        print(
            f"  n={hit.length:<2} u={hit.odd_steps:<2} m={hit.multiplier:<2} "
            f"d={hit.offset:<5} {hit.sign:<8} word={hit.word} coords={coords}"
        )
    print("elapsed", round(perf_counter() - start, 3), "s")


def search(
    *,
    multiplier: int,
    max_length: int,
    max_offset: int,
    sign: str,
    top: int,
) -> None:
    """Search primitive necklaces whose minimal offset is at most max_offset."""
    start = perf_counter()
    tested = 0
    hits = 0
    heap: list[tuple[int, int, int, int, CycleHit]] = []

    for length in range(1, max_length + 1):
        length_start = perf_counter()
        length_tested = 0
        length_hits = 0
        for word in binary_necklaces(length):
            if not is_primitive_word(word):
                continue
            tested += 1
            length_tested += 1
            hit = maybe_hit(
                word,
                multiplier=multiplier,
                max_offset=max_offset,
                sign=sign,
            )
            if hit is None:
                continue

            hits += 1
            length_hits += 1
            keep_top(heap, hit, hit_number=hits, top=top)

        print(
            f"n={length:<2} primitive={length_tested:<8} hits={length_hits:<4} "
            f"time={perf_counter() - length_start:.3f}s"
        )

    print_summary(
        multiplier=multiplier,
        max_length=max_length,
        max_offset=max_offset,
        sign=sign,
        tested=tested,
        hits=hits,
        heap=heap,
        start=start,
    )


def sample(
    *,
    multiplier: int,
    length: int,
    samples: int,
    max_offset: int,
    sign: str,
    top: int,
    seed: int,
) -> None:
    """Randomly sample primitive words at one fixed length."""
    start = perf_counter()
    rng = random.Random(seed)
    tested = 0
    skipped_imprimitive = 0
    hits = 0
    heap: list[tuple[int, int, int, int, CycleHit]] = []

    for index in range(1, samples + 1):
        word = tuple(rng.randrange(2) for _ in range(length))
        if not is_primitive_word(word):
            skipped_imprimitive += 1
            continue

        tested += 1
        hit = maybe_hit(
            word,
            multiplier=multiplier,
            max_offset=max_offset,
            sign=sign,
        )
        if hit is None:
            continue

        hits += 1
        keep_top(heap, hit, hit_number=hits, top=top)
        if hits <= top:
            print(f"hit at sample={index}: n={hit.length} d={hit.offset} word={hit.word}")

    print("skipped imprimitive", skipped_imprimitive)
    print_summary(
        multiplier=multiplier,
        max_length=length,
        max_offset=max_offset,
        sign=sign,
        tested=tested,
        hits=hits,
        heap=heap,
        start=start,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--multiplier", type=int, default=3)
    parser.add_argument("--max-length", type=int, default=22)
    parser.add_argument("--max-offset", type=int, default=101)
    parser.add_argument(
        "--sign", choices=["positive", "negative", "zero", "mixed", "any"], default="positive"
    )
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--samples", type=int, default=0)
    parser.add_argument("--sample-length", type=int, default=64)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    if args.multiplier <= 0 or args.multiplier % 2 == 0:
        raise SystemExit("--multiplier must be positive and odd")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be positive and odd")
    if args.samples:
        sample(
            multiplier=args.multiplier,
            length=args.sample_length,
            samples=args.samples,
            max_offset=args.max_offset,
            sign=args.sign,
            top=args.top,
            seed=args.seed,
        )
    else:
        search(
            multiplier=args.multiplier,
            max_length=args.max_length,
            max_offset=args.max_offset,
            sign=args.sign,
            top=args.top,
        )


if __name__ == "__main__":
    main()
