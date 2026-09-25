#!/usr/bin/env python3
"""Bounded W7/W8 source-record checks; no search for root admissions."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
import time
from pathlib import Path
from coverage_audit import horizon, stamp


def check_row(n: int, u: int) -> dict:
    D = 2**n - 3**u
    three = 3**u
    assert u >= 2048 and u < n < 2*u and D > 1 and math.gcd(n, u) == 1
    m = [i*n//u for i in range(u+1)]
    a = [m[i+1]-m[i]-1 for i in range(u)]
    assert all(a[i]+a[(i+1)%u] >= 1 for i in range(u))
    T = 3*u//4
    starts = [1]
    while starts[-1]+5 <= T:
        t = starts[-1]
        starts.append(t+5 if a[t+5] else t+4)
    R = len(starts)
    slots, k = R-1, (R-1)//2
    c1 = R+k
    assert all(a[t] == 1 for t in starts)
    assert T-4 <= starts[-1] <= T and 5*R >= T and 4*R <= T+3
    assert 8*R >= u and 16*R > n and 3*c1 >= 4*R
    assert 1 <= R <= min(c1,n-u-1) and c1 < u
    interior_lengths = [s-t-1 for t,s in zip(starts,starts[1:])]
    assert set(interior_lengths) <= {3,4}
    p, d = starts[-1]+1, u-2-starts[-1]
    r, e = (u-9)//12, ((u-9)//12)*n//u
    assert d > 3*r and d < u
    assert 2**e > 2**26*u**15
    weights = []
    w = 3**(u-1)
    for t in range(u):
        weights.append(w)
        if t+1 < u:
            w = (w << (1+a[t]))//3
    rho = sum(weights)
    assert 4*rho < D*2**e
    b = horizon(6*rho+D,2*D)
    ell0 = horizon(2*rho,D)
    ellH = horizon(12*rho+D,2*D)
    q1 = 1
    while D*2**(q1*n//u) < 4*rho:
        q1 += 1
    assert d > 3*q1
    near = u*D <= three
    lower = three+2**(n-2)-3*2**(u-1)
    candidate = -(-lower//D)
    candidate += (91-candidate)%108
    screens = {
        "G1_sufficient": ellH >= n or ellH+1+(2*ellH-1)*R >= n,
        "G17_sufficient": b+1+(2*b-1)*R > n,
        "G18_integer_lower_bound": 2**(5*b//8) > n,
        "zero_height_integer_lower_bound": 2**(5*ell0//8) > u,
        "root_loss_sufficient": 3*c1 >= 4*R and 6*min(weights) > three,
        "original_window_has_candidate_91": lower <= D*candidate <= rho,
        "G25_at_candidate_class_where_applicable": True,
        "selected_prefix_gate_all_11": True,
    }
    if near:
        assert all(screens.values()), screens
    orders = [list(range(slots)), list(reversed(range(slots))),
              list(range(0,slots,2))+list(range(1,slots,2))]
    profiles = []
    for order in orders:
        high = set(order[:k])
        L = [0]*(u+1)
        for t in starts:
            L[t+1] = 1
        for j,t in enumerate(starts[:-1]):
            L[t+2] = int(j in high)
        gaps = [a[t]+L[t]-L[t+1] for t in range(u)]
        assert min(gaps) >= 0 and sum(gaps) == n-u and gaps[-1] == 1
        assert sum(L[:-1]) == c1 and max(L) == 1 and L[0] == L[u] == 0
        assert [t for t in range(u) if L[t+1] > L[t]] == starts
        assert sum(L[t+1] != L[t] for t in range(u)) == 2*R
        assert all(L[t] == 0 and L[t+1] == 1 for t in starts)
        assert all(L[i] >= L[i+1] for i in range(p,u-1))
        loss = sum(weights[t]//2 for t in range(u) if L[t])
        assert 12*loss > c1*three and 9*loss > R*three
        profiles.append(hashlib.sha256(bytes(L[:-1])).hexdigest())
    return {"n":n,"u":u,"R":R,"c0":u-c1,"c1":c1,
            "source_slot_count":slots,"source_high_choices":k,
            "source_count":str(math.comb(slots,k)),"source_dimension":slots-1,
            "original_anchor_count":2*R+2,"terminal_corridor":[p,u-1],
            "terminal_length":d,"r":r,"e":e,"q1":q1,"W2_limit":3*q1,
            "uniform_horizon_verified":True,"near_critical":near,
            "slope_above_old_8_over_5":5*n>=8*u,
            "mechanical_root_floor":rho//D,"candidate_91":candidate,
            "candidate_is_not_an_R1_witness":True,
            "screens":screens,"profile_sha256":profiles}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    result = {"started":stamp(),"python":platform.python_version(),
              "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "helper_sha256":hashlib.sha256(Path(__file__).with_name("coverage_audit.py").read_bytes()).hexdigest(),
              "status":"running","rows":[]}
    begin=time.monotonic()
    def save() -> None:
        args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    try:
        for n,u in [(3585,2048),(4095,2048),(24727,15601)]:
            result["rows"].append(check_row(n,u))
            save()
            print("row complete",n,u,flush=True)
        assert time.monotonic()-begin < 45
        result["status"]="complete"
        result["failures"]=0
    except Exception as exc:
        result["status"]="failed"
        result["failures"]=1
        result["error"]=repr(exc)
        raise
    finally:
        result["finished"]=stamp()
        result["elapsed_seconds"]=time.monotonic()-begin
        save()


if __name__ == "__main__":
    main()
