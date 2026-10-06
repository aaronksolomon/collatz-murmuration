#!/usr/bin/env python3
"""Bounded regression of selected exact algebra; no R1 witness search."""
from __future__ import annotations
import hashlib
import itertools
import json
from pathlib import Path


def check() -> dict:
    inequalities = {
        '2^19 < 3^12': (1<<19) < 3**12,
        '100*2^65 > 101*3^41': 100*(1<<65) > 101*3**41,
        '3^5 < 2^8': 3**5 < (1<<8),
    }
    intervals=[(a,b) for a in range(5) for b in range(a,5)]
    tested=0
    for k in range(4):
        for family in itertools.product(intervals,repeat=k):
            vertices=[('h',h) for h in range(5)]+[('k',j) for j in range(k)]
            parent={v:v for v in vertices}
            def find(v):
                while parent[v]!=v:
                    v=parent[v]
                return v
            edge_count=0
            for j,(lo,hi) in enumerate(family):
                for h in range(lo,hi+1):
                    edge_count+=1
                    parent[find(('k',j))]=find(('h',h))
            components=len({find(v) for v in vertices})
            rank=edge_count-len(vertices)+components
            cuts=[sum(a<=h<h+1<=b for a,b in family) for h in range(4)]
            computed=sum(max(c-1,0) for c in cuts)
            potentially_variable=sum(any(a<=h<h+1<=b and cuts[h]>=2 for h in range(4))
                                     for a,b in family)
            if rank!=computed or potentially_variable>2*rank:
                raise RuntimeError(f'interval discrepancy: {family!r}')
            tested+=1
    if not all(inequalities.values()) or tested!=3616:
        raise RuntimeError('fixed verification failed')
    return dict(inequalities=inequalities,interval_lists=tested,max_height=4,
                max_corridors=3,discrepancies=0,analytic_proof_still_required=True,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    result=check()
    dest=Path(__file__).resolve().parents[1]/'evidence'/'fixed-checks.json'
    dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
