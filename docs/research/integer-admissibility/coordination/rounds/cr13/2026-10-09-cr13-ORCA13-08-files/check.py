#!/usr/bin/env python3
"""ORCA13-COMP1: arbitrary-quotient cyclic factor/composition verifier."""
from itertools import combinations
from math import comb
import sys

def compositions(total, width):
    for marks in combinations(range(total+width-1), width-1):
        prev=-1
        values=[]
        for mark in marks+(total+width-1,):
            values.append(mark-prev-1)
            prev=mark
        yield tuple(values)

def heights(u,k,b):
    H=[0]
    prefix=0
    for t,bit in enumerate(b):
        prefix+=bit
        h=(t+1)*k//u-prefix
        if h<0:
            return None
        H.append(h)
    assert H[-1]==0
    return H

def exhaustive():
    pairs=words=windows=nonbinary=0
    for u in range(6,19):
        count=0
        for k in range(1,u//5+1):
            pairs+=1
            for b in compositions(k,u):
                H=heights(u,k,b)
                if H is None:
                    continue
                B=max(H)
                if any(v>1 for v in b):
                    nonbinary+=1
                words+=1
                count+=1
                wrap=b+b
                for s in range(1,u):
                    factors=[wrap[t:t+s] for t in range(u)]
                    w=max(sum(v) for v in factors)
                    assert u*w <= k*s + u*(B+1), (u,k,b,H,s,w)
                    r=k*s//u+B+1
                    bound=comb(s+r,r)
                    assert len(set(factors)) <= bound, (u,k,b,H,s,bound)
                    windows+=1
        print(f"COMP u={u} legal={count}",flush=True)
    return pairs,words,nonbinary,windows

def row_checks():
    for u,n,k in ((96,153,19),(1164,1845,227)):
        D=(1<<n)-pow(3,u)
        assert D>0 and D%7==0
        numerator=sum(
            (1<<(t*n//u))*pow(3,u-1-t) for t in range(u)
        )
        checks=[]
        for B in range(4):
            s=0
            while D*pow(3,s) < (1<<(3*B+3))*numerator:
                s+=1
            assert s<u
            r=k*s//u+B+1
            cap=comb(s+r,r)
            checks.append((B,s,r,cap,cap<u))
        print(
            f"ROW u={u},n={n},k={k},"
            f"COMP(B,s,r,cap,fires)={checks}",flush=True
        )

if __name__=="__main__":
    print("Python",sys.version.split()[0],flush=True)
    counts=exhaustive()
    row_checks()
    print(
        "TERMINAL parameter_pairs,legal_words,"
        "nonbinary_words,indexed_windows=",counts,flush=True
    )
