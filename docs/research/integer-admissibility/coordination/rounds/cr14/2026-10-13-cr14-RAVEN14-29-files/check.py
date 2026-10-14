#!/usr/bin/env python3
"""Single predeclared height-two cap-control RAVEN14/29, exact arithmetic."""
from fractions import Fraction
from pathlib import Path
import json, math

u,n,t=22,35,17
L=[0]*(u+1)
L[2]=L[3]=1
for i in range(4,13):L[i]=2
L[13]=L[14]=1
m=[i*n//u for i in range(u+1)]
e=[m[i+1]-m[i]-(L[i+1]-L[i]) for i in range(u)]
assert set(e)=={1,2} and sum(e)==n
assert all(0<=h<=2 for h in L) and L[0]==L[t]==L[u]==0 and math.gcd(u,n)==1
E=[0]
for a in e:E.append(E[-1]+a)
assert E[t]==27 and (1<<E[t])>3**t
D=(1<<n)-3**u
assert D>0

def rho(es):
    s=0; r=0
    for i,v in enumerate(es):
        r+=(1<<s)*3**(len(es)-1-i)
        s+=v
    return r

def step(x,v):
    return (3*x+1)/(1<<v)

def series(r,es):
    arr=[r]
    for v in es:arr.append(step(arr[-1],v))
    return arr

M=Fraction(rho([m[i+1]-m[i] for i in range(u)]),D)
q0=Fraction(rho(e),D)
a=Fraction(rho(e[:t]),(1<<E[t])-3**t)
b=Fraction(rho(e[t:]),(1<<(n-E[t]))-3**(u-t))
p1=series(a,e[:t]);p2=series(b,e[t:])
assert p1[-1]==a and p2[-1]==b and a!=b
x=p1[:-1]+p2[:-1]
z=[step(x[i],e[i]) for i in range(u)]
assert all(z[i]==x[(i+1)%u] for i in range(u) if i not in (t-1,u-1))
assert z[t-1]==a and z[u-1]==b
assert z[t-1]!=x[t] and z[u-1]!=x[0]
assert sum(z)==sum(x) and math.prod(z)==math.prod(x)
cap=[(1<<(h+1))*M for h in L[:-1]]
fail=[i for i in range(u) if not (0<x[i]<cap[i])]
def frac(v): return [v.numerator,v.denominator]
result=dict(u=u,n=n,t=t,D=D,L=L,e=e,M=frac(M),full_reference_q0=frac(q0),
    prefix_root=frac(a),suffix_root=frac(b),canonical_root_below_M=a<M,
    start_caps_ok=a<cap[0] and b<cap[t],full_caps_ok=len(fail)==0,
    cap_failing_indices=fail,first_cap_failure=fail[0] if fail else None,
    max_cap_ratio=frac(max(x[i]/cap[i] for i in range(u))),
    ordinary_integer_phases=all(y.denominator==1 for y in x),
    seam_defects=[frac((1<<e[t-1])*x[t]-3*x[t-1]-1),frac((1<<e[-1])*x[0]-3*x[-1]-1)],
    scalar_product_equal=True,scalar_moment_equal=True,
    root_full_D_attained=(D*a==rho(e)))
out=Path(__file__).with_name('results.json')
out.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('prefix_root','suffix_root',
    'canonical_root_below_M','start_caps_ok','full_caps_ok',
    'first_cap_failure','max_cap_ratio','ordinary_integer_phases',
    'root_full_D_attained')},indent=2))
