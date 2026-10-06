#!/usr/bin/env python3
"""Exact fixed-row, fixed-root periodic source test; not full R1 admission."""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

N, U, X, G, P = 65, 41, 703, 1, 1
A = (0, 1, 2, 40)
M = [t*N//U for t in range(U+1)]
INC = [M[t+1]-M[t]-1 for t in range(U)]
D = 2**N-3**U
OMEGA = [2**M[t]*3**(U-1-t) for t in range(U)]
MECH = F(sum(OMEGA), D)
TUPLE = {0:X, 1:(3*X+1)//2, 2:(9*X+5)//4, 40:(4*X-1)//3}
HEIGHTS = {0:0, 1:0, 2:1, 40:0}

def unit(z: int) -> bool:
    return z>0 and z%2==1 and z%3!=0

def val2(z: int) -> int:
    assert z>0
    return (z & -z).bit_length()-1

def oddnext(z: int) -> int:
    assert z>0 and z%2==1
    a=3*z+1
    return a//2**val2(a)

def profile(k: int) -> tuple[int, ...]:
    return tuple(int(2<=t<=1+k) for t in range(U))

def source(l: tuple[int, ...]) -> tuple[F, ...]:
    return tuple(F(1, 2**h) for h in l)

def root(l: tuple[int, ...]) -> F:
    return sum((w*z for w,z in zip(OMEGA, source(l))), F(0))/D

def local_masks(l: tuple[int, ...]) -> bool:
    if any(l[t]!=HEIGHTS[t] for t in A):
        return False
    for t in A:
        s=(t+1)%U
        pred=HEIGHTS[t]+1+INC[t]-val2(3*TUPLE[t]+1)
        if pred<0 or l[s]!=pred:
            return False
        i=(t-1)%U
        e=1+INC[i]+l[i]-HEIGHTS[t]
        if e<1 or pow(2,e,9)*(TUPLE[t]%9)%9 not in (4,7):
            return False
    return True

def cert(weights: dict[int,F]) -> dict:
    weights={k:w for k,w in weights.items() if w}
    assert 1<=len(weights)<=4 and all(w>0 for w in weights.values())
    assert sum(weights.values(),F(0))==1
    y=tuple(sum((w*F(1,2**profile(k)[t]) for k,w in weights.items()),F(0)) for t in range(U))
    v=[sum((w*z for w,z in zip(OMEGA,y)),F(0))/D]
    assert v[0]==X
    for t in range(U):
        v.append((3*v[-1]+y[t])/2**(1+INC[t]))
    assert v[U]==v[0]
    for t in A:
        assert 2**HEIGHTS[t]*v[t]==TUPLE[t] and unit(TUPLE[t])
        assert y[t]==F(1,2**HEIGHTS[t])
        suc=(t+1)%U
        hhat=HEIGHTS[t]+1+INC[t]-val2(3*TUPLE[t]+1)
        assert y[suc]==F(1,2**hhat)
        assert 2**hhat*v[suc]==oddnext(TUPLE[t])
    assert len(set(TUPLE.values()))==len(A)
    assert len({oddnext(TUPLE[t]) for t in A})==len(A)
    # Two shortcut steps from the sole observed rise are both odd.
    r=TUPLE[P]
    assert r%4==3 and (3*r+1)//2==TUPLE[P+1]
    observed_end=(3*TUPLE[P+1]+1)//2
    assert observed_end==2375
    expected_k=sum((F(k)*w for k,w in weights.items()),F(0))
    assert 2*sum((1-z for z in y),F(0))==expected_k
    return {
        'weights':{str(k):str(w) for k,w in sorted(weights.items())},
        'root':X, 'original_tuple':TUPLE,
        'expected_c1':str(expected_k), 'expected_c0':str(U-expected_k),
        'expected_histogram_integral':expected_k.denominator==1,
        'source':[str(z) for z in y], 'response':[str(z) for z in v[:-1]],
        'original_oddnext':[oddnext(TUPLE[t]) for t in A],
        'observed_two_step_endpoint':observed_end,
        'checks':'periodic Green; original odd/unit/distinct tuple; simultaneous local masks; source equalities; original injections; observed 11'
    }

def main() -> None:
    started=datetime.now(timezone.utc).isoformat()
    assert N==65 and U==41 and X==703 and D>1
    assert F(1,2)*MECH<=X<=MECH
    assert X%4==3 and pow(2,G+1,3)*X%3==1
    assert all(unit(TUPLE[t]) for t in A)
    # Exact unchanged PS candidate set for the supplied terminal gap.
    b=N-G-3; vs=U-3; cg=5*3**(U-2)+2**(N-G-1)
    plus=[min(M[i+2]-2,b-vs+i) for i in range(vs)]
    rho_min=cg+12*(3**vs-2**vs)
    rho_max=cg+12*sum(2**plus[i]*3**(vs-1-i) for i in range(vs))
    assert rho_min<=D*X<=rho_max
    legal=[]; allowed=[]; roots={}
    for k in range(1,U-P-1):
        l=profile(k)
        assert l[0]==0 and l[1]==0 and l[-1]==0
        assert all(l[(t+1)%U]<=l[t]+INC[t] for t in range(U))
        assert [t for t in range(U) if l[(t+1)%U]>l[t]]==[P]
        legal.append(k); roots[k]=root(l)
        if local_masks(l): allowed.append(k)
    assert len(legal)<=38
    print(f'profiles checked: {len(legal)}, allowed: {len(allowed)}',file=sys.stderr)
    cross=[]; pair_tests=0
    for i,j in combinations(allowed,2):
        pair_tests+=1
        if (roots[i]-X)*(roots[j]-X)<0:
            w=(F(X)-roots[j])/(roots[i]-roots[j])
            weights={i:w,j:1-w}
            ek=i*w+j*(1-w)
            cross.append((ek,i,j,weights))
    assert pair_tests<=703
    assert cross, 'No periodic two-plateau mixture at preregistered root; stop.'
    adjacent=min(cross,key=lambda z:(z[2]-z[1],z[1]))
    first=cert(adjacent[3])
    print('first exact periodic source checked',file=sys.stderr)
    low=min(cross,key=lambda z:z[0]); high=max(cross,key=lambda z:z[0])
    integral=[j for j in range(1,U) if low[0]<j<high[0]]
    second=None
    if integral:
        target=integral[0]
        eta=(high[0]-target)/(high[0]-low[0])
        weights={}
        for k,w in low[3].items(): weights[k]=weights.get(k,F(0))+eta*w
        for k,w in high[3].items(): weights[k]=weights.get(k,F(0))+(1-eta)*w
        second=cert(weights)
        assert second['expected_histogram_integral']
        print('integral-mean-histogram periodic source checked',file=sys.stderr)
    result={
        'status':'passed', 'started_at_utc':started,
        'completed_at_utc':datetime.now(timezone.utc).isoformat(),
        'python':sys.version.split()[0],
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'domain':{'n':N,'u':U,'x':X,'g':G,'rise_set':[P]},
        'D':D, 'mechanical_root':str(MECH),
        'original_candidate_set_pass':True,
        'profiles_checked':len(legal),'allowed_K':allowed,
        'pair_tests':pair_tests,'root_bracketing_pairs':len(cross),
        'deterministic_K_at_root':[k for k in allowed if roots[k]==X],
        'profile_roots':{str(k):str(roots[k]) for k in legal},
        'expected_K_range':[str(low[0]),str(high[0])],
        'integral_K_in_open_range':integral,
        'two_atom_certificate':first,
        'integral_expected_histogram_certificate':second,
        'scope':'A periodic common source with specified original local observations, NOT common-record or full R1 admission; G25 and other global screens not checked in this run.'
    }
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
