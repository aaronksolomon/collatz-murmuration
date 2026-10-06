#!/usr/bin/env python3
"""Exact postprocessing of the retained DE/R0 row; no orbit iteration."""
import hashlib
import json
from pathlib import Path
import resource

resource.setrlimit(resource.RLIMIT_CPU,(10,15))
resource.setrlimit(resource.RLIMIT_AS,(256*1024*1024,256*1024*1024))
base=Path(__file__).resolve().parents[1]
source=base/'evidence/entry-comparison.interrupted.json'
raw=source.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='17eba5c70b79305e897e3c35cab36757cfdd3756612eb101e8a720d8499fba0f'
d=json.loads(raw)
n,u=int(d['n']),int(d['u'])
D=int(d['D']); rhoL=int(d['rho_parent']); Y=int(d['entry_cap'])
P=int(d['new_num']); den=int(d['denominator']); h0=int(d['new_h']); k0=int(d['new_k'])
assert n==65 and u==41 and D==2**n-3**u and P==2*u*2**n and den==3*D
assert den*2**(h0-1)<P<=den*2**h0 and k0==(h0*u+n-1)//n
hcrit=(k0*n)//u+1
Vmax=max(D*Y-rhoL,0)
old_max_num=P+6*Vmax
threshold_num=den*2**(hcrit-1)
result={'schema':'OTTR10-DE-horizon-gate-v1',
 'source_sha256':hashlib.sha256(raw).hexdigest(),
 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'n':n,'u':u,'entry_cap':Y,'h0':h0,'k0':k0,'hcrit':hcrit,
 'Vmax':str(Vmax),'old_max_num':str(old_max_num),'denominator':str(den),
 'threshold_num':str(threshold_num),'strict_gap':str(threshold_num-old_max_num),
 'verdict':'prior_dominated_horizon_comparison' if old_max_num<=threshold_num else 'gate_open_no_witness_claim',
 'row_checks':1,'orbit_steps':0,
 'scope':'all legal children of supplied parent and declared bounded integer entrances; not absence of downward paths'}
assert result['verdict']=='prior_dominated_horizon_comparison'
output=base/'evidence/horizon-gate.json'
output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print(json.dumps(result,sort_keys=True))
