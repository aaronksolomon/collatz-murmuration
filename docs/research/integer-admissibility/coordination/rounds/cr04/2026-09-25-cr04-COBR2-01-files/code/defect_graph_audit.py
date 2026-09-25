#!/usr/bin/env python3
"""Exact bounded recurrence audit of auxiliary defect maps, not an R1 verifier."""
from __future__ import annotations
import argparse
import json
import math
from collections import Counter, deque
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError('v2 expects n > 0')
    return (n & -n).bit_length()-1


def ordinary(x: int) -> tuple[int, int]:
    n = 3*x+1
    e = v2(n)
    return n >> e, e


def components(adj: list[list[int]]) -> list[list[int]]:
    """Iterative Kosaraju; no recursion-depth assumptions."""
    reverse = [[] for _ in adj]
    for x, row in enumerate(adj):
        for y in row:
            reverse[y].append(x)
    seen, order = set(), []
    for start in range(len(adj)):
        if start in seen:
            continue
        seen.add(start)
        stack = [(start, 0)]
        while stack:
            x, i = stack[-1]
            if i == len(adj[x]):
                order.append(x); stack.pop()
            else:
                stack[-1] = (x, i+1)
                y = adj[x][i]
                if y not in seen:
                    seen.add(y); stack.append((y, 0))
    seen, result = set(), []
    for start in reversed(order):
        if start in seen:
            continue
        seen.add(start)
        stack, comp = [start], []
        while stack:
            x = stack.pop(); comp.append(x)
            for y in reverse[x]:
                if y not in seen:
                    seen.add(y); stack.append(y)
        result.append(sorted(comp))
    return result


def sample_cycle(comp: list[int], adj: list[list[int]]) -> list[int]:
    """Find one cycle; prefer a non-self edge when available."""
    allowed, start = set(comp), min(comp)
    options = sorted((y for y in adj[start] if y in allowed), key=lambda y: y == start)
    for first in options:
        if first == start:
            return [start]
        prev = {first: None}
        queue = deque([first])
        while queue and start not in prev:
            x = queue.popleft()
            for y in adj[x]:
                if y in allowed and y not in prev:
                    prev[y] = x; queue.append(y)
        if start in prev:
            path, x = [], start
            while x is not None:
                path.append(x); x = prev[x]
            path.reverse()
            return [start] + path[:-1]
    raise AssertionError('recurrent component has no cycle')


def graph(constants: tuple[int, ...], limit: int, max_steps: int, state_cap: int) -> dict:
    tags = []
    for x in range(1, limit+1, 2):
        if x % 3:
            for b in constants:
                k = v2(9*x+b)
                if k in (5, 6):
                    tags.append((x, b, k))
    by_x = {}
    for i, (x, _, _) in enumerate(tags):
        by_x.setdefault(x, []).append(i)
    adj = [[] for _ in tags]
    paths, positions, stops = [], [], Counter()
    step_count = largest = longest = 0
    for i, (x, b, k) in enumerate(tags):
        y = (9*x+b) >> k
        seen, path, hits = set(), [], {}
        for _ in range(max_steps):
            step_count += 1
            largest = max(largest, y)
            if y > state_cap:
                stops['state_cap'] += 1; break
            if y in seen:
                stops['ordinary_repeat'] += 1; break
            seen.add(y); path.append(y)
            if y in by_x:
                for j in by_x[y]:
                    hits[j] = len(path)-1
            if y == 1:
                stops['one'] += 1; break
            y, _ = ordinary(y)
        else:
            stops['step_cap'] += 1
        longest = max(longest, len(path))
        adj[i] = sorted(hits)
        paths.append(path); positions.append(hits)
    comps = components(adj)
    recurrent = [s for s in comps if len(s) > 1 or s[0] in adj[s[0]]]
    recurrent.sort(key=lambda s: min(s))
    samples = []
    for s in recurrent[:10]:
        cyc = sample_cycle(s, adj)
        if len(cyc) > 10000:
            raise AssertionError('registered sample-cycle cap')
        n = u = 0
        trace, blocks = [], []
        for j, i in enumerate(cyc):
            target = cyc[(j+1) % len(cyc)]
            x, b, k = tags[i]
            stop = positions[i][target]
            segment = paths[i][:stop+1]
            ordinary_exponents = [ordinary(z)[1] for z in segment[:-1]]
            n += k+sum(ordinary_exponents)
            u += 2+len(ordinary_exponents)
            trace.extend([x]+segment[:-1])
            assert segment[-1] == tags[target][0]
            blocks.append({'entrance': x, 'constant': b, 'K': k,
                           'after_defect': segment[0], 'ordinary_segment': segment,
                           'ordinary_exponents': ordinary_exponents})
        samples.append({'defect_choices': [tags[i] for i in cyc],
                        'trace': trace, 'simple_on_integer_states': len(set(trace)) == len(trace),
                        'n': n, 'u': u, 'gcd': math.gcd(n, u), 'D': 2**n-3**u,
                        'blocks': blocks})
    return {'constants': constants,
            'coverage': 'complete' if not (stops['state_cap'] or stops['step_cap']) else 'truncated',
            'vertices': len(tags), 'edges': sum(map(len, adj)),
            'ordinary_iterations': step_count, 'stops': dict(stops),
            'largest_ordinary_state': largest, 'longest_path': longest,
            'scc_count': len(comps), 'recurrent_scc_count': len(recurrent),
            'recurrent_sccs': [[tags[i] for i in s] for s in recurrent],
            'samples': samples,
            'scope': 'tagged defect entrances bounded; ordinary continuations complete only when coverage=complete; not R1 admission'}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--max-entrance', type=int, default=100000)
    p.add_argument('--max-steps', type=int, default=2000)
    p.add_argument('--state-cap', type=int, default=10**9)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    if min(args.max_entrance, args.max_steps, args.state_cap) <= 0:
        p.error('all numeric caps must be positive')
    graphs = []
    for constants in ((13,), (13, 17)):
        r = graph(constants, args.max_entrance, args.max_steps, args.state_cap)
        graphs.append(r)
        print(json.dumps({k:v for k,v in r.items() if k not in ('samples','recurrent_sccs')}), flush=True)
    result = {'limits': {'max_entrance': args.max_entrance, 'max_steps': args.max_steps,
                         'state_cap': args.state_cap}, 'graphs': graphs}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
