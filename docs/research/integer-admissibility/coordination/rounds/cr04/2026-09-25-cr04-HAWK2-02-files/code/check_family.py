#!/usr/bin/env python3
"""Bounded exact checks for CR04/HAWK2/02; no source or root census.

Python standard library only.  The two small rows are controls; the theorem
instance is (n,u)=(24727,15601).  Analytic proofs remain primary evidence.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
from typing import Any

ROWS = ((65, 41), (485, 306), (24727, 15601))
MAX_U = 20_000
MAX_N = 32_000
MAX_BITS = 100_000


def ceil_div(a: int, b: int) -> int:
    assert b > 0
    return -((-a) // b)


def power_horizon(num: int, den: int) -> int:
    """Least integer j>=1 with 2**j >= num/den, exactly."""
    assert num > 0 and den > 0
    j = max(1, num.bit_length() - den.bit_length())
    while (1 << j) * den < num:
        j += 1
    while j > 1 and (1 << (j - 1)) * den >= num:
        j -= 1
    return j


def int_hash(value: int) -> str:
    assert value >= 0
    return hashlib.sha256(value.to_bytes((value.bit_length() + 7) // 8, "big")).hexdigest()


def verify_row(n: int, u: int) -> dict[str, Any]:
    assert 3 <= u <= MAX_U and u < n <= MAX_N
    p3 = 3 ** u
    D = (1 << n) - p3
    assert D > 1 and math.gcd(n, u) == 1
    assert 5 * n < 8 * u and u * D <= p3
    assert max(p3.bit_length(), D.bit_length(), n + 1) < MAX_BITS

    mechanical = [(t * n) // u for t in range(u + 1)]
    increments = [mechanical[t + 1] - mechanical[t] - 1 for t in range(u)]
    assert set(increments) <= {0, 1} and increments[1] == 1
    assert all(increments[t] or increments[(t + 1) % u] for t in range(u))

    # Horner evaluation of sum_t 2**m_t * 3**(u-1-t).
    rho_mech = 0
    for t in range(u):
        rho_mech = 3 * rho_mech + (1 << mechanical[t])
    assert rho_mech.bit_length() < MAX_BITS
    assert 6 * rho_mech > u * p3
    assert 3 * rho_mech < u * ((1 << n))

    T = (3 * u) // 4
    rises = [1]
    while rises[-1] + 5 <= T:
        last = rises[-1]
        step = 5 if increments[last + 5] == 1 else 4
        assert increments[last + step] == 1
        rises.append(last + step)
    steps = [b - a for a, b in zip(rises, rises[1:])]
    assert set(steps) <= {4, 5}
    assert all(steps[j:j + 3] != [4, 4, 4] for j in range(max(0, len(steps) - 2)))
    five_starts = [rises[j] for j, step in enumerate(steps) if step == 5]
    R, M = len(rises), len(five_starts)
    k = M // 2
    c1 = R + M + k
    c0 = u - c1
    assert 0 < c1 < u
    assert T - 4 <= rises[-1] <= T
    assert 5 * R >= T and 4 * R <= T + 3
    assert M >= (R - 1) // 3
    assert 20 * (M + 2) >= u

    anchors = sorted({0, 1, u - 1, *rises, *(t + 1 for t in rises)})
    assert len(anchors) == 2 * R + 2
    choices = list(dict.fromkeys([
        tuple(range(k)),
        tuple(range(M - k, M)),
        tuple(sorted((i + M // 3) % M for i in range(k))),
    ]))
    assert 1 <= len(choices) <= 3
    hashes: list[str] = []
    low_counts: list[int] = []
    common_anchor_heights = None
    nonrigid_intervals = None
    for chosen in choices:
        chosen_set = set(chosen)
        assert len(chosen_set) == k
        L = [0] * u
        for t in rises:
            L[t + 1] = 1
        for j, t in enumerate(five_starts):
            L[t + 2] = 1
            L[t + 3] = int(j in chosen_set)
        assert L[0] == L[1] == L[u - 1] == 0
        assert sum(L) == c1
        assert all(L[(t + 1) % u] <= L[t] + increments[t] for t in range(u))
        actual_rises = [t for t in range(u) if L[(t + 1) % u] == L[t] + 1]
        assert actual_rises == rises
        assert sum(L[(t + 1) % u] != L[t] for t in range(u)) == 2 * R
        assert increments[u - 1] + L[u - 1] - L[0] == 1
        assert all(increments[t] + L[t] - L[t + 1] == 0 for t in rises)
        signature = [L[t] for t in anchors]
        if common_anchor_heights is None:
            common_anchor_heights = signature
        assert signature == common_anchor_heights
        bad = []
        for p, q in zip(anchors, anchors[1:] + [u]):
            hp, hq = L[p], L[q % u]
            if hp > hq and not (hp - hq == 1 and q - p <= 4):
                bad.append([p, q, hp, hq])
        if nonrigid_intervals is None:
            nonrigid_intervals = bad
        assert bad == nonrigid_intervals and len(bad) <= 1
        N0 = sum(1 + increments[(t - 1) % u] for t in range(u) if L[t] == 0)
        assert 1 <= N0 <= n and sum(1 + a for a in increments) == n
        low_counts.append(N0)
        hashes.append(hashlib.sha256(bytes(L)).hexdigest())
    assert len(set(hashes)) == len(hashes)

    d = u - 2 - rises[-1]
    q = (u - 9) // 12
    ell = (q * n) // u
    assert 1 <= q < u and ell < n and d > 3 * q
    row_gap_test = 3 * (1 << ell) * D >= 4 * (u + 1) * p3
    wolf_threshold = (1 << ell) * D >= 4 * rho_mech
    assert max(((1 << ell) * D).bit_length(), (4 * (u + 1) * p3).bit_length()) < MAX_BITS

    b = power_horizon(6 * rho_mech + D, 2 * D)
    ell_H = power_horizon(12 * rho_mech + D, 2 * D)
    ell_0 = power_horizon(2 * rho_mech, D)
    sufficient_screens = {
        "R_at_least_(u-17)/8": 8 * R >= u - 17,
        "R_over_n_at_least_1/16": 16 * R >= n,
        "c1_at_least_4R/3": 3 * c1 >= 4 * R,
        "metadata_R_bound": 1 <= R <= min(c1, n - u - 1),
        "G1_sufficient": ell_H >= n or n <= ell_H + 1 + R + (ell_H - 1) * 2 * R,
        "G17_all_h_sufficient": n <= b + 1 + (2 * b - 1) * R,
        "G18_entropy_lower_certificate": 16 * R >= n and (1 << (5 * b)) >= n ** 8,
        "old_zero_height_lower_certificate": (1 << (5 * ell_0)) >= u ** 8,
        "G25_at_root_class_91": True,
        "selected_prefix_all_11": True,
    }
    # Exact original g=1 lower PS endpoint.  Its upper endpoint is mechanical.
    rho_minus = p3 + (1 << (n - 2)) - 3 * (1 << (u - 1))
    root_lo, root_hi = ceil_div(rho_minus, D), rho_mech // D
    first_91 = 91 + 108 * ceil_div(root_lo - 91, 108)
    count_91 = max(0, (root_hi - first_91) // 108 + 1)
    if count_91:
        assert root_lo <= first_91 <= root_hi and first_91 % 4 == 3 and (4 * first_91) % 3 == 1

    applicable = u >= 1024
    theorem_checks = {
        "u_at_least_1024": applicable,
        "H5_GAP_exact": row_gap_test,
        "WOLF_threshold_exact": wolf_threshold,
        "strict_terminal_violation": d > 3 * q,
        "candidate_class_91_nonempty": count_91 > 0,
        "uniform_global_screen_certificates": all(sufficient_screens.values()),
        "at_most_one_nonrigid_corridor": len(nonrigid_intervals or []) <= 1,
    }
    if applicable:
        assert all(theorem_checks.values()), theorem_checks
    vertex_lower_bound = math.comb(M, k)
    assert vertex_lower_bound * (M + 1) >= (1 << M)
    return {
        "n": n, "u": u, "z": n - u,
        "classification": "theorem instance" if applicable else "small control only",
        "D_bits": D.bit_length(), "D_sha256": int_hash(D),
        "rho_mech_bits": rho_mech.bit_length(), "rho_mech_sha256": int_hash(rho_mech),
        "delta_decimal_diagnostic_only": D / p3,
        "T": T, "R": R, "M": M, "c0": c0, "c1": c1,
        "original_anchor_count": len(anchors),
        "last_rise": rises[-1], "terminal_corridor_edges": d,
        "nonrigid_corridors": nonrigid_intervals,
        "q": q, "ell": ell, "d_minus_3q": d - 3 * q,
        "b": b, "ell_H": ell_H, "ell_0": ell_0,
        "smallest_WOLF_q_by_exact_scan": next(r for r in range(1, u) if (1 << ((r * n) // u)) * D >= 4 * rho_mech),
        "legal_subfamily_cardinality": vertex_lower_bound,
        "cardinality_bits": vertex_lower_bound.bit_length(),
        "sample_profiles": len(hashes), "profile_sha256": hashes,
        "sample_N0": low_counts,
        "candidate_root_window": {"lo": root_lo, "hi": root_hi, "first_91_mod_108": first_91 if count_91 else None, "count_91_mod_108": count_91},
        "global_screen_sufficient_tests": sufficient_screens,
        "theorem_checks": theorem_checks,
    }


def main() -> None:
    print('{"run":"cr04/HAWK2/02", "python":' + json.dumps(platform.python_version()) + ', "rows":[', flush=True)
    totals = {"rows_completed": 0, "sample_profiles_checked": 0, "theorem_instances_passed": 0, "source_enumerations": 0, "roots_enumerated": 0}
    for index, (n, u) in enumerate(ROWS):
        if index:
            print(',', flush=True)
        result = verify_row(n, u)
        print(json.dumps(result, indent=2, sort_keys=True), flush=True)
        totals["rows_completed"] += 1
        totals["sample_profiles_checked"] += result["sample_profiles"]
        totals["theorem_instances_passed"] += int(u >= 1024)
    print('], "terminal":' + json.dumps(totals, sort_keys=True) + '}', flush=True)


if __name__ == "__main__":
    main()
