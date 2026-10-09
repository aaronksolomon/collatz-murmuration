#!/usr/bin/env python3
"""Independent exact-rational BIRCH/PH85 audit for OAK03/09."""
from fractions import Fraction as F
from math import comb, factorial
import hashlib
from pathlib import Path

U, Z, H = 137528045312, 80448749305, 85
REQUIRED = F(145893750, 17)
LOG2_LOW = 2 * (F(1, 3) + F(1, 81) + F(1, 1215) + F(1, 15309))

def count(L, Q):
    return sum(comb(min(Q, L-2*j+1)+j-1, j-1)
               for j in range(max(1,(L-Q+1)//2), (L+1)//2+1)
               if min(Q,L-2*j+1) >= 0)

def up(a, d):
    t=a*LOG2_LOW
    return 1/sum((t**j/F(factorial(j)) for j in range(d+1)),F(0))

def evaluate(ell, degree):
    base=F(0); chord=F(0); tight=F(0); entries=[]
    for r in range((2*ell-29+2)//3, 48):
        p,rem=divmod((r+ell)*Z,U)
        assert 0<rem<U
        f=F(rem,U)
        for Q in range((3*r+29-2*ell)//5+1):
            code=count(H-r,Q)
            G=ell+Q
            h=max(0,G-p-1)
            old=F(code,2**h)
            phase=((1+f)/2 if G>p else F(1))
            factor=(up(1-f,degree) if G>p else F(1))
            base+=old; chord+=old*phase; tight+=old*factor
            entries.append((old*factor,r,Q,code,h,f))
    return base,chord,tight,entries

def ceil(q):
    return (q.numerator+q.denominator-1)//q.denominator

def main():
    print("sha256="+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(f"fixed u={U} z={Z} H={H} log2LOW={LOG2_LOW} threshold={REQUIRED}")
    assert count(41,7)==353630 and count(41,8)==843944
    for ell in range(47,51):
        ddata={}
        for degree in (3,5,7):
            b,ch,t,entries=evaluate(ell,degree)
            ddata[degree]=(b,ch,t,entries)
            print(f"ell={ell} degree={degree} B_old_floor={b.numerator//b.denominator} "
                  f"Chord_ceiling={ceil(ch)} Taylor_upper_ceiling={ceil(t)} "
                  f"fires={t<REQUIRED} positive_margin={float(REQUIRED-t):.8f}")
        b,ch,t,entries=ddata[7]
        print(f"ell={ell} exact_old={b} exact_chord={ch}")
        print(f"ell={ell} taylor7_ceiling_integer={ceil(t)} strict_int_certificate={F(ceil(t))<REQUIRED}")
        print(f"ell={ell} top_sources:")
        for term,r,Q,n,h,f in sorted(entries,reverse=True)[:8]:
            print(f"    r={r} Q={Q} codes={n} h0={h} f={f} upper_ceil={ceil(term)}")
    assert evaluate(49,5)[0]==F(190107935,16)
    assert evaluate(50,5)[0]==F(1073201355,128)
    assert evaluate(49,5)[1]==F(310222905860619348559,35207179599872)
    print("PASS exact GCW B49/B50 and OAK PH85/07 B49 chord independent regression")

if __name__ == "__main__":
    main()
