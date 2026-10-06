"""Exhaustive row certificate for small positive integer Collatz cycle candidates.

Enumerate ALL parity words for rows (n, u) with D = 2^n - 3^u > 0 and
C(n, u) <= --max-combinations.  For each word:

  - Check D | rho  (cycle candidate divisibility test)
  - If candidate: verify parity-correct integer coordinates
  - Compute floor_ratio = min_weight / ab_weight
  - Store top --top-outliers words by floor_ratio across the full run

PROGRESS {completed}/{grand_total} lines are emitted every --progress-interval
completions across all rows.  Per-row summary rows stream to stdout as each row
finishes so the log is useful even if interrupted.  Outlier records are written
to --output as newline-delimited JSON.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
import itertools
import json
import sys
from dataclasses import asdict, dataclass
from math import comb
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import (
    cyclic_numerator,
    uniform_ab_parity_vector,
)
from tools.classify_primitive_cycles import integral_parity_correct_coordinates


@dataclass(frozen=True)
class OutlierRecord:
    """One scored parity word kept as a high-floor or cycle-candidate outlier."""

    n: int
    u: int
    d: int
    word_int: int
    rho: int
    floor_ratio: float
    cycle_candidate: bool
    positive_integer_cycle: bool
    coordinates: tuple[int, ...] | None


@dataclass(frozen=True)
class RowResult:
    """Summary for one (n, u) row."""

    n: int
    u: int
    d: int
    words_checked: int
    cycle_candidates: int
    positive_integer_cycles: int


def _valid_rows(
    min_n: int,
    max_n: int,
    max_combinations: int,
) -> list[tuple[int, int]]:
    """Return all (n, u) pairs with D > 0 and C(n, u) <= max_combinations."""
    rows = []
    for n in range(min_n, max_n + 1):
        for u in range(1, n):
            if 2**n <= 3**u:
                break
            count = comb(n, u)
            if count <= max_combinations:
                rows.append((n, u))
    return rows


def _combo_to_word(combo: tuple[int, ...], n: int) -> tuple[int, ...]:
    bits = [0] * n
    for pos in combo:
        bits[pos] = 1
    return tuple(bits)


def _ab_weight(n: int, u: int) -> float | None:
    """Return AB minimum reciprocal-prefix weight for (n, u), or None if AB not representable."""
    try:
        ab_word = uniform_ab_parity_vector(n, u)
        return minimum_reciprocal_prefix_weight(ab_word)
    except ValueError:
        return None


def probe_rows(
    rows: list[tuple[int, int]],
    *,
    top_outliers: int = 200,
    min_floor: float = 0.10,
    progress_interval: int = 100_000,
    output: TextIO = sys.stdout,
) -> tuple[list[RowResult], list[OutlierRecord]]:
    """Run the certificate probe across all rows.

    Returns row summaries and top outliers by floor_ratio.
    """
    grand_total = sum(comb(n, u) for n, u in rows)
    grand_completed = 0

    # min-heap of (floor_ratio, tiebreak, record) — keep top-k largest
    heap: list[tuple[float, int, OutlierRecord]] = []
    heap_tiebreak = 0

    row_results: list[RowResult] = []

    _print_header(output)

    for n, u in rows:
        d = 2**n - 3**u
        total_words = comb(n, u)
        ab_w = _ab_weight(n, u)
        candidate_count = 0
        positive_cycles = 0

        for combo in itertools.combinations(range(n), u):
            word = _combo_to_word(combo, n)
            rho = cyclic_numerator(word)
            is_candidate = rho % d == 0
            if ab_w is not None:
                floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_w
            else:
                floor_ratio = 0.0

            coords: tuple[int, ...] | None = None
            is_positive = False
            if is_candidate:
                candidate_count += 1
                coords = integral_parity_correct_coordinates(word)
                if coords is not None and all(c > 0 for c in coords):
                    is_positive = True
                    positive_cycles += 1

            if is_candidate or floor_ratio >= min_floor:
                word_int = sum(b << (n - 1 - j) for j, b in enumerate(word))
                rec = OutlierRecord(
                    n=n,
                    u=u,
                    d=d,
                    word_int=word_int,
                    rho=rho,
                    floor_ratio=floor_ratio,
                    cycle_candidate=is_candidate,
                    positive_integer_cycle=is_positive,
                    coordinates=coords,
                )
                heap_tiebreak += 1
                heapq.heappush(heap, (floor_ratio, heap_tiebreak, rec))
                if len(heap) > top_outliers:
                    heapq.heappop(heap)

            grand_completed += 1
            if grand_completed % progress_interval == 0:
                print(
                    f"PROGRESS {grand_completed}/{grand_total}",
                    file=output,
                    flush=True,
                )

        result = RowResult(
            n=n,
            u=u,
            d=d,
            words_checked=total_words,
            cycle_candidates=candidate_count,
            positive_integer_cycles=positive_cycles,
        )
        row_results.append(result)
        _print_row(result, output)

    print(f"PROGRESS {grand_total}/{grand_total}", file=output, flush=True)

    outliers = sorted(
        (rec for _, _, rec in heap),
        key=lambda r: -r.floor_ratio,
    )
    return row_results, outliers


def _print_header(output: TextIO) -> None:
    print(
        "| n | u | D | words | candidates | pos_cycles |",
        file=output,
    )
    print("|---|---|---|---:|---:|---:|", file=output)


def _print_row(result: RowResult, output: TextIO) -> None:
    print(
        f"| {result.n} | {result.u} | {result.d} "
        f"| {result.words_checked:,} "
        f"| {result.cycle_candidates} "
        f"| {result.positive_integer_cycles} |",
        file=output,
        flush=True,
    )


def _write_outliers(outliers: list[OutlierRecord], path: Path) -> None:
    with path.open("w") as f:
        for rec in outliers:
            d = asdict(rec)
            if d["coordinates"] is not None:
                d["coordinates"] = list(d["coordinates"])
            f.write(json.dumps(d) + "\n")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-n", type=int, default=6)
    parser.add_argument("--max-n", type=int, default=28)
    parser.add_argument(
        "--max-combinations",
        type=int,
        default=25_000_000,
        help="Skip rows with C(n,u) above this limit.",
    )
    parser.add_argument(
        "--top-outliers",
        type=int,
        default=200,
        help="Number of highest-floor-ratio words to keep.",
    )
    parser.add_argument(
        "--min-floor",
        type=float,
        default=0.10,
        help="Floor-ratio threshold for outlier eligibility.",
    )
    parser.add_argument(
        "--progress-interval",
        type=int,
        default=100_000,
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Path to write outlier records as newline-delimited JSON.",
    )
    args = parser.parse_args(argv)

    rows = _valid_rows(args.min_n, args.max_n, args.max_combinations)
    if not rows:
        print("No rows satisfy the given constraints.", file=sys.stderr)
        sys.exit(1)

    grand_total = sum(comb(n, u) for n, u in rows)
    print(
        f"# Row Certificate Probe  n=[{args.min_n},{args.max_n}]"
        f"  rows={len(rows)}  words={grand_total:,}",
        flush=True,
    )

    row_results, outliers = probe_rows(
        rows,
        top_outliers=args.top_outliers,
        min_floor=args.min_floor,
        progress_interval=args.progress_interval,
        output=sys.stdout,
    )

    cert_pass = all(r.positive_integer_cycles == 0 for r in row_results)
    cert_candidates = sum(r.cycle_candidates for r in row_results)
    print(
        f"\n**Certificate**: {'PASS' if cert_pass else 'FAIL — positive cycles found!'}"
        f"  total_candidates={cert_candidates}"
        f"  top_outliers_kept={len(outliers)}"
    )

    if outliers:
        print("\n## Top outliers by floor_ratio")
        print("| n | u | D | word_int | rho | floor | candidate | pos_cycle |")
        print("|---|---|---|---:|---:|---:|---:|---:|")
        for rec in outliers[:50]:
            print(
                f"| {rec.n} | {rec.u} | {rec.d} | {rec.word_int} | {rec.rho}"
                f" | {rec.floor_ratio:.4f} | {int(rec.cycle_candidate)}"
                f" | {int(rec.positive_integer_cycle)} |"
            )

    if args.output:
        _write_outliers(outliers, args.output)
        print(f"\nOutliers written to {args.output}")


if __name__ == "__main__":
    main()
