"""Exact, bounded RABT2/04 source-grid and cyclic-gluing audit (stdlib)."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json, platform, sys, time

N, U = 65, 41
D = 2**N - 3**U
COMMON = {6, 7, 12, 18, 19, 24}
EXTRAS = ({20, 21}, {8, 20}, {8, 9})

def ceil(x: F) -> int:
    return -((-x.numerator)//x.denominator)

def cyclic(profile: list[int]) -> tuple[list[F], int]:
    m = [t*N//U for t in range(U+1)]
    c = [2**(m[t+1]-m[t]) for t in range(U)]
    y = [F(1, 2**h) for h in profile]
    a, b = F(1), F(0)
    for t in range(U):
        a, b = 3*a/c[t], (3*b+y[t])/c[t]
    root = b/(1-a)
    numerator = sum(F(2**m[t]*3**(U-1-t))*y[t] for t in range(U))
    assert numerator.denominator == 1
    assert root == numerator/D
    v = [root]
    for t in range(U):
        v.append((3*v[-1]+y[t])/c[t])
    assert v[-1] == root
    return v[:-1], numerator.numerator

def main(output: Path) -> None:
    start = time.monotonic()
    out = {'status':'running','python':sys.version,'platform':platform.platform(),
           'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
           'full_R1_gate_test':False,'independent_review':False,'phases':{}}
    def save() -> None:
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    save()
    a = [(t+1)*N//U-t*N//U-1 for t in range(U)]
    profiles = [[int(t in COMMON|e) for t in range(U)] for e in EXTRAS]
    histograms, rises = [], []
    for L in profiles:
        histograms.append([L.count(0),L.count(1)])
        rises.append([t for t in range(U) if L[(t+1)%U] > L[t]])
        assert L[0] == L[1] == L[-1] == 0
        assert all(L[(t+1)%U]<=L[t]+a[t] for t in range(U))
    assert len(set(map(tuple,histograms))) == len(set(map(tuple,rises))) == 1
    vals = [cyclic(L) for L in profiles]
    roots = [v[0][0] for v in vals]
    numerators = [v[1] for v in vals]
    lower, upper = min(roots), max(roots)
    ints = list(range(ceil(lower), upper.numerator//upper.denominator+1))
    root_pins = [x for x in ints if x>0 and x%4==3 and (4*x)%3==1]
    out['phases']['triangle'] = {
        'n':N,'u':U,'D':str(D),'profiles':profiles,'histograms':histograms,
        'rises':rises,'root_numerators':list(map(str,numerators)),
        'roots':list(map(str,roots)), 'root_interval':[str(lower),str(upper)],
        'interval_integers':ints,'interval_root_pins':root_pins,
        'mechanical_windows':{str(t):''.join(map(str,a[t:t+7])) for t in (5,17)},
        'entrance_coefficients':[2**(1+a[t]) for t in (7,19)],
        'core_coefficients':[2**(1+a[t]) for t in (8,20)],
        'original_anchors':sorted({0,1,U-1}|set(rises[0])|{t+1 for t in rises[0]})}
    save()
    for q in (7,14):
        items, survivors = [], []
        for j in range(q+1):
            for k in range(j+1):
                weights = [F(q-j,q),F(j-k,q),F(k,q)]
                root = sum(w*r for w,r in zip(weights,roots))
                entry = {'j':j,'k':k,'root':str(root)}
                items.append(entry)
                if root.denominator == 1:
                    v = [sum(w*vv[0][t] for w,vv in zip(weights,vals)) for t in range(U)]
                    entry['anchor_states'] = {str(t):str(2**profiles[0][t]*v[t]) for t in out['phases']['triangle']['original_anchors']}
                    survivors.append(entry)
        out['phases'][f'grid_{q}'] = {'count':len(items),'integer_roots':survivors,'candidates':items}
        save()
    checks, int_feasible, half_feasible = 0,0,0
    counts = {}
    for c in (2,4):
        for d in (2,4):
            det = abs(9-c*d)
            n_int=n_half=0
            for q in range(1,31):
                for j in range(q+1):
                    for k in range(j+1):
                        x,y = F(j,q),F(k,q)
                        p,z = 3*x+c*y,d*x+3*y
                        checks += 1
                        if (2*p).denominator==(2*z).denominator==1:
                            n_half += 1
                            assert (2*det*x).denominator==(2*det*y).denominator==1
                        if p.denominator==z.denominator==1:
                            n_int += 1
                            assert (det*x).denominator==(det*y).denominator==1
            int_feasible+=n_int;half_feasible+=n_half
            counts[f'{c},{d}']={'integer':n_int,'half_integer':n_half,'determinant_abs':det}
    out['phases']['grid_identity'] = {'tested':checks,'integer_innovation_cases':int_feasible,'half_integer_innovation_cases':half_feasible,'by_coefficients':counts}
    assert checks < 100_000
    # FOX2's named point, checked independently against our full cyclic vectors.
    rf = F(3,7)*roots[0]+F(4,7)*roots[2]
    assert rf == F(324118247780201730287,420491770248316829)
    out['phases']['fox_fixed_control'] = {'root':str(rf),'integral':rf.denominator==1}
    out['status']='passed';out['wall_seconds']=time.monotonic()-start;save()
    print(json.dumps({k:v for k,v in out['phases']['triangle'].items() if k not in ('profiles',)},indent=2))
    print({key:len(out['phases'][key]['integer_roots']) for key in ('grid_7','grid_14')})
    print(out['phases']['grid_identity'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
    main(p.parse_args().output)
