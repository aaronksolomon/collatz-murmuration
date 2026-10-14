#!/usr/bin/env python3
"""FALCON14/27: preregistered exact BISON17 136-pair scalar repair census."""
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

E=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
X=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
L_SOURCE=(0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0)
L=L_SOURCE[:-1]  # original source includes terminal L_u=0
P_MECH=548440271
D=5077565
U=len(X)
assert U==17 and len(E)==len(L)==U and len(L_SOURCE)==U+1
assert L_SOURCE[0]==L_SOURCE[-1]==0 and sum(E)==27
assert D==2**sum(E)-3**U
assert all(x>0 and x%2 and x%3 for x in X)
assert len(set(X))==U
assert all(x*D<2**(L[t]+1)*P_MECH for t,x in enumerate(X))
assert prod(3*x+1 for x in X)==2**sum(E)*prod(X)

def v2(v):
    return (v & -v).bit_length()-1

assert tuple(v2(3*x+1) for x in X)==E
MOMENT=sum((Fraction(3*x+1,2**E[i])-x) for i,x in enumerate(X))
assert MOMENT==120
BAD=[i for i,x in enumerate(X) if (3*x+1)//(2**E[i])!=X[(i+1)%U]]
assert BAD==[4,13]
A=tuple(8*(Fraction(3,2**e)-1) for e in E)
assert set(A)=={4,-2,-5} and all(a.denominator==1 for a in A)
A=tuple(int(a) for a in A)
CAP_NUM=tuple((1<<(L[i]+1))*P_MECH for i in range(U))

counts={k:0 for k in (
'pairs','real_discriminant_pairs','positive_real_pairs',
'positive_cap_real_pairs','square_discriminant_pairs',
'rational_positive_cap_pairs','positive_integer_pairs','cap_integer_pairs',
'cap_odd_three_free_pairs','cap_val_odd_three_free_pairs',
'cap_odd_val_three_free_distinct_pairs')}
results=[]; all_int=[]; full=[]; near_cap=[]

for i,j in combinations(range(U),2):
    counts['pairs']+=1
    ai,aj=A[i],A[j]
    C=ai*X[i]+aj*X[j]-8*int(MOMENT)
    pq=X[i]*X[j]
    qq=(3*X[i]+1)*(3*X[j]+1)
    k=9*pq-qq
    assert k==-3*(X[i]+X[j])-1
    a=-k*ai
    b=k*C+3*pq*(aj-ai)
    c=3*pq*C+pq*aj
    assert a!=0
    disc=b*b-4*a*c
    realpos=[]; realcap=[]
    if disc>=0:
        counts['real_discriminant_pairs']+=1
        with localcontext() as ctx:
            ctx.prec=90
            sq=Decimal(disc).sqrt()
            for sign in (1,-1):
                yi=(Decimal(-b)+sign*sq)/Decimal(2*a)
                yj=(Decimal(C)-Decimal(ai)*yi)/Decimal(aj)
                if yi>0 and yj>0:
                    realpos.append((yi,yj,sign))
                    um_i=Decimal(CAP_NUM[i])/Decimal(D)
                    um_j=Decimal(CAP_NUM[j])/Decimal(D)
                    margin=min(um_i-yi,um_j-yj)
                    if abs(margin)<Decimal('1e-50'):
                        near_cap.append((i,j,sign,str(margin)))
                    if margin>0: realcap.append((yi,yj,sign))
    if realpos: counts['positive_real_pairs']+=1
    if realcap: counts['positive_cap_real_pairs']+=1
    intsol=[]
    if disc>=0 and isqrt(disc)**2==disc:
        counts['square_discriminant_pairs']+=1
        root=isqrt(disc)
        for sign in (1,-1):
            num=-b+sign*root; den=2*a
            if num%den: continue
            yi=num//den; yj_num=C-ai*yi
            if yj_num%aj: continue
            yj=yj_num//aj
            if yi>0 and yj>0 and (yi,yj) not in intsol:
                intsol.append((yi,yj))
        if realcap: counts['rational_positive_cap_pairs']+=1
    if intsol: counts['positive_integer_pairs']+=1
    capsol=[]; capodd=[]; captyped=[]; capdistinct=[]
    for yi,yj in intsol:
        assert ai*yi+aj*yj==C
        assert (3*yi+1)*(3*yj+1)*pq==qq*yi*yj
        vec=list(X); vec[i]=yi; vec[j]=yj
        assert prod(3*z+1 for z in vec)==2**sum(E)*prod(vec)
        assert sum((Fraction(3*z+1,2**E[t])-z) for t,z in enumerate(vec))==0
        cap=yi*D<CAP_NUM[i] and yj*D<CAP_NUM[j]
        oddfree=bool(yi%2 and yj%2 and yi%3 and yj%3)
        vals=bool(v2(3*yi+1)==E[i] and v2(3*yj+1)==E[j])
        distinct=len(set(vec))==U
        bad_edges=tuple(t for t,z in enumerate(vec) if
            (3*z+1)//(2**v2(3*z+1))!=vec[(t+1)%U])
        all_int.append((i,j,yi,yj,cap,oddfree,vals,distinct,bad_edges))
        if cap: capsol.append((yi,yj))
        if cap and oddfree: capodd.append((yi,yj))
        if cap and oddfree and vals: captyped.append((yi,yj))
        if cap and oddfree and vals and distinct:
            capdistinct.append((yi,yj))
            full.append((i,j,yi,yj,tuple(vec),bad_edges))
    if capsol: counts['cap_integer_pairs']+=1
    if capodd: counts['cap_odd_three_free_pairs']+=1
    if captyped: counts['cap_val_odd_three_free_pairs']+=1
    if capdistinct: counts['cap_odd_val_three_free_distinct_pairs']+=1
    results.append((i,j,a,b,c,disc,len(realpos),len(realcap),
                    tuple(intsol),tuple(captyped),tuple(capdistinct)))

print('FIXED SOURCE u=17 n=27 D=5077565 rho_mech=548440271; original product EXACT and moment +120')
print('SOURCE bad original indexed edges',BAD)
print('ALL COUNTS (per unordered index pair, not root multiplicity)')
for key in counts: print(key,counts[key])
print('NEAR-CAP NUMERICAL ROOT WARNINGS',near_cap)
print('ALL EXACT POSITIVE INTEGER JOINT SOLUTIONS:')
for item in all_int: print('INT',item)
print('ALL FULL GATE SOLUTIONS')
for item in full: print('FULL',item)
print('EXHAUSTIVE PAIR CERTIFICATE: i j coeff_a coeff_b coeff_c discriminant real_positive_roots real_positive_capped_roots integer_positive_roots integer_cap_val_3free integer_full_gate')
for row in results: print('PAIR',*map(str,row))
print('SPECIAL PAIR (5,6)')
for row in results:
    if row[0:2]==(5,6): print('CHECK',row)
