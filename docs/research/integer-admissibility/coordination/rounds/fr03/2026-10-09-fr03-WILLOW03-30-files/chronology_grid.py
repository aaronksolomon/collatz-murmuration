"""WILLOW03/30 chronology-disjoint PC75 phase-grid feasibility test.

Preregistered in the owned 2026-10-09-fr03-WILLOW03-30-files/run.md.
Works on counts, not individual candidates or trajectories.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb, gcd
from heapq import heappop, heappush
import json
import hashlib

U=137_528_045_312
Z=80_448_749_305
D=112
ELL=44
TARGET=Fraction(145_893_750,17)
K=(U-1)//D
ALPHA=Fraction(7*D,10*U)
LAMBDA_LO=1-Fraction(1,2**40)

def ceildiv(a,b):return -(-a//b)

def N(L,q):
    if q<0:return 0
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(ceildiv(L-q,2),(L+1)//2+1)
               if j>=1 and min(q,L-2*j+1)>=0)

def s1(n): return n*(n+1)//2

def s2(n): return n*(n+1)*(2*n+1)//6

def s3(n): return s1(n)**2

def batch_poly(a,b):
    count=b-a+1
    return Fraction(count)-ALPHA*(s1(b)-s1(a-1))+ALPHA**2/2*(s2(b)-s2(a-1))-ALPHA**3/6*(s3(b)-s3(a-1))

def main():
    assert gcd(U,Z)==1 and U%D==0 and ELL+47+1<D
    groups=[]
    for r in range(1,48):
        qcone=(3*r+29-2*ELL)//5
        if qcone<0:continue
        R=r+ELL
        tau=U-(R*Z)%U
        assert 0<tau<U
        k=(R*Z)//U
        for h in range(10):
            lo=min(qcone,h+k-ELL)
            hi=min(qcone,h+k+1-ELL)
            c=N(h+75-r,lo)
            d=N(h+75-r,hi)-c
            assert d>=0
            if c:groups.append({'release':1,'h':h,'r':r,'kind':'low','remaining':c})
            if d:groups.append({'release':ceildiv(tau,D),'h':h,'r':r,'kind':'high','remaining':d})
    groups.sort(key=lambda o:(o['release'],o['h'],o['r'],o['kind']))
    M=sum(g['remaining'] for g in groups)
    assert M==903_697_215
    heap=[]
    j=1
    i=0
    assigned=0
    blocks=[]
    total=Fraction(0)
    byheight={h:Fraction(0) for h in range(10)}
    bykind={'low':Fraction(0),'high':Fraction(0)}
    byheightcount={h:0 for h in range(10)}
    blocked=False
    reason=None
    while assigned<M:
        if not heap and i<len(groups) and groups[i]['release']>j:
            j=groups[i]['release']
        if j>K:
            blocked=True;reason=f'exceeded grid index K={K}, left={M-assigned}';break
        while i<len(groups) and groups[i]['release']<=j:
            g=groups[i]
            heappush(heap,(g['h'],g['release'],g['r'],g['kind'],i))
            i+=1
        if not heap:
            blocked=True;reason='no available jobs and no future releases';break
        h,release,r,kind,gid=heappop(heap)
        next_release=groups[i]['release'] if i<len(groups) else K+1
        end=min(j+groups[gid]['remaining']-1,next_release-1,K)
        if end<j:
            blocked=True;reason='invalid zero-length batch';break
        n=end-j+1
        sum_poly=batch_poly(j,end)
        assert sum_poly>0
        contrib=LAMBDA_LO*sum_poly*Fraction(1,2**h)
        total+=contrib
        byheight[h]+=contrib
        bykind[kind]+=contrib
        byheightcount[h]+=n
        blocks.append((j,end,r,h,kind,n))
        assigned+=n
        groups[gid]['remaining']-=n
        j=end+1
        if groups[gid]['remaining']:
            heappush(heap,(h,release,r,kind,gid))
        if len(blocks)>1000:
            raise RuntimeError('registered batch cap exceeded')
    assert assigned+sum(g['remaining'] for g in groups)==M
    all_allocated=not blocked and assigned==M
    digest=hashlib.sha256(json.dumps(blocks,separators=(',',':')).encode()).hexdigest()
    result=dict(row={'u':U,'z':Z,'ell':ELL},stride=D,q_grid_count=K,
                total_codes=M,assigned=assigned,unassigned=M-assigned,
                feasible=all_allocated,first_failure=reason,
                last_assigned_j=(j-1),q_grid_slack=(K-j+1),
                compressed_blocks=len(blocks),allocation_sha256=digest,
                first_blocks=blocks[:8],last_blocks=blocks[-8:],
                rational_lower=str(total),lower_float=float(total),
                compulsory=str(TARGET),margin=str(total-TARGET),above_compulsory=total>TARGET,
                kind_lower={v:str(k) for v,k in bykind.items()},
                height_lower={str(h):str(v) for h,v in byheight.items()},
                height_counts=byheightcount,
                scope='single globally legal formal height word possible if all assigned; actual integer/source/genealogy/closure not supplied')
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=='__main__':main()
