#!/usr/bin/env python3
from fractions import Fraction
import hashlib, json, math

N,U,Z = 485,306,179
H = 55
K = 1
A = 1 << 71

def floor_frac(x):
    return x.numerator // x.denominator

def ceil_frac(x):
    return -((-x.numerator)//x.denominator)

def crt(a,m,b,n):
    g=math.gcd(m,n)
    if (b-a)%g: return None
    mm,nn=m//g,n//g
    t=((b-a)//g*pow(mm,-1,nn))%nn
    mod=m*nn
    return (a+m*t)%mod,mod

def v2(n):
    c=0
    while n%2==0:
        n//=2; c+=1
    return c

def odd_rep(r,mod):
    r%=mod
    c=mod if r==0 else r
    return c if c%2 else c+mod

a=tuple(((t+1)*Z)//U-(t*Z)//U for t in range(U))
m=tuple((t*Z)//U for t in range(U+1))
T=next(t for t in range(U+1) if m[t]>=H)
L=[None]*(U+1)
for t in range(U+1):
    if t<=T: L[t]=m[t]
    elif t<U: L[t]=H
    else: L[t]=0
g=tuple(L[t]+a[t]-L[t+1] for t in range(U))
assert all(x>=0 for x in g)
assert sum(g)==Z and L[0]==L[U]==0

D=(1<<N)-3**U
assert D>1 and math.gcd(U,Z)==1
P=0; E=0
for t in range(U):
    P += 3**(U-1-t)*(1<<E)
    E += a[t]+1
M=max(L[:-1])
B=Fraction((1<<(M+1))*P,D)

def blocks_from_g():
    ends=[i for i,h in enumerate(g) if h>0]
    blocks=[]; meta=[None]*U
    for idx,end in enumerate(ends):
        prev=ends[idx-1]; start=(prev+1)%U
        phases=[]; t=start
        while True:
            phases.append(t)
            if t==end: break
            t=(t+1)%U
        ko=len(phases); ke=g[end]
        blocks.append((start,end,ko,ke,tuple(phases)))
        for j,p in enumerate(phases): meta[p]=(idx,j,ko,ke)
    return blocks,meta

blocks,meta=blocks_from_g()
by_start={b[0]:i for i,b in enumerate(blocks)}

def incoming_residue(t,k=K):
    mod=3**k; E=0; S=0
    for j in range(k):
        e=g[(t-k+j)%U]+1
        S += 3**(k-1-j)*(1<<E)
        E += e
    return (S*pow(pow(2,E,mod),-1,mod))%mod

def base_class(r,h,k=K):
    m3=3**k; m2=1<<(h+2)
    b2=(((1<<(h+1))-1)*pow(3,-1,m2))%m2
    c,mod=crt(r,m3,b2,m2)
    if c==0: c=mod
    return c,mod

def constraints(t):
    bi,j,ko,ke=meta[t]
    ell=ko-j
    dy=[((1<<ell)-1,1<<(ell+1))]
    te=[]
    if j>0: te.append((3**j-1,3**j))
    if t in by_start:
        prev=blocks[(bi-1)%len(blocks)]
        kop,kep=prev[2],prev[3]
        mod3=3**kop
        te.append(((-pow(2,-kep,mod3))%mod3,mod3))
        mod2=1<<(ko+ke+1)
        res2=((1<<ko)*pow(pow(3,ko,mod2),-1,mod2)*(1+(1<<ke))-1)%mod2
        dy.append((res2,mod2))
    return dy,te

def compatible_deepest(items):
    items=sorted(items,key=lambda z:z[1])
    r,mod=items[-1]
    for a0,m0 in items[:-1]:
        if r%m0 != a0%m0: return None
    return r,mod

def index_congruence(t):
    r=incoming_residue(t); h=g[t]; c,_=base_class(r,h)
    dy,te=constraints(t)
    m2base=1<<(h+2)
    b2=(((1<<(h+1))-1)*pow(3,-1,m2base))%m2base
    dd=compatible_deepest([(b2,m2base),*dy])
    tt=compatible_deepest([(r,3),*te])
    if dd is None or tt is None: return None
    bd,md=dd; bt,mt=tt
    A2=max(0,md.bit_length()-1-(h+2))
    q=0; tmp=mt
    while tmp>1: tmp//=3; q+=1
    B3=max(0,q-K)
    a2=0; q2=1
    if A2:
        q2=1<<A2
        a2=(((bd-c)//(1<<(h+2)))*pow(3,-K,q2))%q2
    a3=0; q3=1
    if B3:
        q3=3**B3
        a3=(((bt-c)//(3**K))*pow(1<<(h+2),-1,q3))%q3
    return crt(a2,q2,a3,q3)

def endpoint_window(t):
    r=incoming_residue(t); h=g[t]; c,step=base_class(r,h)
    f0=(3*c+1)//(1<<(h+1))
    fstep=6*(3**K)
    jlo=max(0,(A-c)//step+1,(A-f0)//fstep+1)
    jhi=min((B.numerator-1-B.denominator*c)//(B.denominator*step),
            (B.numerator-1-B.denominator*f0)//(B.denominator*fstep))
    al=index_congruence(t)
    if al is None: return None
    aa,ll=al
    jm=aa+ll*ceil_frac(Fraction(jlo-aa,ll))
    jp=aa+ll*floor_frac(Fraction(jhi-aa,ll))
    return dict(r=r,h=h,c=c,step=step,a=aa,L=ll,jmin=jlo,jmax=jhi,jminus=jm,jplus=jp)

r29_activated=[]
r29_failure=None
for k in range(1,U):
    if Fraction(3**k,1) >= Fraction((1<<M)*P,D):
        factors={tuple(g[(t+i)%U] for i in range(k)) for t in range(U)}
        r29_activated.append((k,len(factors)))
        if len(factors)<U and r29_failure is None:
            r29_failure=(k,len(factors))
            break

wins=[endpoint_window(t) for t in range(U)]
empty=[t for t,w in enumerate(wins) if w is None or w["jminus"]>w["jplus"]]

mod=2*(3**K)
C0=0; terms=[]; reps=[]
for t,w in enumerate(wins):
    r=incoming_residue(t); h=g[t]
    cr=odd_rep(r,3)
    c,_=base_class(r,h)
    rp=((3*r+1)*pow(2,-(h+1),3))%3
    crp=odd_rep(rp,3)
    A0=(c-cr)//mod
    fc=(3*c+1)//(1<<(h+1))
    B0=(fc-crp)//mod
    C0 += B0-A0
    ww=3-(1<<(h+1))
    al=index_congruence(t)
    if al is None:
        terms.append(None)
    else:
        aa,ll=al; terms.append((ww,aa,ll))
    reps.append(cr)

c11=None; b2c11=None
if not any(x is None for x in terms):
    d=mod
    for c in reps[1:]: d=math.gcd(d,c-reps[0])
    R=C0+sum(ww*aa for ww,aa,ll in terms)
    G=0
    for ww,aa,ll in terms: G=math.gcd(G,abs(ww)*ll)
    g0=math.gcd(G,d)
    case=1 if R%g0 else (2 if R%G else 3)
    sol=crt(R%G,G,0,d) if case!=1 else None
    c11=dict(m=mod,d_star=d,R=R,G=G,case=case,q0=(sol[0] if sol else None),L=(sol[1] if sol else None))
    if not empty and sol is not None:
        qminus=C0; qplus=C0
        for t,w in enumerate(wins):
            ww=3-(1<<(g[t]+1))
            if ww>0:
                qminus += ww*w["jminus"]; qplus += ww*w["jplus"]
            else:
                qminus += ww*w["jplus"]; qplus += ww*w["jminus"]
        Hq=Fraction(U,1)*(B-Fraction(A,1))**2/(mod*(B+Fraction(A,1)))
        lo=max(qminus,floor_frac(-Hq)+1)
        hi=min(qplus,ceil_frac(Hq)-1)
        q0,LL=sol
        first=q0+LL*ceil_frac(Fraction(lo-q0,LL))
        last=q0+LL*floor_frac(Fraction(hi-q0,LL))
        if first>last:
            disp="earlier_j2_rejection"
            points=0
        else:
            points=(last-first)//LL+1
            zero=(first<=0<=last and (0-q0)%LL==0)
            if not zero: disp="conditional_j3_strictness"
            elif points==1: disp="j3_domination"
            else: disp="residual"
        b2c11=dict(Qminus=qminus,Qplus=qplus,Hquad=[Hq.numerator,Hq.denominator],
                     interval_integer_lo=lo,interval_integer_hi=hi,first=first,last=last,
                     lattice_points=points,disposition=disp)

out=dict(
    row=dict(n=N,u=U,z=Z,D=D,gcd=math.gcd(U,Z)),
    construction=dict(H=H,T=T,M=M,r_def=sum(x>0 for x in g),sum_g=sum(g),
                      gap_sha256=hashlib.sha256(json.dumps(g).encode()).hexdigest()),
    mechanical=dict(P=P,m_mech=[P,D],B_mech=[B.numerator,B.denominator],
                    basin_floor=A,window_nonempty=(B>A)),
    r29=dict(first_activated=(r29_activated[0] if r29_activated else None),
             failure=r29_failure),
    phase_windows=dict(empty_count=len(empty),first_empty=(empty[0] if empty else None),
                       min_width=(min(w["jplus"]-w["jminus"]+1 for w in wins if w and w["jminus"]<=w["jplus"]) if len(empty)<U else None)),
    c11=c11,b2c11=b2c11
)
print(json.dumps(out,indent=2,sort_keys=True))
