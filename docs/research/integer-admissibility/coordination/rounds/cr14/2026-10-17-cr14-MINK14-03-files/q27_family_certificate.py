#!/usr/bin/env python3
"""MINK14/03 exact Q27 four-source source/terminal family certificate.

Standard-library fixed domains from preregistration; no stochastic search.
Pass an output path; preserves completed-case JSON after every case.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
from hashlib import sha256
import json
from math import prod
from pathlib import Path
import platform
import time

X=(7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17)
E=(1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
CASES={'A_cross_type':(1,3,5,6),'B_adjacent':(1,3,4,5),'C_repeated_map_control':(1,3,5,7)}

def step(x,e):
    z,r=divmod(3*x+1,1<<e)
    assert x>0 and x%2 and not r and z>0 and z%2
    return z

def caps():
    n,u=sum(E),len(E);D=(1<<n)-3**u
    assert (u,n,D)==(27,43,1170495537221)
    rho=sum((1<<(n*t//u))*3**(u-1-t) for t in range(u))
    ans=[];p=0
    for t,e in enumerate(E):
        h=n*t//u-p;assert h>=0
        ans.append(((rho if t==0 else rho*(1<<(h+1)))-1)//D)
        p+=e
    return ans

def native(i,limit):
    e=E[i];q=1<<(e+1);a=((1<<e)-1)*pow(3,-1,q)%q
    return [(x,step(x,e)) for x in range(a,min(700,limit)+1,q) if step(x,e)<=700]

def solve(ids,upper,counts):
    grids=[native(i,upper[i]) for i in ids]
    outside=[i for i in range(len(E)) if i not in ids]
    m0=sum(step(X[i],E[i])-X[i] for i in outside)
    f0=prod((Fraction(step(X[i],E[i]),X[i]) for i in outside),start=Fraction(1))
    table=defaultdict(list)
    for (x,y),(v,w) in product(grids[2],grids[3]):
        counts['pair_candidates']+=1
        assert counts['pair_candidates']<=75000
        table[(y-x+w-v,Fraction(y*w,x*v))].append((x,v))
    records=[]
    for (x,y),(v,w) in product(grids[0],grids[1]):
        counts['pair_candidates']+=1
        assert counts['pair_candidates']<=75000
        key=(-m0-(y-x)-(w-v),Fraction(1,1)/(f0*Fraction(y*w,x*v)))
        for a,b in table.get(key,()):
            counts['matched']+=1
            src=list(X)
            for i,r in zip(ids,(x,v,a,b)):src[i]=r
            dst=[step(r,e) for r,e in zip(src,E)]
            counts['transitions']+=len(E)
            assert counts['transitions']<=200000
            assert all(r<=upper[i] and z<=700 for i,(r,z) in enumerate(zip(src,dst)))
            assert sum(src)==sum(dst) and prod(src)==prod(dst)
            good=[i for i,z in enumerate(dst) if z==src[(i+1)%len(E)]]
            bad=[i for i,z in enumerate(dst) if z!=src[(i+1)%len(E)]]
            base=tuple((e,tuple(sorted(X[i] for i in ids if E[i]==e))) for e in sorted(set(E[i] for i in ids)))
            current=tuple((e,tuple(sorted(src[i] for i in ids if E[i]==e))) for e in sorted(set(E[i] for i in ids)))
            records.append({'roots':[src[i] for i in ids],'terminals':[dst[i] for i in ids],
                            'good':good,'bad':bad,'pure_old_map_permutation':base==current})
    records.sort(key=lambda o:o['roots'])
    return {'free_indices':ids,'free_exponents':[E[i] for i in ids],
            'native_grid_sizes':[len(g) for g in grids],
            'scalar_count':len(records),
            'nonpermutation_count':sum(not r['pure_old_map_permutation'] for r in records),
            'records':records}

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    started=time.monotonic(); src=Path(__file__).read_bytes(); upper=caps()
    counts={'pair_candidates':0,'transitions':0,'matched':0}
    out={'status':'running','sha256':sha256(src).hexdigest(),'python':platform.python_version(),
         'caps':upper,'cases':{},'counters':counts}
    def save():
        args.output.parent.mkdir(parents=True,exist_ok=True)
        temp=args.output.with_suffix('.tmp')
        temp.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n',encoding='utf-8')
        assert temp.stat().st_size<=8*1024*1024
        temp.replace(args.output)
    save()
    try:
        for name,ids in CASES.items():
            assert time.monotonic()-started<60
            out['cases'][name]=solve(ids,upper,counts)
            save();print('checkpoint',name,out['cases'][name]['scalar_count'],counts,flush=True)
        out['status']='complete'
    except Exception as ex:
        out['status']='partial'
        out['error']=repr(ex)
        raise
    finally:
        out['seconds']=time.monotonic()-started
        save();print('final',out['status'],counts,flush=True)

if __name__=='__main__':main()
