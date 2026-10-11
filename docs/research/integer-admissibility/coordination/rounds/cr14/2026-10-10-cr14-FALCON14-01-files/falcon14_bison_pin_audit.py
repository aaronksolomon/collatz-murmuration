#!/usr/bin/env python3
"""FALCON14 preregistered BISON14/02 fixed 17-state exact PIN audit."""
from math import gcd

u=17
e=(1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
x=(47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
L_source=(0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0)
n=sum(e)
D=2**n-3**u
s=7
mod=3**s
assert (u,n,D)==(17,27,5077565)
assert all(v>0 and v%2==1 and v%3 for v in x)
assert len(set(x))==u
assert gcd(D,mod)==1

def rho_phase(t):
    total=0
    p=1
    for j in range(u):
        total+=p*3**(u-1-j)
        p*=2**e[(t+j)%u]
    return total

def v2(v):
    return (v & -v).bit_length()-1

def v3(v):
    if v==0:
        return 'infinite'
    h=0
    while v%3==0:
        v//=3
        h+=1
    return h

E=[0]
for et in e:
    E.append(E[-1]+et)
L=tuple((t*n)//u-E[t] for t in range(u+1))
assert L==L_source
rho_mech=sum(2**((t*n)//u)*3**(u-1-t) for t in range(u))
assert rho_mech==548440271
caps_num=[2**(L[t]+1)*rho_mech-D*x[t] for t in range(u)]
maxU_ratio=(max(2**(L[t]+1)*rho_mech for t in range(u)),D)
licensed=maxU_ratio[0]<=D*mod and s<u
assert licensed
actual_successors=tuple((3*v+1)//(2**v2(3*v+1)) for v in x)
vals=tuple(v2(3*v+1) for v in x)
assert vals==e
outgoing_indexed=tuple(actual_successors[t]==x[(t+1)%u] for t in range(u))
assert sum(outgoing_indexed)==u-2
assert [i for i,ok in enumerate(outgoing_indexed) if not ok]==[4,13]
assert actual_successors[4]==91 and x[5]==175
assert actual_successors[13]==425 and x[14]==221
assert actual_successors[4]*actual_successors[13]==x[5]*x[14]
phase_numerators=tuple(rho_phase(t) for t in range(u))
assert phase_numerators[0]==300148531
inverse_D=pow(D,-1,mod)
PIN=tuple((rho*inverse_D)%mod for rho in phase_numerators)
occupied=tuple(x[t]==PIN[t] for t in range(u))
assert not occupied[5] and not occupied[14]
assert min(caps_num)>0
signed_endpoint=tuple(D*x[t]-phase_numerators[t] for t in range(u))
vals3=tuple(v3(v) for v in signed_endpoint)
assert all((z>=s)==b for z,b in zip(vals3,occupied))
# Tracked exponent duration h along true edges, reset at two block starts.
h=[-1]*u
for start in (5,14):
    i=start
    count=0
    while True:
        assert h[i]==-1
        h[i]=count
        if not outgoing_indexed[i]:
            break
        i=(i+1)%u
        count+=1
assert len([i for i in h if i==-1])==0
assert all(vals3[i]==h[i]+1 for i in range(u))
assert (actual_successors[4], actual_successors[13]) == (PIN[5], PIN[14])
print('source BISON14/02 B14-C1 canonical u,n,D',u,n,D)
print('rho_mech',rho_mech)
print('gcd(u,n-u)',gcd(u,n-u),'all heights L_t',L)
print('licensed common depth s',s,'3^s',mod,'max cap numerator (denominator D)',maxU_ratio)
print('minimum integer cap margin',min(caps_num))
print('all odd distinct 3-coprime',True,'correct outgoing 2-valuations',vals==e)
print('bad indexed edges', [i for i,t in enumerate(outgoing_indexed) if not t])
print('bad edge outgoing pairs',[(i,actual_successors[i],x[(i+1)%u]) for i in range(u) if not outgoing_indexed[i]])
print('two-seam exact product check',actual_successors[4]*actual_successors[13],x[5]*x[14])
print('endpoint signed defect D*x0-rho_phase0',signed_endpoint[0])
print('uniform s PIN occupied positions', [i for i,z in enumerate(occupied) if z]);print('PIN unoccupied positions',[i for i,z in enumerate(occupied) if not z])
print('reduced seam exchange p,q,nu3(p-q)',25,13,v3(25-13))
print('every phase v3 defect equals 1+h',all(vals3[i]==h[i]+1 for i in range(u)))
print('both broken-seam incoming physical PINs equal predecessor actual successors',actual_successors[4]==PIN[5],actual_successors[13]==PIN[14])
print('both block starts (index,state,pin,h,v3)',[(i,x[i],PIN[i],h[i],vals3[i]) for i in (5,14)])
print('all phases: i e x h pin occupied val3')
for i in range(u):
    print(i,e[i],x[i],h[i],PIN[i],int(occupied[i]),vals3[i])
