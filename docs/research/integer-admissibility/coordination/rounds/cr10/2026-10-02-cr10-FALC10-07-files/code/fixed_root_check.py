#!/usr/bin/env python3
"""FALC10-FIXROOT-1: deterministic, preregistered exact control replay."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import sys
import time

NODE_CAP = 5000
WALL_CAP = 40.0
DIVISOR_TARGET_CAP = 1_000_000

@dataclass(frozen=True)
class Fixture:
    name: str
    gaps: tuple[tuple[int, ...], ...]
    root: int
    known: tuple[int, int, int]

FIXTURES = (
    Fixture('A', ((0, 1), (0,), (0, 2)), 11, (11, 247, 371)),
    Fixture('B', ((0,), (0, 1), (1, 1)), 7, (7, 155, 385)),
    Fixture('C', ((0, 1), (1, 1), (0,)), 155, (155, 385, 7)),
)

class Budget:
    def __init__(self) -> None:
        self.started = time.monotonic()
        self.counts: dict[str, int] = {}

    def tick(self, label: str) -> None:
        self.counts[label] = self.counts.get(label, 0) + 1
        if sum(self.counts.values()) > NODE_CAP:
            raise RuntimeError('preregistered candidate cap exceeded')
        if time.monotonic() - self.started > WALL_CAP:
            raise RuntimeError('preregistered wall limit reached')


def affine(gaps: tuple[int, ...]) -> tuple[int, int, int]:
    a, b, c = 1, 1, 0
    for gap in gaps:
        if gap < 0:
            raise ValueError('negative gap')
        a, b, c = 3*a, b*(1 << (gap+1)), 3*c+b
    return a, b, c


def trace(x: int, gaps: tuple[int, ...]) -> list[int] | None:
    values = [x]
    for gap in gaps:
        if x <= 0 or x % 2 == 0 or x % 3 == 0:
            return None
        numerator = 3*x+1
        exponent = (numerator & -numerator).bit_length()-1
        if exponent != gap+1:
            return None
        x = numerator >> exponent
        values.append(x)
    return values if x > 0 and x % 2 and x % 3 else None


def divisors(n: int) -> list[int]:
    if not 0 < n <= DIVISOR_TARGET_CAP:
        raise ValueError(f'divisor target outside preregistered bound: {n}')
    low, high = [], []
    for d in range(1, math.isqrt(n)+1):
        if n % d == 0:
            low.append(d)
            if d*d != n:
                high.append(n//d)
    return low+high[::-1]


def incoming(gaps: tuple[int, ...], phase: int, depth: int) -> int:
    word = tuple(gaps[(phase-depth+j) % len(gaps)] for j in range(depth))
    _, b, c = affine(word)
    modulus = 3**depth
    return c*pow(b, -1, modulus) % modulus


def truncated_v3(n: int, depth: int) -> int:
    if n == 0:
        return depth
    result = 0
    while result < depth and n % 3 == 0:
        result += 1
        n //= 3
    return result


def run_fixture(fix: Fixture, budget: Budget) -> dict:
    maps = [affine(g) for g in fix.gaps]
    (a1, b1, c1), (a2, b2, c2), (a3, b3, c3) = maps
    first = trace(fix.root, fix.gaps[0])
    assert first is not None
    r, s = first[0], first[-1]
    v = math.gcd(r, s)
    U, V = s//v, r//v
    K, T = b2*b3*V-a2*a3*U, a3*c2+b2*c3
    G = v*K-T
    assert K > 0 and math.gcd(K, 6) == 1
    gaps = tuple(itertools.chain.from_iterable(fix.gaps))
    u, n = len(gaps), len(gaps)+sum(gaps)
    D = (1 << n)-3**u
    rho = a2*a3*c1+b1*a3*c2+b1*b2*c3
    assert b1*G == D*r-rho
    heights = [0]
    for j, g in enumerate(gaps):
        mechanical_gap = n*(j+1)//u-n*j//u-1
        heights.append(heights[-1]+mechanical_gap-g)
    canonical = min(heights) >= 0 and heights[-1] == 0

    def admit(x2: int, x3: int) -> dict | None:
        second, third = trace(x2, fix.gaps[1]), trace(x3, fix.gaps[2])
        if second is None or third is None:
            return None
        paths = [first, second, third]
        sources = list(itertools.chain.from_iterable(p[:-1] for p in paths))
        images = list(itertools.chain.from_iterable(p[1:] for p in paths))
        if len(set(sources)) != u or len(set(images)) != u:
            return None
        if math.prod(sources) != math.prod(images):
            return None
        y2, y3 = second[-1], third[-1]
        v2, v3 = math.gcd(x2, y2), math.gcd(x3, y3)
        P, Q = (U, y2//v2, y3//v3), (V, x2//v2, x3//v3)
        a, b = math.gcd(P[0], Q[1]), math.gcd(P[0], Q[2])
        c, d = math.gcd(P[1], Q[0]), math.gcd(P[1], Q[2])
        e, f = math.gcd(P[2], Q[0]), math.gcd(P[2], Q[1])
        assert P == (a*b, c*d, e*f) and Q == (c*e, a*f, b*d)
        assert c2 % v2 == 0 and c3 % v3 == 0
        assert K*d == b3*e*(c2//v2)+a2*a*(c3//v3)
        assert K*f == a3*b*(c2//v2)+b2*c*(c3//v3)
        return dict(paths=paths, sources=sources, images=images,
                    factors=[a,b,c,d,e,f], v2=v2, v3=v3,
                    closed=sorted(sources)==sorted(images))

    factor_set: dict[tuple[int,int], dict] = {}
    tuple_start = budget.counts.get('factor_tuple', 0)
    for a, c, v2, v3 in itertools.product(divisors(U), divisors(V),
                                         divisors(c2), divisors(c3)):
        budget.tick('factor_tuple')
        b, e = U//a, V//c
        dnum = b3*e*(c2//v2)+a2*a*(c3//v3)
        fnum = a3*b*(c2//v2)+b2*c*(c3//v3)
        if dnum % K or fnum % K:
            continue
        d, f = dnum//K, fnum//K
        if math.gcd(c*d,a*f) != 1 or math.gcd(e*f,b*d) != 1:
            continue
        pair = v2*a*f, v3*b*d
        data = admit(*pair)
        if data is not None:
            assert data['factors'] == [a,b,c,d,e,f]
            assert (data['v2'],data['v3']) == (v2,v3)
            assert pair not in factor_set
            factor_set[pair] = data
    rectangle_set: set[tuple[int,int]] = set()
    target = U*V*b2*b3*c2*c3
    rect_start = budget.counts.get('rectangle_divisor', 0)
    for q1 in divisors(target):
        budget.tick('rectangle_divisor')
        q2 = target//q1
        numerator2, numerator3 = q1+U*a3*c2, q2+U*a2*c3
        if numerator2 % K or numerator3 % K:
            continue
        pair = numerator2//K, numerator3//K
        if admit(*pair) is not None:
            rectangle_set.add(pair)
    assert set(factor_set) == rectangle_set
    known_pair = fix.known[1:]
    assert known_pair in factor_set
    output = dict(name=fix.name, gaps=fix.gaps, r=r, s=s, U=U, V=V,
                  v=v, K=K, T=T, G=G, canonical_heights=heights,
                  canonical_display=canonical, divisor_target=target,
                  factor_tuples=budget.counts['factor_tuple']-tuple_start,
                  rectangle_divisors=budget.counts['rectangle_divisor']-rect_start,
                  decoder_agreement=True, admitted=[])
    for (x2,x3), data in sorted(factor_set.items()):
        a,b,c,d,e,f = data['factors']
        p, q = data['v2']*c, data['v3']*b
        assert c2*V % p == 0 and c3*U % q == 0
        t = Fraction(p,q)
        assert x2 == U*(a3*c2+b2*c3*t)/K
        assert x3 == (b3*V*c2/t+a2*U*c3)/K
        assert (K*x2-U*a3*c2)*(K*x3-U*a2*c3) == target
        genealogy = []
        for depth in range(1,5):
            budget.tick('genealogy_assignment')
            mod3, m = 3**depth, 2*3**depth
            direct = all(x % mod3 == incoming(gaps,j,depth)
                         for j,x in enumerate(data['sources']))
            root_ok = r % mod3 == incoming(gaps,0,depth)
            assert root_ok == (G % m == 0)
            predicted = G % m == 0 and (p-q) % m == 0
            assert direct == predicted
            if root_ok:
                label2 = x2 % mod3 == s % mod3
                label3 = x3 % mod3 == (a2*s+c2)*pow(b2,-1,mod3) % mod3
                assert label2 == label3 == direct
                assert direct == ((K*x2-U*T) % (b2*m) == 0)
                if direct and abs(Fraction(x2)-Fraction(U*T,K)) < Fraction(b2*m,K):
                    assert x2 == Fraction(U*T,K) and t == 1
            genealogy.append(dict(k=depth, root_compatible=root_ok,
                                  all_phase=direct, divisor_difference=p-q))
        all_nodes = list(itertools.chain.from_iterable(data['paths']))
        toy_ok = all(5 < x < 1000 for x in all_nodes)
        cbr_ok = None
        if canonical:
            cbr_ok = all(Fraction(x) < Fraction((1 << (heights[j]+1))*(1<<n)*r,3**u)
                         and Fraction(data['images'][j]) <
                         Fraction((1 << (heights[(j+1)%u]+1))*(1<<n)*r,3**u)
                         for j,x in enumerate(data['sources']))
        item = dict(entrances=[r,x2,x3], paths=data['paths'], factors=data['factors'],
                    v2=data['v2'], v3=data['v3'], p=p, q=q,
                    exact_product=True, closed=data['closed'], genealogy=genealogy,
                    toy_window=toy_ok, cbr_window=cbr_ok,
                    basin=min(data['sources']) >= 2**71)
        output['admitted'].append(item)
        if (x2,x3) == known_pair:
            output['known_control'] = item
    if fix.name == 'C':
        known = output['known_control']['genealogy'][1]
        assert known['root_compatible'] and not known['all_phase']
    residue_sizes = {}
    map27 = {}
    for depth in range(1,5):
        modulus = 3**depth
        images = set()
        for X in range(1,modulus):
            if X % 3 == 0:
                continue
            budget.tick('residue_map')
            Y = U*c3*(a2*X+c2)*pow(K*X-U*a3*c2,-1,modulus) % modulus
            inverse = U*c2*(a3*Y+c3)*pow(K*Y-U*a2*c3,-1,modulus) % modulus
            assert Y % 3 and inverse == X
            images.add(Y)
            if depth == 3:
                map27[X] = Y
        assert len(images) == 2*3**(depth-1)
        residue_sizes[str(depth)] = len(images)
    for X, Xprime in itertools.combinations(map27, 2):
        budget.tick('isometry_pair')
        assert truncated_v3(X-Xprime,3) == truncated_v3(map27[X]-map27[Xprime],3)
    output['bijective_residue_sizes'] = residue_sizes
    output['isometry_pairs'] = math.comb(len(map27),2)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    budget = Budget()
    report = dict(run_id='FALC10-FIXROOT-1', execution_count=1,
                  python=sys.version.split()[0], node_cap=NODE_CAP,
                  wall_cap_seconds=WALL_CAP,
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  fixtures=[], status='running')
    exit_code = 0
    try:
        for fix in FIXTURES:
            report['fixtures'].append(run_fixture(fix,budget))
            args.output.parent.mkdir(parents=True,exist_ok=True)
            args.output.write_text(json.dumps(report,indent=2)+'\n')
        budget.tick('rejected_root_fixture')
        report['A_root3'] = dict(actual_first_block=trace(3,FIXTURES[0].gaps[0]),
                                interpretation='root fails the prescribed actual first block; not a K<=0 survivor')
        assert report['A_root3']['actual_first_block'] is None
        report['status'] = 'passed'
        report['stop_reason'] = 'all preregistered finite fixtures exhausted'
    except Exception as exc:
        report['status'] = 'failed_or_limited'
        report['error'] = f'{type(exc).__name__}: {exc}'
        report['stop_reason'] = 'stopped without altering inputs or restarting'
        exit_code = 1
    report['counts'] = budget.counts
    report['total_candidates'] = sum(budget.counts.values())
    report['elapsed_seconds'] = time.monotonic()-budget.started
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('run_id','status','counts','total_candidates','elapsed_seconds','stop_reason')},indent=2))
    return exit_code

if __name__ == '__main__':
    raise SystemExit(main())
