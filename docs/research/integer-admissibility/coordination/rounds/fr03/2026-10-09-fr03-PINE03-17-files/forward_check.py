#!/usr/bin/env python3
"""PINE03/17 2nd preregistered test: exact actual first-word realization on 287 T94 cores."""
import json
from collections import Counter
from hashlib import sha256

ROOT=(1<<85)+(1<<45)
MIN=1<<71
M=1<<96
def fs(n,m,a,b):
    total=0
    while True:
        if a>=m:
            total+=n*(n-1)//2*(a//m);a%=m
        if b>=m:
            total+=n*(b//m);b%=m
        y=a*n+b
        if y<m:return total
        n,b,m,a=y//m,y%m,a,m

def prefix(n,A,P,J,k):
    return fs(n,P,2*A,A+(J-k)*M)-fs(n,P,2*A,A+(J-k-1)*M)

def cores(r):
    D=52-r;A=3**(r+42);J=1<<(D+26);P=M*J
    target=(1<<(D-1))*((-pow(3**D,-1,1<<27))%(1<<27))
    k=target-1
    upper=(ROOT//(1<<(r+1))+1)//2
    total=prefix(upper,A,P,J,k)
    assert total<=2000
    hits=[]; last=0
    for nth in range(1,total+1):
        lo,hi=last+1,upper
        while lo<hi:
            mid=(lo+hi)//2
            if prefix(mid,A,P,J,k)>=nth:hi=mid
            else:lo=mid+1
        b=2*lo-1
        assert ((A*b+M-1)//M)%J==target
        hits.append(b)
        last=lo
    return hits

def v2(x):
    assert x>0
    return (x&-x).bit_length()-1

def forward(r,b):
    xs=(1<<(r+1))*b-1
    if xs<MIN:return "source_floor",0,None
    X=xs
    for j in range(r):
        if X<MIN:return "zero_run_floor",0,None
        y=3*X+1
        if v2(y)!=1:return "zero_run_word",0,None
        X=y//2
    startpositive=X
    excess=0
    for j in range(42):
        if X<MIN:return "positive_floor",j,None
        y=3*X+1
        e=v2(y)
        if e<2:return "early_zero_gap",j,{"index":j,"excess":excess}
        excess+=e-2
        if excess>12:return "excess_over12",j+1,{"index":j,"excess":excess}
        X=y//(1<<e)
    if excess!=12:return "wrong_total_excess",42,{"excess":excess}
    Xw=X
    if Xw<MIN:return "endpoint_floor",42,None
    if v2(3*Xw+1)!=1:return "no_next_reset",42,None
    R=r+42;D=52-r
    predicted=2*((3**R*b+M-1)//M)
    if Xw+1!=predicted:return "r5_output_mismatch",42,{"actual_Zw":Xw+1,"predicted":predicted}
    for j,e in enumerate([1]*(D-1)+[2]):
        if X<MIN:return "residual_floor",42+j,None
        y=3*X+1
        if v2(y)!=e:return "residual_word_failure",42+j,{"e":e,"actual":v2(y)}
        X=y//(1<<e)
    if X<MIN or v2(X+1)<26:return "later_source_floor_or_renewal",42+D,None
    return "full_local_two_block",42+D,{
        "r":r,"D":D,"b":str(b),"source":str(xs),
        "postzero":str(startpositive),"first_reset":str(Xw),"later_selected_candidate":str(X)}

summary=Counter()
details=[]
checksum={}
closest=[]
best_depth=-1
best_source=None
for r in range(39,48):
    vals=cores(r)
    checksum[str(r)]=sha256("".join(str(x)+"\n" for x in vals).encode()).hexdigest()
    row=Counter()
    for b in vals:
        status,depth,extra=forward(r,b)
        summary[status]+=1
        row[status]+=1
        if depth>best_depth:
            best_depth=depth;best_source={"r":r,"b":str(b),"X":str((1<<(r+1))*b-1),
                                      "status":status,"depth":depth,"extra":extra}
        if status=="full_local_two_block":
            closest.append(extra)
    details.append({"r":r,"count":len(vals),"gate_counts":dict(row)})
assert sum(z["count"] for z in details)==287
print(json.dumps({
    "identity":"PINE03/17 second forward-stage",
    "input":"all 287 exact T94 first-R5+residual+later-renewal cores; unchanged r=39..47",
    "counts":dict(summary),"r_breakdown":details,
    "first_stage_candidate_digest_by_r":checksum,
    "furthest_candidate":best_source,
    "complete_two_block_survivors":closest,
    "omitted":"true original root and mechanical phase, selected first/partner incoming genealogies, far returns and cyclic closure"
},indent=2))
