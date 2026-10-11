#!/usr/bin/env python3
"""EIGER01 RP01/02 preregistered legal nonunit endpoint probe.

No dependencies, no network. All enumerated bridges satisfy L[0]=L[u]=0,
L[t]>=0, L[t+1]<=L[t]+floor((t+1)z/u)-floor(tz/u).

IMPORTANT: The field 'depth' uses provisional q_{r_t} rather than the
source-consistent exponent-labelled coefficient c_{r_t}. Its depth
counts are invalid for RBN-R8; see EIGER01/02 work and the corrected
successor. All legality, unit-count, Q-support and rho metrics are valid.
"""
import json
from collections import Counter
from pathlib import Path

ROWS = [(8, 5), (13, 8), (21, 13)]
MAX_HEIGHT = 2
MAX_COMPLETE = 50_000
MAX_NODES = 200_000


def v3(a):
    if not a:
        return float('inf')
    d = 0
    while a % 3 == 0:
        a //= 3
        d += 1
    return d


def metrics(L, u, z):
    height = max(L)
    if height == 0:
        return None
    by_knight = [None] * u
    for t, h in enumerate(L):
        by_knight[(t * z) % u] = h
    assert all(h is not None for h in by_knight)
    v = [1 << (height - h) for h in by_knight]
    q = [2 * v[0] - v[-1]] + [v[r] - v[r-1] for r in range(1, u)]
    unit = [r for r, c in enumerate(q) if c and c % 3]
    nonunit = [r for r, c in enumerate(q) if c and c % 3 == 0]
    qt = [q[(t * z) % u] for t in range(u)]
    zero_before_unit = 0
    delay = 0
    for t, c in enumerate(qt):
        if c and c % 3:
            zeros = 0
            for k in range(1, u):
                if qt[(t - k) % u] != 0:
                    break
                zeros += 1
            zero_before_unit = max(zero_before_unit, zeros)
            cert = 0
            for k in range(1, u):
                impulse = qt[(t - k) % u]
                if v3(impulse) < k + 1:
                    break
                cert = k
            delay = max(delay, cert)
    j = [t + (t*z)//u - L[t] for t in range(u)]
    assert min(j) >= 0 and all(j[t+1] > j[t] for t in range(u-1))
    rho = sum((1 << j[t]) * 3**(u-1-t) for t in range(u))
    D = (1 << (u+z)) - 3**u
    return dict(L=L.copy(), knight=by_knight, q=q, unit=unit,
                nonunit=nonunit, s_unit=len(unit), K=sum(c != 0 for c in q),
                zero_preunit=zero_before_unit, depth=delay,
                D=D, rho=rho, rho_mod_D=rho % D,
                M=height)


def run_row(u, z):
    a = [((t+1)*z)//u - (t*z)//u for t in range(u)]
    assert 0 < z < u and sum(a) == z
    assert (1 << (u+z)) - 3**u > 1
    # These rows are coprime; counted by recursive traversal.
    from math import gcd
    assert gcd(u, z) == 1
    visited = 0
    completed = 0
    stats = Counter()
    witnesses = {}
    L = [0]
    stop = False

    def dfs(t):
        nonlocal visited, completed, stop
        if stop:
            return
        visited += 1
        if visited > MAX_NODES:
            stop = True
            return
        if t == u-1:
            # Closing L[u]=0 obeys 0<=L[u-1]+a[u-1].
            completed += 1
            x = metrics(L, u, z)
            if x:
                stats['nonzero'] += 1
                assert x['s_unit'] >= 3, x
                assert sum(1 for r in x['unit'] if 1 <= r <= z) >= 2, x
                assert sum(1 for r in x['unit'] if r == 0 or r > z) >= 1, x
                stats['sunit_' + str(x['s_unit'])] += 1
                stats['depth_' + str(x['depth'])] += 1
                stats['preunit_' + str(x['zero_preunit'])] += 1
                if x['nonunit']:
                    stats['with_nonunit'] += 1
                    witnesses.setdefault('first_nonunit', x)
                    if x['s_unit'] == 3:
                        stats['nonunit_three_units'] += 1
                        witnesses.setdefault('nonunit_three_units', x)
                    if x['depth'] == 0:
                        stats['nonunit_delay_zero'] += 1
                        witnesses.setdefault('nonunit_delay_zero', x)
                    if x['zero_preunit'] == 0:
                        stats['nonunit_zero_only_delay_zero'] += 1
                        witnesses.setdefault('nonunit_zero_only_delay_zero', x)
                    if x['depth'] > 0:
                        witnesses.setdefault('nonunit_depth_positive', x)
            else:
                stats['mechanical'] += 1
            if completed >= MAX_COMPLETE:
                stop = True
            return
        for nh in range(0, min(MAX_HEIGHT, L[-1] + a[t]) + 1):
            L.append(nh)
            dfs(t+1)
            L.pop()
            if stop:
                return
    dfs(0)
    return dict(u=u, z=z, D=(1 << (u+z)) - 3**u, nodes=visited,
                completed=completed,
                max_height=MAX_HEIGHT,
                max_complete=MAX_COMPLETE,
                max_nodes=MAX_NODES,
                stopped=stop,
                counts=dict(stats), witnesses=witnesses)


if __name__ == '__main__':
    results = dict(program='EIGER01 RP01/02 bounded legal nonunit probe', rows=[])
    for u, z in ROWS:
        r = run_row(u, z)
        results['rows'].append(r)
        print(f"u={u},z={z}: {r['completed']} legal, {r['nodes']} DFS nodes, "
              f"nonunit={r['counts'].get('with_nonunit', 0)}, "
              f"unit3+nonunit={r['counts'].get('nonunit_three_units',0)}, "
              f"nonunit-delay0={r['counts'].get('nonunit_delay_zero',0)}; "
              f"stop={r['stopped']}")
        for label, x in r['witnesses'].items():
            print(f"  {label}: L={x['L']}, q={x['q']}, "
                  f"units={x['unit']}, nonunits={x['nonunit']}, "
                  f"depth={x['depth']}, rho% D={x['rho_mod_D']}")
    path = Path(__file__).with_name('results.json')
    path.write_text(json.dumps(results, indent=2) + '\n')
    print('Output:', path)
