#!/usr/bin/env python3
"""NI-core: exact equality/zero reduction, no Boolean search."""
from __future__ import annotations
import json, math, time, hashlib, resource
from collections import defaultdict
from pathlib import Path
from nonincidence import step, factor, atomic

OUT = Path('/mnt/data/bison10-wave3/ni-core.json')
class Budget:
    def __init__(self):
        self.ops = 0
        self.start = time.monotonic()
    def tick(self, n=1):
        if self.ops + n > 2_000_000:
            raise RuntimeError('operation cap')
        self.ops += n
        if self.ops % 4096 == 0 and time.monotonic()-self.start > 10:
            raise RuntimeError('wall cap')

def main():
    resource.setrlimit(resource.RLIMIT_AS, (256*1024**2,)*2)
    b=Budget()
    report={'run':'NI-core','status':'working','search_nodes':0,
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    proof=[]
    try:
        xs=[x for x in range(5,2001,2) if x%3]
        idx={x:i for i,x in enumerate(xs)}
        ys=[step(x)[0] for x in xs]
        rows=defaultdict(list); exclusions=set(); by_y=defaultdict(list); cache={}
        for i,(x,y) in enumerate(zip(xs,ys)):
            for v in (x,y):
                if v not in cache: cache[v]=factor(v,b)
            for p in sorted(cache[x].keys()|cache[y].keys()):
                a=cache[y].get(p,0)-cache[x].get(p,0)
                if a: rows[p].append((i,a))
            if y in idx: exclusions.add(tuple(sorted((i,idx[y]))))
            for j in by_y[y]: exclusions.add(tuple(sorted((i,j))))
            by_y[y].append(i)
        parent=list(range(len(xs))); zero=[False]*len(xs)
        def root(i):
            while i!=parent[i]:
                parent[i]=parent[parent[i]]; i=parent[i]
            return i
        def reduced(row):
            ans=defaultdict(int)
            for i,a in row:
                b.tick(); r=root(i)
                if not zero[r]: ans[r]+=a
            return {r:a for r,a in ans.items() if a}
        for passes in range(1,1001):
            changed=False
            for p in sorted(rows):
                agg=reduced(rows[p]); vals=list(agg.values())
                if not agg: continue
                reason=None
                if all(a>0 for a in vals) or all(a<0 for a in vals):
                    reason='one-sign'
                elif len(agg)==2 and sum(vals)!=0:
                    reason='unequal-pair'
                if reason:
                    proof.append({'op':'zero','reason':reason,'prime':p,
                                  'coefficients':sorted(agg.items())})
                    for r in agg: zero[r]=True
                    changed=True
                elif len(agg)==2:
                    r,s=sorted(agg)
                    proof.append({'op':'equal','prime':p,'coefficients':sorted(agg.items())})
                    parent[s]=r; changed=True
            for i,j in sorted(exclusions):
                b.tick(); r,s=root(i),root(j)
                if r==s and not zero[r]:
                    proof.append({'op':'zero','reason':'excluded-pair','root':r,
                                  'source_pair':[xs[i],xs[j]],'indices':[i,j]})
                    zero[r]=True; changed=True
            atomic(OUT.with_name('ni-core.checkpoint.json'),
                   dict(passes=passes,operations=b.ops,deductions=len(proof),
                        remaining=sum(not zero[root(i)] for i in range(len(xs)))))
            if not changed: break
        else: raise RuntimeError('pass cap')
        groups=defaultdict(list)
        for i,x in enumerate(xs):
            r=root(i)
            if not zero[r]: groups[r].append(x)
        residual={str(p):[[int(r),a] for r,a in sorted(reduced(row).items())]
                  for p,row in sorted(rows.items()) if reduced(row)}
        report.update(status='complete',passes=passes,input_candidates=len(xs),
                      deductions=proof,remaining_groups={str(r):v for r,v in groups.items()},
                      remaining_sources=sum(map(len,groups.values())),residual_equations=residual,
                      all_zero=not groups,
                      exclusions_remaining=sorted({(root(i),root(j)) for i,j in exclusions
                                               if not zero[root(i)] and not zero[root(j)]}))
    except Exception as exc:
        report.update(status='incomplete',error=repr(exc),deductions=proof)
    report.update(operations=b.ops,seconds=time.monotonic()-b.start)
    atomic(OUT,report)
    print(json.dumps({k:v for k,v in report.items() if k not in
                      ('deductions','remaining_groups','residual_equations','exclusions_remaining')},sort_keys=True))
    if report.get('remaining_groups'): print('GROUPS',report['remaining_groups'])
    return 0 if report['status']=='complete' else 2
if __name__=='__main__': raise SystemExit(main())
