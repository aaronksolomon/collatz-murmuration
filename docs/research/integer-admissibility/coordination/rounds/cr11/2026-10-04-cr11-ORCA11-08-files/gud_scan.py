#!/usr/bin/env python3
from itertools import product
from math import gcd, isqrt

U_VALUES = (5, 6, 7, 8)
ALPHABET = (1, 2, 3)
MAX_EXAMPLES = 10

def sieve(n):
    bs = bytearray(b"\x01")*(n+1)
    bs[:2] = b"\x00\x00"
    for p in range(2, isqrt(n)+1):
        if bs[p]:
            bs[p*p:n+1:p] = b"\x00" * (((n-p*p)//p)+1)
    return [i for i,b in enumerate(bs) if b]

PRIMES = sieve(5000)

def factorint_small(n):
    out = {}
    x = n
    for p in PRIMES:
        if p*p > x:
            break
        if x % p == 0:
            a = 0
            while x % p == 0:
                x //= p
                a += 1
            out[p] = a
        if x == 1:
            break
    if x > 1:
        out[x] = out.get(x, 0) + 1
    return out

def primitive_word(e):
    u = len(e)
    for d in range(1, u):
        if u % d == 0 and e == e[:d] * (u//d):
            return False
    return True

def vp(x,p):
    a=0
    while x % p == 0:
        x//=p
        a+=1
    return a

def block(e, t, k):
    u=len(e)
    C=0
    E=0
    # composition: append one odd step at a time
    for j in range(k):
        C = 3*C + (1 << E)
        E += e[(t+j)%u]
    return E,C

def prefix_coeffs(e,p):
    u=len(e)
    a=[0]*u
    b=[0]*u
    a[0]=1
    b[0]=0
    E=0
    C=0
    for t in range(1,u):
        C = 3*C + (1 << E)
        E += e[t-1]
        inv = pow(pow(2,E,p), -1, p)
        a[t] = (pow(3,t,p)*inv) % p
        b[t] = (C*inv) % p
    return a,b

def orbits(u,k):
    seen=[False]*u
    out=[]
    for s in range(u):
        if seen[s]:
            continue
        O=[]
        t=s
        while not seen[t]:
            seen[t]=True
            O.append(t)
            t=(t+k)%u
        out.append(O)
    return out

def observation(e,D,p,v,k,O,a,b):
    u=len(e)
    r=u-k
    local={}
    comp={}
    vals={}
    for t in O:
        Ek,Ck=block(e,t,k)
        Er,Cr=block(e,(t+k)%u,r)
        ck=vp(Ck,p)
        cr=vp(Cr,p)
        if ck>=v or cr>=v or ck!=cr:
            return None
        local[t]=(Ek,Ck)
        comp[t]=(Er,Cr)
        vals[t]=ck
    cstar=max(vals.values())
    h=v-cstar
    mod=p**(h+1)
    num=1
    den=1
    for t in O:
        ct=vals[t]
        Ek,Ck=local[t]
        _,Cr=comp[t]
        Ahat=(-pow(3,r)* (Ck//(p**ct))) % mod
        Bhat=(pow(2,Ek,mod) * (Cr//(p**ct))) % mod
        if gcd(Ahat,p)!=1 or gcd(Bhat,p)!=1:
            return None
        num=(num*Bhat)%mod
        den=(den*Ahat)%mod
    U=(num*pow(den,-1,mod))%mod
    ph=p**h
    if (U-1)%ph != 0:
        return None
    theta=((U-1)//ph)%p
    Delta=D//(p**v)
    M=[t for t in O if vals[t]==cstar]
    unit=(-Delta*pow(3,-r,p))%p
    S=0
    T=0
    for t in M:
        _,Ck=local[t]
        Chat=(Ck//(p**cstar))%p
        inv=pow(Chat,-1,p)
        S=(S + a[t]*inv)%p
        T=(T + b[t]*inv)%p
    S=(unit*S)%p
    T=(unit*T)%p
    Y=(theta-T)%p
    return (S,Y,theta,T,cstar,len(M),tuple(O))

def consistent_system(obs,p):
    x=None
    for rec in obs:
        S,Y=rec[0],rec[1]
        if S==0:
            if Y!=0:
                return False,None
        else:
            cand=(Y*pow(S,-1,p))%p
            if x is None:
                x=cand
            elif x!=cand:
                return False,None
    return True,x

def check_horizons(e,D,p,v,ks):
    u=len(e)
    a,b=prefix_coeffs(e,p)
    obs=[]
    for k in ks:
        for O in orbits(u,k):
            rec=observation(e,D,p,v,k,O,a,b)
            if rec is None:
                return False,None,[]
            obs.append((k,)+rec)
    # adapt indices for consistency
    compact=[rec[1:] for rec in obs]
    ok,x=consistent_system(compact,p)
    return ok,x,obs

def globally_unsaturated(e,p,v):
    u=len(e)
    for k in range(1,u):
        for t in range(u):
            _,C=block(e,t,k)
            if vp(C,p)>=v:
                return False
    return True

def full_numerator(e):
    return block(e,0,len(e))[1]

stats={}
examples12=[]
examples_all=[]
for u in U_VALUES:
    ctr=dict(total=0, primitive=0, strip=0, composite=0,
             primary=0, gunsat=0, gud12=0, gudall=0)
    for tup in product(ALPHABET, repeat=u):
        e=list(tup)
        ctr["total"]+=1
        if not primitive_word(e):
            continue
        ctr["primitive"]+=1
        n=sum(e)
        z=n-u
        if not (0<z<u):
            continue
        ctr["strip"]+=1
        D=(1<<n) - 3**u
        if D<=1:
            continue
        fac=factorint_small(D)
        if len(fac)==1 and next(iter(fac.values()))==1:
            continue
        ctr["composite"]+=1
        rho=full_numerator(e)
        for p,v in fac.items():
            if p in (2,3):
                continue
            ctr["primary"]+=1
            if not globally_unsaturated(e,p,v):
                continue
            ctr["gunsat"]+=1
            ks12=[1,2] if u>2 else [1]
            ok12,x12,obs12=check_horizons(e,D,p,v,ks12)
            if ok12:
                ctr["gud12"]+=1
                rec=dict(u=u,e=tuple(e),n=n,z=z,D=D,p=p,v=v,
                         primary=p**v,fraction=(p**v)/D,
                         rho_mod_D=rho%D,x12=x12,
                         obs12=obs12)
                if len(examples12)<MAX_EXAMPLES:
                    examples12.append(rec)
                okall,xall,obsall=check_horizons(e,D,p,v,range(1,u))
                if okall:
                    ctr["gudall"]+=1
                    rec2=dict(rec)
                    rec2["xall"]=xall
                    rec2["obsall"]=obsall
                    if len(examples_all)<MAX_EXAMPLES:
                        examples_all.append(rec2)
    stats[u]=ctr

print("STATS")
for u in U_VALUES:
    print(u, stats[u])
print("EXAMPLES12", len(examples12))
for x in examples12:
    print(x)
print("EXAMPLES_ALL", len(examples_all))
for x in examples_all:
    print(x)
