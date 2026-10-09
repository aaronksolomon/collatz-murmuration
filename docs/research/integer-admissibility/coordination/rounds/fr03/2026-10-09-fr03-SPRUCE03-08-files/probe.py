#!/usr/bin/env python3
"""SPRUCE03 / 08: preregistered, bounded JD1 forward/gap attachment probe.

Read the adjacent run.md BEFORE execution. Scalar roots are not licensed
S129 roots; negative outcomes do NOT exclude the genuine FR03 target.
Only Python standard-library arithmetic; no enumeration beyond hard caps.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from decimal import Decimal, ROUND_FLOOR, localcontext
from pathlib import Path

N = 217_976_794_617
U = 137_528_045_312
Z = 80_448_749_305
ROOTS = (2**71 + 101, 2**71 + 2**69 + 101, 2**71 + 2**70 + 101)
PHASES = tuple(2048 * i for i in range(1, 9))
CANDIDATES = 64
MAX_FWD = 256
PREC = 110
OUT = Path("/mnt/data/spruce03_probe08/results.json")

assert len(ROOTS) == 3 and len(PHASES) == 8
assert CANDIDATES == 64 and MAX_FWD == 256
assert len(ROOTS) * len(PHASES) * CANDIDATES * MAX_FWD <= 393_216
assert all(2**71 + 3 <= x < 2**72 and x % 2 == 1 for x in ROOTS)
assert PHASES[-1] + 256 < U

def Ufloor(t: int) -> int:
    return (t * Z) // U

def mech(t: int) -> int:
    return Ufloor(t + 1) - Ufloor(t)

def v2(q: int) -> int:
    if q <= 0:
        raise ValueError("v2 requires positive")
    return (q & -q).bit_length() - 1

def allowed(k: int, s4: int) -> bool:
    assert s4 in (2, 3)
    return k >= 0 and k % 3 != 0 and k % 8 not in ((1, 5) if s4 == 2 else (1,))

def ebackward(X: int) -> int:
    assert X % 2 and X % 3
    options = (3, 5, 7) if X % 3 == 2 else (4, 6, 8)
    good = [e for e in options if (2**e * X - 1) % 9 in (3, 6)]
    # Equivalent to 2**e * X mod9 =4 or 7.
    assert len(good) == 2
    return good[0]

def packet(t: int, X: int):
    assert X % 32 == 27 and X % 3
    x1, rem = divmod(3 * X + 1, 2)
    assert rem == 0 and x1 % 2
    x2, rem = divmod(3 * x1 + 1, 4)
    assert rem == 0 and x2 % 2
    y, rem = divmod(3 * x2 + 1, 2)
    assert rem == 0 and y % 2
    s4 = Ufloor(t + 4) - Ufloor(t)
    eo = v2(3 * y + 1)
    assert eo <= s4
    xend = (3 * y + 1) >> eo
    assert xend % 2 and xend % 3
    em = ebackward(X)
    prev = (2**em * X - 1) // 3
    assert prev % 2 and prev % 3
    hm = em - 1 - mech(t - 1)
    he = s4 - eo
    assert hm >= 1 and he >= 0
    return dict(t=t, X=X, prev=prev, e_minus=em, h_minus=hm,
                e_out=eo, h_end=he, end=xend, end_phase=t+4,
                end_word=(em, 1, 2, 1, eo))

def fwd_prefix(start: int, t: int, height: int):
    X, phase, h = start, t, height
    for j in range(MAX_FWD):
        e = v2(3 * X + 1)
        budget = 1 + mech(phase) + h
        if e > budget:
            return dict(survived=j, kind="height", phase=phase,
                        forced_e=e, budget=budget, h=h, X=str(X))
        X = (3 * X + 1) >> e
        h = budget - e
        phase += 1
        if X <= 0 or not X % 2:
            return dict(survived=j+1, kind="nonodd", phase=phase,
                        forced_e=e, budget=budget, h=h, X=str(X))
    return dict(survived=MAX_FWD, kind="censored",
                phase=phase, forced_e=None, budget=None, h=h, X=str(X))

def decode_gap(left: dict, right: dict):
    a = left["end_phase"]
    b = right["t"] - 1
    Xa, Yb = left["end"], right["prev"]
    ha, hb = left["h_end"], right["h_minus"]
    size = b - a
    E = size + Ufloor(b) - Ufloor(a) - (hb - ha)
    assert 1 <= size <= 2043 and E >= size
    T = (1 << E) * Yb - pow(3, size) * Xa
    record = dict(start_phase=a, end_phase=b, N=size, E=E,
                  left_height=ha, right_height=hb,
                  left_integer=str(Xa), right_integer=str(Yb),
                  T_sign=(T > 0) - (T < 0))
    if T <= 0:
        return {**record, "kind":"nonpositive_target", "j":0}
    rem, used, power3 = T, 0, pow(3, size - 1)
    for j in range(size - 1):
        D = rem - power3
        if D <= 0:
            return {**record, "kind":"nonpositive_remainder",
                    "j":j, "prefix_total_exponent":used}
        if D % 2:
            return {**record, "kind":"odd_remainder",
                    "j":j, "prefix_total_exponent":used}
        e = v2(D)
        used += e
        remaining = size - j - 1
        if used + remaining > E:
            return {**record, "kind":"exponent_budget",
                    "j":j, "e":e, "prefix_total_exponent":used}
        height = ha + Ufloor(a+j+1) - Ufloor(a) - (used-(j+1))
        if height < 0:
            return {**record, "kind":"negative_height",
                    "j":j, "e":e, "new_height":height,
                    "prefix_total_exponent":used}
        rem = D >> e
        power3 //= 3
    e_last = E - used
    if rem != 1 or e_last < 1:
        return {**record, "kind":"bad_terminal_numerator",
                "j":size-1, "remainder_is_one":rem == 1,
                "e_last":e_last}
    return {**record, "kind":"exact_word_exists", "j":size, "e_last":e_last}

def go():
    outputs = []
    with localcontext() as ctx:
        ctx.prec = PREC
        ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
        loglambda = Decimal(N) * ln2 - Decimal(U) * ln3
        delta = loglambda.exp() - Decimal(1)
        assert 0 < delta < Decimal(2)**(-40)
        Bstar = Decimal(21218888209) / 10
        for root in ROOTS:
            assert delta*root > Bstar and delta*root < Decimal(2)**32
            bprev=Decimal(0)
            packets=[]
            phase_data=[]
            for t in PHASES:
                s4=Ufloor(t+4)-Ufloor(t)
                q=(t*Z)%U
                A=(ln2*Decimal(q)/Decimal(U) -loglambda*Decimal(t)/Decimal(U)).exp()
                assert Decimal(1)<A<Decimal(2)
                threshold=A*(Decimal(root)+bprev+4)+Decimal(1)/8
                k0=int(((threshold-27)/32).to_integral_value(rounding=ROUND_FLOOR))+1
                while not allowed(k0,s4):
                    k0+=1
                candidate_data=[]
                k=k0
                for j in range(CANDIDATES):
                    while not allowed(k,s4):
                        k+=1
                    X=27+32*k
                    pk=packet(t,X)
                    prefix=fwd_prefix(pk["end"], t+4, pk["h_end"])
                    candidate_data.append(dict(k=k,X=str(X),
                         excess=str(Decimal(X)-threshold),
                         survived=prefix["survived"],kind=prefix["kind"],
                         first_bad=(prefix if prefix["kind"]!="censored" else None)))
                    if j==0:
                        packets.append(pk)
                        psource=Decimal(X)/A-Decimal(root)
                        b_i=psource+Decimal(85)/(81*A)
                        assert psource-bprev>4
                        assert b_i < delta*root
                        baseline_b=b_i
                    k+=1
                survival=[d["survived"] for d in candidate_data]
                best=max(candidate_data,key=lambda d:(d["survived"],-int(d["k"])))
                phase_data.append(dict(phase=t,s4=s4,baseline=candidate_data[0],
                    survived_ge_32=sum(s>=32 for s in survival),
                    survived_ge_64=sum(s>=64 for s in survival),
                    survived_ge_128=sum(s>=128 for s in survival),
                    survived_ge_256=sum(s>=256 for s in survival),
                    best=dict(k=best["k"],X=best["X"],
                              survived=best["survived"],excess=best["excess"]),
                    histogram={str(v):count for v,count in sorted(Counter(survival).items())}))
                bprev=baseline_b
            gap_outcomes=[decode_gap(left,right) for left,right in zip(packets,packets[1:])]
            outputs.append(dict(root=str(root),delta_x=str(delta*root),
                    selected_packets=[dict(t=p["t"],X=str(p["X"]),e_minus=p["e_minus"],
                        e_out=p["e_out"],h_end=p["h_end"],end=str(p["end"])) for p in packets],
                    packet_probes=phase_data,gap_decoders=gap_outcomes))
            print("root",root,"baseline survivals", [p["baseline"]["survived"] for p in phase_data],
                "best(64) survivals",[p["best"]["survived"] for p in phase_data],
                "gap first failure",[(g["kind"],g["j"]) for g in gap_outcomes],flush=True)
    meta=dict(domain="FR03 synthetically selected JD1 sources; NOT actual ARR",
        row=dict(n=N,u=U,z=Z),precision_digits=PREC,
        max_forward_edges=MAX_FWD,candidates_per_phase=CANDIDATES,
        phases=list(PHASES),declared_roots=[str(i) for i in ROOTS],
        exp_protocol="SPRUCE03/08 run.md", python_code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    OUT.write_text(json.dumps(dict(metadata=meta,results=outputs),indent=2)+"\n")
    print("saved",OUT,"bytes",OUT.stat().st_size,"sha256",hashlib.sha256(OUT.read_bytes()).hexdigest())

if __name__=="__main__":
    go()
