#!/usr/bin/env python3
"""ASPEN03/02 exact finite same-integer sparse-defect CRT audit; see run.md."""
import argparse
from itertools import combinations_with_replacement

U = (1 << 85) + (1 << 45)
FLOOR = 1 << 71

def direct_trace(X, r, ds):
    states = [X]
    letters = [1] * r + [2+d for d in ds]
    for e in letters:
        v = 3*states[-1]+1
        assert v % (1 << e) == 0, ("nonintegral", X, r, ds, e)
        y = v >> e
        assert y & 1, ("wrong valuation", X, r, ds, e)
        states.append(y)
    assert states[-1] % 4 == 3, ("wrong outgoing reset", X, r, ds)
    return states

def numerator(ell, ds, pow3):
    h = 0
    prefix = 0
    for j, d in enumerate(ds):
        if d:
            h += 4*pow3[ell-1-j]*(1 << (2*j+prefix))*((1 << d)-1)
        prefix += d
    return h

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--ell-min",type=int,default=42)
    ap.add_argument("--ell-max",type=int,default=58)
    ap.add_argument("--q-max",type=int,default=2)
    ap.add_argument("--limit-tests",type=int,default=1500000)
    args=ap.parse_args()
    assert 42<=args.ell_min<=args.ell_max<=58 and 0<=args.q_max<=2
    pow3=[3**i for i in range(args.ell_max+48)]
    counters={"tests":0,"crt_bound":0,"source_floor":0,"full_floor":0}
    witnesses=[]
    for ell in range(args.ell_min,args.ell_max+1):
        for q in range(args.q_max+1):
            E=2*ell+q
            modulus=1 << (E+2)
            inv3=pow(pow3[ell],-1,modulus)
            r_min=max(1,(2*ell+5*q-29+2)//3)
            group=[0,0,0,0]
            for slots in combinations_with_replacement(range(ell),q):
                ds=[0]*ell
                for pos in slots: ds[pos]+=1
                H=numerator(ell,ds,pow3)
                b=(inv3*(H+(1<<(E+1))))%modulus
                for r in range(r_min,48):
                    counters["tests"]+=1; group[0]+=1
                    assert counters["tests"]<=args.limit_tests,"test cap exceeded"
                    assert E+r+2>85
                    pr=pow3[r]
                    invm=pow(modulus,-1,pr)
                    y=b+modulus*(((-2-b)*invm)%pr)
                    bound=((pr*U)//(1<<r))-2
                    if not (0<y<=bound):continue
                    group[1]+=1;counters["crt_bound"]+=1
                    assert y%pr==(-2)%pr
                    X= ((y+2)*(1<<r))//pr-1
                    assert ((y+2)*(1<<r))%pr==0 and 0<X<U
                    if X<FLOOR:continue
                    group[2]+=1;counters["source_floor"]+=1
                    assert (pow3[ell]*y-H)%(1<<E)==0
                    vend=(pow3[ell]*y-H)//(1<<E)
                    assert vend%4==2
                    states=direct_trace(X,r,ds)
                    assert states[r]-1==y and states[-1]-1==vend
                    if min(states)<FLOOR:continue
                    group[3]+=1;counters["full_floor"]+=1
                    if len(witnesses)<12:
                        witnesses.append((ell,q,r,list(slots),X,states[-1],min(states)))
            print("group",ell,q,"tests",group[0],"CRT+upper",group[1],
                  "source_floor",group[2],"all_state_floor",group[3],flush=True)
    print("TOTAL",counters,flush=True)
    for v in witnesses:print("WITNESS",v,flush=True)

if __name__=="__main__":main()
