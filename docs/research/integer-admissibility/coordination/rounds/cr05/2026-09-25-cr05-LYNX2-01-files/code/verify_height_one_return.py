#!/usr/bin/env python3
"""Second implementation: sequential Fraction endpoints, explicit first rises.

Imports no module from the other LYNX2 implementations. This is a same-author
mechanical verification, not independent mathematical review.
"""
from __future__ import annotations
from collections import Counter
from datetime import datetime
from fractions import Fraction
from functools import lru_cache
import argparse, hashlib, json, platform, time
from pathlib import Path
from zoneinfo import ZoneInfo

n,u=65,41
ms=[(t*n)//u for t in range(u+1)]
cs=[2**(ms[t+1]-ms[t]) for t in range(u)]
aa=[(ms[t+1]-ms[t])-1 for t in range(u)]
den=2**n-3**u
mm=Fraction(sum(2**ms[t]*3**(u-1-t) for t in range(u)),den)

def valuation(x):
    z=0
    while x%2==0:z+=1;x//=2
    return z

def is_unit_odd(x):return x.denominator==1 and x>0 and int(x)%2==1 and int(x)%3!=0

def ceil(x):return -((-x.numerator)//x.denominator)

def candidates_for_first(x,g):
    out=[]
    for p in range(1,u-2+(g==2)):
        if aa[p]!=1:continue
        cur=Fraction(x)
        for i in range(p):cur=(3*cur+1)/cs[i]
        if not is_unit_odd(cur) or int(cur)%4!=3:continue
        high=2*(3*cur+1)/cs[p]
        if not is_unit_odd(high):continue
        head=(3*x+1)//2
        predicted=1+aa[1]-valuation(3*head+1)
        if predicted!=(1 if p==1 else 0):continue
        out.append((p,int(cur)))
    return out

@lru_cache(None)
def endpoints(p,q,r,final_high=False):
    """Each entry gives count, source heights, and exact endpoint response."""
    d=q-p;out=[]
    choices=[d-1] if final_high else range(1,d)
    for k in choices:
        hh=[0]+[1]*k+[0]*(d-1-k)
        val=Fraction(r)
        for j,h in enumerate(hh):val=(3*val+Fraction(1,2**h))/cs[p+j]
        out.append((k,hh,2*val if final_high else val))
    return out

def filtered(p,q,r,target,final_high=False,g=1,x=None):
    high=(3*r+1)//2
    predicted=2+aa[p+1]-valuation(3*high+1)
    accepted=[]
    for k,hh,end in endpoints(p,q,r,final_high):
        # The next state after the original rise endpoint is fixed by SUC.
        actual_h=(hh[2] if len(hh)>2 else (1 if final_high and q==p+2 else 0))
        if q==p+1:actual_h=0  # final high anchor's successor is phase 0
        if predicted!=actual_h:continue
        h_end=1 if final_high else 0
        e=(1+aa[q-1])+hh[-1]-h_end
        if e<=0 or (2**e*target)%9 not in (4,7):continue
        if x is not None and g==1:
            req={19:3,31:2,55:1,67:4,91:0,103:1}.get(x%108,99)
            # Extend source heights by the height-zero terminal endpoint.
            extended=hh+[0]
            # d=2 includes both p and p+1 as the two terminal predecessors.
            if max(extended[-3:-1])<req:continue
        accepted.append((k,end))
    return accepted

def main():
    par=argparse.ArgumentParser();par.add_argument('--output',type=Path,required=True);arg=par.parse_args()
    t0=time.monotonic();counts=Counter();root_reports=[];firsts={};nodes_by_root={};returns=[]
    for g in (1,2):
      for x in range(ceil(mm/2),int(mm)+1):
        if x%4!=3 or (2**(g+1)*x)%3!=1:continue
        counts['root_pairs']+=1
        end=Fraction(2**(g+1)*x-1,3)
        rr={'x':x,'g':g}
        if not is_unit_odd(end):rr['status']='terminal_unit';root_reports.append(rr);continue
        if g==1 and {19:3,31:2,55:1,67:4,91:0,103:1}.get(x%108,99)>1:
            rr['status']='G25_height';root_reports.append(rr);continue
        fs=candidates_for_first(x,g);firsts[f'{g}:{x}']=fs
        if not fs:rr['status']='initial_corridor';root_reports.append(rr);continue
        assert len(fs)==1,('multiple initial rises',x,g,fs)
        reaches={p:{r} for p,r in fs};arrived=[];edge_count=0
        for p in range(fs[0][0],u-1):
          for r in sorted(reaches.get(p,())):
            counts['states']+=1;arrived.append([p,r])
            assert counts['states']<=200000
            assert time.monotonic()-t0<40
            final=filtered(p,u-1,r,int(end),g==2,g,x)
            if final:
                low=min(v for _,v in final);high=max(v for _,v in final)
                if low<=end<=high:returns.append({'x':x,'g':g,'p':p,'r':r})
            for q in range(p+2,u-1):
                if aa[q]!=1:continue
                raw=endpoints(p,q,r)
                if not raw:continue
                lower=ceil(min(z[2] for z in raw));upper=int(max(z[2] for z in raw))
                for s in range(lower+((3-lower)%4),upper+1,4):
                    counts['raw_endpoint_candidates']+=1
                    assert counts['raw_endpoint_candidates']<=2000000
                    if not is_unit_odd(Fraction(s)) or s>=2*mm:continue
                    act=filtered(p,q,r,s)
                    if act and min(v for _,v in act)<=s<=max(v for _,v in act):
                        reaches.setdefault(q,set()).add(s);edge_count+=1
        rr|={'status':'graph_complete','first':fs,'states':len(arrived),'edges':edge_count}
        nodes_by_root[f'{g}:{x}']=arrived;root_reports.append(rr)
    result={'status':'complete','row':[n,u],'mechanical_root':str(mm),'counts':dict(counts),'roots':root_reports,
            'first_rise_lists':firsts,'reachable_nodes':nodes_by_root,'terminal_returns':returns,
            'completed':datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),'elapsed_seconds':time.monotonic()-t0,
            'python':platform.python_version(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    arg.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],counts,'terminal returns',len(returns),'seconds',result['elapsed_seconds'])

if __name__=='__main__':main()
