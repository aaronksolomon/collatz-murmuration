#!/usr/bin/env python3
import json

n=217_976_794_617
u=137_528_045_312
RHO_REF=1_568_693
REF_D_ABS=7_153
LO=1<<71
HI=1<<75
STEP_CAP=4096
BIT_CAP=4096

def m(t):
    return (n*t)//u

def m_ref(t):
    return (19*t)//12

def v2(q):
    c=0
    while q and q%2==0:
        q//=2
        c+=1
    return c

def first_residue(s):
    mod=1<<(s+1)
    return ((1<<s)-RHO_REF)*pow(REF_D_ABS,-1,mod)%mod

def local_suffix(T, mod):
    p=u-T
    mp=m(p)
    rho=0
    for t in range(p,u):
        rho=(rho + pow(2,m(t)-mp,mod)*pow(3,u-1-t,mod))%mod
    return n-mp,rho

def global_terminal_residue(T):
    mod=3**T
    rho=0
    for t in range(u-T,u):
        rho=(rho + pow(2,m(t),mod)*pow(3,u-1-t,mod))%mod
    return rho*pow(pow(2,n,mod),-1,mod)%mod

def crt(a,A,b,B):
    q=((b-a)*pow(A,-1,B))%B
    return a+A*q,A*B

def slope_failure(x):
    y=x
    odd=0
    maxbits=y.bit_length()
    for N in range(1,STEP_CAP+1):
        if y&1:
            odd+=1
            y=(3*y+1)//2
        else:
            y//=2
        maxbits=max(maxbits,y.bit_length())
        if maxbits>BIT_CAP:
            return {"status":"bit-cap","N":N,"max_bits":maxbits}
        gap=65*odd-41*N
        if gap<=0:
            return {"status":"slope-fail","N":N,"gap":gap,"odd":odd,"max_bits":maxbits}
    return {"status":"survives-cap","N":STEP_CAP,"gap":65*odd-41*STEP_CAP,
            "odd":odd,"max_bits":maxbits}

rows=[]
for r in range(1,29):
    if m_ref(r)-m_ref(r-1)-1 != 1:
        continue
    s=m_ref(r)-1
    T0=0
    while (1<<(s+1))*3**T0 <= HI:
        T0+=1
    T=T0-1
    base_mod=3**T
    lift_mod=3**(T+1)
    d,rho_lift=local_suffix(T,lift_mod)
    rho_base=rho_lift%base_mod
    b=(rho_base*pow(pow(2,d,base_mod),-1,base_mod))%base_mod
    assert b==global_terminal_residue(T)
    allowed=[]
    forbidden=[]
    for j in range(3):
        blift=b+j*base_mod
        qmod=((pow(2,d,lift_mod)*blift-rho_lift)%lift_mod)//base_mod
        rec={"lift":j,"root_mod_3T0":blift,"entry_mod3":qmod}
        if qmod:
            allowed.append(rec)
        else:
            forbidden.append(rec)
    assert len(allowed)==2 and len(forbidden)==1
    a=first_residue(s)
    A=1<<(s+1)
    candidates=[]
    for rec in allowed:
        x,mod=crt(a,A,rec["root_mod_3T0"],lift_mod)
        assert mod>HI
        item=dict(rec)
        item.update({"crt_residue":x,"in_window":LO<=x<HI,
                     "modulus_bits":mod.bit_length()})
        if item["in_window"]:
            val=v2(REF_D_ABS*x+RHO_REF)
            item["v2_ref_difference"]=val
            assert val==s
            item["trajectory"]=slope_failure(x)
        candidates.append(item)
    rows.append({"r":r,"s":s,"T0":T0,"T":T,"d":d,
                 "forbidden_lift":forbidden[0],"candidates":candidates})

assert len(rows)==16
print(json.dumps({"row":[n,u,n-u],"step_cap":STEP_CAP,"rows":rows},
                 indent=2,sort_keys=True))
