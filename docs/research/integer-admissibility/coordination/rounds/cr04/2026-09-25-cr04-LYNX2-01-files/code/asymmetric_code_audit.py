#!/usr/bin/env python3
"""Bounded LYNX2/01 audit; LP witnesses are verified with exact rational arithmetic."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from itertools import combinations
import json, platform, random, time
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import linprog

CASES = [(6,2,1),(7,2,1),(8,2,1),(9,2,1),(10,3,2)]
SEED = 20260925

def code(m: int, modulus: int) -> np.ndarray:
    rows=[]
    for k in range(0,m+1,modulus):
        for subset in combinations(range(m),k):
            row=[0]*m
            for i in subset: row[i]=1
            rows.append(row)
    return np.asarray(rows,dtype=np.int64)

def legal(m: int,r: int,s: int) -> np.ndarray:
    rows=[]
    for t in range(m//(r+s)+1):
        for neg in combinations(range(m),r*t):
            others=[i for i in range(m) if i not in neg]
            for pos in combinations(others,s*t):
                row=[0]*(2*m)
                for i in neg: row[i]=1
                for i in pos: row[m+i]=1
                rows.append(row)
    return np.asarray(rows,dtype=np.int64)

def setup(m: int,r: int,s: int):
    specs=[]
    for name,k in [('p',r),('q',s),('z',r+s)]:
        if k>1: specs.append((name,code(m,k)))
    n=2*m+sum(len(v) for _,v in specs)
    eq=[]; rhs=[]; off=2*m; blocks=[]
    for name,vertices in specs:
        a=np.zeros(n,dtype=int); a[off:off+len(vertices)]=1
        eq.append(a);rhs.append(1)
        for i in range(m):
            a=np.zeros(n,dtype=int)
            if name in ('p','z'): a[i]=1
            if name in ('q','z'): a[m+i]=1
            a[off:off+len(vertices)]=-vertices[:,i]
            eq.append(a);rhs.append(0)
        blocks.append((name,off,vertices));off+=len(vertices)
    a=np.zeros(n,dtype=int);a[:m]=s;a[m:2*m]=-r
    eq.append(a);rhs.append(0)
    return np.asarray(eq),np.asarray(rhs),blocks,n

def rational_certificate(sol,A,b,blocks,m,direction,vertices):
    vals=[F(float(x)).limit_denominator(100000) if abs(x)>1e-9 else F(0) for x in sol]
    assert all(0<=x<=1 for x in vals)
    for row,target in zip(A,b):
        total=sum((int(a)*x for a,x in zip(row,vals) if a),F(0))
        assert total==int(target),(total,int(target))
    exact_max=max(sum(int(a)*int(v) for a,v in zip(direction,row)) for row in vertices)
    objective=sum((int(a)*x for a,x in zip(direction,vals[:2*m])),F(0))
    assert objective>exact_max
    mixtures={}
    for name,off,vs in blocks:
        mixtures[name]=[
            {'weight':str(vals[off+j]),'word':''.join(map(str,row))}
            for j,row in enumerate(vs) if vals[off+j]
        ]
    return {'p':[str(x) for x in vals[:m]],'q':[str(x) for x in vals[m:2*m]],
            'direction_p':list(map(int,direction[:m])),
            'direction_q':list(map(int,direction[m:2*m])),
            'legal_max':exact_max,'relaxation_value':str(objective),
            'gap':str(objective-exact_max),'code_mixtures':mixtures,
            'exact_equation_checks':len(b),'exact_status':'verified'}

def objectives(m,rng):
    # Bounded symmetric subset and mixed-orientation objectives, then fixed-seed probes.
    for k in range(1,m+1):
        for b in (0,-1,1):
            p=[1]*k+[-1]*(m-k)
            q=[b]*k+[-b]*(m-k)
            yield np.array(p+q,dtype=int)
    for _ in range(200):
        yield np.array([rng.randint(-3,3) for _ in range(2*m)],dtype=int)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True)
    args=ap.parse_args();outpath=Path(args.output);outpath.parent.mkdir(parents=True,exist_ok=True)
    start=time.monotonic();rng=random.Random(SEED)
    report={'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__},
            'seed':SEED,'cases':[],'scope':'independent p/q/z cardinality projections versus exact common resource fiber'}
    stopped=False
    for m,r,s in CASES:
        V=legal(m,r,s);A,b,blocks,n=setup(m,r,s)
        entry={'m':m,'r':r,'s':s,'legal_vertices':len(V),
               'code_vertices':{name:len(vs) for name,_,vs in blocks},
               'lp_variables':n,'probes':0,'solver_failures':0,'certification_failures':0}
        for direction in objectives(m,rng):
            if time.monotonic()-start>40:
                stopped=True;entry['status']='time_limit_checkpoint';break
            objective=np.zeros(n);objective[:2*m]=-direction
            res=linprog(objective,A_eq=A,b_eq=b,bounds=(0,1),method='highs')
            entry['probes']+=1
            if not res.success:
                entry['solver_failures']+=1;continue
            legal_max=int(np.max(V@direction))
            if -res.fun>legal_max+1e-7:
                try:
                    entry['witness']=rational_certificate(res.x,A,b,blocks,m,direction,V)
                except AssertionError as exc:
                    entry['certification_failures']+=1;entry['last_certification_failure']=str(exc)
                    continue
                entry['status']='exact_gap_found';break
        else: entry['status']='no_gap_in_bounded_objectives'
        report['cases'].append(entry);report['elapsed_seconds']=time.monotonic()-start
        report['completed']=not stopped and len(report['cases'])==len(CASES)
        outpath.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({'case':[m,r,s],'status':entry['status'],'probes':entry['probes'],
                          'gap':entry.get('witness',{}).get('gap')}),flush=True)
        if stopped: break
    report['terminal_probes']=sum(c['probes'] for c in report['cases'])
    report['elapsed_seconds']=time.monotonic()-start
    outpath.write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__': main()
