#!/usr/bin/env python3
"""HERON14 scoped, exact-only audit of B14-C1 and H14-G1/G2."""
from fractions import Fraction
from math import gcd, prod

X=(175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121)
E=(1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2)
U=len(X)
N=sum(E)
D=2**N-3**U

def v2(q):
    v=0
    while q % 2 == 0:
        v+=1
        q//=2
    return v

def rho(word):
    m=len(word)
    s=0
    cumulative=0
    for j,ej in enumerate(word):
        s+=2**cumulative * 3**(m-1-j)
        cumulative+=ej
    return s

def block(word):
    return 2**sum(word), 3**len(word), rho(word)

assert U == 17 and N == 27 and D>0
assert len(set(X))==U and all(q>1 and q%2==1 and gcd(q,3)==1 for q in X)
assert all(v2(3*x+1)==e for x,e in zip(X,E))
T=tuple((3*x+1)//(2**e) for x,e in zip(X,E))
fail=tuple(t for t in range(U) if T[t]!=X[(t+1)%U])
assert fail==(8,16) and prod(T)==prod(X)
assert prod(3*x+1 for x in X)==2**N*prod(X)

shift=12
xc=X[shift:]+X[:shift]
ec=E[shift:]+E[:shift]
ps=[0]
for e in ec: ps.append(ps[-1]+e)
L=tuple((t*N)//U-ps[t] for t in range(U+1))
r_mech=sum(2**((t*N)//U)*3**(U-1-t) for t in range(U))
cap_margins=tuple(2**(L[t]+1)*r_mech-D*xc[t] for t in range(U))
r_can=rho(ec)
reference=tuple(Fraction(rho(ec[t:]+ec[:t]),D) for t in range(U))
assert all(2**ec[t]*reference[(t+1)%U]==3*reference[t]+1 for t in range(U))
signs=(sum(Fraction(xc[t])-reference[t]>0 for t in range(U)),
       sum(Fraction(xc[t])-reference[t]<0 for t in range(U)))
assert all(t>=0 for t in L) and L[0]==L[U]==0
assert min(xc)==xc[0]==47 and gcd(U,N-U)==1
assert r_mech==548440271 and min(cap_margins)==208306667
assert r_can==300148531 and r_can-D*xc[0]==61502976 and signs==(9,8)

# H14-G1 on 3 nonempty blocks of BISON's same unrotated integer vector.
# [0] is a true singleton block, [1,9) and [9,17) are two free blocks.
P1,A1,B1=block(E[:1])
PB,AB,BB=block(E[1:9])
PC,AC,BC=block(E[9:])
x1=X[0]
y1=(A1*x1+B1)//P1
b,c=X[1],X[9]
yb,yc=T[8],T[16]
K=PB*PC*x1-AB*AC*y1
d=PC*x1*b-y1*AC*yb
dp=PB*x1*c-y1*AB*yc
assert K>0 and d>0 and dp>0 and d%2 and dp%2
assert d*dp==x1*y1*BB*BC
assert (PB*d+y1*AC*BB)%K==0
assert (PC*dp+y1*AB*BC)%K==0
assert b==(PB*d+y1*AC*BB)//K
assert c==(PC*dp+y1*AB*BC)//K

# H14-G2: exact 3-seam rational perturbation of the same legal word.
blocks=((0,5),(5,11),(11,17))
a=reference[0]
bstar=reference[5]
cstar=reference[11]
_,_,_=block(ec[:5])
P2,A2,B2=block(ec[5:11])
P3,A3,B3=block(ec[11:17])
b=bstar+Fraction(1,10**10)
g2=(A2*b+B2)/(P2*b)
h=a/(bstar*g2)
c=Fraction(B3,1)/(P3*h-A3)
rat=[]
for (lo,hi),seed in zip(blocks,(a,b,c)):
    value=seed
    for j in range(lo,hi):
        rat.append(value)
        value=(3*value+1)/(2**ec[j])
assert len(rat)==U
prod_rat=prod(Fraction(3*q+1,1)/(2**ec[t]*q) for t,q in enumerate(rat))
seams=tuple(t for t in range(U) if 2**ec[t]*rat[(t+1)%U]!=3*rat[t]+1)
cap_rat=all(Fraction(0)<rat[t]<Fraction(2**(L[t]+1)*r_mech,D) for t in range(U))
assert prod_rat==1 and seams==(4,10,16) and cap_rat and rat[0]==reference[0]

print('B14-C1: u,n,D:',U,N,D)
print('B14-C1: true indexed edges, bad indices:',U-len(fail),fail)
print('B14-C1: mechanical numerator, canonical endpoint numerator:',r_mech,r_can)
print('B14-C1: canonical L:',L)
print('B14-C1: minimum cap margin, signed reference offsets:',min(cap_margins),signs)
print('B14-C1: endpoint defect rho-D*x0:',r_can-D*xc[0])
print('H14-G1 three blocks: K, d, dprime, target:',K,d,dp,x1*y1*BB*BC)
print('H14-G1 congruences, reconstructed free starts: PASS',X[1],X[9])
print('H14-G2: rational near-reference, exact product, all caps: PASS; bad indices',seams)
print('H14-G2: rational perturbation absolute:',b-bstar, 'rational c displacement sign:', 'negative' if c<cstar else 'positive')
