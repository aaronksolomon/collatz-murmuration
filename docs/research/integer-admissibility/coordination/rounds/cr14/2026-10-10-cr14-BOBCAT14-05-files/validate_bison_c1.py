#!/usr/bin/env python3
"""BOBCAT14/05 finite independent BISON14-C1 and B14-M2 validation."""
import json
from fractions import Fraction
from math import gcd
from functools import reduce
from operator import mul

x=[175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121]
e=[1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2]
u=len(x); n=sum(e); D=2**n-3**u
assert (u,n,D)==(17,27,5077565)


def nu_p(t,p):
    k=0
    while t%p==0:
        t//=p; k+=1
    return k


def affine_intercept(word):
    acc=0; E=0; length=len(word)
    for j,v in enumerate(word):
        acc+=2**E * 3**(length-1-j)
        E+=v
    return acc

T=[(3*v+1)//(2**a) for v,a in zip(x,e)]
valuation=[nu_p(3*v+1,2) for v in x]
match=[i for i in range(u) if T[i]==x[(i+1)%u]]
lhs=reduce(mul,(3*v+1 for v in x),1)
rhs=2**n * reduce(mul,x,1)
xc=x[12:]+x[:12]; ec=e[12:]+e[:12]
E=[0]
for a in ec:E.append(E[-1]+a)
m=[t*n//u for t in range(u+1)]
L=[m[t]-E[t] for t in range(u+1)]
rho_mech=sum(2**m[t]*3**(u-1-t) for t in range(u))
rho=affine_intercept(ec)
slacks=[2**(L[t]+1)*rho_mech-D*xc[t] for t in range(u)]
# Original unrotated cyclic partition: I1=0..8, I2=9, I3=10..16.
blocks=[(x[0],T[8],e[:9]),(x[9],T[9],e[9:10]),(x[10],T[16],e[10:])]
assert blocks[1][1]==blocks[2][0]  # the middle block boundary closes
assert blocks[0][1]!=blocks[1][0] and blocks[2][1]!=blocks[0][0]  # two broken seams
for (start,endpoint,word) in blocks:
    y=start
    for a in word:
        assert nu_p(3*y+1,2)==a
        y=(3*y+1)//(2**a)
    assert y==endpoint
R=blocks[2][1]; S=blocks[2][0]
B1=affine_intercept(blocks[0][2]); B2=affine_intercept(blocks[1][2]);
ratio=Fraction(blocks[0][1],blocks[1][0])
alpha13=nu_p(blocks[0][1],13)-nu_p(blocks[1][0],13)
t13=nu_p(S,13)-nu_p(R,13)
result={
 'input':{'u':u,'n':n,'D':D,'unrotated_e':e,'unrotated_x':x},
 'actual_successors':T,'actual_valuations':valuation,
 'matched_edge_indices':match,'broken_edge_indices':sorted(set(range(u))-set(match)),
 'product_lhs':lhs,'product_rhs':rhs,
 'all_states_odd_distinct_3free':len(set(x))==u and all(v>1 and v%2 and v%3 for v in x),
 'canonical':{'rotation':12,'e':ec,'x':xc,'heights':L,'rho_mech':rho_mech,'rho':rho,
             'slacks':slacks,'min_cap_slack':min(slacks),'root_is_strict_min':xc[0]==min(xc) and xc.count(xc[0])==1,
             'rho_minus_Dx0':rho-D*xc[0]},
 'three_blocks':{'starts':[b[0] for b in blocks],'terminal_successors':[b[1] for b in blocks],
                 'exponent_blocks':[b[2] for b in blocks],'B1':B1,'B2':B2,
                 'R':R,'S':S,'ratio_numerator':ratio.numerator,'ratio_denominator':ratio.denominator,
                 'alpha13':alpha13,'t13':t13,
                 'global_ratio_balance':R*blocks[0][1]*blocks[1][1]==S*blocks[0][0]*blocks[1][0]},
 'min_above_2^71':min(x)>2**71,
}
result['success']=(valuation==e and len(match)==15 and lhs==rhs and result['all_states_odd_distinct_3free'] and
    all(t>=0 for t in L) and L[-1]==0 and min(slacks)>0 and rho_mech==548440271 and rho==300148531 and
    min(slacks)==208306667 and rho-D*xc[0]==61502976 and
    (B1,B2,R,S)==(37075,1,91,83) and ratio==Fraction(25,13) and alpha13==t13==-1 and
    result['three_blocks']['global_ratio_balance'] and not result['min_above_2^71'])
print(json.dumps(result,indent=2))
assert result['success'], 'Independent finite BISON-C1/M2 audit failed'
