#!/usr/bin/env python3
from fractions import Fraction
import json

u=137_528_045_312
z=80_448_749_305
M=2*3**60
delta=Fraction(89865487086219626068977559543,10**41)
mplus=36_797_780_658_755_000_000_000
S2=4_297_751_417

BR=Fraction(2*M-1,2) / (delta*mplus*(2**61))
xZ=(1+delta)*(Fraction(mplus,1)-Fraction(S2,1)/(12*delta))
BZ=Fraction(2*M-1,2) / (delta*xZ*(2**61))

def interval_segments(start,end):
    # integer cyclic inclusive interval [start,end] mod u
    start%=u; end%=u
    if start<=end:
        return [(start,end)]
    return [(start,u-1),(0,end)]

def coverage(h,W):
    Q=u//h
    events={}
    for j in range(W):
        start=(-j*z)%u
        end=(Q-j*z)%u
        for a,b in interval_segments(start,end):
            events[a]=events.get(a,0)+1
            if b+1<u:
                events[b+1]=events.get(b+1,0)-1
    pts=sorted(set([0,u]+list(events.keys())))
    cur=0; minc=10**9; maxc=-1; minw=None; maxw=None
    ei=0
    keys=sorted(events)
    last=0
    for x in keys+[u]:
        if last<x:
            if cur<minc: minc=cur; minw=last
            if cur>maxc: maxc=cur; maxw=last
        if x<u: cur += events[x]
        last=x
    return {'h':h,'W':W,'Q':Q,'min':minc,'max':maxc,'min_witness_q0':minw,'max_witness_q0':maxw}

panels=[coverage(h,W) for h in (7,6) for W in (11,12)]
assert BR**7>2
assert BZ**6>2
for p in panels:
    if p['W']==12: assert p['min']>=1
    if p['W']==11: assert p['min']==0

print(json.dumps({
 'BR7_gt_2': True,
 'BZ6_gt_2': True,
 'BR_num_bits': (BR**7).numerator.bit_length(),
 'BR_den_bits': (BR**7).denominator.bit_length(),
 'BZ_num_bits': (BZ**6).numerator.bit_length(),
 'BZ_den_bits': (BZ**6).denominator.bit_length(),
 'panels':panels
},indent=2,sort_keys=True))
