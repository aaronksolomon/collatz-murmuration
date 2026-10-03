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

def m_ref(t):
    return (19*t)//12

def v2(q):
    c=0
    while q and q%2==0:
        q//=2; c+=1
    return c

def terminal_residue(T):
    mod=3**T
    rho=0
    for t in range(u-T,u):
        mt=(n*t)//u
        rho=(rho + pow(2,mt,mod)*pow(3,u-1-t,mod))%mod
    return (rho*pow(pow(2,n,mod),-1,mod))%mod

def first_residue(s):
    mod=1<<(s+1)
    return ((1<<s)-RHO_REF)*pow(REF_D_ABS,-1,mod)%mod

def crt(a,A,b,B):
    q=((b-a)*pow(A,-1,B))%B
    x=a+A*q
    return x,A*B

def slope_failure(x):
    y=x; odd=0; maxbits=y.bit_length()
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
    T=0
    while (1<<(s+1))*3**T <= HI:
        T+=1
    A=1<<(s+1)
    B=3**T
    a=first_residue(s)
    b=terminal_residue(T)
    x,mod=crt(a,A,b,B)
    assert mod>HI
    rec={"r":r,"s":s,"T0":T,"modulus_bits":mod.bit_length(),
         "dyadic_residue":a,"ternary_residue":b,"crt_residue":x,
         "in_window":LO<=x<HI}
    if rec["in_window"]:
        val=v2(REF_D_ABS*x+RHO_REF)
        rec["v2_ref_difference"]=val
        assert val==s
        rec["trajectory"]=slope_failure(x)
    rows.append(rec)

assert len(rows)==16
print(json.dumps({"row":[n,u,n-u],"step_cap":STEP_CAP,"rows":rows},indent=2,sort_keys=True))
