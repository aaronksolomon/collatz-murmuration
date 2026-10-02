#!/usr/bin/env python3
"""CR10 KITE10 PI/R0 bounded exact checks. Standard library only.
See run.md for fixed domain, limits, and interpretation. No cycle search.
"""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
import resource
import sys
import time
from fractions import Fraction

ROWS = [(13, 8), (21, 13), (27, 17), (46, 29), (485, 306)]
CAP = 80000
MAX_PHASES = 306
MAX_BITS = 8192
MAX_SUBSET_CELLS = 16
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'evidence')
OUT.mkdir(parents=True, exist_ok=True)
START = time.monotonic()
resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
visits = 0
counts: dict[str, int] = {}

def checkpoint() -> None:
    data = {'visits': visits, 'counts': counts, 'elapsed_s': time.monotonic()-START}
    tmp = OUT/'checkpoint.tmp'
    tmp.write_text(json.dumps(data, sort_keys=True, indent=2)+'\n')
    tmp.replace(OUT/'checkpoint.json')

def visit(kind: str) -> None:
    global visits
    visits += 1
    counts[kind] = counts.get(kind, 0) + 1
    if visits > CAP or time.monotonic()-START > 25:
        checkpoint()
        raise RuntimeError('Preregistered visit or wall cap reached; no impossibility inference')
    if visits % 10000 == 0:
        checkpoint()

def ceil_log2(x: Fraction) -> int:
    r = 0
    while (1 << r) * x.denominator < x.numerator:
        r += 1
    return r

def ceildiv(a: int, b: int) -> int:
    return (a+b-1)//b

def frac(x: Fraction) -> dict[str, str]:
    assert x.numerator.bit_length() <= MAX_BITS
    assert x.denominator.bit_length() <= MAX_BITS
    return {'numerator': str(x.numerator), 'denominator': str(x.denominator)}

def factors(seq: list[int], k: int) -> set[tuple[int, ...]]:
    ans = set()
    for t in range(len(seq)):
        visit('factor_start')
        ans.add(tuple(seq[(t+j) % len(seq)] for j in range(k)))
    return ans

def plateau_max(L: list[int], h: int) -> int:
    u = len(L)
    if all(x == h for x in L):
        return u-1
    ans = 0
    for t in range(u):
        visit('plateau_start')
        if L[t] != h or L[(t-1) % u] == h:
            continue
        length = 1
        while length < u and L[(t+length) % u] == h:
            length += 1
        ans = max(ans, length-1)
    return ans

def fixture(n: int, u: int, central: bool = False) -> dict:
    z = n-u
    assert 0 < z < u and math.gcd(n,u) == 1 and u <= MAX_PHASES
    D = (1 << n) - 3**u
    assert D > 1
    U = [(t*z)//u for t in range(u+1)]
    a = [U[t+1]-U[t] for t in range(u)]
    L = [0] * u
    for t in range(1,u):
        if a[t-1] == 1 and (not central or ceildiv(u,3) <= t <= (2*u)//3):
            L[t] = 1
    assert any(L)
    g = [a[t]+L[t]-L[(t+1)%u] for t in range(u)]
    assert min(g) >= 0 and sum(g) == z
    e = [(t*n)//u-L[t] for t in range(u)]
    assert e[0] == 0 and all(e[t] < e[t+1] for t in range(u-1))
    rho = sum((1 << e[t])*3**(u-1-t) for t in range(u))
    rho0 = sum((1 << ((t*n)//u))*3**(u-1-t) for t in range(u))
    cells = []
    for t in range(u):
        visit('profile_phase')
        for h in range(1,L[t]+1):
            A = (t*n)//u-h-2
            B = u-t-1
            assert A >= 0 and B >= 0
            cells.append((t, h, (1 << A)*3**B))
    S = sum(w for _,_,w in cells)
    assert rho0-rho == 4*S
    gamma = math.gcd(*(w for _,_,w in cells))
    p = min(t for t,h,w in cells)
    q = max(t for t,h,w in cells)
    gamma_formula = (1 << (e[p]-2))*3**(u-q-1)
    assert gamma == gamma_formula
    # C < M follows from (q^u-1)/(q-1) < u q^u for q>1.
    M = Fraction(2*u*(1 << n), 3*D)
    states = []
    x0 = Fraction(rho,D)
    x = x0
    for t in range(u):
        visit('rational_state')
        assert x > 0 and x <= M*(1 << L[t])
        assert x.denominator % 2 == 1 and x.numerator % 2 == 1
        y = (3*x+1)/(1 << (1+g[t]))
        assert y.denominator % 2 == 1 and y.numerator % 2 == 1
        states.append(x)
        x = y
    assert x == x0 and len(set(states)) == u
    k0 = ceildiv(ceil_log2(M)*u,n)
    k1 = ceildiv(ceil_log2(2*M)*u,n)
    kg = ceildiv(ceil_log2(4*M)*u,n)
    assert kg <= 24  # preregistered small observation-depth cap
    max0, max1 = plateau_max(L,0), plateau_max(L,1)
    pg = len(factors(g, kg))
    data = {'n':n,'u':u,'z':z,'profile':'central-bottom' if central else 'all-bottom',
            'L':L,'D':str(D),'rho':str(rho),'S':str(S),
            'gamma':str(gamma),'p':p,'q':q,'cyclic_seam_distance':p+u-q,
            'support':len(cells),'exposure_gt_D':S-min(w for _,_,w in cells)>D,
            'root':frac(x0),'min_odd_state':frac(min(states)),
            'integer_root':x0.denominator==1,'M_upper_envelope':frac(M),
            'k0_using_M':k0,'k1_using_M':k1,'max_flat0_transitions':max0,
            'max_flat1_transitions':max1,
            'K1_using_M_pass':max0<=2*k0 and max1<=2*k1,
            'K3_gcd_using_M_pass':gamma<32*M*M,
            'K3_seam_using_M_pass':p+u-q<=2*k0+2,
            'global_H1_depth_using_M':kg,'gap_factor_count_at_depth':pg,
            'global_H1_distinctness_pass':pg==u,
            'basin_lower_bound_instantiated':False,
            'full_integer_genealogy_instantiated':x0.denominator==1}
    if not central and len(cells) <= MAX_SUBSET_CELLS:
        # These are ambient bottom cells: the induced poset is an antichain,
        # so all subsets are all upper filters of this exact parent.
        weights = [w for t,h,w in cells]
        mass = 0
        old_gray = 0
        neutral = []
        digest = hashlib.sha256()
        for i in range(1,1 << len(weights)):
            visit('nonempty_upper_filter')
            gray = i ^ (i >> 1)
            changed = gray ^ old_gray
            j = changed.bit_length()-1
            mass += weights[j] if gray & changed else -weights[j]
            residue = mass % D
            digest.update(f'{gray}:{residue}\n'.encode())
            if residue == 0:
                neutral.append({'mask':gray,'mass':str(mass)})
            old_gray = gray
        data['complete_upper_filter_audit'] = {
            'weights':[str(w) for w in weights],
            'nonempty_count':(1 << len(weights))-1,
            'neutral_count':len(neutral),'neutral_witnesses':neutral,
            'gray_residue_sha256':digest.hexdigest()}
    else:
        data['complete_upper_filter_audit'] = None
    checkpoint()
    return data

def main() -> None:
    factor_checks = []
    for n,u in ROWS:
        z = n-u
        a = [((t+1)*z)//u-(t*z)//u for t in range(u)]
        for k in range(1,min(12,u-1)+1):
            fs = factors(a,k)
            assert len(fs) <= k+1
            assert all(k+sum(v) >= (k*n)//u for v in fs)
            factor_checks.append({'n':n,'u':u,'k':k,'count':len(fs)})
    fixtures = [fixture(n,u) for n,u in ROWS]
    fixtures.append(fixture(485,306,central=True))
    result = {'schema':'KITE10-PI-R0-check-v1','scope':'candidate evidence, no positive integer cycle census',
              'factor_checks':factor_checks,'fixtures':fixtures,
              'visits':visits,'counts':counts,'elapsed_s':time.monotonic()-START,
              'python_version':sys.version,'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (OUT/'results.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    checkpoint()
    print(json.dumps({'visits':visits,'counts':counts,'elapsed_s':result['elapsed_s'],
                      'results':str(OUT/'results.json')},sort_keys=True))

if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        checkpoint()
        (OUT/'failure.json').write_text(json.dumps({'error':repr(exc),'visits':visits},indent=2)+'\n')
        raise
