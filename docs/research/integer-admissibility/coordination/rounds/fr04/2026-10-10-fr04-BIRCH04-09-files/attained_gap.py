#!/usr/bin/env python3
"""BIRCH04/09 preregistered exact fixed-head-to-ancestor Collatz gap attempt."""
from hashlib import sha256
import json

U=137528045312
Z=80448749305
XROOT=2361183241435159740411
S=900
HS=6
SOURCE=208768560647047556890619
K=[8,4,5,6,5,8,8,3,9,5,4,4,6,7,7,3,8,6,6,5,11,3,7,14,7,9]
incoming=[4,3]+[e for k in K for e in [1,k]]
assert len(incoming)==54
minstate=2**71

def Uat(t): return t*Z//U

def v2(k): return (k&-k).bit_length()-1

def step(x):
    n=3*x+1
    e=v2(n)
    y=n//(2**e)
    assert y>0 and y%2==1
    assert 2**e*y==n
    return y,e

oldest=SOURCE
for e in reversed(incoming):
    num=(2**e)*oldest-1
    assert num%3==0
    parent=num//3
    assert parent>0 and parent%2==1
    assert step(parent)==(oldest,e)
    oldest=parent
T0=S-54
height=HS
for j in range(53,-1,-1):
    time=T0+j
    height=height + incoming[j]-1-(Uat(time+1)-Uat(time))
assert height>=0
old_height=height
old_B=T0+Uat(T0)-old_height
assert oldest>=minstate

prefix=[]
x=XROOT
h=0
B=0
first_support=None
k=None
for t in range(34):
    y,e=step(x)
    nh=h+Uat(t+1)-Uat(t)-(e-1)
    if first_support is None and nh>0: first_support=t+1
    B+=e
    if k is None and B>=34:
       k=t+1; headX=y; headH=nh; headB=B
    prefix.append({'step':t+1,'e':e,'h':nh})
    assert nh>=0 and y>=minstate
    x,h=y,nh
assert first_support==7 and k==24 and headB>=34
assert v2(7153*XROOT+1568693)==10

x=headX
h=headH
B=headB
need_gap= T0-k
required_gap_E=old_B-headB
assert need_gap==822
first_failure=None
first_check={'head_step':k,'head_X':str(headX),'head_L':headH,'head_B':headB,
             'oldest_phase':T0,'oldest_L':old_height,'oldest_B':old_B,
             'oldest_X_bits':oldest.bit_length(),
             'oldest_X_sha256':sha256(str(oldest).encode()).hexdigest(),
             'forced_gap_E':required_gap_E,'gap_edges':need_gap}
if required_gap_E<need_gap:
    first_failure={'gate':'impossible_exponent_budget','at_phase':k,'required_gap_E':required_gap_E}
else:
    for time in range(k,T0):
       y,e=step(x)
       nh=h + Uat(time+1)-Uat(time)-(e-1)
       if y<minstate:
          first_failure={'gate':'minimum_integer_state','at_phase':time+1,'previous_phase':time,
                         'previous_X':str(x),'e':e,'next_X':str(y),'next_L':nh}
          break
       if nh<0:
          first_failure={'gate':'negative_canonical_height','at_phase':time+1,'previous_phase':time,
                         'previous_X':str(x),'e':e,'next_X':str(y),'next_L':nh}
          break
       if not (2**nh*XROOT < y < 2**(nh+1)*XROOT):
          first_failure={'gate':'canonical_state_floor','at_phase':time+1,'previous_phase':time,
                         'previous_X':str(x),'e':e,'next_X':str(y),'next_L':nh}
          break
       x,h=y,nh
       B+=e
    if first_failure is None:
       first_failure = {'gate':'endpoint_mismatch' if (x,h,B)!=(oldest,old_height,old_B) else 'attained_gap',
                        'at_phase':T0,'actual_X_bits':x.bit_length(),'actual_X_sha256':sha256(str(x).encode()).hexdigest(),
                        'actual_L':h,'actual_B':B,'expected_L':old_height,'expected_B':old_B}
result={'type':'one-head-one-ancestor bounded deterministic fixed-path test',
        'original_root':str(XROOT),'first_support_r':first_support,'first_shift_bit':10,
        'first_exponent34_crossing_k':k,'head_prefix_total_after34':sum(v['e'] for v in prefix),
        'head_prefix_L34':prefix[33]['h'], 'head_to_ancestor':first_check,
        'first_failure_or_arrival':first_failure,
        'missing_gates':'no original ARR-selected mass or whole period proven; failure is fixed template only'}
print(json.dumps(result,indent=2,sort_keys=True))
