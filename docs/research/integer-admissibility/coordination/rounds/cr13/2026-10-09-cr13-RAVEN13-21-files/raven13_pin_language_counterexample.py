"""RAVEN13/21: exact s=15 positive u=19 formal PIN-parity witness and physical gates."""
from __future__ import annotations
import json
from raven13_pin_language_certificate import graph,components,exact_max_cycle_mean,rho

s=15
G,allowed=graph(s)
cycle=None
for cc in components(G):
    if len(cc)!=19: continue
    mean,edges=exact_max_cycle_mean(G,cc)
    if edges==19 and mean.numerator==31 and mean.denominator==19:
        cycle=cc
        break
assert cycle is not None
vertices=set(cycle);start=min(vertices);v=start;letters=[]
for _ in range(len(cycle)):
    edges=[(w,e) for w,e in G[v] if w in vertices]
    assert len(edges)==1
    v,letter=edges[0]
    letters.append(letter)
assert v==start
raw=tuple(letters)
u=len(raw);n=sum(raw);D=2**n-3**u
assert (u,n)==(19,31) and D>0 and u>s
assert all(raw!=raw[:d]*(u//d) for d in range(1,u) if u%d==0)

def pin_residue(e,t,span):
    w=tuple(e[(t-span+j)%len(e)] for j in range(span))
    return rho(w)*pow(2**sum(w),-1,3**span)%(3**span)

s_res=[pin_residue(raw,t,s) for t in range(u)]
assert all(r%2 for r in s_res)
m=[t*n//u for t in range(u+1)]
rho_mech=sum(2**m[t]*3**(u-1-t) for t in range(u))
legal=[]
for k in range(u):
    e=raw[k:]+raw[:k]
    E=0;h=[0];ok=True
    for i,x in enumerate(e):
        E+=x
        h.append(m[i+1]-E)
        if h[-1]<0:ok=False;break
    if ok:legal.append((k,e,h))
assert legal
shift,e,L=min(legal)
Hmax=max(L)

def ceil_phys_s(height):
    st=1
    while D*3**st<2**(height+1)*rho_mech:st+=1
    return st

shell={}
for h in range(Hmax+1):
    st=ceil_phys_s(h)
    phases=[t for t in range(u) if L[t]<=h]
    blocks=[tuple(e[(t-st+j)%u] for j in range(st)) for t in phases]
    shell[h]={"s_h":st,"phases":len(phases),
              "distinct_past_factors":len(set(blocks)),
              "all_distinct":len(set(blocks))==len(blocks)}

phase=[]
for t in range(u):
    st=ceil_phys_s(L[t]); rr=pin_residue(e,t,st)
    rr15=pin_residue(e,t,15)
    capnum=2**(L[t]+1)*rho_mech
    in_box=0<rr and rr*D<capnum and rr%2==1
    phase.append({"t":t,"height":L[t],"physical_s":st,
                  "r_physical":rr,"odd_occupied":in_box,
                  "r15":rr15,"r15_odd":rr15%2==1,
                  "r15_in_physical_box":rr15>0 and rr15*D<capnum})

result={"s":s,"raw_cyclic_word":''.join(map(str,raw)),
        "canonical_shift":shift,"canonical_word":''.join(map(str,e)),
        "u":u,"n":n,"D":D,"primitive":True,"s_lt_u":True,
        "all_15_residues_odd":True,"r15_cyclic_raw":s_res,
        "Hmax":Hmax,"rho_canonical":rho(e),"rho_mod_D":rho(e)%D,
        "M_num":rho_mech,"M_den":D,"legal_rotations":len(legal),"R4_shell":shell,
        "physical_pin_odd_occupied_count":sum(p["odd_occupied"] for p in phase),
        "first_physical_pin_failure":next((p for p in phase if not p["odd_occupied"]),None),
        "r15_inside_physical_box_count":sum(p["r15_in_physical_box"] for p in phase),
        "phase_pins":phase,
        "warning":"finite formal parity-only witness, not a cycle; physical PIN1 uses variable s_t and cap+oddness"}
print(json.dumps(result,sort_keys=True,indent=2))
