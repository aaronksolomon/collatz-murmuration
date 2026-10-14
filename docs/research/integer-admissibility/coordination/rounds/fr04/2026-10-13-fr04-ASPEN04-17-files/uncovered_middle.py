#!/usr/bin/env python3
"""ASPEN04/17: single preregistered 2-adic integer cylinder with uncovered reset middle.

Fixed 123-exponent P0112 prefix from CPR1/14 Git witness blob
c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d, insertion 1122 at phase62.
Exactly one modular-inverse seed; no search or change of construction.
The resulting finite integer path is NOT a globally licensed ARR cycle.
"""
from fractions import Fraction as F
import hashlib,json,sys
U=137528045312
Z=80448749305
ORIG="1212122121221212111121111314221211211221131111311111113212123211112111211121222221211212312121211133111117113111131211133314"
def fstr(q):return f"{q.numerator}/{q.denominator}"
def reset(e,j):return 0<j<len(e) and e[j]==1 and e[j-1]>=2
def main():
    old=list(map(int,ORIG))
    assert len(old)==124
    new=old[:62]+[1,1,2,2]+old[62:123]
    T=len(new)
    assert T==127 and new[66:120]==old[62:116]
    B=[0];C=0
    for e in new:
        C=3*C+(1<<B[-1])
        B.append(B[-1]+e)
    E=B[-1];mod=1<<(E+1)
    seed=((1<<E)-C)*pow(3**T,-1,mod)%mod
    assert 0<seed<mod and seed%2==1
    X=[seed];A=[F(1)];H=[0]
    for j,e in enumerate(new):
        t=3*X[-1]+1
        assert t%(1<<e)==0 and (t//(1<<e))%2==1,("valuation",j,e)
        X.append(t>>e)
        A.append(F(3**(j+1),1<<B[j+1]))
        H.append(((j+1)*Z)//U-(B[j+1]-j-1))
    assert min(H)>=0
    for source,end,ell in ((58,62,3),(120,126,3)):
        assert reset(new,source) and reset(new,end)
        w=new[source:end]
        r=next(j for j,e in enumerate(w) if e>=2)
        q=sum(e-2 for e in w[r:])
        assert len(w)-r==ell and 2*ell+5*q<=3*r+29 and H[source]<=9
    v,b=62,120;t=b-54
    assert t==66 and t>v and b-v==58 and reset(new,v) and reset(new,t)
    full_resets=[j for j in range(v,b+1) if reset(new,j)]
    assert len(full_resets)-1==16
    labels=[]
    for start,end in zip(full_resets[:-1],full_resets[1:]):
        w=new[start:end]
        r=next(j for j,e in enumerate(w) if e>=2)
        ell=len(w)-r;q=sum(e-2 for e in w[r:])
        assert ell!=3 and 2*ell+5*q<=3*r+29 and H[start]<=9
        labels.append(dict(start=start,end=end,r=r,ell=ell,Q=q,height=H[start],
                           word="".join(map(str,w))))
    assert new[v:t]==[1,1,2,2]
    Y=lambda j:F(X[j]+1)/A[j]
    direct=Y(t)-Y(v)
    edge=sum(((F(1)-F(1,1<<(new[j]-1)))/A[j+1] for j in range(v,t)),F(0))
    affine=F(X[t]+1)-(A[t]/A[v])*(X[v]+1)
    expected=F(7*(2**98),3**66)
    assert B[62]==95 and B[66]==101 and affine==F(7,8)
    assert direct==edge==affine/A[t]==expected and direct>0
    result=dict(status="PASS",source="P0112 fixed CPR1/14 short integer path, modified locally",
                T=T,E=E,seed=str(seed),seed_bits=seed.bit_length(),
                exceeds_root_band=(seed>=2**75),
                selected_sources=[58,120],selected_heights=[H[58],H[120]],
                selected_first_resets=[62,126],same_selected_ell=3,
                uncovered_interval=[62,66],uncovered_exponents=new[62:66],
                uncovered_surplus=2,uncovered_r=2,uncovered_ell=2,
                uncovered_source_height=H[62],next_incoming54_equal_original=True,
                connector_interval=[62,120],connector_length=58,
                reset_count=len(full_resets)-1,true_resets=full_resets,
                omitted_blocks=labels,
                uncovered_defect=fstr(affine),uncovered_R=fstr(direct),
                fixed_original_exponent_sha=hashlib.sha256(ORIG.encode()).hexdigest(),
                no_original_ARR_or_cycle_claim=True)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
