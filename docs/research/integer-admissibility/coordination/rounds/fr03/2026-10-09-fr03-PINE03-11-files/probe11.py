#!/usr/bin/env python3
"""PINE03/11 exact 3-support, length 42, Q=5, original-frontier test.

Prerecorded in run.md. No sampling, floating arithmetic or external data.
Outputs a compact deterministic certificate; a separate longer local script
also checked all source valuations and first-failure classifications.
"""
import json
from hashlib import sha256
from itertools import combinations

ell, q, rmin, rmax = 42, 5, 27, 47
M = 3 ** (ell+rmin)
E = 2*ell+q
lower=2**71
maximum=(4**ell+3*2**111*3**ell-1)//4**ell
root_ceil=2**85+2**45
p3=3**ell
inv={e:pow(2**e,-1,M) for e in range(2,6)}
counts={'total':0,'endpoint_in_physical_range':0,
        'endpoint_correct_reset_parity':0,
        'exact_positive_word':0,'actual_source_and_zero_run':0}
minimum=(M,None)
sha=sha256()
residue_survivors=[]
all_source_survivors=[]
for inds in combinations(range(ell),3):
    for a in range(1,4):
        for b in range(1,5-a):
            c=5-a-b
            if c<=0:
                continue
            vals=(a,b,c)
            d=dict(zip(inds, vals))
            counts['total']+=1
            X=M-1
            for j in range(ell):
                X=((3*X+1)*inv[2+d.get(j,0)])%M
            label=';'.join(f'{i}:{d[i]}' for i in inds)
            sha.update(f'{label}|{X}\n'.encode('ascii'))
            if X<minimum[0]:
                minimum=(X,tuple(zip(inds,vals)))
            if not (lower<=X<=maximum):
                continue
            counts['endpoint_in_physical_range']+=1
            if X%4!=3:
                continue
            counts['endpoint_correct_reset_parity']+=1
            rho=0
            prefix=0
            for j in range(ell):
                rho=3*rho+2**prefix
                prefix+=2+d.get(j,0)
            assert prefix==E
            n=2**E*X-rho
            if n%p3:
                continue
            Xs=n//p3
            if Xs<lower or Xs%2!=1 or Xs%3==0 or (Xs+1)%4!=2:
                continue
            current=Xs
            for j in range(ell):
                y=3*current+1
                exponent=2+d.get(j,0)
                if current<lower or y%(2**exponent) or (y//2**exponent)%2==0:
                    break
                current=y//2**exponent
            else:
                if current!=X:
                    continue
                counts['exact_positive_word']+=1
                residue_survivors.append({'word':tuple(zip(inds,vals)),'Xw':str(X),'Xs':str(Xs)})
                for r in range(rmin,rmax+1):
                    if (Xs+1)%3**r:
                        continue
                    Xv=2**r*((Xs+1)//3**r)-1
                    if not (lower<=Xv<root_ceil) or Xv%3==0:
                        continue
                    if not 64*3**(r+ell)>2**(r+2*ell+q):
                        continue
                    current=Xv
                    for j in range(r):
                        y=3*current+1
                        if current<lower or y%2 or (y//2)%2==0:
                            break
                        current=y//2
                    else:
                        if current==Xs:
                            counts['actual_source_and_zero_run']+=1
                            all_source_survivors.append({'word':tuple(zip(inds,vals)),
                            'r':r,'Xv':str(Xv),'Xs':str(Xs),'Xw':str(X)})
assert counts['total']==68880
print(json.dumps({'count':counts,'minimum_tag':{'value':str(minimum[0]),
            'word':minimum[1]},'max_physical_endpoint':str(maximum),
            'digest':sha.hexdigest(),'positive_word_survivors':residue_survivors,
            'full_local_source_survivors':all_source_survivors},indent=2))
