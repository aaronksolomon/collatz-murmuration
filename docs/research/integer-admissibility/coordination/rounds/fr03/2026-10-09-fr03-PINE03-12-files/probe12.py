#!/usr/bin/env python3
"""PINE03/12 exact 1,298,388-word original-row reset/source verifier.

Bounded test preregistered in run.md. Standard library integer arithmetic;
full original code/output were also kept in the local experiment artifacts.
"""
from itertools import combinations
from hashlib import sha256
import json

ell,q,rmin,rmax=42,5,27,47
M=3**69
E=2*ell+q
min_state=2**71
max_end=(4**ell+3*2**111*3**ell-1)//4**ell
max_source=2**85+2**45
inverse={e:pow(2**e,-1,M) for e in range(2,6)}
a=3*inverse[2]%M
b=inverse[2]
coefficient=[1];bias=[0]
for _ in range(ell):
    coefficient.append(coefficient[-1]*a%M)
    bias.append((a*bias[-1]+b)%M)

def words():
    for indexes in combinations(range(ell),4):
        for k in range(4):
            yield tuple((i,2 if j==k else 1) for j,i in enumerate(indexes))
    for indexes in combinations(range(ell),5):
        yield tuple((i,1) for i in indexes)

def endpoint(word):
    z=M-1
    last=0
    for i,d in word:
        length=i-last
        z=(coefficient[length]*z+bias[length])%M
        z=((3*z+1)*inverse[2+d])%M
        last=i+1
    return (coefficient[ell-last]*z+bias[ell-last])%M

def full_step_check(X,word):
    d=dict(word)
    for i in range(ell):
        if X<min_state or X%2!=1:return False
        numerator=3*X+1
        e=2+d.get(i,0)
        if numerator%(2**e) or (numerator//(2**e))%2!=1:return False
        X=numerator//(2**e)
    return X

counter={k:0 for k in ['total','support4','support5','physical_endpoint',
       'reset_parity','integer_postzero','exact_positive_word',
       'source_r_divides','source_in_root_interval','complete_reset']}
minimum=(M,None)
hasher=sha256()
positives=[]
for word in words():
    counter['total']+=1
    counter['support4' if len(word)==4 else 'support5']+=1
    Z=endpoint(word)
    label=';'.join(f'{i}:{d}' for i,d in word)
    hasher.update(f'{label}|{Z}\n'.encode('ascii'))
    if Z<minimum[0]:minimum=(Z,word)
    if not (min_state<=Z<=max_end):continue
    counter['physical_endpoint']+=1
    if Z%4!=3:continue
    counter['reset_parity']+=1
    excess=dict(word)
    rho=0;prefix=0
    for i in range(ell):
        rho=3*rho+2**prefix
        prefix+=2+excess.get(i,0)
    assert prefix==E
    numerator=2**E*Z-rho
    if numerator%3**ell:continue
    Xs=numerator//3**ell
    if Xs<min_state or Xs%2!=1 or Xs%3==0 or (Xs+1)%4!=2:continue
    counter['integer_postzero']+=1
    if full_step_check(Xs,word)!=Z:continue
    counter['exact_positive_word']+=1
    positives.append({'word':word,'Xw':str(Z),'Xs':str(Xs)})
    for r in range(rmin,rmax+1):
        if (Xs+1)%3**r:continue
        counter['source_r_divides']+=1
        Xv=2**r*((Xs+1)//3**r)-1
        if not (min_state<=Xv<max_source) or Xv%3==0:continue
        counter['source_in_root_interval']+=1
        if not 64*3**(r+ell)>2**(r+2*ell+q):continue
        x=Xv
        for _ in range(r):
            if x<min_state or (3*x+1)%4!=2:break
            x=(3*x+1)//2
        else:
            if x==Xs:counter['complete_reset']+=1

assert counter['total']==1298388
print(json.dumps({'counts':counter,
 'minimum_residue':{'value':str(minimum[0]),'word':minimum[1]},
 'digest':hasher.hexdigest(),'exact_positive_word_candidates':positives,
 'physical_endpoint_max':str(max_end),'source_root_ceiling':str(max_source)},
 indent=2))
