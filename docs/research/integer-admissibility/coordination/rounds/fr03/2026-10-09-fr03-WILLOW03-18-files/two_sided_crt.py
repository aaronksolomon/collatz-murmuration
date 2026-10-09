#!/usr/bin/env python3
"""WILLOW03/18: preregistered original-ARR local two-sided exact CRT audit."""
import argparse
import itertools
import json
from math import comb
U=(1<<85)+(1<<45)
FLOOR=1<<71
def ceildiv(a,b): return -(-a//b)
def v2(n): return (n & -n).bit_length()-1
def words(ell,Q):
    for pos in itertools.combinations_with_replacement(range(ell),Q):
        ds=[0]*ell
        for j in pos: ds[j]+=1
        H=p=0
        for a in ds:
            H=3*H+4*(1<<p)*((1<<a)-1)
            p+=2+a
        assert p==2*ell+Q
        independent=4*sum(3**(ell-1-j)*(1<<(2*j+sum(ds[:j])))*((1<<ds[j])-1) for j in range(ell))
        assert H==independent
        yield ds,H
def actual_path(src,r,ds,end):
    X=src
    mn=X
    for e in itertools.chain(itertools.repeat(1,r),(2+d for d in ds)):
        N=3*X+1
        assert N>0 and v2(N)==e,(src,r,ds,e,X)
        X=N>>e
        assert X>0 and X&1
        mn=min(mn,X)
    assert X==end and end%4==3
    return mn
def run(lo,hi,qmax):
    grand=total_crt=total_full=0
    for ell in range(lo,hi+1):
      for Q in range(qmax+1):
        E=2*ell+Q
        mod2=1<<(E+2)
        inv3=pow(pow(3,ell,mod2),-1,mod2)
        rmin=max(1,ceildiv(2*ell+5*Q-29,3))
        controls=[]
        for r in range(rmin,48):
            mod3=3**r
            B=(mod3*U//(1<<r))-2
            assert 0<B<mod3*mod2,(ell,Q,r,B)
            controls.append((r,mod3,pow(mod2,-1,mod3),B))
        tests=crt=floor=units=full=wordcount=0
        examples=[]
        for ds,H in words(ell,Q):
            wordcount+=1
            b=((H+(1<<(E+1)))*inv3)%mod2
            for r,mod3,inv2,B in controls:
                tests+=1
                Y=b+mod2*(((-2-b)*inv2)%mod3)
                if not (0<Y<=B): continue
                crt+=1
                assert Y%mod2==b and (Y+2)%mod3==0
                src=(1<<r)*((Y+2)//mod3)-1
                assert 0<src<U
                V,rem=divmod(3**ell*Y-H,1<<E)
                assert rem==0 and V%4==2
                end=V+1
                if src>=FLOOR: floor+=1
                if src%3: units+=1
                if end>0 and src%3:
                    least=actual_path(src,r,ds,end)
                    if least>=FLOOR: full+=1
                if len(examples)<2:
                    examples.append({"r":r,"d":[[j,d] for j,d in enumerate(ds) if d],
                      "Y":str(Y),"source":str(src),"terminal":str(end),
                      "source_floor":src>=FLOOR,"source_unit":bool(src%3)})
        assert wordcount==comb(ell+Q-1,Q)
        assert tests==wordcount*len(controls)
        grand+=tests;total_crt+=crt;total_full+=full
        assert grand<=1000000
        print(json.dumps({"ell":ell,"Q":Q,"rmin":rmin,"words":wordcount,
          "tests":tests,"crt_and_upper":crt,"source_floor":floor,
          "source_nonmultiple3":units,"actual_path_and_state_floor":full,
          "examples":examples},sort_keys=True),flush=True)
    print(json.dumps({"SUMMARY":{"ell":[lo,hi],"Q":[0,qmax],
       "tests":grand,"crt":total_crt,"actual_full_floor":total_full,
       "test_bound":1000000}},sort_keys=True),flush=True)
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--ell-min",type=int,default=36)
    parser.add_argument("--ell-max",type=int,default=50)
    parser.add_argument("--q-max",type=int,default=2)
    a=parser.parse_args()
    if not(36<=a.ell_min<=a.ell_max<=50 and 0<=a.q_max<=2):
        raise SystemExit("outside preregistration")
    run(a.ell_min,a.ell_max,a.q_max)
