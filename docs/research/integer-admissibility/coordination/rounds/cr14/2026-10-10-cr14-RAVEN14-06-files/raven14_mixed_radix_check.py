#!/usr/bin/env python3
"""CR14 RAVEN14/06 preregistered exact, fixed-source arithmetic check."""
import json
import math
from pathlib import Path

X = (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
E = (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
SMALL_WORDS = {
    "RAVEN13-19": (1,2,1,2,1,1,2,1,2,2,2,2,2),
    "RAVEN13-21": tuple(map(int, "1112221222121122222")),
}

def numerator(exponents):
    total, prefix = 0, 0
    for j, e in enumerate(exponents):
        total += (1 << prefix) * 3 ** (len(exponents)-1-j)
        prefix += e
    return total

def cyclic_rho(e, t):
    return numerator(tuple(e[(t+j) % len(e)] for j in range(len(e))))

def v2(a):
    return (a & -a).bit_length() - 1

def run_bison():
    u, n = len(E), sum(E)
    D = (1 << n) - 3**u
    assert (u,n,D)==(17,27,5077565) and len(X)==u
    pref = [0]
    for a in E:
        pref.append(pref[-1]+a)
    floor = [t*n//u for t in range(u+1)]
    L = tuple(floor[t]-pref[t] for t in range(u+1))
    assert L==(0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0)
    mech = sum((1<<floor[t])*3**(u-1-t) for t in range(u))
    assert mech==548440271
    caps_num = tuple((1 << (L[t]+1))*mech for t in range(u))
    assert min(caps_num[t]-D*X[t] for t in range(u))==208306667
    assert len(set(X))==u and min(X)==X[0]==47
    assert all(v>0 and v%2 and v%3 for v in X)
    assert all(v2(3*X[t]+1)==E[t] for t in range(u))
    Y = tuple((3*X[t]+1)//(1<<E[t]) for t in range(u))
    bad = tuple(t for t in range(u) if Y[t]!=X[(t+1)%u])
    assert bad==(4,13) and (Y[4],X[5],Y[13],X[14])==(91,175,425,221)
    assert math.prod(Y)==math.prod(X)
    assert math.prod(3*v+1 for v in X)==(1<<n)*math.prod(X)
    assert D*X[0]-cyclic_rho(E,0)==-61502976
    blocks=[]
    for a,ell,expected in ((5,9,(13,8192,19683,37075,425)),(14,8,(14,16384,6561,40963,91))):
        sub=tuple(E[(a+j)%u] for j in range(ell))
        N=sum(sub)
        P,A,B=(1<<N),3**ell,numerator(sub)
        last=(a+ell-1)%u
        out=Y[last]
        assert (N,P,A,B,out)==expected
        assert P*out==A*X[a]+B
        dyadic_mod=(1<<(N+1))
        combined_mod=3*dyadic_mod
        # Rational same-word profile is a 2-adic and 3-adic unit.
        qres=(cyclic_rho(E,a)*pow(D,-1,combined_mod))%combined_mod
        assert X[a]%combined_mod==qres
        assert (D*X[a]-cyclic_rho(E,a))%3==0
        assert caps_num[a] < D*dyadic_mod
        assert caps_num[a] < D*combined_mod
        assert X[a]*D<caps_num[a]
        blocks.append(dict(start_phase=a,length=ell,exponent_sum=N,block_numerator=B,
                           dyadic_modulus=dyadic_mod,ternary_precision=1,
                           combined_modulus=combined_mod,unique_cap_root=X[a],
                           cap_numerator=caps_num[a],cap_denominator=D,
                           true_outgoing_endpoint=out,receiving_assigned=X[(last+1)%u],
                           indexed_join_closed=(out==X[(last+1)%u])))
    return dict(u=u,n=n,D=D,physical_heights=L,mechanical_numerator=mech,
                broken_edges=bad,product_balanced=True,all_phase_caps=True,
                all_outgoing_valuations=True,blocks=blocks,
                integer_endpoint_attained=False)

def run_small(name,e):
    u,n=len(e),sum(e)
    D=(1<<n)-3**u
    assert 3**u < (1<<n) < 2*3**u
    pre=[0]
    for a in e:
        pre.append(pre[-1]+a)
    L=[t*n//u-pre[t] for t in range(u+1)]
    assert all(0<=v<=2 for v in L) and L[-1]==0
    residues=[]
    for t in range(u):
        C=numerator(tuple(e[(t+1+j)%u] for j in range(u-1)))
        assert cyclic_rho(e,t)==3**(u-1)+(1<<e[t])*C
        assert cyclic_rho(e,(t+1)%u)==(1<<(n-e[t]))+3*C
        a=(-((1<<e[t])*C)*pow(3**(u-1),-1,D))%D
        residues.append(a)
    candidates=[(t,j) for t,a in enumerate(residues)
                for j in range(5,(64*u+2)//3) if j%D==a]
    assert len(candidates)==0
    return dict(name=name,u=u,n=n,D=D,phases=u,
                minimum_residue=min(residues),nonclosing_candidates=0)

if __name__=="__main__":
    bison=run_bison()
    controls=[run_small(name,e) for name,e in SMALL_WORDS.items()]
    assert [(x['minimum_residue'],x['D']) for x in controls]==[
        (30187,502829),(164339181,985222181)]
    obj=dict(prerecord="2026-10-10-cr14-RAVEN14-06-files/run.md",
             environment="Python 3 standard library; fixed-source exact integers",
             bison=bison,legacy_controls=controls)
    dest=Path(__file__).with_name("raven14_mixed_radix_output.json")
    dest.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print("PASS: BISON17 2 block roots unique in cap, exact product, 2 indexed seam failures")
    print("PASS: 32 fixed source phase residues; no nonclosing candidate, minima 30187 / 164339181")
