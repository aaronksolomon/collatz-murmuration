#!/usr/bin/env python3
"""Standalone exact frozen-R1 verifier for CW1-R0.

Imports no discovery module. Input is only the explicit three profiles,
weights and original record/tuple. Also enumerates the full seven-profile
record for deterministic realization, and reports the omitted S2 cap.
"""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path
import platform
from zoneinfo import ZoneInfo


def check(condition, name, ledger):
    if not condition:
        raise AssertionError(name)
    ledger.append(name)

def valuation_two(n):
    if n <= 0:
        raise ValueError('positive argument required')
    count=0
    while n%2==0:
        count+=1;n//=2
    return count

def odd_unit(x):
    return isinstance(x,int) and x>0 and math.gcd(x,6)==1

def horizon(threshold):
    h=1
    while Q(2**h)<threshold:
        h+=1
    return h

def entropy_comparison(N,d,R):
    """Exact N <= (2d+1)*2^(d*EditEnt(R/N))."""
    if 3*R >= N:
        return N <= (2*d+1)*3**d
    quotient=Q(N**N, R**(2*R)*(N-2*R)**(N-2*R))
    return Q(N,2*d+1)**N <= quotient**d

def physical_word(L,a):
    word=[];positions=[];effective=[]
    u=len(L)
    for t,h in enumerate(L):
        zeros=a[t]+h-L[(t+1)%u]
        assert zeros>=0
        positions.append(len(word));word.append(1);effective.append(h)
        for k in range(1,zeros+1):
            word.append(0);effective.append(h+1-k)
    return word,positions,effective

def make_profile(k,u=41):
    return [0 if t<2 else 2 if (4<=t<=3+k or 12<=t<=25-k) else 1 for t in range(u)]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--candidate',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();c=json.loads(args.candidate.read_text());ledger=[]
    n,u=c['row'];x=c['root'];g=c['terminal_gap'];hist=c['histogram'];R=len(c['rise_positions']);H=len(hist)-1
    a=[((t+1)*n//u)-(t*n//u)-1 for t in range(u)]
    m=[t*n//u for t in range(u+1)];D=2**n-3**u
    states={int(t):v for t,v in c['anchor_states'].items()};heights={int(t):v for t,v in c['anchor_heights'].items()}
    A=sorted(states);O=c['rise_positions'];atoms=c['profiles'];weights=[Q(v) for v in c['weights']]
    check((n,u)==(65,41) and 0<n-u<u and math.gcd(n,u)==1 and D>1,'positive coprime core',ledger)
    check(H==2 and g==2 and hist==[2,25,14] and R==3,'record parameters',ledger)
    check(A==sorted({0,1,u-1}|set(O)|{t+1 for t in O}) and len(A)<=min(u,2*R+3),'exact all-rise selector and budgets',ledger)
    check(all(v>0 for v in weights) and sum(weights)==1,'positive one-distribution weights',ledger)
    check(heights[0]==heights[1]==0 and heights[u-1]==g-1,'original boundary heights',ledger)
    # Exact FULL geometric carrier: monotone 2-to-1 corridors at 4..11 and
    # 12..40. Counts force k+(14-k)=14, with k=1..7, and no other choices.
    full=[make_profile(k) for k in range(1,8)]
    projections=[{L[t] for L in full} for t in range(u)]
    atom_info=[];rho_values=[]
    for j,L in enumerate(atoms):
        check(L in full and [L.count(h) for h in range(H+1)]==hist,f'atom {j}: complete-record membership and histogram',ledger)
        check(all(L[(t+1)%u]<=L[t]+a[t] for t in range(u)),f'atom {j}: legality',ledger)
        check([t for t in range(u) if L[(t+1)%u]>L[t]]==O,f'atom {j}: exact complete rise set',ledger)
        check(all(L[t]==heights[t] for t in A),f'atom {j}: original anchors',ledger)
        word,pos,eff=physical_word(L,a)
        check(len(word)==n and sum(word)==u and pos==[m[t]-L[t] for t in range(u)],f'atom {j}: exact physical dictionary',ledger)
        check(word[:2]==[1,1] and word[-g-1:]==[1]+[0]*g,f'atom {j}: head and terminal word',ledger)
        for t in O:
            check([word[(pos[t]+i)%n] for i in range(2)]==[1,1],f'atom {j}: observed 11 at {t}',ledger)
            check(m[t+2]-L[t+2]>=pos[t]+2,f'atom {j}: next-odd cap at {t}',ledger)
        rho=sum(2**p * 3**(u-1-t) for t,p in enumerate(pos));rho_values.append(rho)
        atom_info.append(dict(k=L[4:11].count(2),rho=str(rho),root=str(Q(rho,D)),
                              change=sum(L[(t+1)%u]!=L[t] for t in range(u)),
                              low_physical=[sum(h<=level for h in eff) for level in range(H+1)]))
    # Independent response reconstruction: form root from physical numerators,
    # then use the forward mechanical recurrence, not the discovery Green code.
    check(sum(w*Q(r,D) for w,r in zip(weights,rho_values))==x,'exact periodic root from weighted physical numerators',ledger)
    y=[sum(w*Q(1,2**L[t]) for w,L in zip(weights,atoms)) for t in range(u)]
    v=[Q(x)]
    for t in range(u):v.append((3*v[-1]+y[t])/2**(1+a[t]))
    check(v[-1]==x,'periodic Green return',ledger)
    check(all(2**heights[t]*v[t]==states[t] for t in A),'entire original tuple from one Green source',ledger)
    check(all(odd_unit(s) for s in states.values()) and len(set(states.values()))==len(A),'positive odd-unit distinct anchors',ledger)
    check(states[1]==(3*x+1)//2 and states[u-1]==(2**(g+1)*x-1)//3,'head/tail state pins',ledger)
    # Exact original PS hull and root pins.
    vv=u-3;bb=n-g-3;cg=5*3**(u-2)+2**(n-g-1)
    pplus=[min(m[i+2]-2,bb-vv+i) for i in range(vv)]
    low=cg+12*(3**vv-2**vv);high=cg+12*sum(2**pplus[i]*3**(vv-1-i) for i in range(vv))
    check(low<=D*x<=high and x%4==3 and (2**(g+1)*x)%3==1,'RR-CAR.7 exact candidate window',ledger)
    # Frozen original first-generation filters, computed from full carrier.
    allowed=[set(s) for s in projections];next_states=[];pred={};pred_h={}
    for t in A:
        s=states[t];pr=(t-1)%u
        allowed[pr]={h for h in allowed[pr] if (e:=1+a[pr]+h-heights[t])>=1 and (2**e*s)%9 in (4,7)}
        e=valuation_two(3*s+1);j=(t+1)%u;h=heights[t]+1+a[t]-e;sn=(3*s+1)//2**e
        check(h>=0 and y[j]==Q(1,2**h) and 2**h*v[j]==sn,f'original SUC at {t}',ledger)
        if j in A:check(heights[j]==h and states[j]==sn,f'anchored successor agreement at {t}',ledger)
        allowed[j]&={h};pred[j]=sn;pred_h[j]=h;next_states.append(sn)
    check(all(all(L[t] in allowed[t] for t in range(u)) for L in atoms),'ONE jointly PRE/SUC-conditioned support',ledger)
    check(len(set(next_states))==len(next_states),'OddNext injection on original inventory',ledger)
    endpoints=[(9*states[t]+5)//4 for t in O]
    check(all(states[t]%4==3 for t in O) and len(set(endpoints))==len(O),'actual observed cylinders and endpoint injection',ledger)
    # Original capped-source and rise geometry, including explicit merged tests.
    def E(p,q):return sum(a[t%u] for t in range(p,q))
    def var(aa,hh):return sum(max(0,hh[aa[(i+1)%len(aa)]]-hh[p]) for i,p in enumerate(aa))
    VA=var(A,heights);check(VA==R,'all-rise saturation V_A=R',ledger)
    caps=[min(heights[p]+E(p,p+(t-p)%u) for p in A) for t in range(u)]
    check(all(all(L[t]<=caps[t] for t in range(u)) for L in atoms),'all source atoms obey original mechanical anchor caps',ledger)
    check(all(2**a[t]*y[(t+1)%u]>=y[t] for t in range(u)),'RR-CAR.9 source inequalities',ledger)
    merged=dict(heights);merged.update(pred_h);AA=sorted(merged);envelopes={}
    for j,h in pred_h.items():
        if j in A:continue
        p=max(t for t in A if t<j);q=min(t for t in A if t>j)
        lo=max(0,heights[q]-E(j,q),min(heights[p],heights[q])-(R-VA))
        hi=min(heights[p]+E(p,j),max(heights[p],heights[q])+(R-VA))
        check(lo<=h<=hi,f'GC-R10 one-point envelope at {j}',ledger);envelopes[j]=[lo,hi,h]
    for i,p in enumerate(AA):
        q=AA[(i+1)%len(AA)];q_lift=q if q>p else q+u
        check(merged[q]-merged[p]<=E(p,q_lift),f'merged mechanical cap after {p}',ledger)
    Vmerged=var(AA,merged);check(Vmerged<=R,'merged variation V_Aprime<=R',ledger)
    new=set(pred_h)-set(A);inventory=[]
    for h in range(H+1):
        need=sum(pred_h[t]==h for t in new);have=hist[h]-sum(heights[t]==h for t in A)
        check(need<=have,f'residual successor histogram at height {h}',ledger);inventory.append([h,need,have])
    # Root-loss and original entropy gates.
    mech=Q(sum(2**m[t]*3**(u-1-t) for t in range(u)),D);delta=Q(D,3**u)
    sigma=u-hist[0];rhs=max(Q(sigma,12)/delta,Q(R,9)/delta)
    check(1<=R<=sigma and H<=R<=n-u-1,'scalar metadata',ledger)
    check(mech-x>rhs,'RR-CAR.10 strict root loss',ledger)
    l0=horizon(2*mech)
    check(2*l0>=n or entropy_comparison(hist[0],l0,R),'RR-CAR.11 zero-height entropy',ledger)
    for d in (1,2):
        check(2*d>=n or entropy_comparison(1,d,R),f'RR-CAR.12 distinct-prefix subset at length {d}',ledger)
    b=horizon(3*mech+Q(1,2));lH=horizon(3*2**H*mech+Q(1,2))
    for j,info in enumerate(atom_info):
        chi=info['change'];Ng=info['low_physical'];rr=lH+1+R+(lH-1)*chi
        check(lH>=n or n<=rr,f'atom {j}: G1',ledger)
        g17=[];g18=[]
        for h,ct in enumerate(Ng):
            bound=h+b+1+R+(h+b-1)*chi
            check(ct<=bound,f'atom {j}: G17 at {h}',ledger);g17.append(bound)
            passed=2*(h+b)>=n or entropy_comparison(ct,h+b,R)
            check(passed,f'atom {j}: G18 at {h}',ledger);g18.append(passed)
        info.update(G1_bound=rr,G17_bounds=g17,G18=g18)
    check(g!=1,'G25 specialized table inapplicable at g=2',ledger)
    # Separate deterministic-realization question: all seven profiles, not only atoms.
    deterministic=[]
    for k,L in enumerate(full,1):
        word,pos,eff=physical_word(L,a);rho=sum(2**p * 3**(u-1-t) for t,p in enumerate(pos))
        check(rho%D!=0,f'full-carrier profile k={k} has no integer root',ledger)
        deterministic.append(dict(k=k,rho=str(rho),quotient=rho//D,remainder=str(rho%D)))
    # Diagnostic only. This is an explicitly omitted second generation, NOT R1.
    s2=[]
    for t in A:
        q=(t+1)%u;z=pred[q];h=pred_h[q]
        e=valuation_two(3*z+1);h2=h+1+a[q]-e;z2=(3*z+1)//2**e
        if not 0<=h2<=H:s2.append(dict(original=t,first_position=q,first_state=z,first_height=h,
                                      second_position=(q+1)%u,second_state=z2,second_height=h2))
    check(any(t['original']==4 and t['second_height']==3 for t in s2),'diagnostic: omitted S2 height cap fails at anchor 4',ledger)
    result=dict(status='PASS',schema='CW1-R0 standalone exact all-clause check',row=[n,u],root=x,g=g,
                D=str(D),mechanical_root=str(mech),histogram=hist,rises=O,anchors=A,states=states,heights=heights,
                record_budgets=dict(ell=2,K=min(u,2*R+3),M=R),weights=[str(w) for w in weights],
                atom_checks=atom_info,physical_numerators_weighted_sum=str(sum(w*r for w,r in zip(weights,rho_values))),
                root_target_numerator=str(D*x),PS_numerator_bounds=[str(low),str(high)],
                PRE_SUC_allowed={str(t):sorted(s) for t,s in enumerate(allowed)},
                predicted_states=pred,predicted_heights=pred_h,observed_endpoints=endpoints,
                one_point_envelopes=envelopes,merged_variation=Vmerged,residual_successor_inventory=inventory,
                root_loss=dict(left=str(mech-x),required=str(rhs),margin=str(mech-x-rhs)),
                horizons=dict(b=b,ellH=lH,ell0=l0),source=[str(t) for t in y],green=[str(t) for t in v[:-1]],
                deterministic_carrier=deterministic,deterministic_zero_count=0,omitted_second_generation_failures=s2,
                ledger=ledger,checks=len(ledger),python=platform.python_version(),
                timestamp=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                input_sha256=hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
                caveat='Same author, separate implementation; independent semantic review remains pending. The complete seven-profile carrier characterization is also proved in the accompanying text. No dependency on discovery completeness.')
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('PASS',len(ledger),'checks; deterministic zeros',0)
    print('D',D,'weighted numerator',result['physical_numerators_weighted_sum'])
    print('S2 failures',s2)
    print('Full carrier',deterministic)

if __name__=='__main__':main()
