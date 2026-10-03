#!/usr/bin/env python3
import json

n=217_976_794_617
u=137_528_045_312
RHO_REF=1_568_693
REF_D_ABS=7_153
LO=1<<71
HI=36_797_780_658_755_000_000_000
STEP_CAP=512
TOTAL_NODE_CAP=100_000
BIT_CAP=4096

def m(t):
    return (n*t)//u

def m_ref(t):
    return (19*t)//12

def first_residue(s):
    mod=1<<(s+1)
    return ((1<<s)-RHO_REF)*pow(REF_D_ABS,-1,mod)%mod

def terminal_data(T):
    mod=3**T
    p=u-T
    mp=m(p)
    rho=0
    for t in range(p,u):
        rho += (1<<(m(t)-mp))*3**(u-1-t)
    d=n-mp
    b=(rho*pow(1<<d,-1,mod))%mod
    return b,rho,d,p,mp

def crt(a,A,b,B):
    q=((b-a)*pow(A,-1,B))%B
    return a+A*q,A*B

def first_ge(base,mod,lo):
    if base>=lo:
        return base
    return base + ((lo-base+mod-1)//mod)*mod

def slope_failure(x, remaining):
    y=x
    odd=0
    steps=min(STEP_CAP,remaining)
    maxbits=y.bit_length()
    for N in range(1,steps+1):
        if y&1:
            odd+=1
            y=(3*y+1)//2
        else:
            y//=2
        maxbits=max(maxbits,y.bit_length())
        if maxbits>BIT_CAP:
            return {'status':'bit-cap','N':N,'max_bits':maxbits},N
        gap=65*odd-41*N
        if gap<=0:
            return {'status':'slope-fail','N':N,'gap':gap,'odd':odd,'max_bits':maxbits},N
    return {'status':'survives-cap','N':steps,'gap':65*odd-41*steps,'odd':odd,'max_bits':maxbits},steps

rows=[]
total_roots=0
total_nodes=0
hard_stop=False
for r in range(1,29):
    if m_ref(r)-m_ref(r-1)-1 != 1:
        continue
    s=m_ref(r)-1
    T0=0
    while (1<<(s+1))*3**T0 <= (1<<75):
        T0+=1
    T=T0-2
    b,rho,d,p,mp=terminal_data(T)
    a=first_residue(s)
    x0,mod=crt(a,1<<(s+1),b,3**T)
    x=first_ge(x0,mod,LO)
    recs=[]
    while x<HI:
        total_roots+=1
        if total_roots>256:
            raise RuntimeError('root cap exceeded')
        denom=3**T
        num=(1<<d)*x-rho
        assert num%denom==0
        xp=num//denom
        state_reasons=[]
        if xp<=0:
            state_reasons.append('tail-nonpositive')
        if xp>0 and xp%2==0:
            state_reasons.append('tail-even')
        if xp>0 and xp%3==0:
            state_reasons.append('tail-divisible-by-3')
        if xp<LO:
            state_reasons.append('below-orbit-minimum-floor')
        if xp>0 and x>xp and 10**13*(x-xp) >= 9*xp:
            state_reasons.append('violates-x_over_Lambda-floor')
        prior=None
        if total_nodes<TOTAL_NODE_CAP:
            prior,used=slope_failure(x,TOTAL_NODE_CAP-total_nodes)
            total_nodes+=used
        else:
            hard_stop=True
        recs.append({'x':x,'xp':xp,'state_reasons':state_reasons,'prior_slope':prior})
        x+=mod
    rows.append({'r':r,'s':s,'T0':T0,'T':T,'p':p,'d':d,'modulus':mod,'root_count':len(recs),'roots':recs})
    if hard_stop:
        break

print(json.dumps({'row':[n,u,n-u],'root_upper':HI,'classes_completed':len(rows),'total_roots':total_roots,'trajectory_nodes':total_nodes,'hard_stop':hard_stop,'rows':rows},indent=2,sort_keys=True))
