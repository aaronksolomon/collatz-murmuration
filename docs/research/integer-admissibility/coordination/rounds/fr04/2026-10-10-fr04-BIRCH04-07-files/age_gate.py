#!/usr/bin/env python3
"""BIRCH04/07 preregistered exact head-age and scalar-recentering check."""
from fractions import Fraction
import json

U=137528045312
Z=80448749305
S=900
H=6
X0=2**71+3
DX=337133620
X1=X0+DX
SOURCE=208768560647047556890619
K=[8,4,5,6,5,8,8,3,9,5,4,4,6,7,7,3,8,6,6,5,11,3,7,14,7,9]
IN=[4,3]+[a for k in K for a in (1,k)]
OUT=[1,2]*11
WORD=IN+OUT
M=2**35
BSTAR=Fraction(21218888209,10)
assert len(K)==26 and len(IN)==54 and len(WORD)==76 and (SOURCE+5)%M==0

def ut(t):return (t*Z)//U

def af(t,h):return Fraction(3**t,2**(t+ut(t)-h))

def clock(state,t,h,x):return Fraction(state,1)/af(t,h)-x

def floor_f(z):return z.numerator//z.denominator

def ceil_f(z):return -floor_f(-z)

def lifts_in_early_age(x):
    lower=af(S,H)*x
    upper=af(S,H)*(x+Fraction(S,3))
    kmin=floor_f((lower-SOURCE)/M)+1
    kmax=ceil_f((upper-SOURCE)/M)-1
    return kmin,kmax,max(0,kmax-kmin+1)

# Recover exactly one 54-edge incoming history from the published fixed word.
backward=[SOURCE]
for e in reversed(IN):
    num=2**e*backward[-1]-1
    assert num%3==0
    y=num//3
    assert y>0 and y%2==1
    backward.append(y)
states=list(reversed(backward))
assert len(states)==55 and states[54]==SOURCE
for e in OUT:
    num=3*states[-1]+1
    assert num%(2**e)==0
    states.append(num//(2**e))
assert len(states)==77 and len(set(states))==77
assert all(v>0 and v%2 for v in states)

def v2(v): return (v & -v).bit_length()-1
for i,e in enumerate(WORD):
    assert v2(3*states[i]+1)==e
    assert 3*states[i]+1 == 2**e*states[i+1]

T0=S-54
heights=[None]*77
heights[54]=H
for j in range(53,-1,-1):
    t=T0+j
    a=ut(t+1)-ut(t)
    heights[j]=heights[j+1]+WORD[j]-1-a
for j in range(54,76):
    t=T0+j
    a=ut(t+1)-ut(t)
    heights[j+1]=heights[j]+a-(WORD[j]-1)
assert all(0<=h<=ut(T0+j) for j,h in enumerate(heights))
assert min(heights)==6 and max(heights)==121
reset_times=list(range(S-52,S+23,2))
assert len(reset_times)==38
assert all(states[t-T0]%4==3 for t in reset_times)
assert all(WORD[t-T0]==1 and WORD[t-T0+1]>=2 for t in reset_times[:-1])
assert all(WORD[t-T0-1]>=2 for t in reset_times)
assert states[-1]%4==3
assert X0%2==1 and X1%2==1 and 2**71+3<=X1<2**75

old=[clock(v,T0+j,heights[j],X0) for j,v in enumerate(states)]
new=[clock(v,T0+j,heights[j],X1) for j,v in enumerate(states)]
assert all(p-q==DX for p,q in zip(old,new))
assert all(Fraction(337133720)<=p<Fraction(337133721) for p in old)
assert all(Fraction(100)<=p<Fraction(101) for p in new)
assert all(Fraction(0)<p<Fraction(T0+j,3) for j,p in enumerate(new))
assert all(p<BSTAR for p in new)
assert all(new[j+1]>new[j] for j in range(76))
assert all(new[j+1]-new[j]==Fraction(1,3)/af(T0+j,heights[j]) for j in range(76))
assert all(2**h*X1<v<2**(h+1)*X1 for h,v in zip(heights,states))
assert not old[54]<Fraction(S,3)
old_lifts=lifts_in_early_age(X0)
new_lifts=lifts_in_early_age(X1)
assert old_lifts[2]==0
assert new_lifts==(0,0,1)
assert ut(S)==526
assert S*Z-U*526==64122540388
assert Fraction(S*Z-U*526,U)<Fraction(1,2)
assert all(new[j+1]-new[j]<Fraction(1,3) for j in range(76))

result={
  'source_phase':S,'source_height':H,'u900':ut(S),
  'source_b900':S+ut(S)-H,
  'q900':(S*Z)%U,
  'source':str(SOURCE),'source_residue':str(SOURCE%M),
  'old_numeric_x':str(X0),'recentered_numeric_x':str(X1),
  'recenter_delta':DX,
  'old_source_clock_floor':floor_f(old[54]),
  'new_source_clock_floor':floor_f(new[54]),
  'old_source_clock_gt_300':old[54]>300,
  'new_source_clock_lt_300':new[54]<300,
  'old_age_cylinder_lifts':old_lifts[2],
  'new_age_cylinder_lifts':new_lifts[2],
  'new_age_cylinder_index':new_lifts[0],
  'new_local_clock_floor_min':min(map(floor_f,new)),
  'new_local_clock_floor_max':max(map(floor_f,new)),
  'all_77_phase_age_cap':all(p<Fraction(T0+j,3) for j,p in enumerate(new)),
  'all_77_physical_floors':True,'all_76_exact_successor_exponents':True,
  'all_37_shared_reset_blocks':True,
  'original_ARR_selection': 'unverified',
  'S129_head_licensed': 'unverified',
  'root_to_oldest_attained_gap': 'unverified',
  'cyclic_closure': 'unverified',
  'verdict':'PASS fixed-word recentering / original-root age-cylinder empty'
}
print(json.dumps(result,indent=2,sort_keys=True))
