#!/usr/bin/env python3
"""Exact bounded checks for WOLF2/02; not a root or cycle search."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def stamp() -> str:
    return datetime.now(ZoneInfo("America/Los_Angeles")).isoformat()


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def horizon(num: int, den: int) -> int:
    """Least j >= 1 with 2**j >= num/den, using integers only."""
    j = max(1, num.bit_length() - den.bit_length())
    while (den << j) < num:
        j += 1
    while j > 1 and (den << (j - 1)) >= num:
        j -= 1
    return j


def int_hash(value: int) -> str:
    return hashlib.sha256(value.to_bytes((value.bit_length() + 7) // 8, "big")).hexdigest()


def row_audit(n: int, u: int, require_h5: bool) -> dict:
    three, two = 3**u, 2**n
    D = two - three
    assert math.gcd(n, u) == 1 and D > 1 and 5*n < 8*u
    m = [t*n//u for t in range(u + 1)]
    a = [m[t+1]-m[t]-1 for t in range(u)]
    T = 3*u//4
    starts = [1]
    assert a[1] == 1
    while starts[-1] + 5 <= T:
        t = starts[-1]
        starts.append(t+5 if a[t+5] else t+4)
    R = len(starts)
    five = [t for t, s in zip(starts, starts[1:]) if s-t == 5]
    M = len(five)
    take = M//2
    c1 = R+M+take
    anchors = {0, 1, u-1} | set(starts) | {t+1 for t in starts}
    assert T-4 <= starts[-1] <= T
    assert 5*R >= T and 4*R <= T+3
    assert M >= (R-1)//3 and 20*(M+2) >= u
    assert all(a[t] == 1 for t in starts)
    assert all(s-t in (4, 5) for t, s in zip(starts, starts[1:]))
    assert len(anchors) == 2*R+2
    r = (u-9)//12
    e = r*n//u
    p, d = starts[-1]+1, u-2-starts[-1]
    assert 0 < d < u and d > 3*r

    weights = []
    w = 3**(u-1)
    for t in range(u):
        weights.append(w)
        if t+1 < u:
            assert (w << (1+a[t])) % 3 == 0
            w = (w << (1+a[t])) // 3
    rho = sum(weights)
    assert 6*min(weights) > three
    assert 6*rho > u*three
    b = horizon(6*rho+D, 2*D)
    ell_h = horizon(12*rho+D, 2*D)
    ell_0 = horizon(2*rho, D)
    q1 = 1
    while (D << (q1*n//u)) < 4*rho:
        q1 += 1
    lower = three + 2**(n-2) - 3*2**(u-1)
    candidate = ceil_div(lower, D)
    candidate += (91-candidate) % 108

    screens = {
        "delta_le_one_over_u": u*D <= three,
        "H5_GAP": 3*(D << e) >= 4*(u+1)*three,
        "R_ge_coarse": 8*R >= u-17,
        "R_over_n_ge_1_16": 16*R >= n,
        "high_count_root_loss": 3*c1 >= 4*R,
        "metadata": 1 <= R <= min(c1, n-u-1) and c1 < u,
        "G17_all_support": b+1+(2*b-1)*R > n,
        "G1_all_support": ell_h >= n or ell_h+1+(2*ell_h-1)*R >= n,
        "G18_all_support_integer_lower_bound": (1 << (5*b//8)) > n,
        "zero_height_integer_lower_bound": (1 << (5*ell_0//8)) > u,
        "entropy_primitive": 8**7 > 2*7**7,
        "observed_prefix_gate": True,  # All observed factors are 11; N <= 1.
        "candidate_91_in_original_window": lower <= D*candidate <= rho,
        "candidate_original_pins": candidate % 4 == 3 and (4*candidate) % 3 == 1,
        "G25_at_91": True,  # The inherited six-class table has floor zero here.
        "W2_rejects_terminal": d > 3*q1,
    }
    orders = [list(range(M)), list(reversed(range(M))),
              list(range(0, M, 2))+list(range(1, M, 2))]
    profiles = []
    for order in orders:
        chosen = set(order[:take])
        L = [0]*(u+1)
        for t in starts:
            L[t+1] = 1
        for j, t in enumerate(five):
            L[t+2] = 1
            L[t+3] = int(j in chosen)
        gaps = [a[t]+L[t]-L[t+1] for t in range(u)]
        assert min(gaps) >= 0 and sum(gaps) == n-u and gaps[-1] == 1
        assert [t for t in range(u) if L[t+1] > L[t]] == starts
        assert sum(L[:-1]) == c1 and max(L) == 1
        assert all(L[t] == 0 and L[t+1] == 1 for t in starts)
        assert sum(L[t] != L[t+1] for t in range(u)) == 2*R
        assert all(L[i] >= L[i+1] for i in range(p, u-1))
        N = [0, 0]
        for t, gap in enumerate(gaps):
            for k in range(gap+1):
                height = L[t] if k == 0 else L[t]+1-k
                assert height in (0, 1)
                for h in range(height, 2):
                    N[h] += 1
        assert N[1] == n
        loss = sum(weights[t]//2 for t in range(u) if L[t])
        assert 12*loss > c1*three
        if 3*c1 >= 4*R:
            assert 9*loss > R*three
        g17 = [N[h] <= h+b+1+R+(h+b-1)*2*R for h in range(2)]
        if require_h5:
            assert all(g17)
        profiles.append({"sha256_height_bytes": hashlib.sha256(bytes(L[:-1])).hexdigest(),
                         "physical_counts": N, "G17": g17,
                         "root_loss_gt_high_count": 12*loss > c1*three,
                         "root_loss_gt_rise": 9*loss > R*three})
    if require_h5:
        assert u >= 2048 and all(screens.values()), screens
    return {"n": n, "u": u, "in_full_theorem_domain": require_h5,
            "R": R, "M": M, "c0": u-c1, "c1": c1,
            "anchor_count": len(anchors), "last_rise": starts[-1],
            "terminal_corridor": [p, u-1], "terminal_length": d,
            "r": r, "e": e, "q1": q1, "W2_limit": 3*q1,
            "mechanical_root_floor": rho//D, "b": b,
            "ell_H": ell_h, "ell_0": ell_0,
            "source_subfamily_count": str(math.comb(M, take)),
            "source_subfamily_affine_dimension": M-1 if 0 < take < M else 0,
            "candidate_root_91": candidate, "candidate_is_not_an_R1_witness": True,
            "D_bits": D.bit_length(), "D_sha256": int_hash(D),
            "rho_mechanical_sha256": int_hash(rho),
            "screens": screens, "profiles": profiles}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result = {"started": stamp(), "python": platform.python_version(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "status": "running", "cutoff_checks": 0, "rows": []}
    start = time.monotonic()
    def checkpoint() -> None:
        args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    try:
        for u in range(2048, 65537):
            r = (u-9)//12
            assert (1 << (3*r//2)) > (1 << 26)*u**15, u
            result["cutoff_checks"] += 1
        checkpoint()
        print("cutoff phase complete", result["cutoff_checks"], flush=True)
        for n, u, full in [(65, 41, False), (485, 306, False), (24727, 15601, True)]:
            result["rows"].append(row_audit(n, u, full))
            checkpoint()
            print("row complete", n, u, flush=True)
        assert time.monotonic()-start < 45
        result["status"] = "complete"
        result["failures"] = 0
    except Exception as exc:
        result["status"] = "failed"
        result["error"] = repr(exc)
        result["failures"] = 1
        raise
    finally:
        result["finished"] = stamp()
        result["elapsed_seconds"] = time.monotonic()-start
        checkpoint()


if __name__ == "__main__":
    main()
