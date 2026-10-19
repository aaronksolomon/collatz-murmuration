#!/usr/bin/env python3
"""CR15 RAVEN15/07: preregistered bounded native/distinctness scalar comparison."""
import json
from fractions import Fraction
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix

MS = (5, 6, 7)
MAX_CASES = 8
MAX_PAIRS = 5000
MAX_V_PER_WORD = 200
LIMIT_SECONDS = 5.0

def population(m, E):
    u, n = m + 1, m + E
    D = 2**n - 3**u
    if not (u < n < 2*u and D > 0):
        return None
    floor = [n*t//u for t in range(u+1)]
    pref = list(range(m+1)) + [n]
    height = [floor[t]-pref[t] for t in range(u+1)]
    if min(height) < 0 or height[-1] != 0:
        return None
    rho = sum((2**floor[t])*3**(u-1-t) for t in range(u))
    caps_num = [2**(height[t]+1)*rho for t in range(u+1)]
    opts = []
    for i in range(m):
        maxr = (caps_num[i]-1)//D
        vals = [r for r in range(3, maxr+1, 4)
                if r*D < caps_num[i] and (3*r+1)*D < 2*caps_num[i+1]]
        opts.append(vals)
    maxv = (caps_num[m]-1)//D
    v_candidates = [v for v in range(1,maxv+1,2)
                    if (3*v+1) % (2**(E+1)) == 2**E
                    and v*D < caps_num[m]]
    return dict(m=m,E=E,u=u,n=n,D=D,rho=rho,height=height,
                opts=opts,v_candidates=v_candidates[:MAX_V_PER_WORD],
                v_total=len(v_candidates),
                truncated_v=len(v_candidates)>MAX_V_PER_WORD)

def one_solve(pop, v, distinct):
    m,E = pop["m"],pop["E"]
    opts = pop["opts"]
    z = (3*v+1)//(2**E)
    S = 2*(v-z)-m
    pairs=[(i,r) for i,vals in enumerate(opts) for r in vals]
    if any(not a for a in opts): return dict(status="empty_phase",sum=S)
    if len(pairs)>MAX_PAIRS: return dict(status="too_many_pairs",pairs=len(pairs),sum=S)
    N=len(pairs)
    rr,cc,dd=[],[],[]
    for j,(i,r) in enumerate(pairs):
        rr += [i,m]; cc += [j,j]; dd += [1.0,float(r)]
    lo=[1.]*m+[float(S)]; hi=[1.]*m+[float(S)]
    if distinct:
        keys=sorted(set(r for i,r in pairs))
        rank={r:j for j,r in enumerate(keys)}
        for j,(i,r) in enumerate(pairs):
            rr.append(m+1+rank[r]); cc.append(j); dd.append(1.)
        lo += [-np.inf]*len(keys); hi += [1.]*len(keys)
    A=coo_matrix((dd,(rr,cc)),shape=(len(lo),N)).tocsr()
    c=np.array([np.log((3*r+1)/(2*r)) for i,r in pairs],dtype=float)
    res=milp(c=c,integrality=np.ones(N),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,lo,hi),
             options={"time_limit":LIMIT_SECONDS,"mip_rel_gap":0.0,"node_limit":30000})
    out=dict(status=int(res.status),sum=S,pairs=N)
    if res.x is None: return out
    selected=[(i,r) for j,(i,r) in enumerate(pairs) if res.x[j]>.5]
    selected.sort()
    if len(selected)!=m or sorted(i for i,r in selected)!=list(range(m)):
        out["validation"]="bad_phase_selection";return out
    starts=[r for i,r in selected]
    if sum(starts)!=S or (distinct and len(set(starts))!=m):
        out["validation"]="bad_exact_sum_or_distinctness";return out
    ratio=Fraction(3*v+1,(2**E)*v)
    for r in starts:ratio*=Fraction(3*r+1,2*r)
    out.update(starts=starts,ratio_num=ratio.numerator,
               ratio_den=ratio.denominator,
               ratio_sign=("below" if ratio<1 else "above" if ratio>1 else "equal"),
               verified_native=True)
    return out

words=[]
for m in MS:
    for E in range(2,m+2):
        p=population(m,E)
        if p:words.append(p)
cases=sorted(((v,p) for p in words for v in p["v_candidates"]),
             key=lambda vp:(vp[0],vp[1]["m"],vp[1]["E"]))[:MAX_CASES]
summary=[]
for v,p in cases:
    base=one_solve(p,v,False)
    other=one_solve(p,v,True) if base.get("status")==0 else {"status":"skipped"}
    summary.append(dict(word=f"1^{p['m']},{p['E']}",u=p["u"],n=p["n"],
                        D=p["D"],v=v,contract_terminal=(3*v+1)//2**p["E"],
                        phase_candidate_counts=[len(o) for o in p["opts"]],
                        baseline=base,distinct=other))
print(json.dumps(dict(word_inventory=[dict(m=p["m"],E=p["E"],u=p["u"],n=p["n"],
                                 D=p["D"],v_total=p["v_total"],
                                 truncated_v=p["truncated_v"]) for p in words],
                      cases=summary),indent=2))
