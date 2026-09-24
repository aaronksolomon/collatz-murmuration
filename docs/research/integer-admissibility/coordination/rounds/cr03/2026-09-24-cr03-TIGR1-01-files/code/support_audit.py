#!/usr/bin/env python3
"""Exact, bounded audit of the preregistered TIGR1 CR03 construction.

This is a seven-profile construction audit, not a Collatz root/cycle census.
No third-party packages, floating-point feasibility, or external services.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import platform
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from typing import Any

P = '111110100101111101'
V = '11010'
ANCHORS_HEAD = (0, 1, 2, 3, 4, 8, 9, 10, 11)
HEAD_POS = (0, 1, 2, 3, 4, 12, 13, 14, 15)
RISES = (1, 3, 8, 10)
TRIPLES = ((0,0,0),(2,0,0),(2,2,0),(2,2,2),(1,0,0),(2,1,0),(2,2,1))
ROWS = ((65,41),(485,306),(24727,15601))
TAUS = tuple(F(a,b) for a,b in ((1,10),(1,4),(1,3),(1,2),(2,3),(3,4),(9,10)))


def require(ok: bool, label: str, detail: Any = None) -> None:
    if not ok:
        raise ValueError(json.dumps({'failed': label, 'detail': str(detail)}))


def short(x: int | F) -> str | int | dict[str, Any]:
    if isinstance(x, F):
        if max(abs(x.numerator).bit_length(), x.denominator.bit_length()) < 256:
            return str(x)
        return {'numerator_bits': abs(x.numerator).bit_length(),
                'denominator_bits': x.denominator.bit_length(),
                'sha256_hex_fraction': hashlib.sha256(
                    f'{x.numerator:x}/{x.denominator:x}'.encode()).hexdigest()}
    return x if abs(x).bit_length() < 256 else {
        'bits': abs(x).bit_length(), 'sha256_hex': hashlib.sha256(f'{x:x}'.encode()).hexdigest()}


def word_rho(word: str) -> int:
    rho = 0
    for j, bit in enumerate(word):
        rho = (3*rho + (1 << j)) if bit == '1' else rho
    return rho


def entrance(word: str) -> int:
    modulus = 1 << len(word)
    return (-pow(3**word.count('1'), -1, modulus)*word_rho(word)) % modulus


def oddnext(x: int) -> int:
    n = 3*x+1
    return n // (n & -n)


def valuation2(n: int) -> int:
    if n <= 0:
        raise ValueError('valuation2 requires a positive integer')
    return (n & -n).bit_length()-1


def affine_path() -> tuple[list[tuple[F,F]], int, int]:
    # Position -5 starts V, position 0 is the root, positions 0..17 follow P.
    a,b = F(32,27), F(-23,27)
    path = [(a,b)]
    for bit in V+P:
        a,b = ((3*a/2,(3*b+1)/2) if bit == '1' else (a/2,b/2))
        path.append((a,b))
    require(path[5] == (F(1),F(0)), 'suffix returns root')
    r = entrance(P)
    Q = (1 << len(P))*81
    crt = r + (1 << len(P))*(((10-r)*pow(1 << len(P),-1,81)) % 81)
    return path,crt,Q


def safety(path: list[tuple[F,F]]) -> int:
    bound = F(0)
    for a,b in path:
        require(a>0,'positive affine slope')
        bound = max(bound,-b/a)
    for (a,b),(aa,bb) in itertools.combinations(path,2):
        require(a!=aa,'distinct finite path slopes')
        bound=max(bound,abs(b-bb)/abs(a-aa))
    return 1 + (-(-bound.numerator // bound.denominator))


def path_audit(x: int, path: list[tuple[F,F]]) -> None:
    states = [a*x+b for a,b in path]
    require(all(s.denominator==1 and s>0 and s.numerator%3!=0 for s in states),
            'positive unit actual path',x)
    require(len(set(states))==len(states),'path distinct',x)
    integers=[int(s) for s in states]
    for i,bit in enumerate(V+P):
        current=integers[i]
        require(current%2==int(bit),'specified actual parity',(x,i,current,bit))
        expected=(3*current+1)//2 if current%2 else current//2
        require(expected==integers[i+1],'actual path edge')
    headstates=[integers[5+j] for j in HEAD_POS]
    anchors=headstates+[integers[3]]  # terminal odd state at physical time -2
    require(all(s%2 for s in anchors),'all anchors odd')
    require(len({oddnext(s) for s in anchors})==len(anchors),'anchor OddNext injectivity')
    starts=(1,3,12,14)
    require(len({integers[5+j+2] for j in starts})==4,'observed endpoints injection')
    require(2+1+0-valuation2(3*headstates[4]+1)==1,'predicted h5=1')
    require(2+1+1-valuation2(3*headstates[-1]+1)==2,'predicted h12=2')
    # All original PRE positions follow the prepared integer/unit paths.
    original={t:s for t,s in zip(ANCHORS_HEAD,headstates)}
    height={0:0,1:0,2:1,3:1,4:2,8:0,9:1,10:1,11:2}
    for t in (1,2,3,4,8,9,10,11):
        # Obtain actual preceding odd state in VP by its physical predecessor.
        target_index=5+HEAD_POS[ANCHORS_HEAD.index(t)]
        previous=next(i for i in range(target_index-1,-1,-1) if integers[i]%2)
        exp=target_index-previous
        require(pow(2,exp,9)*(original[t]%9)%9 in (4,7),'PRE unit residue')
    require(integers[3]==(4*x-1)//3,'terminal pin')
    require(x%108==91,'root table class 91',x%108)


def profiles(n: int,u: int) -> tuple[list[list[int]],list[int],list[int]]:
    m=[t*n//u for t in range(u+1)]
    a=[m[t+1]-m[t]-1 for t in range(u)]
    out=[]
    for triple in TRIPLES:
        counts=Counter(triple)
        residual={0:5-counts[0],1:1-counts[1],2:u-16-counts[2]}
        require(min(residual.values())>=0,'nonnegative residual counts')
        L=[0,0,1,1,2,*triple,0,1,1,2]
        L += [2]*residual[2]+[1]*residual[1]+[0]*residual[0]+[0]
        require(len(L)==u,'profile length',len(L))
        out.append(L)
    return out,m,a


def weights(n: int,u: int,m: list[int]) -> list[int]:
    w=3**(u-1)
    out=[w]
    for t in range(1,u):
        w=(w//3) << (m[t]-m[t-1])
        out.append(w)
    return out


def numerator(L: list[int],omega: list[int]) -> int:
    require(all(w % (1<<h)==0 for w,h in zip(omega,L)), 'integral numerator terms')
    return sum(w >> h for w,h in zip(omega,L))


def lower_envelope(points: list[tuple[F,F]],z: F) -> F:
    answers=[]
    for d,c in points:
        if d==z: answers.append(c)
    for (a,ca),(b,cb) in itertools.combinations(points,2):
        if a>b: a,b,ca,cb=b,a,cb,ca
        if a<=z<=b:
            answers.append(((b-z)*ca+(z-a)*cb)/(b-a))
    if not answers: raise ValueError('empty supported mean')
    return min(answers)


def row_audit(n: int,u: int,crt: int,Q: int,Xsafe: int,path: list[tuple[F,F]]) -> dict[str,Any]:
    require(19*u<12*n and 5*n<8*u and u>=24,'fixed row geometry strip')
    A=3**u; B=1<<n; D=B-A
    require(D>1,'positive core determinant')
    Ls,m,a=profiles(n,u)
    hist=Counter({0:9,1:5,2:u-14})
    anchorlist=ANCHORS_HEAD+(u-1,)
    for L in Ls:
        require(Counter(L)==hist,'common histogram')
        rise=[t for t in range(u) if L[(t+1)%u]-L[t]>0]
        require(tuple(rise)==RISES,'complete same rise set',rise)
        require(all(L[(t+1)%u]<=L[t]+a[t] for t in range(u)), 'legal edges')
        require([L[t] for t in anchorlist]==[0,0,1,1,2,0,1,1,2,0],'anchor heights')
    generated=[tr for tr in itertools.product(range(3),repeat=3)
               if tr[0]>=tr[1]>=tr[2] and tr.count(1)<=1]
    require(set(generated)==set(TRIPLES),'complete seven carrier')
    H=[set(L[t] for L in Ls) for t in range(u)]
    require(H[u-4]=={0,1},'decisive exact late support',H[u-4])
    require([i for i,L in enumerate(Ls) if L[5]==1]==[4], 'unique height-one conditioned carrier')
    z0=[F(1,1<<h) for h in Ls[0]]
    z1=[F(1,1<<h) for h in Ls[4]]
    z2=[F(1,1<<h) for h in Ls[1]]
    star=[(x+2*z)/3 for x,z in zip(z0,z2)]
    require([(t,star[t]-z1[t]) for t in range(u) if star[t]!=z1[t]]
            ==[(u-5,F(1,6)),(u-4,F(-1,6))], 'two-site cancellation')
    oddpos={m[t]-Ls[4][t] for t in range(13)}
    require(''.join('1' if j in oddpos else '0' for j in range(18))==P,'fixed P')
    require(m[u-5]==n-8 and m[u-4]==n-7,'terminal mechanical positions')
    omega=weights(n,u,m)
    nums=[numerator(L,omega) for L in Ls]
    r1=F(nums[4],D)
    rstar=F(nums[0]+2*nums[1],3*D)
    width=F(9*B,512*D)
    require(rstar-r1==width,'root width identity')
    mech=F(sum(omega),D)
    rho_minus=A+B//4-3*(1<<(u-1))
    require(all(rho_minus<=num<=sum(omega) for num in nums),'actual PS stratum hull')
    require(mech>F(u*A,6*D) and r1>=mech/4,'safe root lower bound')
    sigma=u-9
    require(all(12*(sum(omega)-num)>sigma*A and 9*(sum(omega)-num)>4*A for num in nums),
            'all source root-loss gates')
    require(2<=4<=min(sigma,n-u-1),'rise metadata bounds')
    require(F(4,9)>=F(1,3),'entropy saturated')
    # Exact source-support cost at seven rational mixtures; never call these integer roots.
    mixture_count=0
    for tau in TAUS:
        y=[(1-tau)*b+tau*s for b,s in zip(z1,star)]
        require(y[5]==F(1,2) and y[12]==F(1,4),'successor mean equalities')
        require(y[u-4]==1-tau/6,'late mean')
        demand=F(4)+F(1)+2*(1-y[u-4])
        require(demand-5==tau/3,'collective level-one deficit')
        # Convex squared-source envelope gives no EXTRA penalty at the filtered means.
        for t in (5,12):
            before=lower_envelope([(F(1,1<<h),F(1,1<<(2*h))) for h in H[t]],y[t])
            after=y[t]*y[t]
            require(before==after,'quadratic filter absorption at dyadic mean')
        mixture_count+=1
    # The two affine identities hold separately at each vertex, hence every mixture.
    for i,L in enumerate(Ls):
        y5=F(1,1<<L[5]); ylate=F(1,1<<L[u-4])
        require(y5==F(1,4)+F(3,4)*(i==0)+F(1,4)*(i==4),'head barycentric identity')
        require(ylate==1-F(1,2)*(i==0),'tail barycentric identity')
    first=crt+Q*((r1-crt)//Q+1)
    fits=r1<first<rstar and first>Xsafe
    coarse=1024*Q*D<=9*A and u*A>24*Xsafe*D
    require(not coarse or fits,'sufficient analytic gate implies full fit')
    result={'kind':'row','n':n,'u':u,'profiles':7,'mixture_cases':mixture_count,
            'Q':Q,'X_safe':Xsafe,'coarse_gate':coarse,'direct_fit':fits,
            'first_CRT_root':first,'r1':short(r1),'width':short(width),
            'first_minus_r1':short(F(first)-r1),'rho1_hash':short(nums[4]),
            'classification':'full_seed_witness' if fits else 'geometry_checked_CRT_no_fit'}
    if fits:
        path_audit(first,path)
        tau=(first-r1)/width
        require(0<tau<1,'root interpolation')
        result['tau']=short(tau)
        result['support_deficit']=short(tau/3)
    return result


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open('w',encoding='utf-8') as fh:
        def emit(obj: dict[str,Any]) -> None:
            line=json.dumps(obj,sort_keys=True)
            fh.write(line+'\n');fh.flush(); print(line,flush=True)
        try:
            emit({'kind':'environment','python':sys.version,'platform':platform.platform(),
                  'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})
            require(word_rho(V)==23,'suffix numerator')
            path,crt,Q=affine_path(); Xsafe=safety(path)
            require(len(P)==18 and P.count('1')==13,'head grades')
            require(Q==(1<<18)*81,'CRT modulus')
            start=crt+Q*max(0,(Xsafe-crt)//Q+1)
            for j in range(1000): path_audit(start+j*Q,path)
            emit({'kind':'local_path','cases':1000,'P':P,'V':V,'rho_P':word_rho(P),
                  'ent_P':entrance(P),'crt':crt,'Q':Q,'X_safe':Xsafe,'first_checked':start})
            # Four-site separate-projection counterexample.
            yy=(F(1,2),F(1,2),F(5,8),F(5,8))
            sup=({0,2},{0,2},{0,1,2},{0,1,2})
            total=sum(lower_envelope([(F(1,1<<h),F(1,1<<(2*h))) for h in hs],z)
                      for hs,z in zip(sup,yy))
            require(total==F(26,16),'four-site quadratic sum')
            for copies in range(1,21): require(copies*(total-F(25,16))==F(copies,16),'replicated deficit')
            emit({'kind':'projection_example','replications':20,'per_group_excess':'1/16'})
            rows=[]
            for n,u in ROWS:
                row=row_audit(n,u,crt,Q,Xsafe,path)
                rows.append(row)
                emit(row)
            emit({'kind':'terminal','status':'complete','discrepancies':0,'local_paths':1000,
                  'rows':len(rows),'profiles':sum(r['profiles'] for r in rows),
                  'mixtures':sum(r['mixture_cases'] for r in rows),
                  'full_seed_numeric_witnesses':sum(bool(r['direct_fit']) for r in rows)})
        except Exception as exc:
            emit({'kind':'failure','type':type(exc).__name__,'message':str(exc)})
            raise


if __name__=='__main__':
    main()
