#!/usr/bin/env python3
"""SPRUCE03 exact CAP27 physical full-word cylinder + actual exit height gate.

Preregistered as test B in 33-files/run.md before this source was published.
No trajectory generation. No root/head sampling. Pure exact Fraction arithmetic.
"""
from fractions import Fraction
from math import comb
from hashlib import sha256
from pathlib import Path
import sys

U=137528045312
Z=80448749305
LOWER=Fraction(145893750,17)
MIN_ELL,MAX_ELL=20,30
MAX_TERMS=160000
Q_BOUND=30

def ceildiv(a,b):
    return -((-a)//b)

def full_word_max_at_height(h,E):
    return 1<<max(0,h+73-E)

def low_word_count(ell,q):
    return comb(ell+q-1,q)

def upper_for_length(ell):
    total=Fraction(0)
    by_q=[]
    count=0
    for q in range(Q_BOUND):
        rmin=max(1,ceildiv(2*ell+5*q-29,3))
        w_count=low_word_count(ell,q)
        qvalue=Fraction(0)
        admissible=0
        for h in range(10):
            rmax=min(47,h+74-2*ell-q)
            for r in range(rmin,rmax+1):
                count+=1
                assert count<=MAX_TERMS
                if h+ceildiv((r+ell)*Z,U) < ell+q:
                    continue
                E=r+2*ell+q
                assert E < h+75
                qvalue+=Fraction(w_count*full_word_max_at_height(h,E),1<<h)
                admissible+=1
        if qvalue:
            total+=qvalue
            by_q.append((q,rmin,admissible,qvalue))
    return total,by_q,count

def CAP27_bound(ell):
    # Existing competitor's closed upper, only valid for ell>=27.
    total=Fraction(0)
    for q in range(30):
        rmin=max(1,ceildiv(2*ell+5*q-29,3))
        hm=rmin+q+2*ell-74
        if hm>9:
            continue
        # At ell>=27 the uncaptured r limit is <=29, so 47 never truncates.
        assert ell>=27 and hm<=9
        total+=Fraction(low_word_count(ell,q)*(10-max(0,hm))*(1<<max(0,-hm)),1<<max(0,hm))
    return total

def main():
    totalterms=0
    successes=[]
    for ell in range(MIN_ELL,MAX_ELL+1):
        V,bq,n=upper_for_length(ell)
        totalterms+=n
        assert totalterms<=MAX_TERMS
        gap=LOWER-(V+1)
        if gap>0:successes.append(ell)
        prior=(CAP27_bound(ell) if ell>=27 else None)
        if prior is not None:
            assert V<=prior,(ell,V,prior)
        print(f"ell={ell} terms={n} V={V} CAP27prior={prior} "
              f"captured_gt={gap} strict={gap>0}",flush=True)
        if ell>=25:
            for q,rmin,num,v in bq:
                print(f"  Q={q} rmin={rmin} physical_h_r={num} upper={v}",flush=True)
    print("TERMS",totalterms,"STRICT_LENGTHS",successes,
          "python",sys.version.split()[0],flush=True)
    print("METHOD: physical original ARR all licensed roots, no exact "
          "candidate occupancy or cyclic closure proved",flush=True)

if __name__=="__main__":
    main()
