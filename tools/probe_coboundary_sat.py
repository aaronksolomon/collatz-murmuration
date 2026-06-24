#!/usr/bin/env python3
"""
Coboundary SAT search for all-inner-ones necklace boundary words.

For row (U=3, Z=2), the all-inner-ones condition is equivalent to:
  a_{i+h} - a_i = c_i   (binary coboundary equation)

where c_i is determined by boundary word (k_1,...,k_{d-1}):
  c_{3m}   = 1 - k_m
  c_{3m+1} = 0
  c_{3m+2} = k_{m+1} - 1

with a_i in {0,1}, sum(a_i) = 2d, k_0=k_d=0, k_m in {0,1,2}, and h = q-r.

Corridor constraints (at resonant positions 3m):
  r-corridor: P_r(3m) - 2m <= 0
  q-corridor: P_r(3m) - 2m + k_m >= 0

Global walk conditions (at ALL positions):
  S_r(j) = 3*P_r(j) - 2*j <= 0  for all j  (r=0 is argmax of S_r)
  S_r(h) <= S_r(j)               for all j  (q=h is argmin of S_r)

This tool:
1. Enumerates all boundary words k[1..d-1] for d up to max_d.
2. For each, tries all shifts h in {1,...,3d-1}.
3. Attempts to solve the binary coboundary equation + density + both
   corridor constraints + both global walk conditions.
4. Groups solutions by canonical necklace (lex-min rotation), filtering
   balanced (period-3-periodic) necklaces.
5. For each nonbalanced necklace, picks the plateau-optimized root
   (argmin A_r) and checks: k_{d-1}=2, interior zeros, suffix dominance.

Verified through d=10:
  - k_last_ne_2 = 0  (Fact A confirmed: k_{d-1}=2 always)
  - suffix_fail  = 0  (suffix dominance holds universally)
  - F_nonpos     = 0  (G > 0 for all nonbalanced all-inner-ones necklaces)
  - double_zero may be nonzero (Fact B is not universal; some necklaces have
    2+ interior zeros but still satisfy G>0 via suffix dominance)

Usage:
  uv run python tools/probe_coboundary_sat.py [--max-d N] [--no-plateau]
"""

import argparse
import math
from collections import defaultdict
from itertools import product
from fractions import Fraction


def coboundary_c(k_word, d):
    """
    Compute coboundary sequence c_i for i=0..3d-1 from boundary word.
    k_word: list of length d+1, k_word[0]=k_word[d]=0, k_word[m] in {0,1,2}.
    """
    n = 3 * d
    c = [0] * n
    for m in range(d):
        c[(3 * m - 1) % n] += k_word[m] - 1
        c[(3 * m) % n] += 1 - k_word[m]
        # c_{3m+1} = 0: no change needed
    return c


def solve_coboundary(c, h, d, k_word=None):
    """
    Solve a_{i+h} - a_i = c_i with a_i in {0,1}, sum=2d.
    If k_word is given, also enforces both corridor constraints:
      r-corridor: P_r(3m) - 2m <= 0
      q-corridor: P_r(3m) - 2m + k_m >= 0
    Returns list of all solutions (each a tuple of length 3d), or [].

    On each h-orbit, orbit sum of c must be 0 and cumulative c-heights must
    have range <= 1 for binary solvability.
    """
    n = 3 * d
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

    all_solutions = []
    orbit_lists = [sol[2] for sol in orbit_solutions]

    for combo in product(*orbit_lists):
        a = [0] * n
        total = 0
        for idx, (orbit, cum, _) in enumerate(orbit_solutions):
            a0 = combo[idx]
            for j, pos in enumerate(orbit):
                val = a0 + cum[j]
                a[pos] = val
                total += val

        if total != 2 * d:
            continue

        if k_word is not None:
            corridor_ok = True
            for m in range(1, d):
                r_prefix = sum(a[:3 * m])
                e_m = r_prefix - 2 * m
                km = k_word[m]
                if e_m > 0 or e_m + km < 0:
                    corridor_ok = False
                    break
            if not corridor_ok:
                continue

        # Global walk conditions:
        #   S_r(j) = 3*P_r(j) - 2*j   (centered walk, r rotated to 0)
        #   r=0 is argmax S_r:  S_r(j) <= S_r(0)=0  for all j
        #     i.e., 3*P_r(j) <= 2*j   (ballot condition)
        #   q=h is argmin S_r:  S_r(h) <= S_r(j)    for all j
        #     i.e., 3*P_r(h) - 2*h <= 3*P_r(j) - 2*j

        # Precompute prefix sums once for efficiency
        s_vals = [0] * (n + 1)
        for j in range(1, n + 1):
            s_vals[j] = s_vals[j - 1] + a[j - 1]
        # P_r(j) = s_vals[j]

        # r=0 ballot: 3*s_vals[j] <= 2*j for all j
        ballot_ok = all(3 * s_vals[j] <= 2 * j for j in range(1, n))
        if not ballot_ok:
            continue

        # q=h global argmin: 3*s_vals[h] - 2*h <= 3*s_vals[j] - 2*j for all j
        sh = 3 * s_vals[h] - 2 * h
        q_ok = all(sh <= 3 * s_vals[j] - 2 * j for j in range(n))
        if not q_ok:
            continue

        all_solutions.append(tuple(a))

    return all_solutions


def compute_A_r(a):
    """
    Compute A_r = sum_{t=1}^{n-1} 2^t * 3^{n-1-t} * 2^{P_r(t)}
    where P_r(t) = sum_{s=0}^{t-1} a[s] and a is the gap sequence with r at 0.
    """
    n = len(a)
    total = 0
    prefix = 0
    for t in range(1, n):
        prefix += a[t - 1]
        total += (2 ** t) * (3 ** (n - 1 - t)) * (2 ** prefix)
    return total


def canonical_rotation(a):
    """Return the lex-min cyclic rotation of tuple a."""
    n = len(a)
    aa = a + a
    best = a
    for i in range(1, n):
        rot = aa[i:i + n]
        if rot < best:
            best = rot
    return best


def check_suffix_dominance(k_interior):
    """Check sum_{m>=j} (k_m-1) >= 0 for all j=1..d-1."""
    s = [km - 1 for km in k_interior]
    for j in range(len(s)):
        if sum(s[j:]) < 0:
            return False
    return True


def F_value(k_interior):
    """Compute F(lambda) = sum_m (k_m-1)*lambda^m for lambda=32/27."""
    lam = Fraction(32, 27)
    total = Fraction(0)
    for m, km in enumerate(k_interior, start=1):
        total += Fraction(km - 1) * lam ** m
    return total


def is_balanced(a):
    """Check if gap sequence a is periodic with period U=3 (balanced necklace)."""
    n = len(a)
    return all(a[i] == a[i % 3] for i in range(n))


def check_boundary_word(k_interior, violations, stats, d, verbose):
    """Check a solvable boundary word (no plateau optimization)."""
    k_last = k_interior[-1]
    n_interior_zeros = sum(1 for km in k_interior[:-1] if km == 0)
    suffix_ok = check_suffix_dominance(k_interior)
    fval = F_value(k_interior)

    bad = []
    if k_last != 2:
        stats["k_last_ne_2"] += 1
        bad.append(f"k_last={k_last}")
    if n_interior_zeros >= 2:
        stats["double_zero"] += 1
        bad.append(f"double_zero(n={n_interior_zeros})")
    if not suffix_ok:
        stats["suffix_fail"] += 1
        bad.append("suffix_fail")
    if fval <= 0:
        stats["F_nonpos"] += 1
        bad.append(f"F_nonpos({float(fval):.4f})")

    if verbose or bad:
        print(f"  k={list(k_interior)}  k_last={k_last}  "
              f"interior_zeros={n_interior_zeros}  suffix_ok={suffix_ok}  F={float(fval):.4f}"
              + (f"  VIOLATION: {bad}" if bad else ""))
    if bad:
        violations.append((d, list(k_interior), bad))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-d", type=int, default=15)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--no-plateau", action="store_true",
                        help="Disable plateau optimization (original mode: "
                             "check each boundary word independently)")
    args = parser.parse_args()

    print("=" * 70)
    print("Coboundary SAT search: all-inner-ones necklaces, row (U=3,Z=2)")
    mode = "no-plateau (raw boundary words)" if args.no_plateau else "plateau-optimized"
    print(f"max d = {args.max_d}, mode = {mode}")
    print("=" * 70)

    violations = []
    stats = {
        "total_boundary_words": 0,
        "solvable": 0,
        "distinct_necklaces": 0,
        "k_last_ne_2": 0,
        "double_zero": 0,
        "suffix_fail": 0,
        "F_nonpos": 0,
    }

    for d in range(2, args.max_d + 1):
        n = 3 * d
        print(f"\nd={d} (u={n}, z={2*d}):")

        if args.no_plateau:
            # Original mode: check each solvable boundary word independently
            found_any = False
            for k_interior in product(range(3), repeat=d - 1):
                k_word = [0] + list(k_interior) + [0]
                stats["total_boundary_words"] += 1

                has_solution = False
                for h in range(1, n):
                    c = coboundary_c(k_word, d)
                    sols = solve_coboundary(c, h, d, k_word=k_word)
                    if sols:
                        has_solution = True
                        break

                if not has_solution:
                    continue

                stats["solvable"] += 1
                found_any = True
                check_boundary_word(k_interior, violations, stats, d, args.verbose)

            if not found_any:
                print("  (no solvable boundary words)")

        else:
            # Plateau-optimized mode: group solutions by canonical necklace,
            # pick argmin A_r, check that root's boundary sequence.
            #
            # necklace_data maps canon_key -> list of (k_interior, A_r, h)
            necklace_data = defaultdict(list)

            for k_interior in product(range(3), repeat=d - 1):
                k_word = [0] + list(k_interior) + [0]
                stats["total_boundary_words"] += 1
                c = coboundary_c(k_word, d)

                for h in range(1, n):
                    sols = solve_coboundary(c, h, d, k_word=k_word)
                    for sol in sols:
                        canon = canonical_rotation(sol)
                        A_r = compute_A_r(sol)
                        necklace_data[canon].append((k_interior, A_r, h))

            stats["distinct_necklaces"] += len(necklace_data)
            if not necklace_data:
                print("  (no solvable necklaces)")
                continue

            for canon, entries in sorted(necklace_data.items()):
                # Skip balanced (periodic) necklaces — outside theorem scope
                if is_balanced(canon):
                    continue

                # Plateau optimization: pick entry with minimum A_r
                min_entry = min(entries, key=lambda x: x[1])
                k_interior, A_r_min, h_min = min_entry

                stats["solvable"] += 1
                if args.verbose:
                    print(f"  necklace={list(canon)}  A_r_min={A_r_min}  "
                          f"h={h_min}  k={list(k_interior)}")

                check_boundary_word(k_interior, violations, stats, d, args.verbose)

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    for k, v in stats.items():
        print(f"  {k}: {v}")

    if violations:
        print(f"\nVIOLATIONS FOUND ({len(violations)}):")
        for d, k, bad in violations:
            print(f"  d={d} k={k}: {bad}")
    else:
        print("\nNo violations found.")
        if not args.no_plateau:
            print("  Under plateau optimization, all necklaces have k_{d-1}=2,")
            print("  at most one interior zero, suffix dominance, and F > 0.")


if __name__ == "__main__":
    main()
