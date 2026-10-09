#!/usr/bin/env python3
"""OAK03/10: bounded full-exponent-word/source/next-reset exact sieve."""
import hashlib
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path

ELL = 48
UPPER = (1 << 85) + (1 << 45)
LOWER = (1 << 71)

def make_pos_word(indices):
    d=[0]*ELL
    for j in indices: d[j]+=1
    return tuple(2+k for k in d)

def affine_numerator(word):
    c=0; E=0
    for e in word:
        c=3*c+(1 << E)
        E+=e
    return c,E

def check_actual_word(x,word):
    y=x
    states=[x]
    for e in word:
        t=3*y+1
        if t % (1 << e) or ((t >> e) & 1)==0:
            return False, states
        y=t >> e
        states.append(y)
    return y%4==3,states

def main():
    src_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print("source_sha256="+src_sha)
    print(f"ell={ELL} lower_X={LOWER} upper_X_exclusive={UPPER}")
    rtable={}
    for Q in range(4):
        rmin=(2*ELL+5*Q-29+2)//3
        rtable[Q]={}
        for r in range(max(1,rmin),48):
            R=r+ELL
            E=r+2*ELL+Q
            modulus=1 << (E+2)
            assert modulus>UPPER
            three_r=pow(3,r)
            inverse=pow(pow(3,R),-1,modulus)
            rtable[Q][r]=(three_r, inverse, modulus, E)
        assert rtable[Q]
    expected=0; tested=0; raw_hits=[]; full_hits=[]
    for Q in range(4):
        rcount=len(rtable[Q])
        expected_here=comb(ELL+Q-1,Q)*rcount
        expected+=expected_here
        nwords=0; ntests=0; nraw=0
        for indices in combinations_with_replacement(range(ELL),Q):
            word=make_pos_word(indices)
            pos_rho,pos_E=affine_numerator(word)
            assert pos_E==2*ELL+Q
            if nwords==0:
                for r in (min(rtable[Q]),max(rtable[Q])):
                    full_word=(1,)*r+word
                    full_rho,full_E=affine_numerator(full_word)
                    assert full_E==r+pos_E
                    assert full_rho==pow(3,ELL)*(pow(3,r)-(1 << r))+(1 << r)*pos_rho
            nwords+=1
            for r,(three_r,inverse,modulus,E) in rtable[Q].items():
                full_rho=pow(3,ELL)*(three_r-(1 << r))+(1 << r)*pos_rho
                source=((3*(1 << E)-full_rho)*inverse)%modulus
                ntests+=1; tested+=1
                if LOWER<=source<UPPER:
                    nraw+=1
                    evidence=(Q,r,indices,source)
                    raw_hits.append(evidence)
                    word_full=(1,)*r+word
                    actual,states=check_actual_word(source,word_full)
                    if not actual: raise AssertionError(("Incorrect dyadic cylinder",evidence))
                    if source%3!=0 and min(states)>=LOWER:
                        full_hits.append((Q,r,indices,source,states[-1]))
        assert nwords==comb(ELL+Q-1,Q),("word count",Q,nwords)
        assert ntests==expected_here
        print(f"Q={Q} rmin={min(rtable[Q])} rmax=47 compositions={nwords} exact_combos={ntests} X_in_global_root_range={nraw}")
    print(f"TOTAL_exhaustive_triples={tested} expected={expected} full_word_source_candidates={len(raw_hits)} candidates_with_3_unit_and_floor={len(full_hits)}")
    for item in raw_hits[:100]:
        print("RAW_SOURCE",item)
    for item in full_hits[:100]:
        print("PHYSICAL_SOURCE",item)
    assert tested==expected and tested<=420000
    print("PASS source-cylinder and complete word coverage assertions")
    if not raw_hits:
        print("STRICT_EMPTY_ROOT_ENVELOPE: no ell48 genuine ARR complete reset block with Q<=3")
    elif not full_hits:
        print("STRICT_EMPTY_PRIME3_FLOOR: no ell48 genuine ARR complete reset block with Q<=3 survives additional necessary state predicates")
    else:
        print("NONEMPTY_WEAK_CARRIER: retain listed actual complete block sources; exact phase/head/ARR selection unproved")

if __name__ == "__main__":
    main()
