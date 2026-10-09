#!/usr/bin/env python3
"""ASH03 FR03/10: bounded independent exact-integer joint reset CRT probe."""
from argparse import ArgumentParser
from itertools import combinations_with_replacement
from math import comb

U = (1 << 85) + (1 << 45)
MIN_ROOT_STATE = 1 << 71
MAX_TESTS = 5_000_000

def cdiv(a, b):
    return -(-a // b)

def sparse_words(ell, q):
    powers3 = [3 ** j for j in range(ell + 1)]
    for positions in combinations_with_replacement(range(ell), q):
        H = 0
        passed = 0
        word = []
        last = -1
        for j in positions:
            if j != last:
                if last >= 0:
                    H += 4 * powers3[ell - 1 - last] * (1 << (2 * last + passed)) * ((1 << mult) - 1)
                    passed += mult
                last, mult = j, 1
            else:
                mult += 1
        if last >= 0:
            H += 4 * powers3[ell - 1 - last] * (1 << (2 * last + passed)) * ((1 << mult) - 1)
        yield positions, H

def independent_H(ell, positions):
    d = [0] * ell
    for j in positions:
        d[j] += 1
    H, p = 0, 0
    for j, k in enumerate(d):
        H += 4 * 3 ** (ell - 1 - j) * (1 << p) * ((1 << k) - 1)
        p += 2 + k
    return H

def stopped_N(L, Q):
    return sum(comb(min(Q, L - 2*j + 1) + j - 1, j - 1)
               for j in range(cdiv(L-Q, 2), (L+1)//2 + 1))

def audit_n():
    for ell in (58, 59):
        counts = []
        for r in range(1, 48):
            qmax = (3*r+29-2*ell)//5
            if qmax >= 0:
                counts.append((r, stopped_N(85-r,qmax)))
        print("H85 ell=%s count=%s rows=%s" %
              (ell, sum(n for r,n in counts), counts), flush=True)

def main():
    ap = ArgumentParser()
    ap.add_argument("--ell-min", type=int, required=True)
    ap.add_argument("--ell-max", type=int, required=True)
    ap.add_argument("--q-min", type=int, required=True)
    ap.add_argument("--q-max", type=int, required=True)
    ap.add_argument("--audit-n", action="store_true")
    a = ap.parse_args()
    if not (40 <= a.ell_min <= a.ell_max <= 63 and 0 <= a.q_min <= a.q_max <= 3):
        raise SystemExit("OUTSIDE authorized prerecord")
    if a.audit_n:
        audit_n()
    total, survivors, eligible, entrances = 0, 0, 0, 0
    samples = []
    for ell in range(a.ell_min, a.ell_max+1):
        for q in range(a.q_min, a.q_max+1):
            E = 2*ell+q
            mod2 = 1 << (E+2)
            inv3 = pow(pow(3,ell,mod2), -1, mod2)
            offset = 1 << (E+1)
            controls = []
            rmin = max(1, cdiv(2*ell+5*q-29,3))
            for r in range(rmin,48):
                t3 = 3**r
                B = t3*U//(1 << r)-2
                assert mod2*t3 > B > 0, (ell,q,r,mod2*t3,B)
                controls.append((r,t3,pow(mod2,-1,t3),B))
            nwords, ntests, nsurvive, ngenuinefloor, nentrance = 0,0,0,0,0
            for pos, H in sparse_words(ell,q):
                nwords += 1
                if q<=2 or nwords<=5 or nwords%4096==0:
                    assert H == independent_H(ell,pos), (ell,q,pos)
                b = ((H+offset)*inv3) % mod2
                for r,t3,inv2,B in controls:
                    total+=1
                    ntests+=1
                    assert total<=MAX_TESTS, ("guard",total)
                    y=b+mod2*(((-2-b)*inv2)%t3)
                    if 0<y<=B:
                        survivors+=1
                        nsurvive+=1
                        assert (y+2)%t3==0 and (3**ell*y-H-offset)%mod2==0
                        xp=((y+2)//t3)*(1<<r)
                        X=xp-1
                        Vnum=3**ell*y-H
                        assert Vnum%(1<<E)==0
                        V=Vnum//(1<<E)
                        assert V%4==2 and X+1==xp and 0<X<U
                        if X>=MIN_ROOT_STATE and V+1>=MIN_ROOT_STATE:
                            eligible+=1
                            ngenuinefloor+=1
                        if y%4==0:
                            entrances+=1
                            nentrance+=1
                        if len(samples)<20:
                            samples.append((ell,q,r,pos,y,X,V))
            assert nwords==comb(ell+q-1,q)
            assert ntests==len(controls)*nwords
            print("ell=%d Q=%d words=%d r=[%d,47] tests=%d crt=%d bothfloor=%d entrance4=%d" %
                  (ell,q,nwords,rmin,ntests,nsurvive,ngenuinefloor,nentrance), flush=True)
    print("TOTAL tests=%d crt=%d bothfloor=%d entrance4=%d" %
          (total,survivors,eligible,entrances), flush=True)
    for s in samples: print("SAMPLE",s,flush=True)
if __name__=="__main__":
    main()
