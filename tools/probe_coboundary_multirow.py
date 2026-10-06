#!/usr/bin/env python3
"""
Multi-row coboundary SAT: verify suffix dominance / C_1=1 universally.

For a positive-multiplier row (U,Z) with gcd(U,Z)=1 and 2^{U+Z}>3^U,
tests all nonbalanced all-inner-ones necklaces up to d periods:

  - C_1 = sum_{m=1}^{d-1}(k_m - 1) = 1   (orbit closure identity)
  - k_{d-1} = 2                             (Fact A)
  - suffix dominance: C_j >= 0 for all j   (equiv to cum[j] <= 1)
  - F(lambda_0) > 0                         (G > 0)

Dipole coboundary: c_{Um} = 1-k_m, c_{Um+U-1} = k_{m+1}-1, rest 0.

Global walk conditions (plateau-optimized):
  - r=0 ballot: U*P_r(j) <= Z*j for all j
  - q=h argmin: U*P_r(h)-Z*h is global min

Usage:
  uv run python tools/probe_coboundary_multirow.py [--max-d N]
"""

import argparse
import math
from collections import defaultdict
from itertools import product
from fractions import Fraction


def is_positive_multiplier(U, Z):
    """Check 2^{U+Z} > 3^U."""
    return (U + Z) * math.log(2) > U * math.log(3)


def coboundary_c(k_word, d, U):
    """
    Dipole coboundary sequence for row (U,Z).
    c_{Um} = 1-k_m,  c_{Um+U-1} = k_{m+1}-1,  all others 0.
    k_word: length d+1, k_word[0]=k_word[d]=0.
    """
    n = U * d
    c = [0] * n
    for m in range(d):
        c[(U * m) % n] += 1 - k_word[m]
        c[(U * m + U - 1) % n] += k_word[m + 1] - 1
    return c


def solve_coboundary(c, h, d, U, Z, k_word=None):
    """
    Solve a_{i+h} - a_i = c_i with a_i in {0,1}, sum = Z*d.

    Enforces:
      - orbit closure and range <= 1 (binary solvability)
      - density Z*d
      - corridor constraints at resonant positions U*m
      - global ballot: U*P_r(j) <= Z*j for all j
      - global q-argmin: U*P_r(h) - Z*h is global minimum
    """
    n = U * d
    visited = [False] * n
    orbits = []
    for start in range(n):
        if not visited[start]:
            orbit = []
            i = start
            while not visited[i]:
                visited[i] = True
                orbit.append(i)
                i = (i + h) % n
            orbits.append(orbit)

    orbit_solutions = []
    for orbit in orbits:
        L = len(orbit)
        cum = [0] * (L + 1)
        for j in range(L):
            cum[j + 1] = cum[j] + c[orbit[j]]
        if cum[L] != 0:
            return []
        min_cum = min(cum[:L])
        max_cum = max(cum[:L])
        lo = -min_cum
        hi = 1 - max_cum
        valid_a0 = [v for v in range(lo, hi + 1) if v in (0, 1)]
        if not valid_a0:
            return []
        orbit_solutions.append((orbit, cum[:L], valid_a0))

    # Precompute orbit contributions for backtracking
    orbit_contributions = []
    for orbit, cum, valid_a0 in orbit_solutions:
        choices = []
        for a0 in valid_a0:
            vals = [(pos, a0 + cum[j]) for j, pos in enumerate(orbit)]
            choices.append((vals, sum(v for _, v in vals)))
        orbit_contributions.append(choices)

    # Precompute suffix min/max sums for density pruning (O(n) once)
    K = len(orbit_contributions)
    suffix_min = [0] * (K + 1)
    suffix_max = [0] * (K + 1)
    for i in range(K - 1, -1, -1):
        suffix_min[i] = suffix_min[i + 1] + min(c[1] for c in orbit_contributions[i])
        suffix_max[i] = suffix_max[i + 1] + max(c[1] for c in orbit_contributions[i])

    all_solutions = []
    target = Z * d

    def backtrack(idx, partial_sum, a):
        if idx == K:
            if partial_sum != target:
                return
            if k_word is not None:
                for m in range(1, d):
                    r_prefix = sum(a[:U * m])
                    e_m = r_prefix - Z * m
                    km = k_word[m]
                    if e_m > 0 or e_m + km < 0:
                        return
            s_vals = [0] * (n + 1)
            for j in range(1, n + 1):
                s_vals[j] = s_vals[j - 1] + a[j - 1]
            if not all(U * s_vals[j] <= Z * j for j in range(1, n)):
                return
            sh = U * s_vals[h] - Z * h
            if not all(sh <= U * s_vals[j] - Z * j for j in range(n)):
                return
            all_solutions.append(tuple(a))
            return

        for vals, s in orbit_contributions[idx]:
            new_sum = partial_sum + s
            if new_sum + suffix_min[idx + 1] > target:
                continue
            if new_sum + suffix_max[idx + 1] < target:
                continue
            for pos, val in vals:
                a[pos] = val
            backtrack(idx + 1, new_sum, a)

    a = [0] * n
    backtrack(0, 0, a)
    return all_solutions


def compute_A_r(a, U, Z):
    """A_r = sum_{t=1}^{n-1} 2^t * 3^{n-1-t} * 2^{P_r(t)}."""
    n = len(a)
    total = 0
    prefix = 0
    for t in range(1, n):
        prefix += a[t - 1]
        total += (2 ** t) * (3 ** (n - 1 - t)) * (2 ** prefix)
    return total


def canonical_rotation(a):
    n = len(a)
    aa = a + a
    best = a
    for i in range(1, n):
        rot = aa[i:i + n]
        if rot < best:
            best = rot
    return best


def is_balanced(a, U):
    n = len(a)
    return all(a[i] == a[i % U] for i in range(n))


def check_suffix_dominance(k_interior):
    s = [km - 1 for km in k_interior]
    for j in range(len(s)):
        if sum(s[j:]) < 0:
            return False
    return True


def F_value(k_interior, lam):
    total = Fraction(0)
    for m, km in enumerate(k_interior, start=1):
        total += Fraction(km - 1) * lam ** m
    return total


def run_row(U, Z, max_d, verbose=False):
    lam = Fraction(2 ** (U + Z), 3 ** U)
    stats = dict(necklaces=0, k_last_ne_2=0, C1_ne_1=0,
                 suffix_fail=0, F_nonpos=0)

    for d in range(2, max_d + 1):
        n = U * d
        necklace_data = defaultdict(list)

        for k_interior in product(range(3), repeat=d - 1):
            k_word = [0] + list(k_interior) + [0]
            c = coboundary_c(k_word, d, U)
            for h in range(1, n):
                sols = solve_coboundary(c, h, d, U, Z, k_word=k_word)
                for sol in sols:
                    canon = canonical_rotation(sol)
                    A_r = compute_A_r(sol, U, Z)
                    necklace_data[canon].append((k_interior, A_r, h))

        for canon, entries in sorted(necklace_data.items()):
            if is_balanced(canon, U):
                continue
            min_entry = min(entries, key=lambda x: x[1])
            k_interior, _, _ = min_entry

            stats["necklaces"] += 1

            k_last = k_interior[-1]
            C1 = sum(km - 1 for km in k_interior)
            suffix_ok = check_suffix_dominance(k_interior)
            fval = F_value(k_interior, lam)

            if k_last != 2:
                stats["k_last_ne_2"] += 1
            if C1 != 1:
                stats["C1_ne_1"] += 1
            if not suffix_ok:
                stats["suffix_fail"] += 1
            if fval <= 0:
                stats["F_nonpos"] += 1

            if verbose:
                print(f"    d={d} k={list(k_interior)}  C1={C1}  "
                      f"k_last={k_last}  suffix_ok={suffix_ok}  F={float(fval):.4f}")

    return stats


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-d", type=int, default=5,
                        help="Max d for small-U rows (U<=6). Large-U rows use min(max_d, 4).")
    parser.add_argument("--max-u", type=int, default=15)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    # Positive-multiplier primitive rows, sorted by U
    rows = []
    for U in range(3, args.max_u + 1):
        for Z in range(1, U):
            if math.gcd(U, Z) != 1:
                continue
            if not is_positive_multiplier(U, Z):
                continue
            rows.append((U, Z))

    print("=" * 70)
    print(f"Multi-row coboundary SAT: suffix dominance / C_1=1, max_d={args.max_d}")
    print("=" * 70)
    print(f"{'Row':>10}  {'lambda_0':>10}  {'necklaces':>10}  "
          f"{'k_last!=2':>10}  {'C1!=1':>6}  {'sfx_fail':>8}  {'F<=0':>6}")
    print("-" * 70)

    grand_violations = 0
    for U, Z in rows:
        lam = 2 ** (U + Z) / 3 ** U
        # Limit d for large-U rows to avoid combinatorial explosion
        row_max_d = args.max_d if U <= 6 else (4 if U <= 9 else 3)
        stats = run_row(U, Z, row_max_d, verbose=args.verbose)
        v = stats["k_last_ne_2"] + stats["C1_ne_1"] + stats["suffix_fail"] + stats["F_nonpos"]
        grand_violations += v
        marker = "  <-- VIOLATION" if v > 0 else ""
        print(f"  ({U:2d},{Z:2d}) d<={row_max_d}  {lam:8.5f}  {stats['necklaces']:8d}  "
              f"{stats['k_last_ne_2']:8d}  {stats['C1_ne_1']:6d}  "
              f"{stats['suffix_fail']:8d}  {stats['F_nonpos']:6d}{marker}")

    print("=" * 70)
    if grand_violations == 0:
        print(f"All rows: 0 violations (k_last_ne_2=0, C1_ne_1=0, suffix_fail=0, F_nonpos=0)")
    else:
        print(f"VIOLATIONS FOUND: {grand_violations} total")


if __name__ == "__main__":
    main()
