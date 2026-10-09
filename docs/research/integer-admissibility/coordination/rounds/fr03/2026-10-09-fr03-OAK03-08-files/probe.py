#!/usr/bin/env python3
"""OAK03/08: one bounded exact-rational 1/4- and 1/8-chord test of PH85."""
from fractions import Fraction as F
from math import comb
from hashlib import sha256
from pathlib import Path

U, Z = 137528045312, 80448749305
MASS = F(145893750, 17)
B = (1000000, 917005, 840897, 771106, 707107,
     648420, 594604, 545254, 500000)
assert B[0] == 1000000 and B[8] == 500000
assert all((1 << j) * B[j]**8 > 10**48 for j in range(1,8))
NODES = tuple(F(b,1000000) for b in B)


def N(L, Q):
    low=(L-Q+1)//2
    high=(L+1)//2
    if low < 1:
        raise ValueError(f"invalid stopped code L={L},Q={Q}")
    return sum(comb(min(Q,L-2*j+1)+j-1,j-1)
               for j in range(low,high+1))


def chord(a, grid):
    """Safe rational upper bound on 2**(-a), a in [0,1]."""
    if not F(0) <= a <= F(1):
        raise ValueError(a)
    n=grid
    v=n*a
    k=int(v)
    if k==n:
        return F(1,2)
    t=v-k
    step=8//n
    return (1-t)*NODES[k*step] + t*NODES[(k+1)*step]


def totals(ell):
    sums=[F(0) for _ in range(4)]  # GCW, old PH, quarter, eighth
    terms=[]
    for r in range(max(1,(2*ell-29+2)//3),48):
        qmax=(3*r+29-2*ell)//5
        M, rem=divmod((r+ell)*Z, U)
        assert 0<rem<U
        f=F(rem,U)
        a=1-f
        for Q in range(qmax+1):
            E=r+2*ell+Q
            if E<85:raise ValueError((ell,r,Q,"E<85"))
            code=N(85-r,Q)
            h=max(0,ell+Q-M)
            hplus=max(0,ell+Q-M-1)
            old=F(1,2**hplus)
            if not h:
                coarse=quarter=eighth=F(1)
            else:
                coarse=F(1+f,2**h)
                quarter=chord(a,4)/2**(h-1)
                eighth=chord(a,8)/2**(h-1)
            assert F(0)<eighth<=quarter<=coarse<=old
            parts=(code*old, code*coarse, code*quarter,code*eighth)
            sums=[a+b for a,b in zip(sums,parts)]
            terms.append((parts[3],r,Q,code,h,f,parts))
    return sums,terms


def main():
    print("source_sha256="+sha256(Path(__file__).read_bytes()).hexdigest())
    print("NODE_INTEGER_CERTS_PASS; ell=36..63, U="+str(U)+", Z="+str(Z))
    data={}
    for ell in range(36,64):
        sums,terms=totals(ell)
        data[ell]=(sums,terms)
        a,b,c,d=sums
        print(f"ell={ell:2d} old={float(a):.5f} coarse={float(b):.5f} "
              f"quarter={float(c):.5f} eighth={float(d):.5f} "
              f"strict={d<MASS} n={len(terms)}")
    a49,b49,*_=data[49][0]
    a50,b50,*_=data[50][0]
    assert a49==F(190107935,16) and a50==F(1073201355,128)
    assert b49==F(310222905860619348559,35207179599872)
    assert b50==F(32158572244633434137,5029597085696)
    print("GCW_AND_PH85_PEER_REGRESSIONS_PASS")
    passed=[ell for ell in data if data[ell][0][3]<MASS]
    failed=[ell for ell in data if data[ell][0][3]>=MASS]
    print("EIGHTH_STRICT_LENGTHS="+",".join(map(str,passed)))
    if passed:
        first=min(passed)
        upper=data[first][0][3]
        print(f"FIRST_STRICT ell={first} upper_exact={upper} "
              f"positive_margin_exact={MASS-upper}")
    if failed:
        last=max(failed)
        upper=data[last][0][3]
        print(f"LAST_NONFIRING ell={last} upper_exact={upper} "
              f"positive_excess_exact={upper-MASS}")
        for val,r,Q,code,h,f,parts in sorted(data[last][1],reverse=True)[:10]:
            print(f"  r={r} Q={Q} code={code} h={h} f={f} newpart={val}")
    for ell in (48,49,50):
        print(f"EXACT_ROW ell={ell}: "
              + "; ".join(f"{k}={v}" for k,v in zip(
                 ("old","coarse","quarter","eighth"),data[ell][0])))
    print("CHECKPOINT_END exact integer/rational tests only")


if __name__ == "__main__":
    main()
