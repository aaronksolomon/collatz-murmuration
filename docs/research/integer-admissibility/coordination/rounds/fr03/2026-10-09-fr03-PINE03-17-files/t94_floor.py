#!/usr/bin/env python3
"""PINE03/17 exact preregistered two-block T94 floor-sum sieve."""
import json
from hashlib import sha256

ROOT=(1<<85)+(1<<45)
M=1<<96
def fs(n,m,a,b):
    ans=0
    while True:
        if a>=m:
            ans+=n*(n-1)//2*(a//m)
            a%=m
        if b>=m:
            ans+=n*(b//m)
            b%=m
        y=a*n+b
        if y<m: return ans
        n,b,m,a=y//m,y%m,a,m

def prefix(n,A,P,J,k):
    return fs(n,P,2*A,A+(J-k)*M)-fs(n,P,2*A,A+(J-k-1)*M)

rows=[]
for r in range(39,48):
    D=52-r
    A=3**(r+42)
    J=1<<(D+26)
    P=M*J
    target=(1<<(D-1))*((-pow(3**D,-1,1<<27))%(1<<27))
    k=target-1
    bmax=ROOT//(1<<(r+1))
    nmax=(bmax+1)//2
    assert 0<target<J
    for n in range(1,5001):
        b=2*n-1
        assert prefix(n,A,P,J,k)-prefix(n-1,A,P,J,k)==int(((A*b+M-1)//M)%J==target)
    count=prefix(nmax,A,P,J,k)
    hits=[]
    if count<=2000:
        last=0
        for nth in range(1,count+1):
            lo,hi=last+1,nmax
            while lo<hi:
                mid=(lo+hi)//2
                if prefix(mid,A,P,J,k)>=nth:hi=mid
                else:lo=mid+1
            j=lo-1
            b=2*j+1
            K=(A*b+M-1)//M
            assert K%J==target
            assert (2*K)&(-(2*K))==(1<<D)
            bw=K//(1<<(D-1))
            assert bw%2==1 and (3**D*bw+1)%(1<<27)==0
            hits.append(b)
            last=lo
        assert len(hits)==count and hits==sorted(set(hits))
    span=1<<(78-r)
    best=[]
    right=0
    for i in range(len(hits)):
        right=max(right,i)
        while right<len(hits) and hits[right]-hits[i]<span:right+=1
        if right-i>len(best):best=hits[i:right]
    rows.append({
        "r":r,"D":D,"odd_core_slots":str(nmax),"ceil_modulus":str(J),
        "required_ceil_residue":str(target),"candidate_count":count,
        "one_cell_core_diameter_lt":str(span),
        "max_candidates_in_one_cell_window":len(best) if count<=2000 else None,
        "witness_window_cores":[str(v) for v in best],
        "all_candidate_odd_cores":[str(v) for v in hits],
        "candidate_digest":sha256("".join(str(v)+"\n" for v in hits).encode()).hexdigest() if count<=2000 else None,
        "direct_prefix_checks":5000
    })
print(json.dumps({
  "identity":"PINE03/17",
  "predicate":"original ell42 Q12 T94 first actual R5 image, unique residual word, later r>=25 on same integer",
  "row":[217976794617,137528045312,80448749305],
  "candidate_total":sum(v["candidate_count"] for v in rows),
  "max_common_label_cell_window":max((v["max_candidates_in_one_cell_window"] for v in rows if v["max_candidates_in_one_cell_window"] is not None),default=None),
  "cases":rows,
  "unverified":"first full word/phase, licensed head/root, original ARR genealogy, far T>110 gaps and cyclic closure"
},indent=2))
