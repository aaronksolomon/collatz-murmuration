#!/usr/bin/env python3
"""RAVEN14/32: preregistered exact DP for one rooted 22/35 split."""
from fractions import Fraction
from pathlib import Path
import json, math

u,n,t=22,35,17
m=[i*n//u for i in range(u+1)]
omegas=[m[i+1]-m[i] for i in range(u)]
D=(1<<n)-3**u
DA=(1<<m[t])-3**t
DB=(1<<(n-m[t]))-3**(u-t)
assert D>0 and DA>0 and DB>0 and math.gcd(u,n)==1
def rho(e):
    p=0;r=0
    for i,v in enumerate(e):
        r+=(1<<p)*3**(len(e)-1-i);p+=v
    return r
def path(upto, heightcap):
    # DP: (min-rho, max-rho, count, min-prefix-L, max-prefix-L)
    dp={0:(0,0,1,(0,),(0,))}
    for i in range(upto):
        nd={}
        for h,(lo,hi,count,lmin,lmax) in dp.items():
            term=(1<<(m[i]-h))*3**(upto-1-i)
            for nh in range(h+omegas[i]-1,-1,-1):
                if heightcap is not None and nh>heightcap:continue
                e=omegas[i]-(nh-h)
                if heightcap is not None and e not in (1,2):continue
                if nh<0 or e<1:continue
                c0,c1,c2,sl,sh=nd.get(nh,(None,None,0,(),()))
                a=lo+term
                b=hi+term
                nd[nh]=(a if c0 is None or a<c0 else c0,
                        b if c1 is None or b>c1 else c1,
                        c2+count,
                        lmin+(nh,) if c0 is None or a<c0 else sl,
                        lmax+(nh,) if c1 is None or b>c1 else sh)
        dp=nd
    lo,hi,count,lmin,lmax=dp[0]
    return dict(minimum_numerator=lo,maximum_numerator=hi,legal_count=count,
                minimum_height=list(lmin),maximum_height=list(lmax),
                minimum_root=[lo,DA], maximum_root=[hi,DA])

def propagate(r,e):
    xs=[r]
    for x in e: xs.append((3*xs[-1]+1)/(1<<x))
    return xs
def report_split(Lprefix):
    L=Lprefix+[0]*(u-t)
    e=[omegas[i]-(L[i+1]-L[i]) for i in range(u)]
    assert all(x>=1 for x in e) and sum(e)==n
    first=e[:t];last=e[t:]
    r=Fraction(rho(first),DA)
    v=Fraction(rho(last),DB)
    x=propagate(r,first)[:-1]+propagate(v,last)[:-1]
    assert propagate(r,first)[-1]==r
    assert propagate(v,last)[-1]==v
    outs=[(3*x[i]+1)/(1<<e[i]) for i in range(u)]
    assert sum(x)==sum(outs) and math.prod(x)==math.prod(outs)
    M=Fraction(rho(omegas),D)
    cap=[(1<<(h+1))*M for h in L[:-1]]
    tofr=lambda z:[z.numerator,z.denominator]
    return dict(heights=L,exponents=e,root=tofr(r),suffix_root=tofr(v),
       numerical_minimum_at_root=(r==min(x)), x0_leq_suffix=(r<=v),
       full_caps_ok=all(x[i]<cap[i] for i in range(u)),
       original_root_below_M=(r<M),
       min_phase=x.index(min(x)), min_value=tofr(min(x)),
       maximum_cap_ratio=tofr(max(x[i]/cap[i] for i in range(u))),
       ordinary_integer_states=all(z.denominator==1 for z in x))

a=path(t,2)
b=path(t,None)
for q in (a,b):
    for tag in ("minimum","maximum"):
        L=q[tag+"_height"]
        e=[omegas[i]-(L[i+1]-L[i]) for i in range(t)]
        assert rho(e)==q[tag+"_numerator"]
rB=Fraction(rho(omegas[t:]),DB)
assert rB==Fraction(319,13)
def verdict(z):
    return Fraction(z["minimum_numerator"],DA)<=rB
data=dict(row=[u,n,t],DA=DA,DB=DB,suffix_root=[rB.numerator,rB.denominator],
          height_two=a,all_nonnegative_heights=b,
          minimum_height_two_split=report_split(a["minimum_height"]),
          minimum_unrestricted_split=report_split(b["minimum_height"]),
          minroot_leq_suffix_height_two=verdict(a),
          minroot_leq_suffix_all_heights=verdict(b))
Path(__file__).with_name("results.json").write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
print("height2 count",a["legal_count"],"min prefix",a["minimum_root"],
      "r<=suffix",data["minroot_leq_suffix_height_two"])
print("all heights count",b["legal_count"],"min prefix",b["minimum_root"],
      "r<=suffix",data["minroot_leq_suffix_all_heights"])
for key in ("minimum_height_two_split","minimum_unrestricted_split"):
 q=data[key]
 print(key,"root smallest",q["numerical_minimum_at_root"],"caps",q["full_caps_ok"],
       "Lmax",max(q["heights"]),"root",q["root"])
