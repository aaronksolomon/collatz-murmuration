"""RAVEN13/21: preregistered exact finite extension s=13,...,16."""
from __future__ import annotations
import sys,json,time
from raven13_pin_language_certificate import graph,components,exact_max_cycle_mean
sys.setrecursionlimit(100000)
START=time.monotonic()
OPCAP=20_000_000

def run():
    rows=[];operations=0
    for s in range(13,17):
        if time.monotonic()-START>40:
            return {"status":"timeout partial","rows":rows,"operations":operations}
        g,good=graph(s)
        comps=components(g)
        cyclic=[]
        for cc in comps:
            if len(cc)==1 and not any(v==cc[0] for v,_ in g[cc[0]]):continue
            S=set(cc)
            edgecount=sum(sum(dst in S for dst,_ in g[v]) for v in cc)
            cost=len(cc)*edgecount
            if operations+cost>OPCAP:
                return {"status":"DP operation cap","rows":rows,"operations":operations,"s":s,"required_extra":cost}
            mean,edges=exact_max_cycle_mean(g,cc)
            operations+=cost
            if len(cc)==1 and cc[0]==(2,)*(s-1):continue
            positive=2**mean.numerator>3**mean.denominator
            branching=edgecount>len(cc)
            cyclic.append({"size":len(cc),"edges":edges,"positive":positive,
                           "mean":[mean.numerator,mean.denominator],"branching":branching})
            if positive and branching:
                rows.append({"s":s,"allowed":len(good),"nonconstant":cyclic})
                return {"status":"new positive branching SCC (requires explicit witness)","operations":operations,"rows":rows}
        rows.append({"s":s,"allowed":len(good),"nonconstant":cyclic})
    return {"status":"no positive branching SCC at s13..16","operations":operations,"rows":rows}
if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
