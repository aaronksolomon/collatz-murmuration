#!/usr/bin/env python3
from __future__ import annotations

import json, math, time
from fractions import Fraction

A_FLOOR = 5
U_MIN, U_MAX = 5, 9
BASE_K = 1
MAX_SKELETONS = 20000
MAX_ASSIGN_NODES = 500000
WALL_SECONDS = 20.0

def v2(n: int) -> int:
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def gap(x: int) -> int:
    return v2(3*x + 1) - 1

def succ(x: int) -> int:
    h = gap(x)
    return (3*x + 1) >> (h + 1)

def crt2(a: int, m: int, b: int, n: int):
    g = math.gcd(m,n)
    if (b-a) % g:
        return None
    m1,n1=m//g,n//g
    t=((b-a)//g * pow(m1,-1,n1)) % n1
    mod=m*n1
    return (a+m*t)%mod, mod

def mech_increments(u,z):
    return tuple(((t+1)*z)//u - (t*z)//u for t in range(u))

def mechanical_numerator(u,z):
    a=mech_increments(u,z)
    E=0
    P=0
    for t in range(u):
        P += 3**(u-1-t) * 2**E
        E += a[t]+1
    return P

def legal_gaps(u,z):
    a=mech_increments(u,z)
    g=[0]*u
    Ls=[0]
    def rec(t,L,rem):
        if t==u:
            if L==0 and rem==0:
                yield tuple(g), tuple(Ls[:-1])
            return
        maxg=min(rem,L+a[t])
        for h in range(maxg+1):
            g[t]=h
            Ln=L+a[t]-h
            Ls.append(Ln)
            yield from rec(t+1,Ln,rem-h)
            Ls.pop()
    yield from rec(0,0,z)

def blocks_from_g(g):
    u=len(g)
    ends=[i for i,h in enumerate(g) if h>0]
    blocks=[]
    meta=[None]*u
    for idx,end in enumerate(ends):
        prev=ends[idx-1]
        start=(prev+1)%u
        phases=[]
        t=start
        while True:
            phases.append(t)
            if t==end: break
            t=(t+1)%u
        ko=len(phases); ke=g[end]
        blocks.append((start,end,ko,ke,tuple(phases)))
        for j,p in enumerate(phases):
            meta[p]=(idx,j,ko,ke)
    return blocks,meta

def odd_rep(r, mod3):
    r%=mod3
    c=mod3 if r==0 else r
    if c%2==0:
        c+=mod3
    return c

def incoming_residue(g,t,k):
    mod=3**k
    es=[g[(t-k+i)%len(g)]+1 for i in range(k)]
    E=0
    S=0
    for j,e in enumerate(es):
        S += 3**(k-1-j)*2**E
        E += e
    return (S*pow(pow(2,E,mod),-1,mod))%mod

def base_class(r,h,k):
    m3=3**k
    m2=2**(h+2)
    b2=((2**(h+1)-1)*pow(3,-1,m2))%m2
    sol=crt2(r,m3,b2,m2)
    if sol is None: return None
    c,M=sol
    if c==0: c=M
    return c,M

def r13_constraints(g):
    blocks,meta=blocks_from_g(g)
    by_start={b[0]:i for i,b in enumerate(blocks)}
    cons=[]
    for t in range(len(g)):
        bi,j,ko,ke=meta[t]
        ell=ko-j
        dy=[(2**ell-1,2**(ell+1))]
        te=[]
        if j>0:
            te.append((3**j-1,3**j))
        if t in by_start:
            prev=blocks[(bi-1)%len(blocks)]
            kop,kep=prev[2],prev[3]
            mod3=3**kop
            te.append(((-pow(2,-kep,mod3))%mod3,mod3))
            mod2=2**(ko+ke+1)
            res2=(2**ko * pow(pow(3,ko,mod2),-1,mod2) * (1+2**ke) - 1)%mod2
            dy.append((res2,mod2))
        cons.append((tuple(dy),tuple(te)))
    return blocks,meta,tuple(cons)

def compatible_deepest(items):
    if not items: return (0,1)
    items=sorted(items,key=lambda z:z[1])
    r,m=items[-1]
    for a,n in items[:-1]:
        if r % n != a % n:
            return None
    return r,m

def phase_index_congruence(g,t,k,cons):
    r=incoming_residue(g,t,k)
    h=g[t]
    c,M=base_class(r,h,k)
    dy,te=cons[t]
    dyall=[((((2**(h+1)-1)*pow(3,-1,2**(h+2)))%(2**(h+2))),2**(h+2)),*dy]
    teall=[(r,3**k),*te]
    d=compatible_deepest(dyall); q=compatible_deepest(teall)
    if d is None or q is None: return None
    bd,md=d; bt,mt=q
    A=max(0,md.bit_length()-1-(h+2))
    qpow=0; tmp=mt
    while tmp>1: tmp//=3; qpow+=1
    B=max(0,qpow-k)
    a2=0; m2=1
    if A:
        m2=2**A
        a2=(((bd-c)//(2**(h+2)))*pow(3**k,-1,m2))%m2
    a3=0; m3=1
    if B:
        m3=3**B
        a3=(((bt-c)//(3**k))*pow(2**(h+2),-1,m3))%m3
    return crt2(a2,m2,a3,m3)

def phase_candidates(g,t,B,cons,k=BASE_K):
    maxx=(B.numerator-1)//B.denominator
    r=incoming_residue(g,t,k)
    dy,te=cons[t]
    out=[]
    for x in range(7,maxx+1,2):
        if gap(x)!=g[t] or x%(3**k)!=r:
            continue
        if any(x%m!=a%m for a,m in dy) or any(x%m!=a%m for a,m in te):
            continue
        y=succ(x)
        if not (A_FLOOR < y and Fraction(y,1) < B):
            continue
        out.append(x)
    return tuple(out)

def r29_ok(g,M,P,D):
    u=len(g)
    for k in range(1,u):
        if Fraction(3**k,1) >= Fraction(2**M*P,D):
            fac={tuple(g[(t+i)%u] for i in range(k)) for t in range(u)}
            if len(fac)<u:
                return False
    return True

def c11_data(g,cons,k=BASE_K):
    m=2*3**k
    rs=[]; C0=0; terms=[]
    for t,h in enumerate(g):
        r=incoming_residue(g,t,k); rs.append(r)
        cr=odd_rep(r,3**k)
        c,_=base_class(r,h,k)
        rp=((3*r+1)*pow(2,-(h+1),3**k))%(3**k)
        crp=odd_rep(rp,3**k)
        A=(c-cr)//m
        fc=(3*c+1)//(2**(h+1))
        Bc=(fc-crp)//m
        C0 += Bc-A
        w=3-2**(h+1)
        al=phase_index_congruence(g,t,k,cons)
        if al is None: return None
        a,L=al
        terms.append((w,a,L))
    cs=[odd_rep(r,3**k) for r in rs]
    d=m
    for c in cs[1:]:
        d=math.gcd(d,c-cs[0])
    R=C0+sum(w*a for w,a,L in terms)
    G=0
    for w,a,L in terms:
        G=math.gcd(G,abs(w)*L)
    g0=math.gcd(G,d)
    case=1 if R%g0 else (2 if R%G else 3)
    Lzero=math.lcm(G,d) if case==3 else None
    return dict(m=m,d_star=d,R=R,G=G,case=case,Lzero=Lzero,residues=rs)

def exact_product_witness(cands,node_state):
    u=len(cands)
    order=tuple(sorted(range(u),key=lambda t:len(cands[t])))
    ratios={t:[(x,Fraction(succ(x),x)) for x in cands[t]] for t in range(u)}
    suffix_min=[Fraction(1)]*(u+1); suffix_max=[Fraction(1)]*(u+1)
    for pos in range(u-1,-1,-1):
        t=order[pos]
        vals=[r for x,r in ratios[t]]
        suffix_min[pos]=suffix_min[pos+1]*min(vals)
        suffix_max[pos]=suffix_max[pos+1]*max(vals)
    assign=[None]*u
    def dfs(pos,used,prodv):
        node_state[0]+=1
        if node_state[0]>MAX_ASSIGN_NODES: return "CAP"
        if prodv*suffix_max[pos] < 1 or prodv*suffix_min[pos] > 1:
            return None
        if pos==u:
            return tuple(assign) if prodv==1 else None
        t=order[pos]
        for x,r in ratios[t]:
            if x in used: continue
            assign[t]=x; used.add(x)
            ans=dfs(pos+1,used,prodv*r)
            used.remove(x); assign[t]=None
            if ans is not None: return ans
        return None
    return dfs(0,set(),Fraction(1))

def adjacent_residue(prev_ko,prev_ke,ko,ke):
    mod3=3**prev_ko
    r3=(-pow(2,-prev_ke,mod3))%mod3
    mod2=2**(ko+ke+1)
    r2=(2**ko * pow(pow(3,ko,mod2),-1,mod2)*(1+2**ke)-1)%mod2
    return crt2(r3,mod3,r2,mod2)

def r16_pass(blocks,u,z):
    rank=len(blocks)
    states=[]
    for i,b in enumerate(blocks):
        ko,ke=b[2],b[3]
        prev=blocks[(i-1)%rank]
        res,mod=adjacent_residue(prev[2],prev[3],ko,ke)
        first=mod if res==0 else res
        if first<7:
            first += ((7-first+mod-1)//mod)*mod
        vals=tuple(first+j*mod for j in range(rank))
        c=Fraction(3**ko-2**ko,3**ko)
        states.append((vals,c))
    best=Fraction(0)
    def dfs(i,used,p):
        nonlocal best
        if i==rank:
            best=max(best,p); return
        for x in states[i][0]:
            if x in used: continue
            used.add(x); dfs(i+1,used,p*(1+states[i][1]/x)); used.remove(x)
    dfs(0,set(),Fraction(1))
    return best >= Fraction(2**(u+z),3**u), best

def run():
    start=time.monotonic()
    counts=dict(rows=0,skeletons=0,empty_phase=0,r29=0,c11_empty=0,
                product_no=0,product_cap=0,product_witness=0,r16_reject=0,seeds=0)
    first=None
    nodes=[0]
    for u in range(U_MIN,U_MAX+1):
      for z in range(1,u):
        if math.gcd(u,z)!=1 or 2**(u+z)<=3**u: continue
        counts["rows"]+=1
        D=2**(u+z)-3**u; P=mechanical_numerator(u,z)
        for g,Ls in legal_gaps(u,z):
            if time.monotonic()-start>WALL_SECONDS or counts["skeletons"]>=MAX_SKELETONS or nodes[0]>=MAX_ASSIGN_NODES:
                return dict(status="capped",elapsed=time.monotonic()-start,counts=counts,first=first)
            counts["skeletons"]+=1
            M=max(Ls) if Ls else 0
            B=Fraction(2**(M+1)*P,D)
            blocks,meta,cons=r13_constraints(g)
            if not r29_ok(g,M,P,D):
                counts["r29"]+=1; continue
            c11=c11_data(g,cons,BASE_K)
            if c11 is None or c11["case"]==1:
                counts["c11_empty"]+=1; continue
            cands=[phase_candidates(g,t,B,cons,BASE_K) for t in range(u)]
            if any(not c for c in cands):
                counts["empty_phase"]+=1; continue
            before=nodes[0]
            w=exact_product_witness(cands,nodes)
            if w=="CAP":
                counts["product_cap"]+=1
                return dict(status="capped",elapsed=time.monotonic()-start,counts=counts,first=first)
            if w is None:
                counts["product_no"]+=1; continue
            counts["product_witness"]+=1
            pass16,best16=r16_pass(blocks,u,z)
            if not pass16:
                counts["r16_reject"]+=1; continue
            counts["seeds"]+=1
            first=dict(u=u,z=z,n=u+z,D=D,g=g,L=Ls,M=M,P=P,
                       B=[B.numerator,B.denominator],c11=c11,
                       candidate_counts=[len(c) for c in cands],assignment=w,
                       successors=tuple(succ(x) for x in w),
                       r16_best=[best16.numerator,best16.denominator],
                       assign_nodes_used=nodes[0]-before)
            return dict(status="found",elapsed=time.monotonic()-start,counts=counts,first=first)
    return dict(status="complete",elapsed=time.monotonic()-start,counts=counts,first=first)

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
