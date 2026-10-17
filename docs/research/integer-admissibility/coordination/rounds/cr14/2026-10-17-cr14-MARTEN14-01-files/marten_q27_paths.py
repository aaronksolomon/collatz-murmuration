#!/usr/bin/env python3
"""MARTEN14/01: bounded exact Q27 genuine-block path-rearrangement witness check."""
import itertools
import json
import math
import sys
import time

E = (1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
X = (7,11,47,71,107,161,121,175,263,395,593,445,167,251,
     377,283,481,361,271,143,215,323,485,221,83,125,17)
CHAINS = {"A": (0,1,26), "B": (23,24,25,2,3,4,5,6),
          "C": tuple(range(7,16)), "D": (16,17,18),
          "E": tuple(range(19,23))}
MAX_PERM = 24

def calc(order):
    ids = [i for c in order for i in CHAINS[c]]
    assert len(ids) == len(set(ids)) == 27
    starts = [X[i] for i in ids]
    exps = [E[i] for i in ids]
    terminals = []
    for x, e in zip(starts, exps):
        numerator = 3*x + 1
        assert numerator % (1 << e) == 0
        z = numerator // (1 << e)
        assert z > 0 and z % 2 == 1
        terminals.append(z)
    u, n = len(exps), sum(exps)
    assert (u, n) == (27,43)
    D = (1 << n) - 3**u
    assert D > 0
    rho = sum((1 << (n*t//u))*3**(u-t-1) for t in range(u))
    heights = []
    caps = []
    prefix = 0
    for t, e in enumerate(exps):
        h = n*t//u - prefix
        heights.append(h)
        if h < 0:
            caps.append(None)
        else:
            num = rho if t == 0 else rho * (1 << (h+1))
            caps.append((num - 1)//D)
        prefix += e
    assert prefix == n
    joins = [t for t in range(u) if terminals[t] == starts[(t+1)%u]]
    missing = [t for t in range(u) if t not in joins]
    product = math.prod(starts) == math.prod(terminals)
    moment = sum(starts) == sum(terminals)
    legal = all(h>=0 for h in heights)
    cap_ok = legal and all(x<=c for x,c in zip(starts,caps))
    return {"order":"".join(order), "ids":ids,
            "starts":starts,"exps":exps,"terminals":terminals,
            "join_count":len(joins),"wrong_joins":missing,
            "scalar_product":product,"scalar_moment":moment,
            "legal":legal,"cap_ok":cap_ok,
            "min_height":min(heights),"max_height":max(heights),
            "first_cap_failure":next((t for t in range(u)
                if caps[t] is None or starts[t]>caps[t]),None),
            "max_start":max(starts),"max_terminal":max(terminals)}

def main():
    t0 = time.monotonic()
    assert len(E)==len(X)==27
    outgoing = [(3*x+1)//(1<<e) for x,e in zip(X,E)]
    assert sum(outgoing)==sum(X)
    assert math.prod(outgoing)==math.prod(X)
    orig_joins=[t for t in range(27) if outgoing[t]==X[(t+1)%27]]
    assert len(orig_joins)==20
    assert len(set(X))==27 and 1 not in X
    sinks=[(3*X[CHAINS[k][-1]]+1)//(1<<E[CHAINS[k][-1]])
           for k in "ABCDE"]
    assert sorted(sinks)==[13,91,91,407,425]
    assert not set(sinks).intersection(X)
    rows=[]
    for n,rest in enumerate(itertools.permutations("BCDE"),start=1):
        assert n<=MAX_PERM
        row=calc(("A",)+rest)
        assert row["join_count"]==22 and row["scalar_product"] and row["scalar_moment"]
        rows.append(row)
    assert len(rows)==MAX_PERM
    legal=[r for r in rows if r["legal"]]
    capped=[r for r in rows if r["cap_ok"]]
    summary={"source":"MINK14/02 saved repaired Q27; OTTER14/27 Q27",
             "control_joins":len(orig_joins),"sink_values":sinks,
             "scored_candidates":len(rows),
             "odd_transitions":len(E)*(len(rows)+1),
             "all_two_scalars":True,"all_22_joins":True,
             "legal_count":len(legal),"cap_count":len(capped),
             "first_legal":legal[0]["order"] if legal else None,
             "first_cap":capped[0]["order"] if capped else None,
             "elapsed_seconds":round(time.monotonic()-t0,6)}
    result={"summary":summary,"rows":rows}
    blob=json.dumps(result,indent=2,sort_keys=True)+"\n"
    assert len(blob.encode())<1_000_000
    if len(sys.argv)>1:
        with open(sys.argv[1],"w",encoding="utf-8") as f:
            f.write(blob)
    print(json.dumps(summary,sort_keys=True))
if __name__=="__main__":
    main()
