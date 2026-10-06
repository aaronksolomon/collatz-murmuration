#!/usr/bin/env python3
import json
u=137_528_045_312
z=80_448_749_305
R=[2,4,6,7,9,11,12,14,16,18,19,21,23,24,26,28]
def U(t): return (t*z)//u
rows=[]
for r in R:
    ur=U(r)
    q=ur+60
    tau=(q*u+z-1)//z
    assert U(tau-1)<=q-1
    assert U(tau)>=q
    rows.append({'r':r,'U_r':ur,'tau_r':tau,'U_tau_minus_1':U(tau-1),'U_tau':U(tau)})
print(json.dumps({'row':[217976794617,u,z],'rows':rows},indent=2,sort_keys=True))
