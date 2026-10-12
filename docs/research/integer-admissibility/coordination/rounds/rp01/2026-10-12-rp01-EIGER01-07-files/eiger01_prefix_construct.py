#!/usr/bin/env python3
"""EIGER01 RP01/07: preregistered one-row finite prefix-compatible PoC.

No network, packages, randomization, other-row searches or dynamic resource expansion.
"""
import hashlib
import json
import math
import sys
from pathlib import Path

N,U,Z = 485,306,179
D = 2**N-3**U
A = [( (t+1)*Z//U - t*Z//U) for t in range(U)]
OMEGA = [(2**(t+t*Z//U)) * 3**(U-1-t) for t in range(U)]
RHO_MECH=sum(OMEGA)
M_MECH_FLOOR=RHO_MECH//D
B=1
while 2**B <= M_MECH_FLOOR:
    B+=1
S=pow(Z,-1,U)
INV_DIST=min(S,U-S)
HEIGHT=6
N_GADGETS=6
X_LOW=2**15
X_HIGH=min(M_MECH_FLOOR,72058)


def orbit_bits(x,b):
    out=[]
    for i in range(b):
        w=x&1
        out.append(w)
        x = (3*x+1)//2 if w else x//2
    return out


def prefix_heights(bits):
    if not bits or bits[0]!=1 or bits[-1]!=1:
        return None,"not-start-end-odd"
    positions=[j for j,v in enumerate(bits) if v]
    # The candidate prefix ends at an odd phase; its previous gaps are complete.
    heights=[0]
    gaps=[]
    for t in range(1,len(positions)):
        gap=positions[t]-positions[t-1]-1
        gaps.append(gap)
        h=(t*Z)//U + t-positions[t]
        if h<0 or h>2: return None,"height-out-of-[0,2]"
        if gap>2: return None,"completed-gap-above-2"
        heights.append(h)
    run=0
    for g in gaps:
        run=run+1 if g==0 else 0
        if run>3: return None,"prefix-odd-run-over-4"
    return (positions,heights,gaps),"ok"


def make_prefix_and_bump(data):
    positions, hs, gaps=data
    tlast=len(positions)-1
    L=[0]*(U+1)
    for t,h in enumerate(hs):L[t]=h
    # Down-ramp after preserved complete B-bit prefix.
    for t in range(tlast,U):
        if L[t]>0:L[t+1]=L[t]-1
        else:L[t+1]=0
    last_pos=tlast+hs[-1]
    start=max(last_pos+4,tlast+4)
    ones=[t for t in range(start,U-12) if A[t]==1]
    if len(ones)<2*HEIGHT-1:return None,"too-few-ones"
    selected_ones=ones[:2*HEIGHT-1:2]
    peak=selected_ones[-1]+1
    end=peak+HEIGHT
    if end>=U-4:return None,"end-too-late"
    if end-start >= INV_DIST:return None,"bump-span-not-below-knight-displacement"
    if any(L[t] for t in range(start,end+1)):return None,"bump-overlaps-prefix"
    h=0
    chosen=set(selected_ones)
    for t in range(start,peak):
        if t in chosen:h+=1
        L[t+1]=h
    if h!=HEIGHT:return None,"bad-peak-height"
    for t in range(peak,end):
        h-=1
        L[t+1]=h
    if h!=0:return None,"bad-descent"
    if L[(peak-S)%U]!=0 or L[(peak+S)%U]!=0:
        return None,"peak-knight-neighbor-occupied"
    return (L,peak,end,tlast),"ok"


def choose_gadgets(base,peak,end,order):
    L=base[:]
    top_selected=[]
    protected_peak={(peak-S)%U,(peak+S)%U}
    candidates=[t for t in range(end+4,U-3) if A[t-2]==1 and A[t-1]==1]
    if order=="descending":candidates.reverse()
    for t in candidates:
        supp={t-1,t}
        if any(L[j]!=0 for j in supp):continue
        if supp & protected_peak:continue
        knight_neighbors={(t-S)%U,(t+S)%U}
        if any(L[j]!=0 for j in knight_neighbors):continue
        if any(abs(t-old)<=2 for old in top_selected):continue
        if any((supp & {(old-S)%U,(old+S)%U}) or (knight_neighbors & {old-1,old}) for old in top_selected):continue
        L[t-1],L[t]=1,2
        top_selected.append(t)
        if len(top_selected)==N_GADGETS:
            return (L,top_selected),"ok"
    return None,"insufficient-protected-gadgets"


def maximal_cyclic_zero_run(gaps):
    current=0;best=0
    for v in gaps+gaps:
        if v==0:current+=1;best=max(best,current)
        else:current=0
    return min(best,len(gaps))


def v3(x):
    if x==0:return None
    x=abs(x)
    count=0
    while x%3==0:x//=3;count+=1
    return count


def bezout(a,b):
    if not b:return (1,0,a)
    x,y,d=bezout(b,a%b)
    return y,x-(a//b)*y,d


def boundary_checks(L,peak,tops,rho):
    M=max(L)
    vals=[0]*U
    for t in range(U): vals[(t*Z)%U]=1<<(M-L[t])
    q=[0]*U
    q[0]=2*vals[0]-vals[-1]
    for r in range(1,U):q[r]=vals[r]-vals[r-1]
    peak_r=(peak*Z)%U
    high={"r":peak_r,"q":q[peak_r],"v3":v3(q[peak_r])}
    gadgets=[{"t":t,"r":(t*Z)%U,"q":q[(t*Z)%U],"v3":v3(q[(t*Z)%U])} for t in tops]
    qq, bb, dd=bezout(U,N)
    assert dd==1
    gamma=pow(2,qq,D)*pow(3,bb,D)%D
    assert pow(gamma,U,D)==2 and pow(gamma,N,D)==3
    Qval=(q[0]+sum((q[r]*pow(gamma,U-r,D)) for r in range(1,U)))%D
    factor=(pow(2,M,D)*pow(gamma,U,D)*(1-pow(gamma,-1,D)))%D
    consistent=((pow(3,U-1,D)*Qval-factor*rho)%D)==0
    return {"height":M,"peak":high,"gadgets":gadgets,"Q_gamma_mod_D":Qval,"boundary_rho_identity":consistent}


def try_word(x,data,direction):
    bump,err=make_prefix_and_bump(data)
    if bump is None:return None,err
    base,peak,end,tlast=bump
    selected,err=choose_gadgets(base,peak,end,direction)
    if selected is None:return None,err
    L,tops=selected
    gaps=[A[t]+L[t]-L[t+1] for t in range(U)]
    if L[0]!=0 or L[-1]!=0 or min(L)<0:return None,"bad-heights-endpoints"
    if min(gaps)<0 or max(gaps)>2:return None,"gap-out-of-[0,2]"
    if maximal_cyclic_zero_run(gaps)>3:return None,"too-long-cyclic-zero-gap-run"
    if sum(gaps)!=Z:return None,"wrong-total-zero-gaps"
    w=[]
    for g in gaps:w.extend([1]+[0]*g)
    if len(w)!=N or sum(w)!=U:return None,"wrong-word-length-weight"
    original=orbit_bits(x,B)
    if w[:B]!=original:return None,"changed-first-B-bits"
    before_ones=sum(original)
    if B!=(data[0][-1]+1):return None,"prefix-not-end-at-odd"
    if math.gcd(N,U)!=1:return None,"nonprimitive-row"
    oddcount=before_ones
    rho=sum((1<<(t+t*Z//U-L[t]))*(3**(U-1-t)) for t in range(U))
    hcheck=boundary_checks(L,peak,tops,rho)
    if hcheck["peak"]["v3"] is None or hcheck["peak"]["v3"]<2:return None,"high-val-not-present"
    if len(hcheck["gadgets"])!=N_GADGETS or len({j["r"] for j in hcheck["gadgets"]})!=N_GADGETS:return None,"gadget-count-rank-fail"
    if any(j["v3"]!=1 for j in hcheck["gadgets"]):return None,"gadget-valuation-fail"
    if hcheck["peak"]["r"] in {j["r"] for j in hcheck["gadgets"]}:return None,"peak-gadget-overlap"
    if not hcheck["boundary_rho_identity"]:return None,"Q-rho-identity-fail"
    # A prefix generated by x has entrance residue exactly x (<2**B).
    assert x < 2**B and x<=M_MECH_FLOOR
    rb=x
    first_b_ones=sum(w[:B]);prefix_rho=sum(w[j]*(2**j)*3**sum(w[j+1:B]) for j in range(B))
    independent_rb=(-prefix_rho*pow(pow(3,first_b_ones),-1,2**B))%(2**B)
    if independent_rb!=rb:return None,"modular-RB-inconsistent"
    return {
        "row":{"n":N,"u":U,"z":Z},"B":B,"m_mech_floor":M_MECH_FLOOR,"R_B":rb,"prefix_source_odd_x":x,
        "height_prefix":data[1],"prefix_odd_positions":data[0],"prefix_gaps":data[2],
        "peak_time":peak,"bump_end":end,"gadgets":tops,"gap_max":max(gaps),"max_cyclic_zero_gap_run":maximal_cyclic_zero_run(gaps),
        "max_height":max(L),"variation":sum(abs(L[t+1]-L[t]) for t in range(U)),"positive_height_sites":sum(v>0 for v in L[:U]),
        "rho_mod_D":rho%D,"D":str(D),"Q_checks":hcheck,"prefix_bits":"".join(map(str,w[:B])),
        "bridge_heights":L,"word_bits":"".join(map(str,w))
    },"ok"


def main():
    summary={"domain":{"n":N,"u":U,"z":Z,"B":B,"floor_m_mech":M_MECH_FLOOR,"inverse_knight":S,"distance":INV_DIST,"high_height":HEIGHT,"gadget_goal":N_GADGETS,"x_low":X_LOW,"x_high":X_HIGH},
             "scanned_odd":0,"prefix_candidates":0,"full_attempts":0,"failure_counts":{},"first_candidate_prefixes":[],"success":None}
    failures=summary["failure_counts"]
    for x in range(X_LOW|1,X_HIGH+1,2):
        summary["scanned_odd"]+=1
        data,error=prefix_heights(orbit_bits(x,B))
        if data is None:
            failures[error]=failures.get(error,0)+1
            continue
        summary["prefix_candidates"]+=1
        summary["first_candidate_prefixes"].append({"x":x,"k_last":len(data[0])-1,"L_end":data[1][-1],"positions":data[0]})
        for direction in ["ascending","descending"]:
            summary["full_attempts"]+=1
            result,error=try_word(x,data,direction)
            if result is not None:
                result["gadget_order"]=direction
                summary["success"]=result
                break
            failures[error]=failures.get(error,0)+1
        if summary["success"] is not None or summary["prefix_candidates"]>=12:
            break
    out=Path(__file__).with_name('results.json')
    out.write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    short={k:v for k,v in summary.items() if k!='success'}
    if summary['success'] is not None:
        w=summary['success']
        short['success']={k:v for k,v in w.items() if k not in ('word_bits','bridge_heights','D')}
        short['success']['rho_mod_D_str']=str(w['rho_mod_D'])
        short['success']['D_digits']=len(w['D'])
    print(json.dumps(short,indent=2,sort_keys=True))
    print('source_sha256:',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print('results_sha256:',hashlib.sha256(out.read_bytes()).hexdigest())

if __name__=='__main__':main()
