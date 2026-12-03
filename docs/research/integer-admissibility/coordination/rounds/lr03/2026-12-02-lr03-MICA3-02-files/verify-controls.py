"""Fixed-list exact controls, using the unchanged frozen LR02 evaluator."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import hashlib, importlib.util, json, math, platform, time

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent.parent/"lr02"/"2026-11-26-lr02-CPR1-01-files"/"evaluate.py"
EXPECTED="944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae"
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==EXPECTED
START=time.monotonic()
def tick():
    assert time.monotonic()-START<60,"Fixed-list wall-time limit"
def frac(d):
    return F(int(d["numerator"]),int(d["denominator"]))
def provenance(generator,reason,contrast):
    return {"generator":generator,"reason":reason,
      "prior_coverage":"MICA3/01 fixed-above-third and bounded-complexity decay; not a retained critical counterfamily",
      "contrast":contrast,"phase":"actual supplied entrance; first J odd run and terminal m=31 run retained"}
q=4273
A0=(31*2**q+1)//3**8
assert A0*3**8==31*2**q+1
x0=2**8*A0-1
E=937
A1=(661*2**E+1)//3**8
assert A1*3**8==661*2**E+1
x1=2**8*A1-1
requests=[
 {"seed":255,"length":19,"expected_row":[19,10],
  "provenance":provenance("x=255; first 19 actual shortcut steps",
    "Preserve actual first-reset correction failure and eventual crossing to 29 for the proposed m=31 boundary.",
    "Boundary data 256-243=13 have slack; their own middle fails.")},
 {"seed":str(x0),"length":4286,"expected_row":[4286,13],
  "provenance":provenance("A=(31*2^4273+1)/3^8; x=2^8*A-1; word 1^8 0^4273 1^5",
    "Verify exact least pure-even repair for fixed m31,J8,r5, including full native join and actual lift.",
    "Repair is critical but root share <14*2^-4273.")},
 {"seed":str(x1),"length":956,"expected_row":[956,14],
  "provenance":provenance("A=(661*2^937+1)/3^8; x=2^8*A-1; word 1^8 0^937 1 0^5 1^5",
    "Verify the one-odd repair via 661 -> 992 ->31, with the complete parent retained.",
    "Shorter than the pure-even repair, still unaligned; not a global minimum repair.")}
]
assert sum(r["length"] for r in requests)==5261
modulus=3**8;period=2*3**7
exponents={}
for m in (31,661):
    successes=[j for j in range(1,period+1) if (m*pow(2,j,modulus)+1)%modulus==0]
    assert len(successes)==1
    exponents[str(m)]=successes[0]
assert exponents=={"31":4273,"661":937}
spec=importlib.util.spec_from_file_location("lr02_frozen_mica3_controls",SOURCE)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
records=[]
checks=[]
for i,request in enumerate(requests):
    tick()
    record=module.evaluate_request(request)
    assert record["evaluator_sha256"]==EXPECTED
    actual=record["observed_or_lifted"] or record["least"]
    assert int(actual["start"])==int(request["seed"])
    assert actual["survives_above_two"] and actual["full_native_join"]
    if i==0:
        assert int(actual["end"])==29
        assert actual["word"]=="1"*8+"0"*5+"100100"
    else:
        expected_word=("1"*8+"0"*q+"1"*5) if i==1 else ("1"*8+"0"*E+"1"+"0"*5+"1"*5)
        assert actual["word"]==expected_word
        assert int(actual["end"])==242
        values=list(map(int,actual["states"]))
        m=min(v for v in values[:-1] if v%2)
        assert m==31
        expected_first=8+q if i==1 else 8+E+6
        assert values.index(31)==expected_first
        assert frac(actual["correction_product"])<=(1+F(1,93))**3
        theta=frac(actual["theta"]);rootshare=frac(actual["root_share"])
        beta=F(int(actual["rho"]),2**actual["n"])
        assert theta<F(1,4) and beta<7
        assert rootshare<F(14,int(actual["start"]))
        power=q if i==1 else E
        assert int(actual["start"])>2**power and rootshare<F(14,2**power)
    records.append(record)
    checks.append({"request_index":i,"n":actual["n"],"u":actual["u"],
      "start_bit_length":int(actual["start"]).bit_length(),"end":actual["end"],
      "lift":actual["lift"],"least_address_equals_supplied":actual["start"]==record["least"]["least_positive_address"],
      "survives_above_two":actual["survives_above_two"],"source_distinct":actual["source_distinct"],
      "full_native_join":actual["full_native_join"]})

# Exact count-row recovery for the single predeclared scalar control x=255.
x=255;z=6560;m=31;y=242;J=8;r=5
Cmax=(1+F(1,3*m))**3
Chead=F((x+1)*z,x*(z+1))
Ctail=F((m+1)*y,m*(y+1))
assert Chead*Ctail<Cmax
assert F(616,615)>Cmax/(Chead*Ctail)
rows=[]
u=0
for n in range(3,513):
    tick()
    while 3**(u+1)<2**n:u+=1
    ell=n-J-r;b=u-J-r
    if b<=0 or ell<=b:continue
    theta=F(3**u,2**n);g=1-theta
    R=(F(y,x)-theta)/g;C=F(y,x)/theta
    CV=F(2**ell*m,3**b*z);Cpre=F(2**(n-r)*m,3**(u-r)*x)
    if not (F(1,4)<=R<=F(7,4) and 1<CV and Chead*Ctail<=C<=Cmax):continue
    if Cpre-1-F(1,x)>F(8,m*m) or CV-1>F(80,m*m):continue
    rows.append({"n":n,"u":u,"ell":ell,"b":b,"R":str(R),"C":str(C),"CV":str(CV)})
summary={"python":platform.python_version(),"source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "evaluator_sha256":EXPECTED,"requests":3,"supplied_native_steps":5261,
 "actual_evaluator_state_steps":sum(r["least"]["n"]+(r["observed_or_lifted"]["n"] if r["observed_or_lifted"] else 0) for r in records),
 "least_exponents_mod_6561":exponents,"checks":checks,
 "boundary_255":{"coupled_rows":rows,"critical_first_middle_factor_exceeds_budget":True,
 "joint_product":"13/256","primitive_radical":78,"primitive_height":256,
 "unit_constant_radical_gate":78**24<=256**23},
 "elapsed_seconds":time.monotonic()-START,"failures":0}
texts={
 "requests.jsonl":"".join(json.dumps(r,sort_keys=True)+"\n" for r in requests),
 "witnesses-01.jsonl":"".join(json.dumps(r,sort_keys=True)+"\n" for r in records),
 "controls-summary.json":json.dumps(summary,indent=2)+"\n"
}
total=sum(len(t.encode()) for t in texts.values())
assert total<=8*1024*1024
for name,text in texts.items():(HERE/name).write_text(text,encoding="utf-8")
print(json.dumps({"requests":3,"steps":5261,"elapsed_seconds":summary["elapsed_seconds"],
 "output_bytes":total,"witness_bytes":len(texts["witnesses-01.jsonl"].encode()),
 "coupled_rows_255":rows,"checks":checks,"failures":0},indent=2))

