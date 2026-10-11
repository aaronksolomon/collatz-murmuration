#!/usr/bin/env python3
"""DENALI01/08: preregistered bounded dyadic prefix cylinder checks.

No claim about all legal bridges, generic Collatz exclusion, or full-D
nonattainment from a bounded collection of rational noncycles.
"""
import json
from math import gcd
import platform
import sys

ROWS = ((485,306,179),(1600,1009,591),(3197,2017,1180),(4757,3001,1756))


def witness(n, u, z, k):
    assert n == u+z and gcd(n,u)==1 and 0<z<u
    a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
    inv=pow(z,-1,u)
    M=2*3**(k-1)
    T=(M*u+z-1)//z
    if T*2>=u or M>=z:
        return None
    L=[(t*z)//u if t<=T else 0 for t in range(u)] + [0]
    assert L[T]==M and L[0]==0
    prev=(T-inv)%u
    nex=(T+inv)%u
    side='negative' if prev>T else 'positive'
    protected=prev if side=='negative' else nex
    assert protected>T
    occupied={t for t in range(u) if L[t]}
    selected=[]
    target=u//200
    for t in range(T+3,u-1):
        if len(selected)==target: break
        if a[t-2]!=1 or a[t-1]!=1: continue
        supp={t-1,t}
        if supp & occupied or protected in supp: continue
        neigh={(t-inv)%u,(t+inv)%u}
        if neigh & (occupied|supp): continue
        if any({(v-inv)%u,(v+inv)%u} & supp for v in selected): continue
        selected.append(t)
        L[t-1]=1
        L[t]=2
        occupied |= supp
    assert len(selected)==target, (n,u,k,len(selected),target)
    g=[a[t]+L[t]-L[t+1] for t in range(u)]
    assert all(gi>=0 for gi in g) and sum(g)==z
    bits=[]
    for gi in g:
        bits.append(1)
        bits.extend([0]*gi)
    assert len(bits)==n and sum(bits)==u
    weights=[(1<<(t+(t*z)//u))*pow(3,u-1-t) for t in range(u)]
    rho_mech=sum(weights)
    rho=sum(weights[t]//(1<<L[t]) for t in range(u))
    D=(1<<n)-pow(3,u)
    assert D>1
    B=1
    while (1<<B)*D<=rho_mech:
        B+=1
    assert B<n
    r, nrho, s=0,0,0
    rB=None
    firstReject=None
    limit=min(n,4*B)
    for b in range(limit):
        bit=bits[b]
        # Composition of first b affine branch maps:
        # x -> (3^s*x + nrho)/2^b.
        numerator=pow(3,s)*r+nrho
        assert numerator%(1<<b)==0
        x_b=numerator>>b
        correction=(bit-x_b)&1
        r += correction<<b
        assert 0<=r<(1<<(b+1))
        if bit:
            nrho=3*nrho+(1<<b)
            s+=1
        if b+1==B: rB=r
        if b+1>=B and firstReject is None and r*D>rho_mech:
            firstReject=b+1
    assert rB is not None
    # Independent exact check: the 2-adic fixed point equals rho/D,
    # and D is odd so invertible modulo powers of two.
    assert D & 1
    assert rB == (rho * pow(D,-1,1<<B)) % (1<<B)
    assert rho*D>0
    return {
        'n':n, 'u':u,'z':z,'k':k,'M':M,'T':T,'gadgets':len(selected),
        'high_sign':side, 'max_gap':max(g),
        'initial_one_run':T+1,
        'B_first_modulus_larger_than_mech_floor':B,
        'R_B':rB,
        'R_B_less_equal_mmech':rB*D<=rho_mech,
        'first_prefix_reject_b':firstReject,
        'max_prefix_checked':limit,
        'odd_run_size_alone_reject':((1<<(T+1))-1)*D>rho_mech,
        'D_divides_rho':rho%D==0,
        'rho_mod_D_nonzero':rho%D!=0,
        'rho_mech_quotient_lower_bound_floor':rho_mech//D,
    }


def main():
    cases=[]
    for n,u,z in ROWS:
        for k in (1,2,3):
            x=witness(n,u,z,k)
            if x is not None: cases.append(x)
    out={
        'program':'rp01_cylinder_probe.py',
        'python':sys.version.split()[0],
        'platform':platform.platform(),
        'predetermined_rows':ROWS,
        'activated':len(cases),
        'cases':cases,
        'limits':'u<=3001; k in {1,2,3}; at most 12 cases, <=4B bits each',
        'gate':'Root-cylinder necessary condition; not an integral-cycle witness.'
    }
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
