#!/usr/bin/env python3
"""Bounded exact falsification of ORCA13-SP2 transfer bounds.

Run under the preregistered limits from this directory:
    python3 probe.py --max-u 40 --max-s 8

Only uses integer arithmetic to make every inequality reproducible.
"""
from __future__ import annotations

import argparse
import itertools
import math
import sys
from collections import Counter
from typing import Iterable


def gaps(bits: tuple[int, ...]) -> tuple[int, ...]:
    """Zero-run lengths before, between and after the ones."""
    answer = [0]
    for bit in bits:
        if bit == 0:
            answer[-1] += 1
        else:
            if bit != 1:
                raise ValueError("c must be binary")
            answer.append(0)
    return tuple(answer)


def count_three(bits: Iterable[int]) -> int:
    """Dynamic path count using the exact H in {0,1,2} transfer matrices."""
    a, b, c = 1, 1, 1
    for bit in bits:
        if bit == 0:
            a, b, c = a + b + c, b + c, c
        else:
            t = a + b + c
            a, b, c = t, t, b + c
    return a + b + c


def count_two_brute(bits: tuple[int, ...]) -> int:
    total = 0
    for states in itertools.product((0, 1), repeat=len(bits) + 1):
        if all(bit + states[t] - states[t + 1] >= 0 for t, bit in enumerate(bits)):
            total += 1
    return total


def count_three_brute(bits: tuple[int, ...]) -> int:
    total = 0
    for states in itertools.product((0, 1, 2), repeat=len(bits) + 1):
        if all(bit + states[t] - states[t + 1] >= 0 for t, bit in enumerate(bits)):
            total += 1
    return total


def mechanical(u: int, k: int) -> tuple[int, ...]:
    return tuple((t + 1) * k // u - t * k // u for t in range(u))


def local_bound_check(bits: tuple[int, ...], u: int, k: int, s: int) -> int:
    gg = gaps(bits)
    m = len(gg) - 1
    actual = count_three(bits)
    # N <= (80/9) * prod ((g+2)(g+9)/8).
    lhs = 9 * 8 ** (m + 1) * actual
    rhs = 80 * math.prod((g + 2) * (g + 9) for g in gg)
    if lhs > rhs:
        raise AssertionError(
            f"LOCAL falsifier u={u} k={k} s={s} c={bits} "
            f"gaps={gg} N={actual} lhs={lhs} rhs={rhs}"
        )
    return actual


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-u", type=int, default=40)
    parser.add_argument("--max-s", type=int, default=8)
    args = parser.parse_args()
    if not (5 <= args.max_u <= 40 and 0 <= args.max_s <= 8):
        raise SystemExit("Run outside preregistered domain")
    checks: Counter[str] = Counter()
    hardest: tuple[int, int, int, int, int] | None = None

    for s in range(0, args.max_s + 1):
        for bits in itertools.product((0, 1), repeat=s):
            gg = gaps(bits)
            predicted = math.prod(g + 2 for g in gg)
            actual = count_two_brute(bits)
            checks["binary_c_blocks"] += 1
            checks["binary_height_assignments"] += 2 ** (s + 1)
            if predicted != actual:
                raise AssertionError(
                    f"HEIGHT-ONE falsifier s={s} c={bits} predicted={predicted} actual={actual}"
                )
    print(
        f"height-one exact paths PASS blocks={checks['binary_c_blocks']} "
        f"assignments={checks['binary_height_assignments']}", flush=True
    )

    for u in range(5, args.max_u + 1):
        for k in range(1, u // 5 + 1):
            c = mechanical(u, k)
            checks["rows"] += 1
            for s in range(1, min(args.max_s, u - 1) + 1):
                distinct = {
                    tuple(c[(t + j) % u] for j in range(s))
                    for t in range(u)
                }
                max_m = (s * k + u - 1) // u
                total = 0
                for bits in distinct:
                    checks["mechanical_blocks"] += 1
                    total += local_bound_check(bits, u, k, s)
                # Sum over all local paths <= SP2.4, exact rational comparison.
                numerator = (s + max_m + 2) * (s + 8 * max_m + 9)
                denominator = 8 * (max_m + 1) ** 2
                lhs = 9 * denominator ** (max_m + 1) * total
                rhs = 80 * (s + 1) * numerator ** (max_m + 1)
                checks["aggregate_windows"] += 1
                if lhs > rhs:
                    raise AssertionError(
                        f"AGGREGATE falsifier u={u} k={k} s={s} "
                        f"total_paths={total} lhs={lhs} rhs={rhs}"
                    )
                if hardest is None or lhs * hardest[4] > hardest[3] * rhs:
                    hardest = (u, k, s, lhs, rhs)
                if u in (5, 11, 17, 29, 40) and s <= 6 and distinct:
                    example = next(iter(sorted(distinct)))
                    independent = count_three_brute(example)
                    checks["three_height_brute_assignments"] += 3 ** (s + 1)
                    if independent != count_three(example):
                        raise AssertionError(
                            f"MATRIX orientation falsifier u={u},k={k},s={s},"
                            f" c={example}, brute={independent}, DP={count_three(example)}"
                        )
        print(
            f"u={u} complete; rows={checks['rows']} "
            f"blocks={checks['mechanical_blocks']} "
            f"windows={checks['aggregate_windows']}",
            flush=True,
        )

    print(f"PYTHON={sys.version.split()[0]}")
    print("COUNTS=" + repr(dict(sorted(checks.items()))))
    if hardest is not None:
        print(
            f"HARDEST_RATIO=u:{hardest[0]} k:{hardest[1]} s:{hardest[2]} "
            f"local_path_sum_over_bound={hardest[3]}/{hardest[4]} "
            f"approx={hardest[3]/hardest[4]:.12g}"
        )
    print("RESULT=PASS, bounded exact algebraic falsification only", flush=True)


if __name__ == "__main__":
    main()
