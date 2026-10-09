#!/usr/bin/env python3
"""BIRCH03/16: bounded exact same-source high-excess reset-packet witness test.

Execute only after fr03/BIRCH03-16-files/run.md is committed.
No external access, imports outside Python standard library, or actual cycle claims.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
import json
import sys

n, u, z = 217976794617, 137528045312, 80448749305
s, h, r, ell, Q = 1000, 9, 22, 33, 5
R, E, G = r + ell, r + 2 * ell + Q, ell + Q
LIMIT, GOAL = 150000, 3
MOD = 1 << (E + 2)
INV = pow(pow(3, R, MOD), -1, MOD)
P3 = [3**j for j in range(R + 1)]
base_A_num = P3[s] if s <= R else 3**s
ms = (s*n)//u
base_A_den = 1 << (ms - h)
root_lo, root_hi = (1 << 71) + 3, 1 << 75
floor_state = 1 << 71

assert n == u + z
assert 2 * ell + 5 * Q <= 3 * r + 29
assert P3[R] * 64 > (1 << E)  # original ARR c>1/64
assert 0 < ms-h
assert 0 < s-1 and s+R+1 < u

def val2(q):
    if q <= 0:
        raise ValueError("v2 input must be positive")
    return (q & -q).bit_length() - 1

def U(t):
    return t*z//u

def positive_numerator(d):
    p = 0
    ans = 0
    for j in range(ell):
        ans += (3 ** (ell-1-j)) << p
        p += 2 + d[j]
    assert p == 2*ell+Q
    return ans

def complete_validation(X, x, d, p_approx):
    letters = [1]*r + [2+q for q in d]
    states = [X]
    heights = [h]
    for j, e in enumerate(letters):
        Z = 3*states[-1]+1
        if val2(Z) != e:
            return None, "incorrect_actual_exponent"
        states.append(Z >> e)
        hj = heights[-1]+1+(U(s+j+1)-U(s+j))-e
        if hj < 0:
            return None, "negative_height"
        heights.append(hj)
    Y = states[-1]
    if Y%4 != 3 or val2(3*Y+1) != 1:
        return None, "not_complete_next_reset"
    successor = (3*Y+1)//2
    states.append(successor)
    heights.append(heights[-1] + (U(s+R+1)-U(s+R)))
    if min(states) < floor_state:
        return None, "physical_floor_failure"
    if any(v%2 != 1 or v%3 == 0 for v in states):
        return None, "odd_or_three_unit_failure"
    F = 2*((P3[R]*(X+1) + (1 << (R+G+1)) - 1) // (1 << (R+G+1)))
    if F != Y+1:
        return None, "actual_R5_map_failure"

    # At the original high-excess source, attach one *actual*
    # earlier e>=2 edge, not an independent formal genealogy.
    candidates = (2,4) if X%3 == 1 else (3,5)
    chosen = next((ep for ep in candidates
                   if ((1 << ep)*X - 1)//3 % 3 != 0), None)
    if chosen is None:
        return None, "no_three_unit_predecessor"
    Vnum = (1 << chosen)*X - 1
    if Vnum%3:
        return None, "nonintegral_predecessor"
    V = Vnum//3
    hp = h+chosen-1-(U(s)-U(s-1))
    if V <= X or V%2 != 1 or V%3 == 0 or hp < 0 or U(s-1) < hp:
        return None, "predecessor_height_or_domain_failure"
    if val2(3*V+1) != chosen:
        return None, "wrong_predecessor_exponent"

    # Same scalar root x and *all* actual corresponding phase corridors:
    # P_t = X_t/A_t - x.  It grows by 1/(3 A_t) at every actual edge.
    A = Fraction(base_A_num, base_A_den)
    P = Fraction(X, 1)/A - x
    if not (2 <= P < 4):
        return None, "source_phase_clock_failure"
    first_P, last_P = P, None
    for j, e in enumerate(letters+[1]):
        if not (0 < P < 42):
            return None, "joint_fine_phase_clock_failure"
        P = P + Fraction(1,3)/A
        A *= Fraction(3,1 << e)
        if states[j+1]/A - x != P:
            return None, "exact_source_clock_mismatch"
    last_P = P
    if not (0 < P < 42):  # all <42 << delta*x by accepted C6
        return None, "exit_fine_phase_clock_failure"
    A_prev = Fraction(base_A_num * (1 << chosen),base_A_den*3)
    P_prev = Fraction(V,1)/A_prev-x
    if not (0 < P_prev < first_P < last_P):
        return None, "incoming_phase_clock_failure"
    if first_P-P_prev != Fraction(1,3)/A_prev:
        return None, "incoming_phase_step_identity_failure"

    return {
        "s": s, "r": r, "ell": ell, "Q": Q, "h_source": h,
        "sparse_excess": [[i,q] for i,q in enumerate(d) if q],
        "source_X": str(X), "scalar_root_x": str(x),
        "incoming_exponent": chosen, "incoming_state": str(V),
        "postzero_T": str(states[r]), "next_reset_Y": str(Y),
        "after_reset": str(successor),
        "end_height": heights[R], "after_reset_height": heights[R+1],
        "source_phase_clock": str(first_P),
        "end_phase_clock": str(last_P),
        "R5_verified": True, "all_actual_edges": len(letters)+2,
        "min_state": str(min([V]+states)),
        "root_head_licensed": False,
        "global_ARR_membership_verified": False,
        "global_integer_path_closed": False
    }, "success"

def run():
    counters = Counter()
    witnesses = []
    for inds in combinations_with_replacement(range(ell), Q):
        if counters["tested_words"] >= LIMIT or len(witnesses) >= GOAL:
            break
        counters["tested_words"] += 1
        d = [0]*ell
        for t in inds:
            d[t] += 1
        N_plus = positive_numerator(d)
        N = P3[ell]*(P3[r] - (1 << r)) + (1 << r)*N_plus
        X = ((3 * (1 << E) - N) * INV) % MOD
        if not (0 < X < MOD and X%2 == 1):
            counters["source_residue_failure"] += 1
            continue
        if X%3 == 0:
            counters["source_divisible_by_three"] += 1
            continue
        x_floor = (X*base_A_den)//base_A_num
        x = x_floor-2 if (x_floor-2)%2 else x_floor-3
        if not (root_lo <= x < root_hi):
            counters["root_range_failure"] += 1
            continue
        counters["root_eligible_cylinders"] += 1
        if not (2*base_A_num <= X*base_A_den-x*base_A_num < 4*base_A_num):
            counters["bad_root_placement"] += 1
            continue
        witness, reason = complete_validation(X,x,d,None)
        if witness is None:
            counters[reason] += 1
            continue
        counters["verified_complete_packets"] += 1
        witnesses.append(witness)
    print(json.dumps({"test_id":"BIRCH03-16","python":sys.version.split()[0],
                      "cap":LIMIT,"target_witnesses":GOAL,
                      "counters":dict(counters),"witnesses":witnesses},
                     indent=2,sort_keys=True))
if __name__ == "__main__":
    run()
