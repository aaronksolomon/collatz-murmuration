"""Probe cyclic denominator obstruction profiles by parity necklace."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import heapq
from collections import Counter
from dataclasses import dataclass
from math import gcd, log2
from time import perf_counter

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import (
    all_words_with_u,
    canonical_parity_vector,
    cycle_denominator,
    max_one_count_positive_denom,
    rho_vector,
)


@dataclass(frozen=True)
class ObstructionHit:
    """Best local obstruction data for one parity necklace."""

    max_gcd: int
    missing_denominator: int
    word: str
    period: int
    rotation: int
    rho: int
    gcds: tuple[int, ...]


def factor_string(value: int) -> str:
    """Return a compact prime factorization string."""
    factorization = prime_factorization(value)
    if not factorization:
        return "1"

    factors = []
    for prime, exponent in factorization:
        if exponent == 1:
            factors.append(str(prime))
        else:
            factors.append(f"{prime}^{exponent}")
    return " * ".join(factors)


def prime_factorization(value: int) -> tuple[tuple[int, int], ...]:
    """Return the prime factorization of a positive integer."""
    if value == 1:
        return ()

    remaining = value
    factors: list[tuple[int, int]] = []
    prime = 2
    while prime * prime <= remaining:
        exponent = 0
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
        if exponent:
            factors.append((prime, exponent))
        prime += 1 if prime == 2 else 2

    if remaining > 1:
        factors.append((remaining, 1))
    return tuple(factors)


def divisors(value: int) -> tuple[int, ...]:
    """Return all positive divisors of value."""
    result = [1]
    for prime, exponent in prime_factorization(value):
        current = tuple(result)
        factor = 1
        for _ in range(exponent):
            factor *= prime
            result.extend(divisor * factor for divisor in current)
    return tuple(sorted(result))


def as_word(word: tuple[int, ...]) -> str:
    return "".join(map(str, word))


def primitive_period(word: tuple[int, ...]) -> int:
    """Return the shortest cyclic period of a word."""
    length = len(word)
    for period in range(1, length + 1):
        if length % period == 0 and word == word[:period] * (length // period):
            return period
    return length


def summarize_row(n: int, u: int, *, top: int, primitive_only: bool) -> None:  # noqa: C901
    """Print obstruction-profile summaries for one fixed `(n, u)` row."""
    start = perf_counter()
    denominator = abs(cycle_denominator((1,) * u + (0,) * (n - u)))
    seen: set[tuple[int, ...]] = set()
    primitive_count = 0
    nontrivial_gcd_count = 0
    exact_count = 0
    repeated_count = 0
    gcd_invariant_failures = 0
    missing_denominators: Counter[int] = Counter()
    gcd_values: Counter[int] = Counter()
    best_heap: list[tuple[int, int, int, int, ObstructionHit]] = []

    for word in all_words_with_u(n, u):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        period = primitive_period(canonical)
        if period != n:
            repeated_count += 1
            if primitive_only:
                continue

        rhos = rho_vector(canonical)
        gcds = tuple(gcd(denominator, abs(rho)) for rho in rhos)
        if len(set(gcds)) != 1:
            gcd_invariant_failures += 1
        max_gcd = max(gcds)
        rotation = gcds.index(max_gcd)
        missing_denominator = denominator // max_gcd
        hit = ObstructionHit(
            max_gcd=max_gcd,
            missing_denominator=missing_denominator,
            word=as_word(canonical),
            period=period,
            rotation=rotation,
            rho=rhos[rotation],
            gcds=gcds,
        )

        primitive_count += 1
        if max_gcd > 1:
            nontrivial_gcd_count += 1
        if max_gcd == denominator:
            exact_count += 1
        missing_denominators[missing_denominator] += 1
        gcd_values[max_gcd] += 1

        heap_key = (max_gcd, -missing_denominator, -rotation)
        heap_entry = (*heap_key, primitive_count, hit)
        if len(best_heap) < top:
            heapq.heappush(best_heap, heap_entry)
        elif heap_key > best_heap[0][:3]:
            heapq.heapreplace(best_heap, heap_entry)

    elapsed = perf_counter() - start
    print(
        f"\nrow n={n} u={u} D={denominator} factors={factor_string(denominator)} "
        f"necklaces={primitive_count} elapsed={elapsed:.3f}s"
    )
    if repeated_count:
        label = "skipped repeated necklaces" if primitive_only else "repeated necklaces"
        print(f"  {label}: {repeated_count}")
    print(
        f"  max-gcd>1: {nontrivial_gcd_count} "
        f"({nontrivial_gcd_count / primitive_count:.2%}); exact: {exact_count}"
    )
    print(f"  rotation gcd invariant failures: {gcd_invariant_failures}")
    print("  most common missing denominators:")
    for missing, count in missing_denominators.most_common(8):
        print(f"    {missing:<12} count={count:<8} factors={factor_string(missing)}")
    print("  largest gcd values:")
    for value, count in sorted(gcd_values.items(), reverse=True)[:8]:
        print(f"    gcd={value:<12} count={count:<8} missing={denominator // value}")
    print("  random Z/DZ divisor baseline:")
    divisor_rows = []
    for divisor in divisors(denominator):
        if divisor == 1:
            continue
        observed = sum(count for value, count in gcd_values.items() if value % divisor == 0)
        if observed == 0:
            continue
        expected = primitive_count / divisor
        ratio = observed / expected if expected else 0
        divisor_rows.append((divisor, observed, expected, ratio))
    for divisor, observed, expected, ratio in sorted(
        divisor_rows,
        key=lambda row: (row[0], row[3]),
        reverse=True,
    )[:8]:
        print(
            f"    q={divisor:<12} observed={observed:<6} "
            f"expected={expected:>8.3f} ratio={ratio:>7.2f}"
        )
    print("  top near misses:")
    for _, _, _, _, hit in sorted(best_heap, reverse=True):
        print(
            f"    word={hit.word} period={hit.period:<2} rot={hit.rotation:<2} "
            f"gcd={hit.max_gcd:<12} missing={hit.missing_denominator:<8} rho={hit.rho}"
        )


def best_row_hit(n: int, u: int, *, primitive_only: bool) -> tuple[int, int, int, int, str]:
    """Return compact obstruction data for one row."""
    denominator = abs(cycle_denominator((1,) * u + (0,) * (n - u)))
    seen: set[tuple[int, ...]] = set()
    necklace_count = 0
    nontrivial_count = 0
    best_gcd = 0
    best_missing = denominator
    best_word = ""

    for word in all_words_with_u(n, u):
        canonical = canonical_parity_vector(word)
        if canonical in seen:
            continue
        seen.add(canonical)
        if primitive_only and primitive_period(canonical) != n:
            continue

        necklace_count += 1
        row_gcd = gcd(denominator, abs(rho_vector(canonical)[0]))
        if row_gcd > 1:
            nontrivial_count += 1
        missing = denominator // row_gcd
        if (row_gcd, -missing) > (best_gcd, -best_missing):
            best_gcd = row_gcd
            best_missing = missing
            best_word = as_word(canonical)

    return necklace_count, nontrivial_count, best_gcd, best_missing, best_word


def scan_positive_rows(n_min: int, n_max: int, *, primitive_only: bool) -> None:
    """Scan max-positive-denominator rows and print their strongest near misses."""
    print("\nnear-critical positive-denominator row scan")
    print("n  u   necklaces  E[hits]  n-log2D  nontriv%  best_gcd  missing   D factors")
    for n in range(n_min, n_max + 1):
        start = perf_counter()
        u = max_one_count_positive_denom(n)
        if u <= 0 or u > n or cycle_denominator((1,) * u + (0,) * (n - u)) <= 0:
            continue
        denominator = abs(cycle_denominator((1,) * u + (0,) * (n - u)))
        necklace_count, nontrivial_count, best_gcd, best_missing, best_word = best_row_hit(
            n,
            u,
            primitive_only=primitive_only,
        )
        if necklace_count == 0:
            continue
        nontrivial_pct = 100 * nontrivial_count / necklace_count
        expected_hits = necklace_count / denominator
        denominator_gap_bits = n - log2(denominator)
        print(
            f"{n:<2} {u:<3} {necklace_count:<10} {expected_hits:>7.4f}  "
            f"{denominator_gap_bits:>7.3f}  {nontrivial_pct:>7.2f}  "
            f"{best_gcd:<9} {best_missing:<9} {factor_string(denominator)} "
            f"word={best_word} time={perf_counter() - start:.2f}s"
        )


def parse_row(row: str) -> tuple[int, int]:
    try:
        n_text, u_text = row.split(",", maxsplit=1)
        return int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n,u") from exc


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--row",
        action="append",
        type=parse_row,
        help="Fixed row to probe, as n,u. May be supplied multiple times.",
    )
    parser.add_argument("--top", type=int, default=8)
    parser.add_argument("--primitive-only", action="store_true")
    parser.add_argument(
        "--scan-positive",
        metavar=("N_MIN", "N_MAX"),
        nargs=2,
        type=int,
        help="Scan rows using the largest u with positive denominator.",
    )
    args = parser.parse_args()

    if args.scan_positive:
        scan_positive_rows(
            args.scan_positive[0],
            args.scan_positive[1],
            primitive_only=args.primitive_only,
        )
        return

    rows = args.row or [(15, 9), (18, 11), (20, 12), (22, 13)]
    for n, u in rows:
        summarize_row(n, u, top=args.top, primitive_only=args.primitive_only)


if __name__ == "__main__":
    main()
