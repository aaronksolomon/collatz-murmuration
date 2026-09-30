#!/usr/bin/env python3
from __future__ import annotations
from itertools import combinations
import json, math

MAX_U = 16
PROFILE_CAP = 200000
MAX_HITS = 20

def legal_profiles(u, z):
    U=[(t*z)//u for t in range(u+1)]
    a=[U[t+1]-U[t] for t in range(u)]
    out=[]
    L=[0]*(u+1)
    def rec(t):
        if t==u:
            L[u]=0
            out.append(tuple(L))
            return
        hi=min(U[t], L[t-1]+a[t-1])
        for v in range(hi+1):
            L[t]=v
            rec(t+1)
    rec(1)
    return out,U,a

def cell_mass(u,U,t,h):
    e2=t+U[t]-h-2
    assert e2>=0, (u,t,h,U[t],e2)
    return (2**e2)*(3**(u-1-t))

def profile_cells_mass(u,U,L):
    cells={}
    total=0
    for t in range(1,u):
        for h in range(1,L[t]+1):
            w=cell_mass(u,U,t,h)
            cells[(t,h)]=w
            total+=w
    return cells,total

def contained(K,L):
    return all(k<=l for k,l in zip(K,L))

def nonzero(K):
    return any(K[1:-1])

def filter_cells(L,K):
    return {(t,h) for t in range(1,len(L)-1)
                  for h in range(K[t]+1,L[t]+1)}

def overlap_excess(filters, weights):
    total=sum(sum(weights[c] for c in F) for F in filters)
    union=set().union(*filters)
    return total-sum(weights[c] for c in union)

def seam_h3(L):
    return len(L)>4 and L[2]>=1 and L[3]>=1 and L[4]>=2

def source_sets(R,q):
    S={0,2,4,7}
    plus=[m for m in range(1,R+1) if m%8 in S]
    minus=[m for m in range(q+1,q+R+1) if m%8 in S]
    return plus,minus

hits=[]
rows=0
skipped=[]
parents_tested=0
branch_parents=0

for u in range(5,MAX_U+1):
    for z in range(1,u):
        if math.gcd(u,z)!=1 or not (2*z>u and 3*z<2*u):
            continue
        n=u+z
        D=2**n-3**u
        if D<=1:
            continue

        profs,U,a=legal_profiles(u,z)
        rows+=1
        if len(profs)>PROFILE_CAP:
            skipped.append((u,z,len(profs)))
            continue

        mass={}
        cells={}
        mass_to_profiles={}
        nonzero_by_mass=[]
        for L in profs:
            c,s=profile_cells_mass(u,U,L)
            cells[L]=c
            mass[L]=s
            mass_to_profiles.setdefault(s,[]).append(L)
            if nonzero(L):
                nonzero_by_mass.append(L)
        nonzero_by_mass.sort(key=mass.__getitem__)

        for b in range(2,n):
            Q=2**(n+b-2)
            q=Q//D
            if q%8!=6:
                continue

            for L in profs:
                if not seam_h3(L):
                    continue
                parents_tested+=1

                min_child=None
                for K in nonzero_by_mass:
                    if K==L:
                        continue
                    if mass[K] >= mass[L]:
                        break
                    if contained(K,L):
                        min_child=K
                        break
                if min_child is None:
                    continue

                E=mass[L]-mass[min_child]
                if not (Q<=E<2*Q):
                    continue
                mstar=E//D
                R=mstar-q
                if R not in (2,4):
                    continue
                A=(E-Q)//D
                if A!=R:
                    continue

                plus_src,minus_src=source_sets(R,q)
                if len(plus_src)!=R//2 or len(minus_src)!=R//2+1:
                    continue
                branch_parents+=1

                targets_plus={m:D*m+Q for m in plus_src}
                targets_minus={m:D*m-Q for m in minus_src}
                labels=[("P",m,targets_plus[m]) for m in plus_src]
                labels += [("N",m,targets_minus[m]) for m in minus_src]

                choices=[]
                failed=False
                for _,_,t in labels:
                    child_mass=mass[L]-t
                    ch=[K for K in mass_to_profiles.get(child_mass,[])
                        if K!=L and nonzero(K) and contained(K,L)]
                    if not ch:
                        failed=True
                        break
                    choices.append(ch)
                if failed:
                    continue

                total_choices=1
                for ch in choices:
                    total_choices*=len(ch)
                if total_choices>5000:
                    continue

                def rec_choice(i, chosen):
                    if len(hits)>=MAX_HITS:
                        return
                    if i==len(labels):
                        Fs=[]
                        for (sgn,m,t),K in zip(labels,chosen):
                            Fs.append((sgn,m,filter_cells(L,K)))
                        Ps=[x for x in Fs if x[0]=="P"]
                        Ns=[x for x in Fs if x[0]=="N"]
                        for k in range(1,min(len(Ps),len(Ns))+1):
                            for PI in combinations(Ps,k):
                                for NI in combinations(Ns,k):
                                    omega=overlap_excess(
                                        [x[2] for x in PI+NI], cells[L])
                                    if omega%D==0:
                                        return
                        hits.append({
                            "u":u,"z":z,"n":n,"D":D,"b":b,"Q":Q,"q":q,
                            "R":R,"E":E,"mstar":mstar,"A":A,
                            "L":L,"S_L":mass[L],
                            "labels":[(sgn,m,t,K)
                                      for (sgn,m,t),K in zip(labels,chosen)]
                        })
                        return
                    for K in choices[i]:
                        rec_choice(i+1, chosen+[K])
                rec_choice(0,[])

                if len(hits)>=MAX_HITS:
                    break
            if len(hits)>=MAX_HITS:
                break
        if len(hits)>=MAX_HITS:
            break
    if len(hits)>=MAX_HITS:
        break

print(json.dumps({
    "max_u":MAX_U,
    "profile_cap":PROFILE_CAP,
    "rows_checked":rows,
    "parents_tested":parents_tested,
    "branch_parents":branch_parents,
    "skipped":skipped,
    "hit_count":len(hits),
    "hits":hits
}, indent=2, default=list))
