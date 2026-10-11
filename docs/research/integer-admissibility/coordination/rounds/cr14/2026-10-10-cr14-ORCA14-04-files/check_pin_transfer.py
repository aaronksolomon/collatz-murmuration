#!/usr/bin/env python3
"""ORCA14/04: independently audit R13 physical PIN activation at BISON14 seams."""
from math import gcd

x=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
e=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
u=len(x); n=sum(e); D=(1<<n)-3**u

def rho(E):
    power=0
    ans=0
    for i,v in enumerate(E):
        ans += (1<<power)*3**(len(E)-1-i)
        power+=v
    return ans

def T(state):
    k=3*state+1
    a=0
    while k%2==0:
        k//=2
        a+=1
    return k,a

assert u==17 and n==27 and D==5077565
height=[]
root_E=0
mech=sum((1<<(t*n//u))*3**(u-1-t) for t in range(u))
assert mech==548440271
for t in range(u):
    height.append(t*n//u-root_E)
    root_E+=e[t]
assert min(height)>=0 and root_E==n
assert all(D*v < (1<<(height[t]+1))*mech for t,v in enumerate(x))

s_list=[]
for t in range(u):
    h=next(s for s in range(1,u) if 3**s*D >= (1<<(height[t]+1))*mech)
    s_list.append(h)
assert all(s_list[(t+1)%u]<=s_list[t]+1 for t in range(u))
assert max(s_list)<u

pins=[]
for t,s in enumerate(s_list):
    past=tuple(e[(t-s+j)%u] for j in range(s))
    E=sum(past)
    modulus=3**s
    pin=(rho(past)*pow(1<<E,-1,modulus))%modulus
    pins.append(pin)
    assert pin >= 0 and pin < modulus
    assert x[t] < 3**s

occup=[x[t]==pins[t] for t in range(u)]
false_edges=[]
for t in range(u):
    successor,valuation=T(x[t])
    assert valuation==e[t]
    if successor!=x[(t+1)%u]:
        false_edges.append(t)
assert false_edges==[4,13]
print('ORCA14/04 exact physical past PIN test: ALL ASSERTIONS PASSED')
print('u n D mechanical_numerator',u,n,D,mech)
print('ordinary heights',height)
print('minimal licensed physical depths',s_list)
print('physical past PIN representatives',pins)
print('assigned states',list(x))
print('occupied PIN mask',occup)
print('occupied PIN phases',[t for t in range(u) if occup[t]])
print('false original edges',false_edges)
for t in false_edges:
    after=(t+1)%u
    actual=T(x[t])[0]
    assigned=x[after]
    difference=actual-assigned
    nu=min(s_list[t]+1,s_list[after])
    modulus=2*3**nu
    three_v=0
    tmp=abs(difference)
    while tmp and tmp%3==0: tmp//=3;three_v+=1
    print('SEAM phase',t,'to',after,'current',x[t],'next',assigned,
          'actual_outgoing',actual,'difference',difference,
          'v3',three_v,'depths',s_list[t],s_list[after],
          'nu',nu,'m',modulus,'diff_mod_m',difference%modulus,
          'both_PINS_occupied',occup[t] and occup[after])

# For unrotated block split 9|8 the reciprocal seam ratio and exact PT divisors.
p,q,v,w=25,13,17,7
B1,B2=37075,40963
assert p*v==425 and q*v==221 and p*w==175 and q*w==91
assert B1%p==0 and B2%q==0
assert all(gcd(z,6)==1 for z in (p,q,v,w))
for m in (2,4,6,12,18,486,4374):
    print('TRANSFER MODULUS',m,'p-q mod m',(p-q)%m,
          'seam1 (425-221) mod m',(425-221)%m,
          'seam2 (91-175) mod m',(91-175)%m)
print('PT.6 automatic activation word-only at seam depths?',
      2*3**min(s_list[13]+1,s_list[14])>=max(B1,B2),
      2*3**min(s_list[4]+1,s_list[5])>=max(B1,B2))
