#!/usr/bin/env python3
"""R3V: verify the two-prime contradiction found by BISON10 R3."""
from __future__ import annotations
import argparse, hashlib, json, time
from pathlib import Path

INPUT_SHA="7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960"
N,U,Z,ROOT=24727,15601,9126,171816095
EXPECTED={
  10427:{"baseline":-2,"terms":{4728:-1,7582:-1,7733:-1,7820:1,12990:1},"forced":0},
  14029:{"baseline":-3,"terms":{4728:1,4983:1,10408:1,12037:-1,12902:-1},"forced":1},
}

def vp(n:int,p:int)->int:
    e=0
    while n%p==0:
        n//=p; e+=1
    return e

def atomic(path:Path,obj:dict)->None:
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
    tmp.replace(path)

def main()->int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args(); start=time.monotonic()
    out={"run":"R3V","status":"working","input_sha256":INPUT_SHA}
    try:
        raw=a.input.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==INPUT_SHA
        d=json.loads(raw); lo,hi=d["minus"],d["plus"]
        assert len(lo)==U and len(hi)==U and lo[0]==hi[0]==ROOT
        mech=[((t+1)*Z)//U-(t*Z)//U for t in range(U)]
        eligible=[t for t in range(1,U) if mech[t-1]==1]
        h=[0]*U
        for i,t in enumerate(eligible): h[t]=int(i%2==0)
        ex=[mech[t]+h[t]-h[(t+1)%U]+1 for t in range(U)]
        assert sum(ex)==N
        got={}
        records=0
        for p in EXPECTED:
            baseline=0; terms={}
            for t in range(U):
                cs=[]
                for x in (lo[t],hi[t]):
                    y,rem=divmod(3*x+1,1<<ex[t])
                    assert rem==0 and y>0 and y%2==1
                    cs.append(vp(y,p)-vp(x,p)); records+=1
                baseline+=cs[0]
                delta=cs[1]-cs[0]
                if delta: terms[t]=delta
            e=EXPECTED[p]
            assert baseline==e["baseline"] and terms==e["terms"]
            t0=4728; delta=terms[t0]
            rem=[v for t,v in terms.items() if t!=t0]
            intervals={}
            for choice in (0,1):
                b=baseline+choice*delta
                intervals[str(choice)]=[
                    b+sum(min(0,v) for v in rem),
                    b+sum(max(0,v) for v in rem),
                ]
            allowed=[choice for choice in (0,1) if intervals[str(choice)][0]<=0<=intervals[str(choice)][1]]
            assert allowed==[e["forced"]]
            got[str(p)]={"baseline":baseline,"terms":{str(k):v for k,v in terms.items()},
                         "phase_4728_intervals":intervals,
                         "forced_choice":"plus" if allowed[0] else "minus"}
        assert got["10427"]["forced_choice"]=="minus"
        assert got["14029"]["forced_choice"]=="plus"
        out.update(status="complete",records=records,prime_equations=got,
                   contradiction={"phase":4728,"10427":"minus","14029":"plus"},
                   fixed_cube_exact_product_ruled_out=True)
    except Exception as exc:
        out.update(status="incomplete",error_type=type(exc).__name__,error=str(exc))
    out["elapsed_seconds"]=time.monotonic()-start
    atomic(a.output,out)
    print(json.dumps(out,indent=2,sort_keys=True))
    return 0 if out["status"]=="complete" else 2

if __name__=="__main__":
    raise SystemExit(main())
