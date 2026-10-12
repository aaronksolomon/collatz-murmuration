#!/usr/bin/env python3
"""EIGER01/07 second bounded preregistration: three same-word factor tests."""
import hashlib
import json
from pathlib import Path
P=Path(__file__).parent
source=json.loads((P/'results.json').read_text())
witness=source['success']
assert witness is not None
w=witness['word_bits']
N,U,Z=485,306,179
D=2**N-3**U
L=witness['bridge_heights']
a=[(t+1)*Z//U-t*Z//U for t in range(U)]
g=[a[t]+L[t]-L[t+1] for t in range(U)]
assert len(w)==N and sum(g)==Z
omega=[2**(t+t*Z//U)*3**(U-1-t) for t in range(U)]
rho_mech=sum(omega)
M=max(L)
positions=[]
index=0
for t in range(U):
    assert w[index]=='1'
    positions.append(index)
    index+=1+g[t]
assert index==N

def exact_b(c):
    b=0
    while (2**b)*D<=c:b+=1
    return b

def factor_at(j,b):return ''.join(w[(j+k)%N] for k in range(b))

def census(b,subset):
    seen={}
    collision=None
    for j in subset:
        f=factor_at(j,b)
        if f in seen and collision is None:collision={'phase_1':seen[f],'phase_2':j,'common_factor':f}
        else:seen.setdefault(f,j)
    return {'starts':len(subset),'distinct':len(seen),'collision':collision}


res={'row':{'n':N,'u':U,'z':Z},'prefix_RB':witness['R_B'],'prefix_B':witness['B'],
     'h_tests':{},'global':{}}
for h in (2,M):
    b=exact_b((2**(h+2))*rho_mech)
    subset=[positions[t] for t in range(U) if L[t]<=h]
    allc=census(b,range(N))
    local=census(b,subset)
    res['h_tests'][str(h)]={'b':b,'Nlow':len(subset),'all_factor_count':allc['distinct'],
                            'all_collision':allc['collision'], 'local':local,
                            'E06_coarse_rejects':len(subset)>allc['distinct'],
                            'exact_local_factor_rejects':local['collision'] is not None}
full_b=exact_b(6*(2**M)*rho_mech+D)
full=census(full_b,range(N))
res['global']={'b':full_b,'all':full,'exact_global_factor_rejects':full['collision'] is not None}
path=P/'factor-results.json'
path.write_text(json.dumps(res,indent=2,sort_keys=True)+'\n')
print(json.dumps(res,indent=2,sort_keys=True))
print('script_sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
print('result_sha256',hashlib.sha256(path.read_bytes()).hexdigest())
