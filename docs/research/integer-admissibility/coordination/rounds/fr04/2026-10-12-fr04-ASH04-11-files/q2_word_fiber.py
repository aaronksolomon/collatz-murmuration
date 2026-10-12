#!/usr/bin/env python3
"""ASH04/11: exact capped Q<=2 complete-word source-fiber inventory.

Finite combinatorial bound, NOT a source or cycle realization.
See adjacent run.md prerecord and ASH04/11 mathematical proof.
"""
from fractions import Fraction
from math import comb

U=137528045312
Z=80448749305
F=Fraction(145893750,17)
H3=Fraction(39975191,1088)

def ceildiv(a,b):
    return -((-a)//b)

def cells(ell):
    out=[]
    for q in range(3):
        rmin=max(1,ceildiv(2*ell+5*q-29,3))
        count=0
        for r in range(rmin,48):
            assert 2*ell+5*q<=3*r+29
            E=r+2*ell+q
            count+=comb(ell+q-1,q)*(1<<max(0,83-E))
        out.append((q,rmin,count))
    return out

def fmt(fr):
    return str(fr.numerator) if fr.denominator==1 else f"{fr.numerator}/{fr.denominator}"

def main():
    print("ASH04/11 exact Q<=2 full-word absolute-source cap (no cycle/word realization)")
    print(f"row u={U} z={Z}; F={fmt(F)} H3={fmt(H3)}")
    table={ell:sum(c for _,_,c in cells(ell)) for ell in range(1,45)}
    print("ell | B_ell | F-B_ell | H3-B_ell | 47*comb(ell+2,2)")
    for ell in range(26,45):
        b=table[ell]
        print(f"{ell} | {b} | {fmt(F-b)} | {fmt(H3-b)} | {47*comb(ell+2,2)}")
    print("First ell in 1..44 with F>B_ell:",next((k for k in range(1,45) if F>table[k]),"none"))
    print("First ell in 1..44 with H3>B_ell:",next((k for k in range(1,45) if H3>table[k]),"none"))
    for ell in list(range(27,34))+[34,35,44]:
        print(f"DETAIL ell={ell}: ",end="")
        print("; ".join(f"Q={q} rmin={r} cap={v}" for q,r,v in cells(ell)))
    checks=[
      ("ell34 Q0=39",cells(34)[0][2]==39),
      ("all bounded integer counts",all(isinstance(v,int) and v>=0 for v in table.values())),
      ("ell35..44 loose high-E cap",all(table[e]<=47*comb(e+2,2) for e in range(35,45))),
      ("ell32..44 H3 firing status",all(H3>table[e] for e in range(32,45))),
    ]
    for name,ok in checks: print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    print("FINISHED: at most 44*47*3 exact grid terms; no integer orbit search")

if __name__=="__main__":
    main()
