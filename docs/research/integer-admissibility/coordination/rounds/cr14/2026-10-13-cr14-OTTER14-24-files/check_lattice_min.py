#!/usr/bin/env python3
"""Exact, preregistered OTTER14/24 checks; standard library only."""
from __future__ import annotations
import argparse
import itertools
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from typing import Any

DEADLINE_SECONDS = 45.0
START = time.monotonic()

def checkpoint() -> None:
    if time.monotonic() - START > DEADLINE_SECONDS:
        raise TimeoutError('Preregistered wall-time limit reached')

def prod(values: Any) -> Q:
    out = Q(1)
    for value in values:
        out *= value
    return out

def floor(x: Q) -> int:
    return x.numerator // x.denominator

def ceil(x: Q) -> int:
    return -((-x.numerator) // x.denominator)

def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1

def factor(A: int, B: int, P: int, r: int | Q) -> Q:
    assert r > 0
    return (A * Q(r) + B) / (P * Q(r))

def greedy_min(maps: list[tuple[int, int, int]], bases: list[int],
               steps: list[int], capacities: tuple[int, ...],
               budget: int) -> tuple[Q, list[int]]:
    signs = [1 if A > P else -1 for A, _, P in maps]
    plus = [i for i, e in enumerate(signs) if e == 1]
    minus = [i for i, e in enumerate(signs) if e == -1]
    hp = sum(capacities[i] for i in plus)
    hn = sum(capacities[i] for i in minus)
    if not -hn <= budget <= hp:
        raise ValueError('Infeasible signed index budget')
    k = [0] * len(maps)
    if budget <= hp - hn:
        for i in minus:
            k[i] = capacities[i]
        remaining, group = budget + hn, plus
    else:
        for i in plus:
            k[i] = capacities[i]
        remaining, group = hp - budget, minus
    for _ in range(remaining):
        choices = []
        for i in group:
            if k[i] < capacities[i]:
                A, B, P = maps[i]
                r = bases[i] + steps[i] * k[i]
                ratio = Q(1) + Q(B * steps[i], r * (A * (r + steps[i]) + B))
                choices.append((ratio, -i, i))
        if not choices:
            raise AssertionError('Greedy capacity exhausted')
        k[max(choices)[2]] += 1
    assert sum(e * x for e, x in zip(signs, k)) == budget
    return prod(factor(A, B, P, bases[i] + steps[i] * k[i])
                for i, (A, B, P) in enumerate(maps)), k

def validate_family(name: str, maps: list[tuple[int, int, int]],
                    bases: list[int], steps: list[int], T: int) -> dict[str, Any]:
    signs = [1 if A > P else -1 for A, _, P in maps]
    for (A, B, P), a, d, sign in zip(maps, bases, steps, signs):
        assert d % (2 * P) == 0
        assert Q((A - P) * d, P) == sign * T
        assert (A * a + B) % P == 0
        assert ((A * a + B) // P) % 2 == 1
    vector_count = budget_count = 0
    for capacities in itertools.product(range(4), repeat=4):
        checkpoint()
        minima: dict[int, Q] = {}
        for k in itertools.product(*(range(c + 1) for c in capacities)):
            vector_count += 1
            b = sum(e * x for e, x in zip(signs, k))
            value = prod(factor(A, B, P, bases[i] + steps[i] * k[i])
                         for i, (A, B, P) in enumerate(maps))
            if b not in minima or value < minima[b]:
                minima[b] = value
        hp = sum(capacities[i] for i, e in enumerate(signs) if e == 1)
        hn = sum(capacities[i] for i, e in enumerate(signs) if e == -1)
        assert set(minima) == set(range(-hn, hp + 1))
        for b, exact in minima.items():
            budget_count += 1
            actual, k = greedy_min(maps, bases, steps, capacities, b)
            assert actual == exact, (name, capacities, b, str(exact), str(actual), k)
    assert vector_count == 10000
    return {'name': name, 'maps_A_B_P': maps, 'bases': bases, 'steps': steps,
            'common_moment_step': T, 'capacity_tuples': 256,
            'enumerated_index_vectors': vector_count,
            'budgets_checked': budget_count, 'all_exact_minima_match': True}

def c1_panel() -> dict[str, Any]:
    x = [47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125]
    e = [1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3]
    u, n = len(x), sum(e)
    assert (u, n) == (17, 27)
    assert [v2(3*r+1) for r in x] == e
    z = [(3*r+1)//(2**a) for r,a in zip(x,e)]
    assert prod(Q(y,r) for y,r in zip(z,x)) == 1
    delta = sum(y-r for y,r in zip(z,x))
    assert delta == 120
    E = [0]
    for a in e:
        E.append(E[-1]+a)
    L = [(n*t)//u-E[t] for t in range(u+1)]
    assert min(L) == 0 and L[-1] == 0
    D = 2**n-3**u
    rho = sum(2**((n*t)//u)*3**(u-1-t) for t in range(u))
    assert (D,rho) == (5077565,548440271)
    M = Q(rho,D)
    caps = [2**(h+1)*M for h in L[:-1]]
    assert all(Q(r)<U for r,U in zip(x,caps))
    rows = []
    for i in range(u):
        for j in range(u):
            if (e[i],e[j]) != (1,2):
                continue
            checkpoint()
            C = 4*delta+x[j]-2*x[i]
            assert C % 8 == 3
            lower = max(Q(0), Q(-C,2))
            upper = min(caps[i], (caps[j]-C)/2)
            target = factor(3,1,2,x[i])*factor(3,1,4,x[j])
            row: dict[str, Any] = {'expanding_phase': i, 'contracting_phase': j,
                    'original_pair': [x[i],x[j]], 'moment_line_constant': C,
                    'caps': [str(caps[i]),str(caps[j])],
                    'strict_real_interval': [str(lower),str(upper)],
                    'original_pair_product_ratio': str(target)}
            if upper <= lower:
                row.update(real_moment_feasible=False,real_joint_feasible=False,
                           integer_moment_feasible=False, separator=False)
            else:
                infimum = factor(3,1,2,upper)*factor(3,1,4,2*upper+C)
                real_ok = infimum < target
                lo = 3+4*(floor((lower-3)/4)+1)
                hi = 3+4*(ceil((upper-3)/4)-1)
                row.update(real_moment_feasible=True,real_joint_feasible=real_ok,
                           real_infimum_over_target=str(infimum/target),
                           native_start_bounds=[lo,hi],integer_moment_feasible=(lo<=hi))
                if lo<=hi:
                    terminal = 2*hi+C
                    assert hi>lower and Q(hi)<upper
                    assert v2(3*hi+1)==1 and v2(3*terminal+1)==2
                    integer_min=factor(3,1,2,hi)*factor(3,1,4,terminal)
                    row.update(integer_minimizer_pair=[hi,terminal],
                               integer_minimum_over_target=str(integer_min/target),
                               integer_minimum_rejects=(integer_min>target),
                               minimum_equal_target=(integer_min==target),
                               separator=(real_ok and integer_min>target))
                else:
                    row.update(separator=False, integer_moment_absence_only=real_ok)
            rows.append(row)
    return {'source': 'BISON14/02 canonical C1, blob 369f9f5f10d2cdee7209b6b6d0c685d2581aa940',
            'source_validation': {'u':u,'n':n,'D':D,'rho_mechanical':rho,
                                  'canonical_heights':L,'exact_product':True,'moment_defect':delta},
            'pair_count':len(rows),
            'real_moment_feasible':sum(r['real_moment_feasible'] for r in rows),
            'real_joint_feasible':sum(r['real_joint_feasible'] for r in rows),
            'integer_moment_feasible':sum(r['integer_moment_feasible'] for r in rows),
            'integer_minimum_rejects':sum(r.get('integer_minimum_rejects',False) for r in rows),
            'strict_real_vs_integer_minimum_separators':sum(r['separator'] for r in rows),
            'pairs':rows}

def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args=parser.parse_args()
    result: dict[str,Any]={'status':'in_progress'}
    try:
        result['C1']=c1_panel()
        result['validation']=[
            validate_family('S',[(3,1,2),(3,1,4),(3,1,4),(3,1,4)],
                            [3,1,9,17],[4,8,8,8],2),
            validate_family('B',[(3,1,2),(9,5,4),(3,1,4),(3,1,8)],
                            [3,7,1,13],[20,8,40,16],10)]
        result['status']='completed'
    except Exception as exc:
        result['status']='failed_or_partial'
        result['error']=repr(exc)
        raise
    finally:
        result['elapsed_seconds']=time.monotonic()-START
        args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result['C1'].items() if k not in ('pairs','source_validation')},indent=2))
    print(json.dumps(result['validation'],indent=2))
    print('SEPARATORS',json.dumps([r for r in result['C1']['pairs'] if r['separator']],indent=2))
    print('OUTPUT',str(args.output),'SECONDS',result['elapsed_seconds'])

if __name__=='__main__':
    main()
