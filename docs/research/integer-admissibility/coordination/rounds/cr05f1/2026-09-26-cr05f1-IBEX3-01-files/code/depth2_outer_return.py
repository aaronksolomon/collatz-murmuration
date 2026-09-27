#!/usr/bin/env python3
"""CR-05F1 IBEX3 exact depth-two outer-return audit.

Single row (65,41), H<=2. Standard library only.
This is an OUTER periodic-return comparison, not a new R1 definition.
"""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
from collections import defaultdict, deque
import argparse, json, sys, time, hashlib

N,U = 65,41
M = [(t*N)//U for t in range(U+1)]
A = [M[t+1]-M[t]-1 for t in range(U)]
D = 2**N - 3**U
RHO0 = sum(2**M[t]*3**(U-1-t) for t in range(U))
MMECH = Fraction(RHO0,D)
LAMBDA = Fraction(2**N,3**U)

def fracstr(x: Fraction) -> str:
    return str(x.numerator) if x.denominator==1 else f"{x.numerator}/{x.denominator}"
def v2(x:int)->int:
    e=0
    while x%2==0:
        x//=2; e+=1
    return e
def oddnext(x:int):
    y=3*x+1; e=v2(y); return y>>e,e
def odd_unit(x:int)->bool:
    return x>0 and x%2==1 and x%3!=0
def propagate_actual(x:int,h:int,t:int):
    nx,e=oddnext(x); return nx,h+1+A[t]-e,e
def ceil_frac(f:Fraction)->int:
    return -(-f.numerator//f.denominator)
def floor_frac(f:Fraction)->int:
    return f.numerator//f.denominator
def pred_ok(s:int,hr:int,tprev:int,hp:int)->bool:
    k=1+A[tprev]+hp-hr
    return k>=1 and (pow(2,k,9)*(s%9))%9 in (4,7)

def root_candidates(H:int,g:int):
    lo=ceil_frac(MMECH/Fraction(2**H,1)); hi=floor_frac(MMECH)
    out=[]
    for x in range(lo,hi+1):
        if x%4 != 3: continue
        num=2**(g+1)*x-1
        if num%3: continue
        T=num//3
        if odd_unit(T): out.append((x,T))
    return out

def first_rise(x:int,H:int):
    X=x
    for t in range(U-1):  # edge 40 closes to the root; it cannot be a positive rise
        nx,e=oddnext(X); expected=1+A[t]
        if e==expected:
            X=nx
            continue
        if t>=1 and A[t]==1 and e==1 and H>=1:
            return t,X
        return None
    return None

@lru_cache(None)
def profiles_cached(l:int,q:int,hl:int,hr:int,pins_items:tuple):
    pins=dict(pins_items)
    if q<l or hl<hr or pins.get(l,hl)!=hl or pins.get(q,hr)!=hr:
        return ()
    if q==l:
        return ((hl,),) if hl==hr else ()
    out=[]; seq=[hl]
    def rec(pos:int,prev:int):
        if pos==q:
            h=hr
            if h<=prev and pins.get(q,h)==h:
                out.append(tuple(seq+[h]))
            return
        choices=[pins[pos]] if pos in pins else range(prev,-1,-1)
        for h in choices:
            if 0<=h<=prev:
                seq.append(h); rec(pos+1,h); seq.pop()
    rec(l+1,hl)
    return tuple(out)

def endpoint_state(Xl:int,prof:tuple,l:int,q:int)->Fraction:
    v=Fraction(Xl,2**prof[0])
    for t in range(l,q):
        v=(3*v+Fraction(1,2**prof[t-l]))/2**(1+A[t])
    return v*2**prof[-1]

@lru_cache(None)
def envelope_groups(l:int,Xl:int,hl:int,q:int,hr:int,pins_items:tuple):
    profs=profiles_cached(l,q,hl,hr,pins_items)
    groups={}
    for prof in profs:
        hp=prof[-2]
        val=endpoint_state(Xl,prof,l,q)
        if hp not in groups:
            groups[hp]=[val,val,1]
        else:
            groups[hp][0]=min(groups[hp][0],val)
            groups[hp][1]=max(groups[hp][1],val)
            groups[hp][2]+=1
    return tuple((hp,v[0],v[1],v[2]) for hp,v in sorted(groups.items())),len(profs)

def state_upper_int(base:int,x:int)->int:
    bound=2**(base+1)*min(MMECH,LAMBDA*x)
    return (bound.numerator-1)//bound.denominator

def rise_successors(l,Xl,hl,q,hr,pins,x):
    pi=tuple(sorted((t,h) for t,h in pins.items() if l<=t<=q))
    groups,pc=envelope_groups(l,Xl,hl,q,hr,pi)
    if not groups: return [],pc,0
    glo=min(g[1] for g in groups); ghi=max(g[2] for g in groups)
    lo=max(3,ceil_frac(glo)); hi=min(state_upper_int(hr,x),floor_frac(ghi))
    s0=lo + ((3-lo)%4)
    out=[]; checked=0
    for s in range(s0,hi+1,4):
        if s%3==0: continue
        checked+=1
        chosen=[g for g in groups if pred_ok(s,hr,q-1,g[0])]
        if not chosen: continue
        mn=min(g[1] for g in chosen); mx=max(g[2] for g in chosen)
        if mn<=s<=mx: out.append(s)
    return out,pc,checked

def terminal_feasible(l,Xl,hl,T,ht,pins):
    q=U-1
    if l==q: return Xl==T and hl==ht,0,None
    pi=tuple(sorted((t,h) for t,h in pins.items() if l<=t<=q))
    groups,pc=envelope_groups(l,Xl,hl,q,ht,pi)
    chosen=[g for g in groups if pred_ok(T,ht,q-1,g[0])]
    if not chosen: return False,pc,None
    mn=min(g[1] for g in chosen); mx=max(g[2] for g in chosen)
    return mn<=T<=mx,pc,(mn,mx)

def all_paths(start,parents,node,limit=20000):
    memo={}
    def rec(v):
        if v==start: return [(start,)]
        if v in memo: return memo[v]
        out=[]
        for p in parents.get(v,()):
            for path in rec(p):
                out.append(path+(v,))
                if len(out)>limit: raise AssertionError("path limit")
        memo[v]=out
        return out
    return rec(node)

def search_one(H:int,g:int,x:int,depth2:bool):
    T=(2**(g+1)*x-1)//3
    fr=first_rise(x,H)
    empty={"returns":[],"nodes":0,"edges":0,"tested":0,"profiles":0,"first":None,"death":{}}
    if fr is None: return empty
    p0,r0=fr
    if not (odd_unit(r0) and r0%4==3 and r0 < 2*min(MMECH,LAMBDA*x)):
        out=dict(empty); out["first"]=[p0,r0]; out["death"]={"first_gate":1}; return out
    start=(p0,0,r0)
    qd=deque([start]); seen={start}; adj=defaultdict(list); parents=defaultdict(list)
    terminal=[]; tested=0; pcnt=0; death=defaultdict(int)
    terminal_info={}
    while qd:
        node=qd.popleft()
        p,b,r=node
        if not (p<=U-2 and A[p]==1 and 0<=b<H):
            death["geom"]+=1; continue
        Xl,e=oddnext(r)
        if e!=1:
            death["rise_e"]+=1; continue
        l=p+1; hl=b+1
        if l==U-1:
            if hl==g-1 and Xl==T:
                xr,hr,_=propagate_actual(Xl,hl,U-1)
                if xr==x and hr==0:
                    terminal.append(node); terminal_info[node]={"kind":"adjacent"}
            continue
        X1,h1,_=propagate_actual(Xl,hl,l)
        if not 0<=h1<=H:
            death["r1_height"]+=1; continue
        pins={l+1:h1}
        if depth2:
            X2,h2,_=propagate_actual(X1,h1,l+1)
            if l+1==U-1:
                if X2!=x or h2!=0:
                    death["depth2_wrap"]+=1; continue
            elif not 0<=h2<=H:
                death["depth2_height"]+=1; continue
            if l+2<=U-1: pins[l+2]=h2
        ok,pc,env=terminal_feasible(l,Xl,hl,T,g-1,pins)
        pcnt+=pc; tested+=1
        if ok:
            terminal.append(node)
            terminal_info[node]={"kind":"corridor","envelope":[fracstr(env[0]),fracstr(env[1])],"local_profiles":pc}
        if l<=U-2 and A[l]==1 and hl<H and Xl%4==3 and odd_unit(Xl):
            tested+=1
            if h1==hl+1:
                nxt=(l,hl,Xl); adj[node].append(nxt); parents[nxt].append(node)
                if nxt not in seen: seen.add(nxt); qd.append(nxt)
        for q in range(l+1,U-1):
            if A[q]!=1: continue
            for c in range(min(H-1,hl)+1):
                if q in pins and pins[q]!=c: continue
                succ,pc,chk=rise_successors(l,Xl,hl,q,c,pins,x)
                pcnt+=pc; tested+=chk
                for s in succ:
                    nxt=(q,c,s); adj[node].append(nxt); parents[nxt].append(node)
                    if nxt not in seen: seen.add(nxt); qd.append(nxt)
        assert len(seen)<=20000
        assert tested<=250000
        assert pcnt<=2000000
    returns=[]
    for node in terminal:
        for path in all_paths(start,parents,node):
            returns.append({
                "rises":[{"phase":p,"base":b,"state":r} for p,b,r in path],
                "terminal":terminal_info[node],
            })
    return {
        "returns":returns,"nodes":len(seen),"edges":sum(len(v) for v in adj.values()),
        "tested":tested,"profiles":pcnt,"first":[p0,r0],"death":dict(death),
    }

def survivor_atomic_check():
    H,g,x=2,1,703
    T=(4*x-1)//3
    X4=oddnext(2375)[0]
    X5,h5,e5=propagate_actual(X4,2,4)
    X6,h6,e6=propagate_actual(X5,h5,5)
    assert (X4,X5,h5,X6,h6)==(3563,5345,2,4009,2)
    pins=((5,2),(6,2))
    profs=profiles_cached(4,40,2,0,pins)
    allowed=[]
    hist_map={}
    for prof in profs:
        if not pred_ok(T,0,39,prof[-2]): continue
        val=endpoint_state(X4,prof,4,40)
        hist=tuple(prof.count(h) for h in (0,1,2))
        if hist in hist_map and hist_map[hist]!=prof:
            raise AssertionError("histogram not injective on monotone tail")
        hist_map[hist]=prof
        allowed.append((val,prof,hist))
    hits=[z for z in allowed if z[0]==T]
    X=X6; h=h6; forced=[]
    for t in (6,7,8):
        Xn,hn,e=propagate_actual(X,h,t)
        forced.append({"edge":t,"a":A[t],"state":X,"height":h,"valuation":e,
                       "next_state":Xn,"next_height":hn})
        X,h=Xn,hn
    assert forced[-1]["next_height"]==3
    return {
        "root":x,"terminal_gap":g,"terminal_state":T,
        "rise_path":[[1,0,1055],[3,1,2375]],
        "depth2_chain":{"phase4":[X4,2],"phase5":[X5,h5],"phase6":[X6,h6]},
        "tail_local_profiles":len(profs),"tail_PRE_allowed":len(allowed),
        "distinct_local_histograms":len(hist_map),
        "histogram_to_profile_injective":True,
        "deterministic_terminal_hits":len(hits),
        "forced_after_phase6":forced,
        "structural_conclusion":"Any fixed whole-record histogram makes the sole monotone tail support atomic; an atomic periodic source would be a deterministic zero, but its forced orbit reaches height 3 at phase 9.",
    }

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--output",required=True)
    args=ap.parse_args()
    t0=time.time()
    cw_before=search_one(2,2,383,False)
    cw_after=search_one(2,2,383,True)
    before_rise_sets=[[r["phase"] for r in rr["rises"]] for rr in cw_before["returns"]]
    assert [1,3,11] in before_rise_sets and [1,3,18] in before_rise_sets
    assert not cw_after["returns"]

    pairs=[]; returns=[]; totals={"root_terminal_pairs":0,"nodes":0,"edges":0,"tested_state_candidates":0,"local_profiles_evaluated":0}
    for H in (1,2):
        for g in range(1,H+2):
            for x,T in root_candidates(H,g):
                rr=search_one(H,g,x,True)
                totals["root_terminal_pairs"]+=1
                totals["nodes"]+=rr["nodes"]; totals["edges"]+=rr["edges"]
                totals["tested_state_candidates"]+=rr["tested"]; totals["local_profiles_evaluated"]+=rr["profiles"]
                entry={"H":H,"g":g,"root":x,"terminal":T,"first":rr["first"],"nodes":rr["nodes"],
                       "edges":rr["edges"],"returns":len(rr["returns"]),"death":rr["death"]}
                pairs.append(entry)
                for ret in rr["returns"]:
                    returns.append({"H":H,"g":g,"root":x,"terminal":T,**ret})
    assert totals["root_terminal_pairs"]<=1000
    assert totals["nodes"]<=20000
    assert totals["tested_state_candidates"]<=250000
    assert totals["local_profiles_evaluated"]<=2000000
    assert len(returns)==1
    assert returns[0]["H"]==2 and returns[0]["g"]==1 and returns[0]["root"]==703
    assert [r["phase"] for r in returns[0]["rises"]]==[1,3]

    atomic=survivor_atomic_check()
    assert atomic["deterministic_terminal_hits"]==0

    out={
        "status":"PASS",
        "scope":"IBEX-H2-P2-OUT/R0; row (65,41), H<=2; outer comparison, not full R1",
        "python":sys.version.split()[0],
        "row":[N,U],
        "D":D,
        "m_mech":fracstr(MMECH),
        "elapsed_seconds":time.time()-t0,
        "cw1_control":{
            "root":383,"g":2,
            "returns_without_depth2":before_rise_sets,
            "returns_with_depth2":len(cw_after["returns"]),
            "depth2_deaths":cw_after["death"],
        },
        "depth2_audit":{"totals":totals,"complete_returns":returns,"rootwise":pairs},
        "sole_survivor_analysis":atomic,
        "interpretation":{
            "outer_result":"Exactly one depth-two outer return survives in H<=2.",
            "full_fiber_result":"Its rise set is {1,3}; after phase 4 there is one monotone tail. Exact fixed histogram therefore makes every same-record support atomic.",
            "consequence":"No non-deterministic depth-two false admission exists in this finite sector; the sole outer return cannot lift to a deterministic zero and hence cannot lift to a full fixed-histogram periodic fiber.",
        }
    }
    data=json.dumps(out,indent=2,sort_keys=True)+"\n"
    with open(args.output,"w") as f: f.write(data)
    print(json.dumps({"status":"PASS","sha256":hashlib.sha256(data.encode()).hexdigest(),
                      "totals":totals,"returns":len(returns),"elapsed":out["elapsed_seconds"]},sort_keys=True))

if __name__=="__main__":
    main()
