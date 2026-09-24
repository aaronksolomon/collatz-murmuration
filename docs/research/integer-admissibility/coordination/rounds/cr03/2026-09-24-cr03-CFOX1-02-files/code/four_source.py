#!/usr/bin/env python3
"""Bounded four-source CR03-R0 construction. Floats select; integers certify."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import platform
import resource
import time

ROWS = ((65, 41), (485, 306), (24727, 15601))
DIVISORS = (32, 24, 20, 16)
COUNTS = {"recipes": 0, "candidate_pairs": 0, "corner_edges": 0,
          "common_edges": 0, "survivors": 0}
START = time.process_time()

def require(ok: bool, message: str) -> None:
    if not ok:
        raise ArithmeticError(message)

def limits() -> None:
    require(time.process_time()-START < 120, "CPU limit")
    require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 512*1024, "memory limit")
    require(COUNTS['candidate_pairs'] <= 1200, "pair limit")
    require(COUNTS['corner_edges']+COUNTS['common_edges'] <= 400000, "edge limit")

def digest(v: int) -> str:
    return hashlib.sha256(str(v).encode()).hexdigest()

def crt(a: int, m: int, b: int, n: int) -> int:
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n)

def near(value: F, residue: int, modulus: int) -> list[int]:
    k = (value-residue)//modulus
    return [residue+modulus*(k+i) for i in (0, 1, -1, 2, -2)]

def oddnext(x: int) -> int:
    require(x>0 and x%2==1, "OddNext input")
    z=3*x+1
    return z//(z & -z)

def v2(x: int) -> int:
    return (x & -x).bit_length()-1

def step(x: int) -> int:
    return (3*x+1)//2 if x%2 else x//2

def rho(L: list[int], m: list[int]) -> int:
    ans=0
    for t,h in enumerate(L):
        require(m[t]>=h, "negative one position")
        ans=3*ans+(1 << (m[t]-h))
    return ans

def profile(u: int, m: list[int], s: int, starts: list[int], d: int,
            b1: int, b2: int) -> list[int]:
    A1,A2,B1,B2=starts
    cut1,cut2=A1+b1*d,A2+b2*d
    cut3,cut4=B1+(1-b1)*d,B2+(1-b2)*d
    require(7<cut1<cut2<s<s+2<cut3<cut4<u-2, "drop ordering")
    L=[3]*u
    for t in range(7): L[t]=m[t]-t
    L[cut1:cut2]=[2]*(cut2-cut1)
    L[cut2:s+1]=[1]*(s+1-cut2)
    L[s+1]=2
    L[cut3:cut4]=[2]*(cut4-cut3)
    L[cut4:u-1]=[1]*(u-1-cut4)
    L[-1]=0
    return L

def choose_recipe(n: int,u: int,divisor: int) -> tuple[dict, list[list[int]],list[int],list[int]]:
    m=[t*n//u for t in range(u+1)]
    a=[m[t+1]-m[t]-1 for t in range(u)]
    require(m[:8]==[0,1,3,4,6,7,9,11], "initial pattern")
    s=next((t for t in range(u//2, min(u-10,9*u//16))
            if a[t-1:t+3]==[0,1,1,0]),None)
    require(s is not None, "middle 0110 missing")
    d=max(1,u//divisor)
    windows=[(10,u//4-d-10),(u//4+10,s-d-10),
             (s+10,3*u//4-d-10),(3*u//4+10,u-d-10)]
    require(all(lo<=hi for lo,hi in windows), "insufficient corridor space")
    pref=[0.0]
    for t in range(u):
        pref.append(pref[-1]+2.0**(m[t]-t*math.log2(3))/3)
    starts=[]
    for j,(lo,hi) in enumerate(windows):
        chooser=max if j in (0,3) else min
        starts.append(chooser(range(lo,hi+1),key=lambda t:pref[t+d]-pref[t]))
    rec={"n":n,"u":u,"s":s,"d":d,"divisor":divisor,"block_starts":starts}
    LL=[profile(u,m,s,starts,d,*b) for b in ((0,0),(1,0),(0,1),(1,1))]
    return rec,LL,m,a

def geometry(LL: list[list[int]],m: list[int],a:list[int]) -> tuple[list[int],list[int],dict]:
    u=len(a)
    refhist=Counter(LL[0])
    O=[t for t in range(u) if LL[0][(t+1)%u]-LL[0][t]==1]
    A=sorted({0,1,u-1}|set(O)|{(t+1)%u for t in O})
    require(len(O)==5 and refhist[0]==3 and max(refhist)==3, "record constants")
    for L in LL:
        require(Counter(L)==refhist, "histogram mismatch")
        require(L[0]==L[1]==L[-1]==0,"boundary heights")
        require(all(0<=L[(t+1)%u]<=L[t]+a[t] for t in range(u)),"legality")
        require([t for t in range(u) if L[(t+1)%u]-L[t]==1]==O,"rise-set mismatch")
        require(all(L[t]==LL[0][t] for t in A),"anchor mismatch")
        require(all(a[t]+L[t]-L[(t+1)%u]==0 for t in O),"observed 11")
        require(all(8>>LL[3][t] == (8>>LL[1][t])+(8>>LL[2][t])-(8>>LL[0][t]) for t in range(u)),"source rectangle")
    local=set(A)|{(t-1)%u for t in A}|{(t+1)%u for t in A}
    require(all(all(L[t]==LL[0][t] for L in LL) for t in local),"variable local neighbor")
    return O,A,{str(h):refhist[h] for h in sorted(refhist)}

def corner_states(L:list[int],N:int,D:int,a:list[int],keep:set[int])->dict[int,int]:
    out={}; cur=N; u=len(a)
    for t in range(u):
        if t in keep: out[t]=cur
        e=1+a[t]+L[t]-L[(t+1)%u]
        v=3*cur+D
        require(v % (1<<e)==0,"corner odd recurrence division")
        cur=v>>e
        COUNTS['corner_edges']+=1
        if t%2048==0: limits()
    require(cur==N,"corner closure")
    return out

def yslice(x:int,D:int,N:list[int],Z:list[int])->tuple[F,F]|None:
    dn1,dn2=N[1]-N[0],N[2]-N[0]
    dm1,dm2=Z[1]-Z[0],Z[2]-Z[0]
    w=D*x-N[0]; pts=[]
    for t1 in (F(0),F(1)):
        if dn2:
            t2=(w-dn1*t1)/dn2
            if 0<=t2<=1: pts.append((Z[0]+dm1*t1+dm2*t2)/D)
    for t2 in (F(0),F(1)):
        if dn1:
            t1=(w-dn2*t2)/dn1
            if 0<=t1<=1: pts.append((Z[0]+dm1*t1+dm2*t2)/D)
    return (min(pts),max(pts)) if pts else None

def coefficients(x:int,Y:int,D:int,N:list[int],Z:list[int])->tuple[F,F]:
    p,q=N[1]-N[0],N[2]-N[0]
    r,s=Z[1]-Z[0],Z[2]-Z[0]
    det=p*s-q*r
    require(det!=0,"zero moment determinant")
    xx,yy=D*x-N[0],D*Y-Z[0]
    return F(xx*s-q*yy,det),F(p*yy-xx*r,det)

def certify(rec:dict,LL:list[list[int]],m:list[int],a:list[int],O:list[int],A:list[int],
            N:list[int],state:list[dict[int,int]],x:int,Y:int,ts:tuple[F,F],D:int,
            mech:int,full:bool=False)->dict:
    u=len(a); t1,t2=ts
    require(0<t1<1 and 0<t2<1,"outside open source rectangle")
    den=math.lcm(t1.denominator,t2.denominator)
    c1=t1.numerator*(den//t1.denominator);c2=t2.numerator*(den//t2.denominator)
    cc=[den-c1-c2,c1,c2]
    def val(t:int)->int:
        z=sum(cc[k]*state[k][t] for k in range(3))
        require(z%(den*D)==0,f"noninteger local state {t}")
        return z//(den*D)
    local=sorted(set(A)|{(t-1)%u for t in A}|{(t+1)%u for t in A})
    X={t:val(t) for t in local}
    require(X[0]==x and X[rec['s']]==Y,"coordinate mismatch")
    require(all(v>0 and v%2 and v%3 for v in X.values()),"nonpositive/nonodd/nonunit local state")
    require(len({X[t] for t in A})==len(A),"anchor collision")
    require(len({oddnext(X[t]) for t in A})==len(A),"OddNext collision")
    end=[]
    for t in O:
        require(X[t]%2 and step(X[t])%2,"observed segment not 11")
        end.append(step(step(X[t])))
    require(len(set(end))==len(end),"T2 collision")
    for s0 in A:
        p=(s0-1)%u;h=LL[0][p];k=1+a[p]+h-LL[0][s0]
        require(k>=1 and (pow(2,k,9)*(X[s0]%9))%9 in (4,7),f"PRE {s0}")
        require((3*X[p]+1)==(1<<k)*X[s0],"predecessor state alignment")
        q=(s0+1)%u;e=v2(3*X[s0]+1)
        require(LL[0][s0]+1+a[s0]-e==LL[0][q],f"SUC height {s0}")
        require(oddnext(X[s0])==X[q],"SUC value")
    AA=sorted(set(A)|{(t+1)%u for t in A})
    V=sum(max(0,LL[0][AA[(j+1)%len(AA)]]-LL[0][p]) for j,p in enumerate(AA))
    require(V<=5,"joint rise")
    new=set(AA)-set(A); C=Counter(LL[0]);old=Counter(LL[0][t] for t in A)
    require(all(sum(LL[0][t]==h for t in new)<=C[h]-old[h] for h in C),"new histogram")
    require(x%4==3 and (4*x-1)%3==0,"PS pins")
    alpha=3**u;lower=alpha+(1<<(rec['n']-2))-3*(1<<(u-1))
    require(lower<=D*x<=mech,"PS hull")
    loss=mech-D*x
    require(12*loss>(u-3)*alpha and 9*loss>5*alpha,"root-loss gate")
    require(3<=5<=u-3 and 5<=rec['n']-u-1,"metadata rise")
    # c0=3 implies RR-CAR.11 for ell0>=1; each distinct-prefix subset has N=1.
    if full:
        cur=N[:3];w0=None;prevW=None;prevys=None
        for t in range(u+1):
            tt=t%u
            W=sum(cc[k]*(8>>LL[k][tt])*cur[k] for k in range(3))
            ys=sum(cc[k]*(8>>LL[k][tt]) for k in range(3))
            require(ys>0 and W>0,"source/Green positivity")
            if t==0:w0=W
            else:
                require((1<<(1+a[t-1]))*W-3*prevW==D*prevys,"common Green equation")
                COUNTS['common_edges']+=1
            prevW,prevys=W,ys
            if t==u:break
            for k in range(3):
                e=1+a[t]+LL[k][t]-LL[k][(t+1)%u]
                cur[k]=(3*cur[k]+D)>>e
            if t%2048==0:limits()
        require(W==w0,"common closure")
    return {"root":x,"interior_state":Y,"tau_approx":[float(t1),float(t2)],
            "tau_recipe":"solve the two integer moment equations; see code and proof",
            "tau_denominator_bits":[t1.denominator.bit_length(),t2.denominator.bit_length()],
            "anchor_states":{str(t):X[t] for t in A},"original_anchors":A,"rise_set":O,
            "local_states":{str(t):X[t] for t in local},"observed_endpoints":end,
            "checks":"same-record corners; PS; metadata; all original anchors and actual segments; PRE support; SUC source and shared inventories; both injections"}

def main()->None:
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    log=args.out/'progress.jsonl';records=[]
    def save(event:dict)->None:
        with log.open('a') as f:f.write(json.dumps(event,sort_keys=True)+'\n')
        print(json.dumps(event,sort_keys=True),flush=True)
        payload={"status":"running","rows":records,"counters":COUNTS,"cpu_seconds":time.process_time()-START}
        (args.out/'receipt.json').write_text(json.dumps(payload,indent=2)+'\n')
    rootclasses=[crt(127,512,b,27) for b in range(27)
                 if (32*b-11)%9==0 and (32*b-11)%27!=0]
    midclasses=[crt(15,16,b,9) for b in (2,8)]
    for n,u in ROWS:
        row={"n":n,"u":u,"recipes":[]};records.append(row);found=False
        D=(1<<n)-3**u
        for div in DIVISORS:
            COUNTS['recipes']+=1;limits()
            try:rec,LL,m,a=choose_recipe(n,u,div)
            except ArithmeticError as exc:
                row['recipes'].append({"divisor":div,"status":"geometry-ineligible","first_clause":str(exc)})
                save({"row":[n,u],"divisor":div,"status":"geometry-ineligible","first_clause":str(exc)});continue
            O,A,hist=geometry(LL,m,a)
            N=[rho(L,m) for L in LL];mech=rho([0]*u,m)
            keep=set(A)|{(t-1)%u for t in A}|{(t+1)%u for t in A}
            state=[corner_states(L,nn,D,a,keep) for L,nn in zip(LL,N)]
            Z=[st[rec['s']] for st in state]
            require(N[3]==N[1]+N[2]-N[0] and Z[3]==Z[1]+Z[2]-Z[0],"moment rectangle")
            det=(N[1]-N[0])*(Z[2]-Z[0])-(N[2]-N[0])*(Z[1]-Z[0])
            info={**rec,"histogram":hist,"R":5,"H":3,"g":1,"ell":2,"K":min(u,13),"M":5,
                  "root_span_approx":float(F(max(N)-min(N),D)),
                  "root_changes_approx":[float(F(N[j]-N[0],D)) for j in (1,2)],
                  "moment_determinant_nonzero":bool(det),"status":"no-selected-lattice-witness","failures":[]}
            row['recipes'].append(info)
            center=F(N[1]+N[2],2*D)
            if not det:
                info['first_clause']='zero moment determinant';save(info);continue
            xs=sorted(set(xx for r in rootclasses for xx in near(center,r,512*27)))
            maxwidth=0.0
            for x in xs:
                interval=yslice(x,D,N,Z)
                if interval is None:continue
                lo,hi=interval;maxwidth=max(maxwidth,float(hi-lo));mid=(lo+hi)/2
                YY=sorted(set(yy for r in midclasses for yy in near(mid,r,16*9) if lo<yy<hi))
                for Y in YY:
                    COUNTS['candidate_pairs']+=1;limits()
                    ts=coefficients(x,Y,D,N,Z)
                    try:cert=certify(rec,LL,m,a,O,A,N,state,x,Y,ts,D,mech)
                    except ArithmeticError as exc:
                        info['failures'].append({"x":x,"Y":Y,"first_clause":str(exc)});continue
                    cert=certify(rec,LL,m,a,O,A,N,state,x,Y,ts,D,mech,full=True)
                    info['status']='exact-CR03-R0-witness';info['certificate']=cert
                    info['source_numerator_bits']=[v.bit_length() for v in N]
                    info['source_numerator_sha256']=[digest(v) for v in N]
                    COUNTS['survivors']+=1;found=True;break
                if found:break
            info['selected_max_vertical_width_approx']=maxwidth
            save({k:v for k,v in info.items() if k not in ('source_numerator_sha256','certificate')})
            if found:
                save({"row":[n,u],"root":info['certificate']['root'],"interior_state":info['certificate']['interior_state'],"status":"survivor"});break
        row['status']='witness' if found else 'no-witness-in-registered-recipes'
    payload={"status":"completed","rows":records,"counters":COUNTS.copy(),
             "cpu_seconds":time.process_time()-START,"peak_rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
             "python":platform.python_version(),"root_crt":{"modulus":13824,"residues":rootclasses},
             "interior_crt":{"modulus":144,"residues":midclasses}}
    (args.out/'receipt.json').write_text(json.dumps(payload,indent=2)+'\n')
    saveevent={"status":"completed","counters":COUNTS,"cpu_seconds":payload['cpu_seconds']}
    with log.open('a') as f:f.write(json.dumps(saveevent)+'\n')
    print(json.dumps(saveevent),flush=True)

if __name__=='__main__':
    import sys
    if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
    main()
