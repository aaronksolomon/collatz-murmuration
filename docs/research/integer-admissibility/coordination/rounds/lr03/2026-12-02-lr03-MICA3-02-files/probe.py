"""Preregistered finite boundary-to-native join probe. No all-word search."""
from __future__ import annotations
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, math, platform, time

HERE=Path(__file__).resolve().parent
START=time.monotonic()
COUNTS=Counter()
LIMIT_SECONDS=60
MAX_BOUNDARIES=50000
KAPPA=F(1,4)

def tick():
    if time.monotonic()-START>LIMIT_SECONDS:
        raise TimeoutError("Preregistered wall-time limit")

def enc(x):
    if isinstance(x,F): return str(x.numerator)+"/"+str(x.denominator)
    if isinstance(x,dict): return {str(k):enc(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [enc(v) for v in x]
    return x

def rad(a):
    result=1
    p=2
    while p*p<=a:
        tick()
        if a%p==0:
            result*=p
            while a%p==0:a//=p
        p=3 if p==2 else p+2
    if a>1:result*=a
    return result

def valuation(a,p):
    a=abs(a);v=0
    if not a:return None
    while a%p==0:a//=p;v+=1
    return v

rows=[]
u=0
for n in range(3,513):
    while 3**(u+1)<2**n:u+=1
    rows.append((F(3**u,2**n),n,u))
rows.sort()
rowthetas=[v[0] for v in rows]
passing=[]
status="complete"
try:
    for B in (1,3,5):
        for k in range(2,21):
            m=(2**k)*B-1
            for r in range(1,k+1):
                for J in range(1,2*k+9):
                    L=J-k+r
                    if L<=0:continue
                    denominator=2**L
                    target=3**r*B
                    floor=target//denominator
                    low=floor if floor%2 else floor-1
                    for A in (low,low+2):
                        if A<=0:continue
                        COUNTS["boundary_candidates"]+=1
                        if COUNTS["boundary_candidates"]>MAX_BOUNDARIES:
                            raise RuntimeError("Preregistered candidate limit")
                        tick()
                        h=k-r
                        x=2**J*A-1;z=3**J*A-1
                        y=3**r*2**h*B-1;e=2**L*A-target
                        if x<=m or m<=2 or e==0:continue
                        COUNTS["positive_boundary"]+=1
                        if m%3==0:continue
                        COUNTS["three_unit_minimum"]+=1
                        N=max(2**L*A,target)
                        if 72*(z+1)<m*m:continue
                        if F(2,3)**(J+r)>F(384,m):continue
                        if F(A*B*abs(e),N)>F(4*x,2**(J+k)):continue
                        COUNTS["static_source_bounds"]+=1
                        Cmax=(1+F(1,3*m))**3
                        Chead=F((x+1)*z,x*(z+1))
                        Ctail=F((m+1)*y,m*(y+1))
                        Cboundary=Chead*Ctail
                        if Cboundary>=Cmax:continue
                        COUNTS["positive_correction_slack"]+=1
                        lo=F(y,x)/Cmax
                        hi=F(y,x)/Cboundary
                        row_start=bisect_left(rowthetas,lo)
                        row_end=bisect_right(rowthetas,hi)
                        matches=[]
                        for theta,n,u in rows[row_start:row_end]:
                            ell=n-J-r;b=u-J-r
                            if ell<=0 or b<=0 or b>=ell:continue
                            COUNTS["coupled_row_trials"]+=1
                            C=F(y,x)/theta
                            g=1-theta
                            R=(F(y,x)-theta)/g
                            if not (KAPPA<=R<=2-KAPPA):continue
                            COUNTS["raw_band_rows"]+=1
                            CV=F(2**ell*m,3**b*z)
                            Cpre=F(2**(n-r)*m,3**(u-r)*x)
                            if CV<=1:continue
                            if Cpre-1-F(1,x)>F(8,m*m):continue
                            if CV-1>F(80,m*m):continue
                            if Cboundary>C or C>Cmax:continue
                            matches.append({"n":n,"u":u,"ell":ell,"b":b,
                                "theta":theta,"R":R,"C":C,"Cpre":Cpre,"CV":CV})
                        if matches:
                            matches.sort(key=lambda w:w["n"])
                            COUNTS["scalar_passing_boundary_tuples"]+=1
                            COUNTS["scalar_passing_rows"]+=len(matches)
                            passing.append({"B":B,"k":k,"r":r,"J":J,"L":L,
                              "A":A,"m":m,"x":x,"z":z,"y":y,"e":e,"N":N,
                              "Cmax":Cmax,"Chead":Chead,"Ctail":Ctail,
                              "row":matches[0],"passing_row_count":len(matches)})
except (TimeoutError,RuntimeError) as exc:
    status="limit_reached: "+str(exc)

passing.sort(key=lambda v:(v["m"],v["x"],v["J"],v["r"],v["B"]))
selected=passing[:16]
traces=[]
for case in selected:
    tick()
    A=case["A"]; B=case["B"]; J=case["J"]; k=case["k"]; r=case["r"]
    m=case["m"];x=case["x"];z=case["z"];row=case["row"]
    n=row["n"];u=row["u"];cut=n-r
    G=math.gcd(2**case["L"]*A,3**r*B)
    P=2**case["L"]*A//G;Q=3**r*B//G;E=case["e"]//G
    M=max(P,Q,abs(E));radical=rad(P*Q*abs(E))
    case["primitive"]={"G":G,"P":P,"Q":Q,"E":E,"M":M,"radical":radical,
        "unit_constant_radical_gate":radical**24<=M**23}
    H=2**(row["ell"]+k)*B-3**(row["b"]+J)*A
    case["H"]=H
    values=[x];bits=[];odds=0
    first={}
    for j in range(n):
        v=values[-1]
        if v<=2:break
        if j<cut and v<m:first.setdefault("below_prescribed_minimum",{"time":j,"state":v})
        if j<cut and v==m:first.setdefault("premature_prescribed_minimum",{"time":j,"state":v})
        if J<=j<cut and v%2 and F(v)<F(m*m,240):
            first.setdefault("middle_odd_source_floor",{"time":j,"state":v})
        bit=v%2;bits.append(str(bit));odds+=bit
        nxt=(3*v+1)//2 if bit else v//2
        values.append(nxt)
        Cprefix=F(2**(j+1)*nxt,3**odds*x)
        if j<cut:
            if Cprefix*case["Ctail"]>row["C"]:
                first.setdefault("prescribed_row_correction_budget",{"time_after_step":j+1,"source":v,"state":nxt})
            if Cprefix*case["Ctail"]>case["Cmax"]:
                first.setdefault("critical_correction_budget",{"time_after_step":j+1,"source":v,"state":nxt})
        if j+1==cut and nxt!=m:
            first.setdefault("middle_endpoint",{"time":cut,"state":nxt,"required":m})
    actual_n=len(bits);actual_u=sum(int(t) for t in bits)
    actual_theta=F(3**actual_u,2**actual_n)
    actual_C=F(values[-1],x)/actual_theta
    actual_R=(F(values[-1],x)-actual_theta)/(1-actual_theta) if actual_theta<1 else None
    actual_min=min((v for v in values[:-1] if v%2),default=None)
    success=(actual_n==n and actual_u==u and values[cut]==m
        and values[-1]==case["y"] and all(v>2 for v in values)
        and all(v>m for v in values[:cut])
        and actual_min==m and actual_C<=case["Cmax"])
    traces.append({"boundary":case,"states":values,"word":"".join(bits),
        "first_failures":first,"actual_n":actual_n,"actual_u":actual_u,
        "actual_theta":actual_theta,"actual_C":actual_C,"actual_R":actual_R,
        "actual_minimum_odd_source":actual_min,"complete_native_target":success,
        "stopped_at_or_below_two":values[-1]<=2})
    COUNTS["selected_continuations"]+=1
    COUNTS["native_target_successes"]+=int(success)

elapsed=time.monotonic()-START
summary={"status":status,"python":platform.python_version(),
 "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "elapsed_seconds":elapsed,"counts":dict(COUNTS),"selection_limit":16,
 "boundaries_with_radical_gate":sum(c["primitive"]["unit_constant_radical_gate"] for c in selected),
 "scope":"Finite fixed-cofactor/count-row probe. No asymptotic exclusion or native counterfamily."}
outputs={
 "summary.json":json.dumps(enc(summary),indent=2)+"\n",
 "boundary-candidates.jsonl":"".join(json.dumps(enc(c),sort_keys=True)+"\n" for c in selected),
 "traces.jsonl":"".join(json.dumps(enc(t),sort_keys=True)+"\n" for t in traces)}
assert sum(len(s.encode()) for s in outputs.values())<=5*1024*1024
for name,content in outputs.items():(HERE/name).write_text(content,encoding="utf-8")
print(json.dumps(summary,indent=2))

