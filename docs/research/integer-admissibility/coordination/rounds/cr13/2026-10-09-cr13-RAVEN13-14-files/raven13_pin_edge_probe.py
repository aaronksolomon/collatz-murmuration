"""RAVEN13/14: deterministic exact PIN1 odd-root gluing tests; stdlib."""
from __future__ import annotations
from collections import Counter
from itertools import islice
from math import gcd

ROWS = ((4,7),(5,8),(13,21),(13,22),(17,27))
MAX_PER_ROW = 20000
MAX_TOTAL = 100000
MAX_EDGES = 2000000

def legal(u,n):
    k=n-u
    c=tuple((t+1)*k//u-t*k//u for t in range(u))
    def rec(t,H,e):
        if t==u:
            if H[-1]==0: yield tuple(e),tuple(H)
            return
        for v in (0,1,2):
            b=c[t]+H[-1]-v
            if b in (0,1) and (t!=u-1 or v==0):
                yield from rec(t+1,H+[v],e+[1+b])
    yield from rec(0,[0],[])

def mechanical_rho(u,n):
    return sum((1<<((t*n)//u))*pow(3,u-1-t) for t in range(u))

def pin(e,H,t,u,n,D,rhomech):
    h=H[t]
    s=1
    while s<u and pow(3,s)*D < (1<<(h+1))*rhomech:
        s+=1
    if s==u: return None
    block=[e[(t-s+j)%u] for j in range(s)]
    F=0;B=0
    for v in block:
        B=3*B+(1<<F)
        F+=v
    modulus=pow(3,s)
    r=B*pow(2,-F,modulus)%modulus
    passes=r>0 and r%2==1 and r*D < (1<<(h+1))*rhomech
    return (s,r,passes)

def rho(e):
    u=len(e);E=0;v=0
    for t,x in enumerate(e):
        v+=(1<<E)*pow(3,u-1-t)
        E+=x
    return v

def check():
    summary={}
    global_words=global_edges=0
    first_nonzero=None
    first_all_pins_nonclosed=None
    for u,n in ROWS:
        D=(1<<n)-pow(3,u)
        if D<=0:continue
        mech=mechanical_rho(u,n)
        words=0
        eligible=Counter();passing_edges=Counter();zero_edges=Counter();nonzero_carries={}
        certified_local_edges=Counter(); certified_local_bad=Counter()
        all_pin=all_pin_closed=0
        s_invalid=0
        for e,H in islice(legal(u,n),MAX_PER_ROW):
            words+=1;global_words+=1
            if global_words>MAX_TOTAL:raise RuntimeError('word cap')
            P=[pin(e,H,t,u,n,D,mech) for t in range(u)]
            if all(p is not None and p[2] for p in P):
                all_pin+=1
                if rho(e)%D==0:all_pin_closed+=1
                elif first_all_pins_nonclosed is None:
                    first_all_pins_nonclosed={'u':u,'n':n,'e':e,'H':H,'pins':[(p[0],p[1]) for p in P]}
            s_invalid+=any(p is None for p in P)
            for t in range(u):
                global_edges+=1
                if global_edges>MAX_EDGES:raise RuntimeError('edge cap')
                nxt=(t+1)%u
                typ='rise' if H[t+1]>H[t] else 'drop' if H[t+1]<H[t] else 'flat'
                eligible[typ]+=1
                a,b=P[t],P[nxt]
                if a is None or b is None or not (a[2] and b[2]): continue
                passing_edges[typ]+=1
                sn, rn = b[0],b[1]
                rt = a[1]
                defect=(1<<e[t])*rn-3*rt-1
                assert defect%2==0
                assert defect%pow(3,sn)==0,(u,n,e,H,t,sn,defect)
                j=defect//pow(3,sn)
                local_valuation = ((3*rt+1)&-(3*rt+1)).bit_length()-1
                if local_valuation==e[t]:
                    certified_local_edges[typ]+=1
                    if defect!=0:
                        certified_local_bad[typ]+=1
                        raise AssertionError(('local valuation gluing failed',u,n,e,H,t,rt,rn,defect))
                if defect==0:zero_edges[typ]+=1
                else:
                    nonzero_carries.setdefault(typ,Counter())[j]+=1
                    if first_nonzero is None:
                        first_nonzero={'u':u,'n':n,'e':e,'H':H,'t':t,
                                       'kind':typ,'s_t':a[0],'s_next':sn,
                                       'r_t':rt,'r_next':rn,'defect':defect,'carry':j}
                    if typ=='rise':raise AssertionError(('rising gluing failed',u,n,e,H,t,defect))
        summary[f'{u},{n}']={'D':D,'words':words,'s_invalid_word_count':s_invalid,
                           'eligible_edges':dict(eligible),'passing_adjacent_edges':dict(passing_edges),
                           'exact_passing_edges':dict(zero_edges),
                           'nonzero_carry_distribution':{k:dict(v) for k,v in nonzero_carries.items()},
                           'passing_edges_with_correct_outgoing_valuation':dict(certified_local_edges),
                           'correct_valuation_bad_edge_count':dict(certified_local_bad),
                           'all_pin_words':all_pin,'all_pin_closed_words':all_pin_closed}
    print({'summary':summary,'total_words':global_words,'total_edges':global_edges,
           'first_passing_nonzero_edge':first_nonzero,
           'first_all_pin_nonclosed':first_all_pins_nonclosed})

if __name__=='__main__':check()
