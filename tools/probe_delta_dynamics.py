#!/usr/bin/env python3
"""
Delta-dynamics audit for zero-return block profiles in gap necklaces.

For each small (U,Z), enumerates:
  (A) Abstract admissible (p_s, delta_s) profiles for a zero-return block.
      Constraints:
        - p_0 = delta_0 = 0 (start of block)
        - delta_U = 0 (end of block = next zero return)
        - p_{s+1} - p_s in {0,1}        (binary r-corridor)
        - (p+delta)_{s+1} - (p+delta)_s in {0,1}  (binary q-corridor)
        - delta_s >= 1 for s=1,...,U-1  (no inner zero returns; zero returns only at
                                          multiples of U)
      Classifies each by Formula N (negative-block condition).

  (B) Actual block profiles extracted from all nonbalanced necklaces in row (dU, dZ)
      for small d >= 2. Compares against the abstract list.

Formula N: block charge e_m < 0 iff
    sum_{s=1}^{U-1} 2^{p_s - beta*s} * (2^{delta_s - 1} - 1) < 1
where beta = log2(3/2).

Usage:
  uv run python tools/probe_delta_dynamics.py [--max-U N] [--max-d N]
"""

import argparse
import math
from fractions import Fraction


# ─── Abstract profile enumeration ────────────────────────────────────────────

def enumerate_block_profiles(U):
    """
    Return all admissible (p, delta) sequences for a zero-return block of period U.

    Each entry is (p_list, delta_list) where:
      p_list[s] = r-corridor prefix count at step s  (p_0=0, increments in {0,1})
      delta_list[s] = Delta_t at step s              (delta_0=delta_U=0, >= 1 for inner)
    """
    profiles = []

    def dfs(s, p, delta, p_path, delta_path):
        if s == U:
            if delta == 0:
                profiles.append((list(p_path), list(delta_path)))
            return
        for r_step in (0, 1):
            for q_step in (0, 1):
                new_p = p + r_step
                new_delta = delta + q_step - r_step
                # delta must stay >= 0 throughout; additionally > 0 for inner steps
                # (no inner zero returns except at boundaries)
                inner = (s + 1 < U)  # True if next position is an inner position
                if inner and new_delta < 1:
                    continue
                if not inner and new_delta < 0:
                    continue
                p_path.append(new_p)
                delta_path.append(new_delta)
                dfs(s + 1, new_p, new_delta, p_path, delta_path)
                p_path.pop()
                delta_path.pop()

    dfs(0, 0, 0, [0], [0])
    return profiles


def formula_N_lhs(p_list, delta_list, U):
    """
    Exact rational value of Formula N LHS:
      sum_{s=1}^{U-1} 2^{p_s + s - 1} * (2^{delta_s} - 2) / 3^s

    Derived from: 2^{p_s - beta*s} * (2^{delta_s-1} - 1)
                = 2^{p_s} * (2/3)^s * (2^{delta_s-1} - 1)
                = 2^{p_s+s} / 3^s * (2^{delta_s-1} - 1)
                = 2^{p_s+s-1} * (2^{delta_s} - 2) / 3^s
    """
    total = Fraction(0)
    for s in range(1, U):
        d_s = delta_list[s]
        p_s = p_list[s]
        term = Fraction(2 ** (p_s + s - 1) * (2 ** d_s - 2), 3 ** s)
        total += term
    return total


def classify_profile(p_list, delta_list, U):
    lhs = formula_N_lhs(p_list, delta_list, U)
    if lhs < 1:
        return "negative", lhs
    elif lhs == 1:
        return "zero", lhs
    else:
        return "positive", lhs


def profile_key(p_list, delta_list):
    """Compact string representation for a profile."""
    U = len(delta_list) - 1
    inner_p = tuple(p_list[1:U + 1])
    inner_d = tuple(delta_list[1:U])
    return (inner_p, inner_d)


# ─── Necklace geometry (reused from probe_local_ladder_chain_charging.py) ────

def all_compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for first in range(n + 1):
        for rest in all_compositions(n - first, k - 1):
            yield (first,) + rest


def canonical(g):
    u = len(g)
    return min(tuple(g[(i + j) % u] for j in range(u)) for i in range(u))


def all_necklaces(u, z):
    seen = set()
    for g in all_compositions(z, u):
        c = canonical(g)
        if c not in seen:
            seen.add(c)
            yield c


def balanced_canonical(u, z):
    return canonical(
        tuple(math.floor((i + 1) * z / u) - math.floor(i * z / u) for i in range(u))
    )


def centered_walk(g):
    u = len(g)
    z = sum(g)
    frac = Fraction(z, u)
    S = [Fraction(0)] * u
    for i in range(1, u):
        S[i] = S[i - 1] + g[i - 1] - frac
    return S


def all_rooted(g):
    u = len(g)
    results = []
    for start in range(u):
        val = 0
        prefix = 0
        for t in range(u):
            val += (2 ** (t + prefix)) * (3 ** (u - 1 - t))
            prefix += g[(start + t) % u]
        results.append(val)
    return results


def find_extremal_pair(g, A, S):
    u = len(g)
    min_S = min(S)
    max_S = max(S)
    q = max((i for i in range(u) if S[i] == min_S), key=lambda i: A[i])
    r = min((i for i in range(u) if S[i] == max_S), key=lambda i: A[i])
    return q, r


def compute_profile_arrays(g, q, r):
    u = len(g)
    gq = tuple(g[(q + h) % u] for h in range(u))
    gr = tuple(g[(r + h) % u] for h in range(u))
    Pq = [0] * (u + 1)
    Pr = [0] * (u + 1)
    for t in range(u):
        Pq[t + 1] = Pq[t] + gq[t]
        Pr[t + 1] = Pr[t] + gr[t]
    Delta = [Pq[t + 1] - Pr[t + 1] for t in range(u - 1)]
    W = [2 ** (t + 1) * 3 ** (u - 2 - t) * 2 ** Pr[t + 1] for t in range(u - 1)]
    return Delta, W, Pq, Pr


def extract_block_profiles(Delta, Pq, Pr, U, d):
    """
    For each block m=1,...,d-1, extract (p_list, delta_list).
    Only includes blocks where Delta_{t0} = 0 (actual zero returns).
    Block m spans t = mU .. (m+1)U, i.e., s=0..U within the block.
    Delta is 0-indexed with Delta[i] = Delta_{i+1}.
    """
    blocks = []
    for m in range(1, d):
        t0 = m * U  # zero-return position
        # Check actual zero return: Delta[t0-1] = Delta_t0
        delta_at_t0 = Delta[t0 - 1] if t0 - 1 < len(Delta) else 0
        if delta_at_t0 != 0:
            continue  # skip: not a zero-return block

        p_list = []
        delta_list = []
        for s in range(U + 1):
            t = t0 + s
            if t <= len(Delta):
                p_list.append(Pr[t] - Pr[t0])
                delta_list.append(Delta[t - 1] if t - 1 < len(Delta) else 0)
            else:
                # t = u: wrap, Delta_u = 0
                p_list.append(Pr[t0 + U] - Pr[t0])
                delta_list.append(0)
        # Correct s=0 entry: Pr[t0]-Pr[t0]=0, Delta[t0-1]=0
        p_list[0] = 0
        delta_list[0] = 0
        blocks.append({
            "m": m,
            "p_list": p_list,
            "delta_list": delta_list,
            "delta_inner": tuple(delta_list[1:U]),
            "p_U": p_list[U],
        })
    return blocks


def block_charge(p_list, delta_list, Pr_block_start, U):
    """
    Compute E_m / W_{mU} = -2 + sum_{s=1}^{U-1} R_{m,s} * (2^{delta_s} - 2)
    where R_{m,s} = (2/3)^s * 2^{p_s}.
    Returns exact Fraction.
    """
    total = Fraction(-2)
    for s in range(1, U):
        d_s = delta_list[s]
        p_s = p_list[s]
        # R_{m,s} = 2^{p_s + s} / 3^s
        R = Fraction(2 ** (p_s + s), 3 ** s)
        total += R * (2 ** d_s - 2)
    return total


# ─── Main audit logic ─────────────────────────────────────────────────────────

def audit_abstract(U, verbose=True):
    profiles = enumerate_block_profiles(U)
    neg, zer, pos = [], [], []
    for p, d in profiles:
        cls, lhs = classify_profile(p, d, U)
        if cls == "negative":
            neg.append((p, d, lhs))
        elif cls == "zero":
            zer.append((p, d, lhs))
        else:
            pos.append((p, d, lhs))

    if verbose:
        print(f"\n{'='*60}")
        print(f"Abstract profiles for U={U}: {len(profiles)} total")
        print(f"  Negative: {len(neg)}, Zero: {len(zer)}, Positive: {len(pos)}")

        print(f"\n  Negative profiles (Formula N LHS < 1):")
        all_ones = all(dd == 1 for pp, dd, _ in neg for x in dd[1:U])
        for p, d, lhs in sorted(neg, key=lambda x: x[2]):
            inner_d = d[1:U]
            inner_p = p[1:U + 1]
            flag = " <-- ALL-ONES delta" if all(x == 1 for x in inner_d) else ""
            print(f"    delta_inner={list(inner_d)} p_inner={list(inner_p)} p_U={p[U]}"
                  f"  LHS={float(lhs):.4f} ({lhs}){flag}")

        if pos:
            print(f"\n  Non-negative profiles (Formula N LHS >= 1):")
            for p, d, lhs in sorted(pos, key=lambda x: -x[2])[:10]:
                inner_d = d[1:U]
                inner_p = p[1:U + 1]
                print(f"    delta_inner={list(inner_d)} p_inner={list(inner_p)} p_U={p[U]}"
                      f"  LHS={float(lhs):.4f}")

    return neg, zer, pos


def audit_actual(U, Z, d_max, verbose=True):
    """
    For row (dU, dZ) with d=2..d_max, extract all actual zero-return block profiles
    from nonbalanced necklaces. Report which are negative and their delta profiles.
    """
    if verbose:
        print(f"\n{'─'*60}")
        print(f"Actual blocks for (U={U}, Z={Z}), d=2..{d_max}:")

    all_actual_neg = {}   # profile_key -> count
    all_actual_pos = {}

    for d in range(2, d_max + 1):
        u = d * U
        z = d * Z
        if math.gcd(u, z) != d:
            continue
        if Fraction(2 ** (U + Z), 3 ** U) <= 1:
            continue

        bal = balanced_canonical(u, z)
        B = 3 ** (u - 1)

        for g in all_necklaces(u, z):
            if canonical(g) == bal:
                continue
            F = all_rooted(g)
            A = [f - B for f in F]
            S = centered_walk(g)
            q, r = find_extremal_pair(g, A, S)
            Delta, W, Pq, Pr = compute_profile_arrays(g, q, r)

            block_data = extract_block_profiles(Delta, Pq, Pr, U, d)
            for bd in block_data:
                p = bd["p_list"]
                dl = bd["delta_list"]
                lhs = formula_N_lhs(p, dl, U)
                key = profile_key(p, dl)
                if lhs < 1:
                    all_actual_neg[key] = all_actual_neg.get(key, 0) + 1
                else:
                    all_actual_pos[key] = all_actual_pos.get(key, 0) + 1

    if verbose:
        print(f"  Negative block profiles observed:")
        if not all_actual_neg:
            print("    (none)")
        for (inner_p, inner_d), cnt in sorted(all_actual_neg.items(),
                                               key=lambda x: -x[1]):
            print(f"    delta_inner={list(inner_d)} p_inner={list(inner_p)}  count={cnt}")
        print(f"  Positive block profiles observed: {len(all_actual_pos)} distinct")

    return all_actual_neg, all_actual_pos


def check_all_ones(U, Z, d_max):
    """Check whether the all-ones inner delta tuple actually occurs."""
    for d in range(2, d_max + 1):
        u = d * U
        z = d * Z
        if math.gcd(u, z) != d:
            continue
        if Fraction(2 ** (U + Z), 3 ** U) <= 1:
            continue

        bal = balanced_canonical(u, z)
        B = 3 ** (u - 1)

        for g in all_necklaces(u, z):
            if canonical(g) == bal:
                continue
            F = all_rooted(g)
            A = [f - B for f in F]
            S = centered_walk(g)
            q, r = find_extremal_pair(g, A, S)
            Delta, W, Pq, Pr = compute_profile_arrays(g, q, r)

            block_data = extract_block_profiles(Delta, Pq, Pr, U, d)
            for bd in block_data:
                inner_d = bd["delta_inner"]
                if all(x == 1 for x in inner_d):
                    return True, g, bd["m"], d
    return False, None, None, None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-U", type=int, default=5, help="Max primitive period to audit")
    parser.add_argument("--max-d", type=int, default=6, help="Max multiplicity d")
    args = parser.parse_args()

    print("=" * 60)
    print("ABSTRACT PROFILE AUDIT (Formula N classification)")
    print("=" * 60)
    for U in range(2, args.max_U + 1):
        audit_abstract(U, verbose=True)

    print("\n" + "=" * 60)
    print("ACTUAL BLOCK PROFILE AUDIT (from real necklaces)")
    print("=" * 60)

    # Positive rows (U,Z) with lambda = 2^{U+Z}/3^U > 1
    positive_rows = []
    for U in range(2, args.max_U + 1):
        for Z in range(1, U + 1):
            if Fraction(2 ** (U + Z), 3 ** U) > 1:
                positive_rows.append((U, Z))

    for U, Z in positive_rows[:12]:
        audit_actual(U, Z, args.max_d, verbose=True)

    print("\n" + "=" * 60)
    print("ALL-ONES INNER DELTA OCCURRENCE CHECK")
    print("=" * 60)
    for U, Z in positive_rows[:8]:
        found, g, m, d = check_all_ones(U, Z, args.max_d)
        if found:
            print(f"  (U={U}, Z={Z}): ALL-ONES found! necklace={g}, block m={m}, d={d}")
        else:
            print(f"  (U={U}, Z={Z}): all-ones NOT found in d=2..{args.max_d}")


if __name__ == "__main__":
    main()
