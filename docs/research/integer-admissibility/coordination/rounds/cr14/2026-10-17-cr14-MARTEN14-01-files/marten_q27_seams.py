#!/usr/bin/env python3
"""MARTEN14/01: 720 witness-directed original-chain arrangements, exact native/cap replay."""
import itertools
import json
import sys
import time

import marten_q27_paths as base

SEVEN = {"A":(0,1), "B":tuple(range(2,7)),
         "C":tuple(range(7,16)), "D":tuple(range(16,19)),
         "E":tuple(range(19,23)), "F":tuple(range(23,26)),
         "G":(26,)}
MAX_CANDIDATES = 720

def main():
    t0=time.monotonic()
    base.CHAINS=SEVEN
    old=base.calc(tuple("ABCDEFG"))
    assert old["join_count"]==20 and old["legal"] and old["cap_ok"]
    counts={}
    viable=[]
    records=[]
    for i,tail in enumerate(itertools.permutations("BCDEFG"),start=1):
        assert i<=MAX_CANDIDATES
        order=("A",)+tail
        row=base.calc(order)
        assert row["scalar_product"] and row["scalar_moment"]
        gain=int(any(order[t]=="F" and order[(t+1)%7]=="B" for t in range(7)))
        gain+=int(any(order[t]=="A" and order[(t+1)%7]=="G" for t in range(7)))
        assert row["join_count"]==20+gain
        tag=f'{row["join_count"]}/{int(row["legal"])}/{int(row["cap_ok"])}'
        counts[tag]=counts.get(tag,0)+1
        if row["cap_ok"]:
            viable.append(row)
        records.append({
            "order":row["order"],
            "joins":row["join_count"],
            "legal":row["legal"],
            "cap_ok":row["cap_ok"],
            "first_cap_failure":row["first_cap_failure"],
            "min_height":row["min_height"],
        })
    assert len(records)==MAX_CANDIDATES
    best=max((r["join_count"] for r in viable),default=None)
    result={
        "source":"MINK14/02 repaired Q27: seven maximal original path components",
        "scope":"720 anchored source7 component permutations; no re-root",
        "control_joins":old["join_count"],"control_caps":old["cap_ok"],
        "total_scored":len(records),
        "odd_transitions":27*len(records)+27,
        "counts_by_joins_legal_cap":counts,
        "max_cap_admitted_joins":best,
        "number_cap_admitted":len(viable),
        "strongest_capped_witnesses":[
            {k:v for k,v in r.items() if k in
             ("order","ids","starts","exps","terminals",
              "join_count","wrong_joins","min_height","max_height","cap_ok")}
            for r in viable if r["join_count"]==best
        ][:12],
        "records":records,
        "elapsed_seconds":round(time.monotonic()-t0,6),
    }
    blob=json.dumps(result,indent=2,sort_keys=True)+"\n"
    assert len(blob.encode())<1_000_000
    if len(sys.argv)>1:
        with open(sys.argv[1],"w",encoding="utf-8") as f:
            f.write(blob)
    print(json.dumps({k:result[k] for k in
      ("total_scored","odd_transitions","counts_by_joins_legal_cap",
       "max_cap_admitted_joins","number_cap_admitted","elapsed_seconds")},
      sort_keys=True))
if __name__=="__main__":
    main()
