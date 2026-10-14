#!/usr/bin/env python3
"""FALCON14 preregistered independent exact audit of the ONE RAVEN14/29 u22 word."""
from fractions import Fraction as F
from math import gcd
from functools import reduce
import json

U,N,CUT=22,35,17
H=[0]*(U+1)
for j in (2,3,13,14): H[j]=1
for j in range(4,13): H[j]=2
clock=[N*j//U for j in range(U+1)]
e=[(clock[j+1]-clock[j])-(H[j+1]-H[j]) for j in range(U)]
assert len(e)==U and set(e)=={1,2} and sum(e)==N and gcd(U,N)==1
prefix=[0]
for v in e: prefix.append(prefix[-1]+v)
assert all(clock[j]-prefix[j]==H[j] for j in range(U+1))
D=(1<<N)-3**U
assert D>0

# Evaluate affine numerator through backward composition, independent of RAVEN's forward rho routine.
def affine_block(es):
    A,B,P=1,0,1
    for a in es:
        B=3*B+P
        A=3*A
        P*=1<<a
    return A,B,P

def fixed_point(es):
    A,B,P=affine_block(es)
    assert P>A
    return F(B,P-A), (A,B,P)

def actual(x,step):
    return (3*x+1)/(1<<step)

def v2(k):
    assert isinstance(k,int) and k>0
    return (k & -k).bit_length()-1

def fpair(x): return [x.numerator,x.denominator]

# The original mechanical root uses the lower mechanical difference word.
mech_e=[clock[j+1]-clock[j] for j in range(U)]
_,rho_mech,_=affine_block(mech_e)
M=F(rho_mech,D)
r,(Aa,Ba,Pa)=fixed_point(e[:CUT]); v,(Ab,Bb,Pb)=fixed_point(e[CUT:]);
assert (Pa, Aa, Pb, Ab)==(1<<27,3**17,1<<8,3**5)
assert r!=v
states=[]
for start,word in [(r,e[:CUT]),(v,e[CUT:])]:
    cur=start
    for a in word:
        states.append(cur)
        cur=actual(cur,a)
    assert cur==start
assert len(states)==U
outgoing=[actual(states[j],e[j]) for j in range(U)]
bad=[j for j in range(U) if outgoing[j]!=states[(j+1)%U]]
assert bad==[CUT-1,U-1]
assert sorted(states)==sorted(outgoing) # ALL symmetric statistics exactly, not only product/moment
assert len(set(states))==U

caps=[F(1<<(H[j]+1),1)*M for j in range(U)]
cap_margins=[caps[j]-states[j] for j in range(U)]
assert all(x>0 for x in states)
assert all(m>0 for m in cap_margins)
assert r<M
assert all(q.denominator%2 and q.numerator%2 and q.denominator%3 and q.numerator%3 for q in states)
# 2-adic valuation of rational (3x+1) equals assigned e at every phase.
valuation=[v2((3*x+1).numerator)-v2((3*x+1).denominator) for x in states]
assert valuation==e
assert all(x.denominator>1 for x in states)
assert all(x.denominator%13 for x in states[:CUT])
assert all(x.denominator==13 for x in states[CUT:])
_,rho_word,_=affine_block(e)
full_q0=F(rho_word,D)
assert D*r!=rho_word
cuts=[t for t in range(1,U) if (1<<prefix[t])>3**t and (1<<(N-prefix[t]))>3**(U-t)]
assert cuts==[CUT]
remainders=[(t,(N*t)%U,H[t]) for t in cuts]
assert len(remainders)<=5

result={
    'agent':'FALCON14','source':'RAVEN14/29 REALCAP1, independent exact recheck',
    'u':U,'n':N,'cut':CUT,'D':D,'e':e,'L':H,
    'block_lengths':[CUT,U-CUT], 'block_exponent_sums':[prefix[CUT],N-prefix[CUT]],
    'block_numerators':[Ba,Bb], 'block_denominators':[Pa-Aa,Pb-Ab],
    'fixed_starts':[fpair(r),fpair(v)],'mechanical_root':fpair(M),
    'full_word_reference_root':fpair(full_q0),
    'states':[fpair(x) for x in states],
    'outgoing':[fpair(x) for x in outgoing],
    'broken_edges':bad,
    'max_cap_ratio':fpair(max(states[j]/caps[j] for j in range(U))),
    'min_cap_margin':fpair(min(cap_margins)),
    'phase_cap_pass_count':sum(m>0 for m in cap_margins),
    'canonical_root_below_M':r<M,
    'all_rational_2_3_units':True,
    'all_outgoing_rational_2_valuations_correct':valuation==e,
    'all_distinct_rational_phases':len(set(states))==U,
    'outgoing_multiset_equals_states':sorted(states)==sorted(outgoing),
    'product_ratio':fpair(reduce(lambda a,b:a*b,outgoing,F(1))/reduce(lambda a,b:a*b,states,F(1))),
    'moment_defect':fpair(sum(outgoing,F(0))-sum(states,F(0))),
    'full_endpoint_attained':D*r==rho_word,
    'all_phases_ordinary_integer':all(q.denominator==1 for q in states),
    'cut_count':len(cuts),'cuts':cuts,'cut_rem_and_height':remainders,
    'seam_defects':[fpair((1<<e[j])*states[(j+1)%U]-3*states[j]-1) for j in bad],
}
with open('/mnt/data/falcon14_raven22_audit.json','w',encoding='utf-8') as f:
    json.dump(result,f,indent=2,sort_keys=True);f.write('\n')
print(json.dumps({k:result[k] for k in ('e','L','D','fixed_starts','mechanical_root','broken_edges','max_cap_ratio','min_cap_margin','phase_cap_pass_count','cut_count','cuts','cut_rem_and_height','outgoing_multiset_equals_states','all_rational_2_3_units','all_outgoing_rational_2_valuations_correct','full_endpoint_attained','all_phases_ordinary_integer')},sort_keys=True,indent=2))
