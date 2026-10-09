#!/usr/bin/env python3
"""Preregistered TS47 suffix/phase/reset packet probe (SPRUCE03/13).

Uses only exact integers and 95-digit Decimal endpoint corridors.
The scalar trial roots are NOT certified S129 heads; no cycle claim.
"""
from collections import Counter
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING, getcontext
from itertools import combinations_with_replacement
import json

getcontext().prec = 95
U = 137528045312
Z = 80448749305
N = 217976794617
ELL = 63
K = 47
ROOTS = ((1 << 71) + 5, (1 << 74) + 1)
TUPLES = ((44, 7, 63, 8), (47, 8, 65, 6))
LN2 = Decimal(2).ln()
LOG_LAMBDA = Decimal(N)*LN2 - Decimal(U)*Decimal(3).ln()
LAMBDA = LOG_LAMBDA.exp()
LAMBDA_LOG2 = LOG_LAMBDA / LN2
DELTA = LAMBDA - 1
THREE_K = 3**K
MOD = 4*THREE_K
INV_Z = pow(Z, -1, U)
INV2 = [pow(2, -j, THREE_K) for j in range(2*K+4)]
POW3 = [3**a for a in range(K)]

assert Decimal(0) < DELTA < Decimal(2)**(-40)
assert Decimal(U)*LAMBDA_LOG2 < Decimal("0.25")
assert 51*2688674476 < U

def source_cells():
    cuts = sorted({(i*Z)%U for i in range(-1, 55)})
    assert len(cuts)==56 and cuts[0]==0
    return [(a,b) for a,b in zip(cuts, cuts[1:]+[U])]

def selected_cells(r, C):
    shift = (r+ELL)*Z-C*U
    out = []
    for a,b in source_cells():
        lo,hi = max(a,-shift),min(b,U-shift)
        if lo<hi:
            out.append((hi-lo,a,b,lo,hi,lo+shift,hi+shift))
    return sorted(out,key=lambda x:(-x[0],x[1]))[:2]

def power2_frac(q):
    return (LN2*Decimal(q)/Decimal(U)).exp()

def envelope(x,h,a,b):
    low = Decimal(x)*(2**h)*power2_frac(a)/LAMBDA
    high = Decimal(x)*(2**h)*power2_frac(b)*LAMBDA
    assert high>low and high-low < Decimal(THREE_K)
    return (int(low.to_integral_value(rounding=ROUND_FLOOR))+1,
            int(high.to_integral_value(rounding=ROUND_CEILING))-1)

def suffix_residue(chosen):
    # Chosen is a multiset of zero-based forward positions with d_i increased.
    ds=[0]*K
    for i in chosen: ds[i]+=1
    summand=0
    excess=0
    for a in range(K):
        excess += ds[K-1-a]
        e_tail=2*(a+1)+excess
        summand+=POW3[a]*INV2[e_tail]
    return summand%THREE_K

def crt_endpoint(remainder, low, high):
    # residue mod 3^47, and Y=3 mod 4
    j=((3-remainder)*3)%4  # (3^47)^(-1)=3 (mod 4)
    representative=remainder+j*THREE_K
    k=(low-representative+MOD-1)//MOD
    y=representative+k*MOD
    return y if low<=y<=high else None

def canonical_phase(integer, h, x):
    y=Decimal(U)*((Decimal(integer)/(Decimal(x)*(2**h))).ln()/LN2)
    q=int(y.to_integral_value(rounding="ROUND_HALF_EVEN"))
    if not (0<=q<U):
        return None
    t=(INV_Z*q)%U
    v=y-Decimal(q)+Decimal(t)*LAMBDA_LOG2
    if t==0 and q==0 and h==0 and integer==x:
        return (0,0)
    if Decimal(0)<v<Decimal(U)*LAMBDA_LOG2:
        return (t,q)
    return None

def preimage_source(y,r,ell,qtotal):
    R=r+ell
    E=r+2*ell+qtotal
    denom=3**R
    scale=1<<(E-r-1)
    lo=((y-1)*scale)//denom+1
    hi=((y+1)*scale)//denom
    assert hi-lo<=1  # alpha>1/256, r>=44; much stronger here
    out=[]
    for b in range(lo,hi+1):
        if b>0 and b%2:
            x=(1<<(r+1))*b-1
            Yplus1=2*((3**R*(x+1)+(1<<(E+1))-1)//(1<<(E+1)))
            if Yplus1==y+1:
                out.append(x)
    return out

def realized_word(x,y,r,Q):
    v=x
    ex=[]
    for _ in range(r+ELL):
        n=3*v+1
        e=(n & -n).bit_length()-1
        ex.append(e)
        v=n>>e
    return (v==y and all(e==1 for e in ex[:r])
            and all(e>=2 for e in ex[r:])
            and sum(e-2 for e in ex[r:])==Q)

def run():
    out={"meta":{"row":[N,U,Z],"scalar_roots":[str(x) for x in ROOTS],
                 "tuples":TUPLES,"suffix_length":K,
                 "suffix_j":[0,1,2,3],"precision":getcontext().prec,
                 "lambda":str(LAMBDA),"delta":str(DELTA),
                 "note":"Uncertified scalar roots; no S129/head or original ARR membership test"},
         "checks":[]}
    total=0
    for root in ROOTS:
        for r,Q,C,h in TUPLES:
            R=r+ELL
            h_endpoint=h+C-(ELL+Q)
            assert 0<=h_endpoint<=4
            for width,a,b,lo,hi,elo,ehi in selected_cells(r,C):
                low,high=envelope(root,h_endpoint,elo,ehi)
                for j in range(4):
                    c=Counter()
                    witness={}
                    for positions in combinations_with_replacement(range(K),j):
                        c["suffixes"]+=1
                        y=crt_endpoint(suffix_residue(positions),low,high)
                        if y is None: continue
                        c["endpoint_envelope"]+=1
                        witness.setdefault("envelope",str(y))
                        phase=canonical_phase(y,h_endpoint,root)
                        if phase is None: continue
                        p,qv=phase
                        c["endpoint_phase"]+=1
                        witness.setdefault("phase",{"y":str(y),"p":p,"q":qv})
                        s=(p-R)%U
                        qs=(s*Z)%U
                        if not (lo<=qs<hi and
                                (s+R)*Z//U-(s*Z)//U==C):
                            continue
                        c["mechanical_label"]+=1
                        xs=preimage_source(y,r,ELL,Q)
                        if not xs: continue
                        c["reset_source"]+=len(xs)
                        for x in xs:
                            xp=canonical_phase(x,h,root)
                            if xp==(s,qs):
                                c["source_phase"]+=1
                                witness.setdefault("source",{"X":str(x),"Y":str(y),"s":s,"p":p})
                                if realized_word(x,y,r,Q):
                                    c["full_word"]+=1
                                    witness.setdefault("actual",{"X":str(x),"Y":str(y),"s":s})
                    expected=(1,47,1128,18424)[j]
                    assert c["suffixes"]==expected
                    total+=c["suffixes"]
                    out["checks"].append({"root":str(root),"r":r,"Q":Q,
                       "C":C,"h":h,"h_end":h_endpoint,"cell":[a,b],
                       "eligible_source_q":[lo,hi],"end_q":[elo,ehi],
                       "suffix_excess":j,"counts":dict(c),"witness":witness})
    assert total<=156800, total
    out["total_cases"]=total
    out["total_gates"]=dict(sum((Counter(e["counts"]) for e in out["checks"]),Counter()))
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=="__main__":
    run()
