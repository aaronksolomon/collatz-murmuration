#!/usr/bin/env python3
"""Two-case exact audit of analytically constructed O14-Q27 and Q27-P1."""
import json
import math
import platform
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parent
CONFIGS=[
 {"name":"Q27",
  "X":[7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17],
  "e":[1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2],
  "L":[0,0,1,1,2,2,2,2,2,3,3,3,2,2,3,2,3,3,2,3,3,4,5,2,1,1,0],
  "false":[1,6,15,18,22,25,26],
  "gaps":[-30,-84,-56,264,-130,30,6],
  "residuals":[60,336,112,-528,2080,-240,-24],
  "incoming_bad":[16,23]},
 {"name":"Q27-P1",
  "X":[7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,83,143,215,323,485,481,361,271,221,125,17],
  "e":[1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,1,1,1,1,4,2,2,1,3,3,2],
  "L":[0,0,1,1,2,2,2,2,2,3,3,3,2,2,3,2,3,4,4,5,5,3,3,2,3,1,0],
  "false":[1,6,15,16,20,23,24,25,26],
  "gaps":[-30,-84,342,-18,-390,186,-42,30,6],
  "residuals":[60,336,-684,36,6240,-372,336,-240,-24],
  "incoming_bad":[]}
]
log=(ROOT/"events.jsonl").open("w",encoding="utf-8")


def event(stage,**detail):
    line=json.dumps({"stage":stage,**detail},sort_keys=True)
    log.write(line+"\n")
    log.flush()
    print(line,flush=True)


def vp(value,p):
    if value==0:
        return "infinity"
    value=abs(value)
    k=0
    while value%p==0:
        value//=p
        k+=1
    return k


def affine_numerator(word):
    B=E=0
    for a in word:
        B=3*B+(1<<E)
        E+=a
    return B,E


def audit(config):
    X,e,expected_L=config["X"],config["e"],config["L"]
    event("case_start",name=config["name"])
    u,n=len(X),sum(e)
    assert u==27 and n==43 and len(e)==u and len(set(X))==u
    assert all(x>0 and x%2 and x%3 for x in X)
    Y=[]
    for x,a in zip(X,e):
        v=3*x+1
        assert vp(v,2)==a
        Y.append(v//(1<<a))
    assert math.prod(Y)==math.prod(X)
    assert sum(Y)==sum(X)
    true=[t for t in range(u) if Y[t]==X[(t+1)%u]]
    false=[t for t in range(u) if t not in true]
    assert false==config["false"] and len(true)==27-len(false)
    gaps=[Y[t]-X[(t+1)%u] for t in false]
    residuals=[(1<<e[t])*X[(t+1)%u]-3*X[t]-1 for t in false]
    assert gaps==config["gaps"]
    assert residuals==config["residuals"]
    incoming_bad=[t for t in range(u) if X[t]%3 != pow(2,-e[(t-1)%u],3)]
    assert incoming_bad==config["incoming_bad"]
    D=(1<<n)-3**u
    rho_mech=sum((1<<((t*n)//u))*3**(u-1-t) for t in range(u))
    assert D==1170495537221 and rho_mech==53749761723047
    M=Fraction(rho_mech,D)
    assert 45<M<46
    E=[0]
    for a in e:
        E.append(E[-1]+a)
    L=[(t*n)//u-E[t] for t in range(u+1)]
    assert L==expected_L+[0] and min(L)>=0
    scores=[u*E[t]-n*t for t in range(u)]
    assert scores[0]==max(scores) and scores.count(max(scores))==1
    cap_margins=[(1<<(L[t]+1))*rho_mech-D*X[t] for t in range(u)]
    assert min(cap_margins)>0 and D*X[0]<rho_mech
    assert X[0]==min(X)==7 and math.gcd(u,n)==math.gcd(*[a-1 for a in e])==1
    normalized=max(Fraction(X[t],1<<(L[t]+1)) for t in range(u))
    assert normalized==Fraction(593,16)
    event("integer_product_moment_caps_checked",name=config["name"],true_edges=len(true),false_edges=len(false))
    rho,total=affine_numerator(e)
    assert total==n
    rhos=[rho]
    for a in e:
        numerator=3*rhos[-1]+D
        assert numerator%(1<<a)==0
        rhos.append(numerator//(1<<a))
    assert rhos[-1]==rho
    rhos=rhos[:-1]
    assert all(0<rhos[t]<(1<<(L[t]+1))*rho_mech for t in range(u))
    endpoint=D*X[0]-rho
    assert endpoint!=0
    errors=[D*x-r for x,r in zip(X,rhos)]
    phase_records=[]
    past_steps=0
    for t in range(u):
        depth=1
        while (3**depth)*D<(1<<(L[t]+1))*rho_mech:
            depth+=1
        assert 1<=depth<u
        modulus=3**depth
        pin=(rhos[t]*pow(D,-1,modulus))%modulus
        past=[e[(t-depth+j)%u] for j in range(depth)]
        B,F=affine_numerator(past)
        past_steps+=depth
        past_pin=(B*pow(1<<F,-1,modulus))%modulus
        assert pin==past_pin
        phase_records.append({"phase":t,"X":X[t],"e":e[t],"Y":Y[t],"L":L[t],
             "reference_numerator_over_D":rhos[t],"integer_error_over_D":errors[t],
             "v2_error":vp(errors[t],2),"v3_error":vp(errors[t],3),
             "cap_margin_numerator":cap_margins[t],"depth":depth,
             "modulus":modulus,"physical_pin":pin,"past_pin":past_pin,
             "occupied":X[t]==pin,"pin_odd_positive":pin>0 and pin%2==1,
             "pin_under_cap":D*pin<(1<<(L[t]+1))*rho_mech})
    assert past_steps<=27*26
    depths=[r["depth"] for r in phase_records]
    assert all(depths[(t+1)%u]<=depths[t]+1 for t in range(u))
    out={"name":config["name"],"status":"complete_all_assertions_pass","python":platform.python_version(),
         "u":u,"n":n,"D":D,"rho_mech":rho_mech,"M":str(M),"rho":rho,
         "X":X,"e":e,"Y":Y,"prefix_E":E,"L":L,"product":str(math.prod(X)),
         "sum_X":sum(X),"sum_Y":sum(Y),"moment_defect":sum(Y)-sum(X),
         "root_endpoint_defect":endpoint,"root_strict_cap":True,"root_strict_minimum":True,
         "maximum_normalized_state":str(normalized),"true_edges":true,"false_edges":false,
         "unscaled_false_gaps":gaps,"scaled_false_residuals":residuals,
         "above_reference":sum(x>0 for x in errors),"below_reference":sum(x<0 for x in errors),
         "equal_reference":sum(x==0 for x in errors),"past_steps":past_steps,
         "occupied_phases":[r["phase"] for r in phase_records if r["occupied"]],
         "block_starts":sorted((t+1)%u for t in false),"phase_records":phase_records,
         "depth_one_incoming_failures":incoming_bad,
         "basin_pass":False,"least_cycle_period_claimed":False}
    event("case_complete",name=config["name"],status=out["status"],endpoint=endpoint,
          occupied_phases=out["occupied_phases"],above_reference=out["above_reference"],
          below_reference=out["below_reference"],past_steps=past_steps)
    return out


def main():
    event("start",python=platform.python_version(),cases=2)
    cases=[]
    for config in CONFIGS:
        cases.append(audit(config))
        (ROOT/"q27_exact_audit.json").write_text(json.dumps({"status":"partial" if len(cases)<2 else "complete_all_assertions_pass","cases":cases},indent=2,sort_keys=True)+"\n",encoding="utf-8")
    event("complete",status="complete_all_assertions_pass",cases=len(cases))


try:
    main()
except BaseException as exc:
    event("error",error_type=type(exc).__name__,error=str(exc))
    raise
finally:
    log.close()
