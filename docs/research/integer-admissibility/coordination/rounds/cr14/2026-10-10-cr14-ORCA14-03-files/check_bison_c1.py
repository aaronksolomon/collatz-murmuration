#!/usr/bin/env python3
"""Independent exact-integer BISON14-C1 audit, ORCA14/03 preregistered."""
from math import gcd, prod

X=(175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121)
E=(1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2)
U=len(X); N=sum(E); Z=N-U; D=(1<<N)-3**U

def accelerated(x):
    m=3*x+1; exponent=0
    while m%2 == 0:
        m//=2; exponent+=1
    return m,exponent

def numerator(e):
    value=0; ex=0; n=len(e)
    for i,v in enumerate(e):
        value+=(1<<ex)*3**(n-1-i)
        ex+=v
    return value

assert U == 17 and N == 27 and D == 5077565
assert len(set(X))==U and all(x>1 and x%2 and x%3 for x in X)
T=[accelerated(x) for x in X]
assert all(v[1] == E[i] for i,v in enumerate(T))
false_original=[i for i,v in enumerate(T) if v[0] != X[(i+1)%U]]
assert false_original == [8,16]
assert T[8][0]==425 and T[16][0]==91
assert T[8][0]*T[16][0]==X[9]*X[0]
assert prod(3*x+1 for x in X) == (1<<N)*prod(X)

R=12
Y=X[R:]+X[:R]
F=E[R:]+E[:R]
assert Y == (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
assert F == (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
assert gcd(U,Z)==1
assert gcd(*[v-1 for v in F])==1
prefix=[0]
for v in F: prefix.append(prefix[-1]+v)
M=[t*N//U for t in range(U+1)]
L=[M[t]-prefix[t] for t in range(U+1)]
assert L == [0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0]
assert min(L)==0 and L[-1]==0
mechanical=sum((1<<M[t])*3**(U-1-t) for t in range(U))
assert mechanical==548440271
capmargin=[(1<<(L[t]+1))*mechanical-D*Y[t] for t in range(U)]
assert min(capmargin)==208306667
assert all(v>0 for v in capmargin)
rho=numerator(F)
assert rho == 300148531
assert rho - D*Y[0] == 61502976
assert (rho - D*Y[0]) % D != 0
rot_out=[accelerated(x)[0] for x in Y]
assert [i for i,v in enumerate(rot_out) if v!=Y[(i+1)%U]]==[4,13]

# Rational reference at each cyclic root, displacement signs exact.
ref_num=[numerator(F[t:]+F[:t]) for t in range(U)]
signed=[D*Y[t]-ref_num[t] for t in range(U)]
assert sum(s>0 for s in signed)==9 and sum(s<0 for s in signed)==8

split=9
P1,P2=(1<<sum(E[:split])),(1<<sum(E[split:]))
A1,A2=3**split,3**(U-split)
B1,B2=numerator(E[:split]),numerator(E[split:])
assert (P1,P2,A1,A2,B1,B2)==(8192,16384,19683,6561,37075,40963)
d=P2*X[0]-A2*T[split-1][0]
dprime=P1*X[split]-A1*T[-1][0]
assert (d,dprime)==(78775,19279)
assert d*dprime==B1*B2==1518703225
assert (P1*d+A2*B1)%D==0 and (P2*dprime+A1*B2)%D==0
assert (P1*d+A2*B1)//D==X[0]
assert (P2*dprime+A1*B2)//D==X[split]
print('ORCA14/03 independent exact BISON14-C1 audit: ALL ASSERTIONS PASSED')
print('u,n,z,D',U,N,Z,D)
print('outgoing actual accelerated T(X)',[v[0] for v in T])
print('outgoing valuations',[v[1] for v in T])
print('false indexed edges unrotated',false_original)
print('two seam actual/assigned values', T[8][0], X[9], T[16][0], X[0])
print('product seam equality',T[8][0]*T[16][0], X[9]*X[0])
print('canonical rotation',R)
print('canonical X',Y)
print('canonical e',F)
print('canonical ordinary heights',L)
print('canonical false indexed edges',[i for i,v in enumerate(rot_out) if v!=Y[(i+1)%U]])
print('mechanical numerator,D',mechanical,D)
print('all cap margins',capmargin)
print('min cap margin',min(capmargin),'at phase',capmargin.index(min(capmargin)))
print('canonical rho, D*x0, difference',rho,D*Y[0],rho-D*Y[0])
print('displacement signs +,-',sum(s>0 for s in signed),sum(s<0 for s in signed))
print('P1,P2,A1,A2,B1,B2',P1,P2,A1,A2,B1,B2)
print('noncanonical d,dprime, product',d,dprime,d*dprime)
print('canonical d,dprime',B2,B1)
print('basin min',min(X),'> 2^71?',min(X)>(1<<71))
print('physical large-cycle source guard u>=512?',U>=512)
