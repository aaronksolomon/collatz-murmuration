#!/usr/bin/env python3
"""
Check 2 failure analysis: prefix failures with no competing max root.

For each all-inner-ones necklace (U=3, Z=2, d up to max_d):
  - Enumerate all gap sequences 'a' that satisfy ballot + argmin conditions
    but are NOT the plateau root (i.e., not argmin-A among max-walk roots)
  - For each non-plateau ballot root with prefix failure p_j >= 2:
    * Find ALL positions in M = {i : S(i) = max S} (not just multiples of U)
    * For each r' in M, compute A_{r'}
    * Record whether any r' in M satisfies A_{r'} < A_r
  - "Check 2 failures" = cases where p_j >= 2 but no r' in M has A_{r'} < A_r

Also reports:
  - For each failure: the full list of M positions and their A values
  - Whether the correct plateau root does have p_j <= 1 (confirming it's resolved by
    switching to the plateau root)
  - Distribution of M (max walk roots) by residue mod U

Usage:
  uv run python tools/probe_check2_prefix_failures.py [--max-d N] [--verbose]
"""

import argparse
import math
from collections import defaultdict
from itertools import product


def coboundary_c(k_word, d, U=3):
    n = U * d
    c = [0] * n
    for m in range(d):
        c[(U * m) % n] += 1 - k_word[m]
        c[(U * m + U - 1) % n] += k_word[m + 1] - 1
    return c


def solve_coboundary_all(c, h, d, U, Z, k_word=None):
    """
    Return all binary solutions to a_{i+h} - a_i = c_i with sum = Z*d.
    Enforces corridor constraints and global ballot + q-argmin conditions.
    Returns list of solution tuples.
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

    orbit_contributions = []
    for orbit, cum, valid_a0 in orbit_solutions:
        choices = []
        for a0 in valid_a0:
            vals = [(pos, a0 + cum[j]) for j, pos in enumerate(orbit)]
            choices.append((vals, sum(v for _, v in vals)))
        orbit_contributions.append(choices)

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


def compute_A(a):
    """A_r = sum_{t=1}^{n-1} 2^t * 3^{n-1-t} * 2^{P_r(t)}."""
    n = len(a)
    total = 0
    prefix = 0
    for t in range(1, n):
        prefix += a[t - 1]
        total += (2 ** t) * (3 ** (n - 1 - t)) * (2 ** prefix)
    return total


def centered_walk(a, U, Z):
    """S(j) = U*P_r(j) - Z*j for j=0..n."""
    n = len(a)
    s = [0] * (n + 1)
    for j in range(1, n + 1):
        s[j] = s[j - 1] + a[j - 1]
    return [U * s[j] - Z * j for j in range(n + 1)]


def rotate(a, r):
    """Rotate sequence a by r positions (a[r], a[r+1], ..., a[r-1])."""
    n = len(a)
    return tuple(a[(i + r) % n] for i in range(n))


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
    return all(a[i] == a[i % U] for i in range(len(a)))


def get_k_word_from_root(a, d, U):
    """Extract boundary word k_m from gap sequence a rooted at 0."""
    n = U * d
    k_word = [0] * (d + 1)
    for m in range(d):
        k_word[m] = a[U * m]  # k_m = 1 in all-inner-ones; actually it's the gap value
    # In all-inner-ones, a[Um] in {0,1} and k_m = sum of a in block [Um, U(m+1))
    # Actually k_m = a[Um+h] - a[Um] + 1 from coboundary relation a_{Um+h}-a_{Um}=1-k_m
    # But simpler: k_m = block sum in [Um, U(m+1)), i.e., sum(a[Um:U(m+1)])
    # Wait -- in all-inner-ones, the gap word is all 1s in non-resonant positions.
    # Let's just read k_m from the coboundary relation directly.
    # We need the actual k_m from the suffix dominance perspective.
    # k_m is defined by c_{Um} = 1 - k_m, and c_{Um} = a_{Um+h} - a_{Um}.
    # But h is the shift, so we need h to compute this.
    # Instead, use: in all-inner-ones, k_m = sum of gap sequence bits in block m of length U.
    # Actually no. k_m in the boundary word sense is: k_m = floor(Z*m_end/u) - floor(Z*m_start/u)
    # Let's use the block-sum definition: k_m = sum(a[U*m : U*(m+1)])
    k = [0] * d
    for m in range(d):
        k[m] = sum(a[U * m: U * (m + 1)])
    return k  # k[m] for m=0..d-1, where k[0]=k[d-1] boundary behavior varies


def prefix_sums_k(a, d, U, h):
    """
    Given gap sequence a (rooted at some r) and shift h,
    compute s_m = k_m - 1 and prefix sums p_j = sum_{m=1}^j s_m.
    k_m is determined by a_{Um+h} - a_{Um} = 1 - k_m, so k_m = 1 - (a_{Um+h} - a_{Um}).
    """
    n = U * d
    s_m = []
    for m in range(d):
        # k_m = 1 - c_{Um} where c_{Um} = a_{(Um+h)%n} - a[Um]
        diff = a[(U * m + h) % n] - a[U * m]  # = c_{Um} = 1 - k_m
        k_m = 1 - diff
        s_m.append(k_m - 1)  # s_m = k_m - 1

    # p_j = sum_{m=1}^{j} s_m (note: m starts at 1, s_m[0] is m=0)
    p = [0] * d  # p[j] for j=1..d-1
    running = 0
    for j in range(1, d):
        running += s_m[j]
        p[j] = running

    return s_m, p


def find_all_max_roots(a, U, Z):
    """
    Find all positions i (0-indexed) where S(i) = max S.
    S(i) = U*P_r(i) - Z*i, rooted at position 0 (i.e., a is already rotated).
    Returns list of (position, S_value, A_value).
    """
    n = len(a)
    sw = centered_walk(a, U, Z)
    max_s = sw[0]  # S(0) = 0 since a is ballot-rooted
    # All max roots
    max_roots = []
    for i in range(n):
        if sw[i] == max_s:
            a_rotated = rotate(a, i)
            A_i = compute_A(a_rotated)
            max_roots.append((i, sw[i], A_i))
    return max_roots


def main():
    U, Z = 3, 2

    parser = argparse.ArgumentParser()
    parser.add_argument("--max-d", type=int, default=10)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    print("=" * 72)
    print(f"Check 2 failure analysis: U={U}, Z={Z}, d up to {args.max_d}")
    print("Looking for: non-plateau ballot roots with p_j>=2 AND no r'∈M with A_{r'}<A_r")
    print("=" * 72)

    total_necklaces = 0
    total_nonplateau_roots = 0
    total_prefix_failures = 0
    total_check2_failures = 0

    check2_failures = []

    for d in range(2, args.max_d + 1):
        n = U * d

        # Collect ALL gap sequences per necklace (across all k_words and h values)
        necklace_data = defaultdict(list)  # canon -> list of (a, A_r, h, k_interior)

        for k_interior in product(range(3), repeat=d - 1):
            k_word = [0] + list(k_interior) + [0]
            c = coboundary_c(k_word, d, U)
            for h in range(1, n):
                sols = solve_coboundary_all(c, h, d, U, Z, k_word=k_word)
                for sol in sols:
                    canon = canonical_rotation(sol)
                    A_r = compute_A(sol)
                    necklace_data[canon].append((sol, A_r, h, k_interior))

        for canon, entries in sorted(necklace_data.items()):
            if is_balanced(canon, U):
                continue
            total_necklaces += 1

            # Find plateau root: argmin A_r among all entries
            plateau_entry = min(entries, key=lambda x: x[1])
            plateau_a, plateau_A, plateau_h, plateau_k = plateau_entry

            # Check plateau root has no prefix failure (sanity check)
            _, plateau_p = prefix_sums_k(plateau_a, d, U, plateau_h)
            plateau_max_p = max(plateau_p[1:d]) if d > 1 else 0
            if plateau_max_p >= 2:
                print(f"  WARNING: plateau root has prefix failure d={d} k={list(plateau_k)} p={plateau_p}")

            # Find all distinct roots (by position in the canonical form)
            # Each entry has a gap sequence; the "root" is position 0 in that sequence.
            # Different entries with different h but same a represent the same root.
            # We group by gap sequence a to get distinct roots.
            seen_roots = {}  # a_tuple -> (A, h, k_interior)
            for (a, A_r, h, k_interior) in entries:
                if a not in seen_roots:
                    seen_roots[a] = (A_r, h, k_interior)

            for a, (A_r, h, k_interior) in seen_roots.items():
                if a == plateau_a:
                    continue  # skip plateau root itself
                total_nonplateau_roots += 1

                # Compute prefix sums for this root
                _, p = prefix_sums_k(a, d, U, h)
                max_p = max(p[1:d]) if d > 1 else 0

                if max_p < 2:
                    continue  # no prefix failure, not interesting

                total_prefix_failures += 1

                # Find ALL max-walk roots and their A values
                all_max_roots = find_all_max_roots(list(a), U, Z)
                # all_max_roots: list of (position, S_value, A_i)

                # Check: is there any r' in M with A_{r'} < A_r?
                better_roots = [(pos, S_val, A_i) for (pos, S_val, A_i) in all_max_roots
                                if A_i < A_r]

                if better_roots:
                    # A-comparison route works for this case
                    pass
                else:
                    total_check2_failures += 1
                    check2_failures.append({
                        'd': d, 'n': n,
                        'a': a,
                        'A_r': A_r,
                        'h': h,
                        'k_interior': k_interior,
                        'max_p': max_p,
                        'p': p,
                        'all_max_roots': all_max_roots,
                        'plateau_A': plateau_A,
                        'plateau_k': plateau_k,
                        'plateau_h': plateau_h,
                    })

                    if args.verbose or total_check2_failures <= 20:
                        print(f"\n  FAIL d={d} k={list(k_interior)} h={h} A_r={A_r} max_p={max_p}")
                        print(f"       M positions and A values:")
                        for pos, sv, Ai in sorted(all_max_roots, key=lambda x: x[2]):
                            marker = " <-- plateau" if Ai == plateau_A else ""
                            res = pos % U
                            print(f"         r'={pos} (mod U: {res}) S={sv} A={Ai}{marker}")
                        print(f"       plateau root: k={list(plateau_k)} h={plateau_h} A={plateau_A}")

    print("\n" + "=" * 72)
    print("SUMMARY")
    print("=" * 72)
    print(f"  Total distinct necklaces: {total_necklaces}")
    print(f"  Total non-plateau ballot roots seen: {total_nonplateau_roots}")
    print(f"  Non-plateau roots with prefix failure (p_j>=2): {total_prefix_failures}")
    print(f"  Check 2 failures (prefix fail, no r'∈M with A<A_r): {total_check2_failures}")

    if check2_failures:
        print(f"\nDetailed Check 2 failures ({len(check2_failures)} total):")
        # Group by d
        by_d = defaultdict(list)
        for f in check2_failures:
            by_d[f['d']].append(f)
        for d_val in sorted(by_d.keys()):
            print(f"\n  d={d_val}: {len(by_d[d_val])} failures")
            for f in by_d[d_val][:5]:  # show first 5 per d
                k = list(f['k_interior'])
                h = f['h']
                A_r = f['A_r']
                max_p = f['max_p']
                # Residues of M positions
                m_residues = sorted(set(pos % U for pos, _, _ in f['all_max_roots']))
                m_at_resonant = [pos for pos, _, _ in f['all_max_roots'] if pos % U == 0]
                m_at_nonres = [pos for pos, _, _ in f['all_max_roots'] if pos % U != 0]
                print(f"    k={k} h={h} max_p={max_p}")
                print(f"      M residues mod U={U}: {m_residues}")
                print(f"      M∩resonant (mU): {m_at_resonant}  M∩nonresonant: {m_at_nonres}")
                print(f"      A values in M: {sorted(A for _,_,A in f['all_max_roots'])}")
                print(f"      This root A_r={A_r}, plateau A={f['plateau_A']}")

        # Analyze residue patterns
        print("\n  Residue analysis of M in Check 2 failures:")
        resonant_only = sum(1 for f in check2_failures
                            if all(pos % U == 0 for pos, _, _ in f['all_max_roots']))
        has_nonres = sum(1 for f in check2_failures
                         if any(pos % U != 0 for pos, _, _ in f['all_max_roots']))
        print(f"    Failures where M ⊆ resonant positions (mU only): {resonant_only}")
        print(f"    Failures where M contains non-resonant positions: {has_nonres}")

        # Analyze: does the plateau root appear in M of non-plateau root?
        plateau_in_M = sum(1 for f in check2_failures
                           if any(abs(A - f['plateau_A']) < 1e-9
                                  for _, _, A in f['all_max_roots']))
        print(f"    Failures where plateau A is in M: {plateau_in_M}")

        # Show A comparison: current root vs plateau
        a_diffs = [(f['A_r'] - f['plateau_A']) for f in check2_failures]
        print(f"    A_r - A_plateau range: [{min(a_diffs)}, {max(a_diffs)}]")
        print(f"    All A_r > A_plateau: {all(d > 0 for d in a_diffs)}")


if __name__ == "__main__":
    main()
