#!/usr/bin/env python3
"""BIRCH03/24: bounded exact Q=2 one-source full-word/reset/future screen.

Tests only necessary conditions of the genuine original ARR-selected population.
No random samples, head assumptions, or full-cycle enumeration.
"""
from collections import Counter

ELL_MIN, ELL_MAX = 35, 51
R_MAX = 47
SOURCE_UPPER = (1 << 85) + (1 << 45)
FLOOR = 1 << 71
FUTURE_STEPS = 128
MAX_CASES = 500_000

def odd_step(v):
    assert v > 0 and (v & 1)
    a = 3*v + 1
    e = (a & -a).bit_length() - 1
    nxt = a >> e
    assert (1 << e)*nxt == a and (nxt & 1)
    return nxt, e

def verify(x, ell, r, j, k, postzero):
    if not (FLOOR <= x < SOURCE_UPPER and (x & 1) and (x % 3)):
        return "source_bound_or_3", -1, None
    t = x
    for i in range(r+ell):
        if t < FLOOR:
            return "prefix_floor", i, t
        y, e = odd_step(t)
        expected = 1 if i < r else 2+int(i-r==j)+int(i-r==k)
        if e != expected:
            return "wrong_letter", i, (t,e,expected)
        t = y
        if i == r-1 and t != postzero:
            return "postzero_mismatch", i, (t,postzero)
    if t < FLOOR or t%4 != 3 or t%3 == 0:
        return "terminal_reset_floor", r+ell, t
    terminal = t
    t, e = odd_step(t)
    if e != 1 or t < FLOOR:
        return "following_reset", r+ell+1, (terminal,e,t)
    for step_idx in range(1,FUTURE_STEPS+1):
        if t < FLOOR:
            return "future_floor", r+ell+step_idx, (t,terminal)
        t, e = odd_step(t)
    return "future_nonfiring", r+ell+FUTURE_STEPS+1, (t,terminal)

def main():
    total=0
    total_counts=Counter()
    for ell in range(ELL_MIN, ELL_MAX+1):
        e_total = 2*ell + 2
        mod2 = 1 << (e_total+2)
        inv3 = pow(pow(3,ell), -1, mod2)
        base = 1 << (e_total+1)
        words=[]
        for j in range(ell):
            aj = pow(3,ell-1-j)*(1 << (2*j))
            for k in range(j,ell):
                if j==k:
                    h = 12*aj
                else:
                    ak=pow(3,ell-1-k)*(1 << (2*k+1))
                    h=4*(aj+ak)
                words.append((j,k,(h+base)*inv3 % mod2))
        counters=Counter()
        examples={}
        for r in range(max(1,(2*ell-19+2)//3),R_MAX+1):
            mod3=pow(3,r)
            inv_mod2=pow(mod2,-1,mod3)
            upper=mod3*SOURCE_UPPER//(1 << r)-2
            period=mod2*mod3
            assert period > upper, ("period",ell,r)
            for j,k,a in words:
                total+=1
                if total>MAX_CASES: raise RuntimeError(("case limit",total))
                counters["cases"]+=1
                multiplier=((-2-a)*inv_mod2)%mod3
                v=a+mod2*multiplier
                assert 0<=v<period
                if not 0<v<=upper: continue
                counters["crt_positive"]+=1
                examples.setdefault("crt",(r,j,k,v,upper))
                assert (v+2)%mod3==0
                x=(1 << r)*(v+2)//mod3-1
                status,idx,detail=verify(x,ell,r,j,k,v+1)
                counters[status]+=1
                examples.setdefault(status,(r,j,k,x,idx,detail))
        total_counts.update(counters)
        print("ELL",ell,"COUNTS",dict(counters),"EXAMPLES",repr(examples))
    print("TOTAL_CASES",total,"TOTAL_COUNTS",dict(total_counts))

if __name__=="__main__":
    main()
