"""Probe promising fixed rows for rare generalized mx+d cycle closures."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import comb, log2
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import all_words_with_u, canonical_parity_vector, cycle_denominator
from tools.probe_cycle_obstructions import factor_string, primitive_period
from tools.search_generalized_cycle_hits import CycleHit, keep_top, maybe_hit


@dataclass(frozen=True)
class RowCandidate:
    """One fixed `(n,u)` row ranked before exact necklace scanning."""

    score: float
    length: int
    odd_steps: int
    denominator: int
    word_count: int
    necklace_estimate: float
    expected_exact_hits: float


def positive_odd_count_limit(length: int, *, multiplier: int) -> int:
    """Return the largest odd count with positive `2^n - m^u`."""
    odd_steps = 0
    while odd_steps <= length and multiplier**odd_steps < 2**length:
        odd_steps += 1
    return odd_steps - 1


def candidate_rows(
    *,
    multiplier: int,
    min_length: int,
    max_length: int,
    top_rows: int,
    max_words: int,
) -> list[RowCandidate]:
    """Rank positive-denominator rows by random exact-hit pressure."""
    candidates: list[RowCandidate] = []
    for length in range(min_length, max_length + 1):
        for odd_steps in range(1, positive_odd_count_limit(length, multiplier=multiplier) + 1):
            word_count = comb(length, odd_steps)
            if word_count > max_words:
                continue
            denominator = abs(
                cycle_denominator(
                    (1,) * odd_steps + (0,) * (length - odd_steps),
                    multiplier=multiplier,
                )
            )
            if denominator == 0:
                continue
            necklace_estimate = word_count / length
            expected_exact_hits = necklace_estimate / denominator
            score = log2(necklace_estimate) - log2(denominator)
            candidates.append(
                RowCandidate(
                    score=score,
                    length=length,
                    odd_steps=odd_steps,
                    denominator=denominator,
                    word_count=word_count,
                    necklace_estimate=necklace_estimate,
                    expected_exact_hits=expected_exact_hits,
                )
            )

    return sorted(candidates, key=lambda row: row.score, reverse=True)[:top_rows]


def print_row_candidates(rows: list[RowCandidate]) -> None:
    """Print row-ranking data."""
    print("ranked positive-denominator rows")
    print("n  u   words      necklaces~  D bits   score    E[exact]   D factors")
    for row in rows:
        print(
            f"{row.length:<2} {row.odd_steps:<3} {row.word_count:<10} "
            f"{row.necklace_estimate:>10.1f} {log2(row.denominator):>7.2f} "
            f"{row.score:>7.2f} {row.expected_exact_hits:>10.4g} "
            f"{factor_string(row.denominator)}"
        )


def scan_row(
    *,
    multiplier: int,
    length: int,
    odd_steps: int,
    max_offset: int,
    sign: str,
    top: int,
) -> tuple[int, int, int, list[tuple[int, int, int, int, CycleHit]]]:
    """Exactly scan one fixed row for verified low-offset primitive cycles."""
    denominator = abs(
        cycle_denominator(
            (1,) * odd_steps + (0,) * (length - odd_steps),
            multiplier=multiplier,
        )
    )
    seen: set[tuple[int, ...]] = set()
    primitive_necklaces = 0
    hits = 0
    heap: list[tuple[int, int, int, int, CycleHit]] = []

    for word in all_words_with_u(length, odd_steps):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_period(canonical) != length:
            continue

        primitive_necklaces += 1
        hit = maybe_hit(
            canonical,
            multiplier=multiplier,
            max_offset=max_offset,
            sign=sign,
        )
        if hit is None:
            continue
        hits += 1
        keep_top(heap, hit, hit_number=hits, top=top)

    return denominator, primitive_necklaces, hits, heap


def probe_rows(
    *,
    multiplier: int,
    rows: list[tuple[int, int]],
    max_offset: int,
    sign: str,
    top: int,
) -> None:
    """Probe selected rows and print exact low-offset cycle hits."""
    for length, odd_steps in rows:
        start = perf_counter()
        denominator, primitive_necklaces, hits, heap = scan_row(
            multiplier=multiplier,
            length=length,
            odd_steps=odd_steps,
            max_offset=max_offset,
            sign=sign,
            top=top,
        )
        print(
            f"\nrow m={multiplier} n={length} u={odd_steps} "
            f"D={denominator} factors={factor_string(denominator)}"
        )
        print(
            f"  primitive necklaces={primitive_necklaces} hits={hits} "
            f"time={perf_counter() - start:.3f}s"
        )
        for _, _, _, _, hit in sorted(heap, reverse=True):
            coords = hit.coordinates[: min(12, len(hit.coordinates))]
            print(f"    d={hit.offset:<5} {hit.sign:<8} word={hit.word} coords={coords}")


def parse_row(row: str) -> tuple[int, int]:
    try:
        length_text, odd_steps_text = row.split(",", maxsplit=1)
        return int(length_text), int(odd_steps_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--multiplier", type=int, default=3)
    parser.add_argument("--min-length", type=int, default=2)
    parser.add_argument("--max-length", type=int, default=28)
    parser.add_argument("--top-rows", type=int, default=8)
    parser.add_argument("--max-words", type=int, default=2_000_000)
    parser.add_argument("--max-offset", type=int, default=101)
    parser.add_argument(
        "--sign",
        choices=["positive", "negative", "zero", "mixed", "any"],
        default="positive",
    )
    parser.add_argument("--top", type=int, default=10)
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        help="Fixed row to probe, as n,u. May be supplied multiple times.",
    )
    parser.add_argument(
        "--rank-only",
        action="store_true",
        help="Only rank rows; do not run exact row scans.",
    )
    args = parser.parse_args()

    if args.multiplier <= 1 or args.multiplier % 2 == 0:
        raise SystemExit("--multiplier must be an odd integer greater than 1")
    if args.max_offset <= 0 or args.max_offset % 2 == 0:
        raise SystemExit("--max-offset must be positive and odd")

    candidates = candidate_rows(
        multiplier=args.multiplier,
        min_length=args.min_length,
        max_length=args.max_length,
        top_rows=args.top_rows,
        max_words=args.max_words,
    )
    print_row_candidates(candidates)

    if args.rank_only:
        return

    rows = args.row or [(row.length, row.odd_steps) for row in candidates]
    probe_rows(
        multiplier=args.multiplier,
        rows=rows,
        max_offset=args.max_offset,
        sign=args.sign,
        top=args.top,
    )


if __name__ == "__main__":
    main()
