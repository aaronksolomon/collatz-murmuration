#!/usr/bin/env python3
"""Bounded auxiliary two-defect search. Not a Collatz-cycle search or R1 verifier."""
from __future__ import annotations
import argparse
import json
import math
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError('v2 expects a positive integer')
    return (n & -n).bit_length() - 1


def odd_next(x: int) -> tuple[int, int]:
    q = 3*x+1
    k = v2(q)
    return q >> k, k


def encode(x):
    if isinstance(x, Fraction):
        return str(x)
    raise TypeError(type(x).__name__)


def ceil_log2(q: Fraction) -> int:
    j = 1
    while (1 << j) < q:
        j += 1
    return j


def check_cycle(nodes: list[int], defect_pair: tuple[int, int], special: dict) -> tuple[str, dict]:
    ka, kb, states = [], [], []
    for x in nodes:
        states.append(x)
        if x in defect_pair:
            _, k = special[x]
            first_a = 2 if x == defect_pair[0] else 4
            first_b = 6-first_a
            ka.extend([first_a, k-first_a])
            kb.extend([first_b, k-first_b])
            states.append(None)
        else:
            _, k = odd_next(x)
            ka.append(k); kb.append(k)
    n, u = sum(ka), len(ka)
    base = {'n': n, 'u': u, 'defects': list(defect_pair), 'node_count': len(nodes)}
    if not (u < n < 2*u and math.gcd(n, u) == 1 and 2**n-3**u > 1):
        return 'outside_core', base
    def root_at(k):
        j = 0
        scores = []
        for t, e in enumerate(k):
            scores.append(u*j-n*t)
            j += e
        return max(range(u), key=scores.__getitem__)
    ra, rb = root_at(ka), root_at(kb)
    if ra != rb:
        return 'different_canonical_roots', base
    k_a = ka[ra:]+ka[:ra]
    k_b = kb[ra:]+kb[:ra]
    actual = states[ra:]+states[:ra]
    mech = [t*n//u for t in range(u+1)]
    a = [mech[t+1]-mech[t]-1 for t in range(u)]
    def heights(k):
        out, j = [], 0
        for t, e in enumerate(k):
            out.append(mech[t]-j)
            j += e
        return out
    la, lb = heights(k_a), heights(k_b)
    if min(la+lb) < 0:
        raise AssertionError('canonical root computation')
    if Counter(la) != Counter(lb):
        return 'different_histograms', base
    oa = {t for t in range(u) if la[(t+1)%u] == la[t]+1}
    ob = {t for t in range(u) if lb[(t+1)%u] == lb[t]+1}
    if oa != ob:
        return 'different_rises', base
    anchors = {0, 1, u-1} | oa | {(t+1)%u for t in oa}
    if any(la[t] != lb[t] for t in anchors):
        return 'anchor_height_conflict', base
    D = 2**n-3**u
    ya = [Fraction(1, 2**h) for h in la]
    yb = [Fraction(1, 2**h) for h in lb]
    yy = [(p+q)/2 for p, q in zip(ya, yb)]
    rho_a = sum(2**(mech[t]-la[t])*3**(u-1-t) for t in range(u))
    rho_b = sum(2**(mech[t]-lb[t])*3**(u-1-t) for t in range(u))
    root = Fraction(rho_a+rho_b, 2*D)
    if root.denominator != 1:
        return 'noninteger_root', base
    vv = [root]
    for t in range(u):
        vv.append((3*vv[-1]+yy[t])/2**(1+a[t]))
    if vv[-1] != root:
        raise AssertionError('cyclic Green root')
    xx = {t: 2**la[t]*vv[t] for t in anchors}
    if any(q.denominator != 1 or q <= 0 or q.numerator % 2 != 1 or q.numerator % 3 == 0 for q in xx.values()):
        return 'anchor_not_odd_unit', base
    if len(set(xx.values())) != len(xx):
        return 'anchor_collision', base
    for t, st in enumerate(actual):
        if st is not None and (la[t] != lb[t] or 2**la[t]*vv[t] != st):
            raise AssertionError('fixed-position integer trace')
    base.update({'root': root, 'L_a': la, 'L_b': lb, 'a': a, 'A': sorted(anchors),
                 'O': sorted(oa), 'x_A': {str(t): xx[t] for t in sorted(anchors)},
                 'rho_a': rho_a, 'rho_b': rho_b, 'D': D,
                 'nodes': nodes, 'mean_y': yy})
    for t in anchors:
        q = int(xx[t]); nu = v2(3*q+1)
        predicted = la[t]+1+a[t]-nu
        if any(L[(t+1)%u] != predicted for L in (la, lb)):
            base['failing_anchor'] = t
            return 'successor_support', base
        p = (t-1)%u
        for L in (la, lb):
            k = 1+a[p]+L[p]-L[t]
            if k < 1 or (pow(2, k, 9)*q) % 9 not in (4, 7):
                base['failing_anchor'] = t
                return 'predecessor_support', base
    rho_mech = sum(2**mech[t]*3**(u-1-t) for t in range(u))
    m = Fraction(rho_mech, D)
    H, R = max(la), len(oa)
    b = ceil_log2(3*m+Fraction(1, 2))
    ell = ceil_log2(3*2**H*m+Fraction(1, 2))
    screen = []
    for L in (la, lb):
        chi = sum(L[t] != L[(t+1)%u] for t in range(u))
        low = [0]*(H+1)
        for t in range(u):
            gap = a[t]+L[t]-L[(t+1)%u]
            for j in range(gap+1):
                eff = L[t] if j == 0 else L[t]+1-j
                for h in range(max(0, eff), H+1):
                    low[h] += 1
        if sum(1+a[t]+L[t]-L[(t+1)%u] for t in range(u)) != n or low[-1] != n:
            raise AssertionError('physical count')
        if ell < n and n > ell+1+R+(ell-1)*chi:
            return 'G1', base
        if any(low[h] > h+b+1+R+(h+b-1)*chi for h in range(H+1)):
            return 'G17', base
        screen.append({'chi': chi, 'N_h': low})
    base.update({'m_mech': m, 'H': H, 'R': R, 'b': b, 'ell_H': ell, 'screens': screen,
                 'scope': 'G18, G25 and complete original R0 gates NOT verified'})
    return 'partial_survivor', base


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--max-entrance', type=int, default=100000)
    p.add_argument('--max-steps', type=int, default=2000)
    p.add_argument('--state-cap', type=int, default=10**9)
    p.add_argument('--max-cycles', type=int, default=10000)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    start = time.monotonic()
    special = {}
    for x in range(1, args.max_entrance+1, 2):
        if x % 3:
            k = v2(9*x+13)
            if k in (5, 6):
                special[x] = ((9*x+13) >> k, k)
    edges, paths, stops = {}, {}, Counter()
    total_steps = 0
    for x, (y, _) in special.items():
        path, seen, positions = [], {x}, {}
        for _ in range(args.max_steps):
            total_steps += 1
            if y > args.state_cap:
                stops['state_cap'] += 1; break
            path.append(y)
            if y in special:
                positions[y] = len(path)-1
            if y in seen:
                stops['repeat'] += 1; break
            if y == 1:
                stops['one'] += 1; break
            seen.add(y)
            y, _ = odd_next(y)
        else:
            stops['step_cap'] += 1
        paths[x] = path
        edges[x] = positions
    print(json.dumps({'checkpoint': 'graph', 'special_entrances': len(special),
                      'ordinary_steps': total_steps, 'seconds': time.monotonic()-start}), flush=True)
    counts, samples = Counter(), {}
    seen_cycles = set()
    bounded_stop = False
    for x in special:
        for z, iz in edges[x].items():
            if z <= x or x not in edges.get(z, {}):
                continue
            ix = edges[z][x]
            nodes = [x] + paths[x][:iz+1] + paths[z][:ix]
            if len(set(nodes)) != len(nodes):
                counts['nonsimple_pair'] += 1; continue
            key = tuple(sorted((x, z)))
            if key in seen_cycles:
                continue
            if len(seen_cycles) >= args.max_cycles:
                bounded_stop = True; break
            seen_cycles.add(key)
            stage, obj = check_cycle(nodes, (x, z), special)
            counts[stage] += 1
            if len(samples.setdefault(stage, [])) < 10:
                samples[stage].append(obj)
        if bounded_stop:
            break
    result = {'status': 'bounded_complete' if not bounded_stop else 'cycle_cap_reached',
              'limits': {k: str(v) if isinstance(v, Path) else v for k,v in vars(args).items()},
              'special_entrances': len(special), 'ordinary_steps': total_steps,
              'walk_stops': dict(stops), 'simple_cycles_checked': len(seen_cycles),
              'stage_counts': dict(counts), 'samples': samples,
              'seconds': time.monotonic()-start,
              'claim_boundary': 'auxiliary defect search; no full R1 admission certified'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=encode)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k,v in result.items() if k != 'samples'}, default=encode), flush=True)

if __name__ == '__main__':
    main()
