#!/usr/bin/env python3
"""ORCA13/05 finite a=3, R=1 all-band/R4 and guarded CRT reproduction.

Domain is exactly the preregistered m=306 nearcritical row, fixed 64-word
seed-130513 sample; all large-integer comparisons and residues are exact.
This is a calibration of a declared relaxation, not an integer-cycle search.
"""
from __future__ import annotations

from hashlib import sha256
from math import ceil, log
from random import Random

M, K, U, N, A = 306, 358, 1836, 2910, 3
SEED, SAMPLE_LIMIT = 130513, 64
D = (1 << N) - 3**U
assert D > 0 and D % 7 == 0 and U == 6*M and N == U+A*K
B = ceil(log(U)**3)
block_count = U//B
lengths = [U//block_count+(j < U % block_count) for j in range(block_count)]
endpoints = [0]
for size in lengths:
    endpoints.append(endpoints[-1]+size)
quotas = [K*endpoints[j+1]//U-K*endpoints[j]//U for j in range(block_count)]
h0 = int((K/U)*B/4)
quotas[0] -= h0
quotas[-1] += h0
assert all(0 <= q <= z for q,z in zip(quotas,lengths)) and sum(quotas) == K
S_GLOBAL, S_BOUND = ceil(12*log(U)), ceil(1.75*log(U))


def draw(rng: Random) -> list[int]:
    bits = []
    for length,quota in zip(lengths,quotas):
        selected = set(rng.sample(range(length),quota))
        bits.extend(int(i in selected) for i in range(length))
    return bits


def canonical(word: list[int]) -> tuple[list[int],list[int],int]:
    walk=best=rotation=0
    for t,bit in enumerate(word):
        if walk>best:
            best,rotation=walk,t
        walk += U*bit-K
    assert walk==0
    b=word[rotation:]+word[:rotation]
    H=[0];prefix=0
    for t,bit in enumerate(b,1):
        prefix+=bit
        H.append(t*K//U-prefix)
    assert H[-1]==0 and min(H)>=0
    return b,H,rotation


def duplicate(bits: list[int],s: int,phase_ends: list[int] | None = None):
    allowed = None if phase_ends is None else {(t-s)%U for t in phase_ends}
    current = sum(bits[i]<<i for i in range(s))
    seen = {}
    for start in range(U):
        if allowed is None or start in allowed:
            if current in seen:
                return ((seen[current]+s)%U,(start+s)%U)
            seen[current]=start
        current=(current>>1)|(bits[(start+s)%U]<<(s-1))
    return None


def physical_heights(b: list[int]) -> list[int]:
    L=[];E=0
    for t,bit in enumerate(b):
        L.append((t*N)//U-E)
        E+=1+A*bit
    assert E==N and min(L)>=0
    return L


def numerator(b: list[int]) -> int:
    rho=0;power3=3**(U-1);E=0
    for bit in b:
        rho+=(1<<E)*power3
        E+=1+A*bit
        power3//=3
    assert E==N
    return rho


def guarded_crt(b: list[int],rho: int,mechanical: int) -> dict:
    e=[1+A*t for t in b]
    d=2;E=0;P=0
    for j in range(d):
        P+=(1<<E)*3**(d-1-j)
        E+=e[j]
    mod2=1<<(E+1)
    r2=pow(3,-d,mod2)*((1<<E)-P)%mod2
    F=T=0
    for j in range(1,d+2):
        F+=e[-j]
        T=(1<<e[-j])*T+3**(j-1)
    mod3=3**(d+1)
    r3=pow(2,-F,mod3)*T%mod3
    residue=r2+mod2*(((r3-r2)*pow(mod2,-1,mod3))%mod3)
    modulus=mod2*mod3
    low=(mechanical+4*D-1)//(4*D)
    high=mechanical//(2*D)
    root=residue+((max(0,low-residue)+modulus-1)//modulus)*modulus
    count=max(0,(high-root)//modulus+1)
    forward=[root];cur=root
    for j in range(d):
        num=3*cur+1
        assert num%(1<<e[j])==0
        cur=num//(1<<e[j]);forward.append(cur)
    backward=[root];cur=root
    for j in range(1,d+2):
        num=(1<<e[-j])*cur-1
        assert num%3==0
        cur=num//3;backward.append(cur)
    obs=backward[1:d+1][::-1]+forward
    return {"class":(residue,modulus),"root_interval":(low,high),
        "count":count,"chosen_root":root,"observed":obs,
        "positive_odd_non3_distinct":all(t>0 and t%2 and t%3 for t in obs)
                                      and len(set(obs))==len(obs),
        "defect_nonzero":rho!=D*root,
        "defect_sign":1 if rho>D*root else -1,
        "defect_bits":abs(rho-D*root).bit_length()}


def main() -> None:
    mechanical=0;power3=3**(U-1)
    for t in range(U):
        mechanical+=(1<<((t*N)//U))*power3
        power3//=3
    rng=Random(SEED)
    samples=[];global_count=boundary_count=corridor_count=0
    first=None
    for index in range(SAMPLE_LIMIT):
        original=draw(rng)
        b,H,rotation=canonical(original)
        L=physical_heights(b)
        max_h=max(L)
        lengths_by_height=[];pow3=3;depth=1
        for h in range(max_h+1):
            while pow3*D < (1<<(h+1))*mechanical:
                pow3*=3;depth+=1
            lengths_by_height.append(depth)
        failures=[]
        for h,s in enumerate(lengths_by_height):
            ends=[t for t in range(U) if L[t]<=h]
            pair=duplicate(b,s,ends)
            if pair is not None:
                failures.append((h,s,*pair))
        global_ok=duplicate(b,S_GLOBAL) is None
        bound_ends=list(range(endpoints[1]))+list(range(endpoints[-2],U))
        bound_ok=duplicate(original,S_BOUND,bound_ends) is None
        corridor_ok=all(2*(H[(t-rotation)%U]+1)>=h0
                        for t in range(endpoints[1],endpoints[-2]))
        global_count+=global_ok
        boundary_count+=bound_ok
        corridor_count+=corridor_ok
        samples.append((index,len(failures),failures[:1]))
        if not failures and first is None:
            first=(index,b,H,L,rotation,global_ok,corridor_ok)
    print('row (u,n,k,a)=', (U,N,K,A),'D mod 7',D%7,
          'block lengths/quotas',list(zip(lengths,quotas)),'h0',h0)
    print('global/boundary lengths',S_GLOBAL,S_BOUND)
    print('samples global_unique,boundary_unique,interior_corridor',
          global_count,boundary_count,corridor_count)
    print('full-band passing indices',[i for i,f,_ in samples if not f],
          'histogram',{f:sum(n==f for _,n,_ in samples) for f in sorted({n for _,n,_ in samples})})
    print('first sample defect',samples[0])
    assert first is not None
    index,b,H,L,rotation,global_ok,corridor_ok=first
    rho=numerator(b)
    print('first full-band winner',index,'rotation',rotation,
          'Hmax/Lmax/Cq',max(H),max(L),sum(H[t]!=H[t+1] for t in range(U)),
          'global unique',global_ok,'corridor',corridor_ok)
    print('word sha256',sha256(bytes(b)).hexdigest(),
          'numerator residue zero?',rho%D==0,'M floor',mechanical//D)
    print('guarded CRT',guarded_crt(b,rho,mechanical))


if __name__=='__main__':
    main()
