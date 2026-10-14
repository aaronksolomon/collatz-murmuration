#!/usr/bin/env python3
"""RAVEN14/33: preregistered finite panel on u=7..256; exact arithmetic."""
from fractions import Fraction
from pathlib import Path
from math import gcd, prod
import json

def rho(e):
    power=0;out=0
    for i,v in enumerate(e):
        out+=(1<<power)*3**(len(e)-i-1);power+=v
    return out

def prefix_min(m,t):
    states={0:(0,(0,))}
    for i in range(t):
        omega=m[i+1]-m[i]
        nxt={}
        for h,(cost,path) in states.items():
            term=(1<<(m[i]-h))*3**(t-i-1)
            for h2 in range(3):
                e=omega-(h2-h)
                if e not in (1,2):continue
                candidate=(cost+term,path+(h2,))
                if h2 not in nxt or candidate[0]<nxt[h2][0]:
                    nxt[h2]=candidate
        states=nxt
    return states[0]

def propagate(x,e):
    r=[x]
    for v in e:r.append((3*r[-1]+1)/(1<<v))
    return r

def fraction(x):
    return [x.numerator,x.denominator]

def control(u,n,t,m,Lp,da,db):
    L=list(Lp)+[0]*(u-t)
    e=[m[i+1]-m[i]-(L[i+1]-L[i]) for i in range(u)]
    assert set(e).issubset({1,2}) and L[t]==L[u]==0
    a=Fraction(rho(e[:t]),da)
    b=Fraction(rho(e[t:]),db)
    left=propagate(a,e[:t]);right=propagate(b,e[t:])
    assert left[-1]==a and right[-1]==b
    x=left[:-1]+right[:-1]
    z=[(3*x[i]+1)/(1<<e[i]) for i in range(u)]
    assert sum(x)==sum(z) and prod(x)==prod(z)
    M=Fraction(rho([m[i+1]-m[i] for i in range(u)]),(1<<n)-3**u)
    U=[(1<<(v+1))*M for v in L[:-1]]
    return dict(row=[u,n,t], e=e,L=L,starts=[fraction(a),fraction(b)],
                root_is_min=(a==min(x)),min_phase=x.index(min(x)),
                caps_ok=all(0<x[i]<U[i] for i in range(u)),
                root_below_M=a<M, integer_states=all(v.denominator==1 for v in x),
                first_seam_false=z[t-1]!=x[t],second_seam_false=z[-1]!=x[0],
                max_cap_ratio=fraction(max(x[i]/U[i] for i in range(u))))

def main():
    eligible_rows=0;cuts=0;nonpos_generic=[];nonpos_binary=[]
    count_per_row=[];examples=[]
    for u in range(7,257):
        n=(3**u).bit_length()
        if n>=2*u or gcd(u,n)!=1:continue
        if not ((1<<(u*n))<64*(3**(u*u))):continue
        eligible_rows+=1
        m=[(i*n)//u for i in range(u+1)]
        row_cuts=0
        for t in range(1,u):
            E=m[t]
            da=(1<<E)-3**t
            if da<=0:continue
            db=(1<<(n-E))-3**(u-t)
            assert db>0
            row_cuts+=1;cuts+=1
            suffix=[m[i+1]-m[i] for i in range(t,u)]
            bmax=rho(suffix)
            G=db*(3**t-2**t)-da*bmax
            if G<=0:nonpos_generic.append(dict(u=u,n=n,t=t,G=G))
            amin,Lpath=prefix_min(m,t)
            H=db*amin-da*bmax
            if H<=0:
                nonpos_binary.append(dict(u=u,n=n,t=t,H=H,G=G,
                        prefix_min=amin,da=da,db=db,suffix_max=bmax))
                if len(examples)<5:
                    examples.append(control(u,n,t,m,Lpath,da,db))
        if row_cuts:count_per_row.append([u,n,row_cuts])
    result=dict(panel_u=[7,256],eligible_rows=eligible_rows,exceptional_cuts=cuts,
            rows_with_cuts=count_per_row,
            generic_bound_nonpositive_count=len(nonpos_generic),
            generic_bound_nonpositive_first=nonpos_generic[:30],
            binary_optimized_nonpositive_count=len(nonpos_binary),
            binary_optimized_nonpositive_first=nonpos_binary[:30],
            reconstructed_first_five=examples,
            method="exact nearcritical row and prefix DP, no random enumeration")
    Path(__file__).with_name("results.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print("rows",eligible_rows,"exceptional cuts",cuts)
    print("generic G<=0",len(nonpos_generic),"height2 H<=0",len(nonpos_binary))
    for r in examples:
        print("candidate",r["row"],"root-min",r["root_is_min"],
              "caps",r["caps_ok"],"ordinary",r["integer_states"])
if __name__=="__main__":
    main()
