#!/usr/bin/env python3
"""NI-1: registered exact-product test on actual Collatz integer edges."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import resource
import sys
import time
from collections import defaultdict
from pathlib import Path

LIMIT_X = 2000
MAX_VISITS = 100_000
MAX_OPS = 10_000_000
MAX_SECONDS = 20


class CapReached(RuntimeError):
    pass


class Budget:
    def __init__(self, output: Path):
        self.started = time.monotonic()
        self.visits = 0
        self.nodes = 0
        self.ops = 0
        self.next_check = 50_000
        self.output = output
        self.stage = 'setup'

    def check(self):
        if self.visits > MAX_VISITS or self.ops > MAX_OPS:
            raise CapReached('work cap')
        if time.monotonic() - self.started >= MAX_SECONDS:
            raise CapReached('wall cap')

    def tick(self, n=1):
        self.ops += n
        if self.ops >= self.next_check:
            self.next_check = self.ops + 50_000
            self.check()
            self.checkpoint()

    def checkpoint(self):
        atomic(self.output.with_name('ni-1.checkpoint.json'), self.stats())

    def stats(self):
        return dict(stage=self.stage, visits=self.visits, nodes=self.nodes,
                    operations=self.ops, seconds=time.monotonic() - self.started)


def atomic(path: Path, obj):
    raw = json.dumps(obj, indent=2, sort_keys=True) + '\n'
    if len(raw.encode()) > 8 * 1024 * 1024:
        raise CapReached('output cap')
    tmp = path.with_suffix('.tmp')
    tmp.write_text(raw)
    tmp.replace(path)


def step(x: int):
    n = 3 * x + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


def factor(n: int, budget: Budget):
    original = n
    out = {}
    p = 2
    while p * p <= n:
        budget.tick()
        while n % p == 0:
            budget.tick()
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    assert math.prod(p ** e for p, e in out.items()) == original
    return out


def solve(rows, edges, n, budget: Budget):
    """Every row is sum a_i z_i=0; edges forbid both endpoint bits being 1."""
    degree = [0] * n
    for row in rows:
        for i, a in row:
            degree[i] += 1000 // max(1, len(row)) + abs(a)
    for i in range(n):
        degree[i] += len(edges[i])
    counts = dict(contradictions=0, forced=0, leaves=0)

    def propagate(v):
        changed = True
        while changed:
            changed = False
            for i, value in enumerate(v):
                budget.tick()
                if value != 1:
                    continue
                for j in edges[i]:
                    budget.tick()
                    if v[j] == 1:
                        return False
                    if v[j] == -1:
                        v[j] = 0
                        counts['forced'] += 1
                        changed = True
            for row in rows:
                lo = hi = 0
                free = []
                for i, a in row:
                    budget.tick()
                    if v[i] == -1:
                        free.append((i, a))
                        lo += min(0, a)
                        hi += max(0, a)
                    elif v[i]:
                        lo += a
                        hi += a
                if lo > 0 or hi < 0:
                    return False
                for i, a in free:
                    budget.tick()
                    l0, h0 = lo - min(0, a), hi - max(0, a)
                    ok0 = l0 <= 0 <= h0
                    ok1 = l0 + a <= 0 <= h0 + a
                    if not ok0 and not ok1:
                        return False
                    if ok0 != ok1:
                        v[i] = int(ok1)
                        counts['forced'] += 1
                        changed = True
            if 1 not in v:
                free = [i for i, x in enumerate(v) if x == -1]
                if not free:
                    return False
                if len(free) == 1:
                    v[free[0]] = 1
                    counts['forced'] += 1
                    changed = True
        return True

    def dfs(v, depth=0):
        budget.nodes += 1
        budget.visits += 1
        budget.check()
        if budget.nodes % 1024 == 0:
            budget.checkpoint()
        if not propagate(v):
            counts['contradictions'] += 1
            return None
        undecided = [i for i, x in enumerate(v) if x == -1]
        if not undecided:
            counts['leaves'] += 1
            assert any(v)
            assert all(sum(a * v[i] for i, a in row) == 0 for row in rows)
            assert not any(v[i] and v[j] for i in range(n) for j in edges[i])
            return v
        i = max(undecided, key=lambda j: (degree[j], -j))
        for val in (1, 0):
            nxt = v.copy()
            nxt[i] = val
            result = dfs(nxt, depth + 1)
            if result is not None:
                return result
        return None

    result = dfs([-1] * n)
    return result, counts


def certificate(s):
    y_e = [step(x) for x in s]
    y = [a for a, _ in y_e]
    ex = [e for _, e in y_e]
    u, n = len(s), sum(ex)
    return dict(sources=s, successors=y, exponents=ex, u=u, n=n, z=n-u,
                gcd_n_u=math.gcd(n, u), source_product=math.prod(s),
                successor_product=math.prod(y), sources_distinct=len(set(s)) == u,
                successors_distinct=len(set(y)) == u,
                incidence=sorted(set(s) & set(y)),
                positive_odd_three_free=all(x > 0 and math.gcd(x, 6) == 1 for x in s+y))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 ** 2,) * 2)
    sys.setrecursionlimit(2000)
    budget = Budget(args.output)
    report = dict(run='NI-1', source_ceiling=LIMIT_X, status='working',
                  code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    try:
        # Known actual-product control has incidences, so is NOT an NI witness.
        old = certificate([11, 17, 247, 371, 557])
        assert old['source_product'] == old['successor_product']
        assert old['incidence'] == [17, 371, 557]
        assert old['successors_distinct']
        ans, _ = solve([[(0, 1), (1, -1)]], [set(), set()], 2, budget)
        assert ans == [1, 1]
        ans, _ = solve([[(0, 1), (1, -1)]], [{1}, {0}], 2, budget)
        assert ans is None
        report['controls_passed'] = True
        xs = [x for x in range(5, LIMIT_X + 1, 2) if x % 3]
        budget.visits += len(xs)
        report['input_candidates'] = len(xs)
        pos = {x: i for i, x in enumerate(xs)}
        ys = [step(x)[0] for x in xs]
        by_image = defaultdict(list)
        coeffs = defaultdict(list)
        edges = [set() for _ in xs]
        cache = {}
        budget.stage = 'factor-constraints'
        for i, (x, y) in enumerate(zip(xs, ys)):
            assert y <= 3001
            for a in (x, y):
                if a not in cache:
                    cache[a] = factor(a, budget)
            for p in sorted(cache[x].keys() | cache[y].keys()):
                a = cache[y].get(p, 0) - cache[x].get(p, 0)
                if a:
                    coeffs[p].append((i, a))
            if y in pos:
                j = pos[y]
                edges[i].add(j)
                edges[j].add(i)
            for j in by_image[y]:
                edges[i].add(j)
                edges[j].add(i)
            by_image[y].append(i)
        rows = [coeffs[p] for p in sorted(coeffs)]
        report.update(prime_equations=len(rows), binary_exclusions=sum(map(len, edges)) // 2)
        budget.stage = 'exact-boolean-search'
        result, counts = solve(rows, edges, len(xs), budget)
        report['search_counts'] = counts
        if result is None:
            report.update(status='exhausted', finite_nonincidence_model_empty=True)
        else:
            chosen = [x for x, b in zip(xs, result) if b]
            cert = certificate(chosen)
            assert cert['source_product'] == cert['successor_product']
            assert cert['positive_odd_three_free'] and cert['successors_distinct']
            assert cert['sources_distinct'] and not cert['incidence']
            report.update(status='witness', certificate=cert, exhaustive=False)
    except CapReached as e:
        report.update(status='capped', reason=str(e), exhaustive=False)
    except Exception as e:
        report.update(status='error', reason=repr(e), exhaustive=False)
    finally:
        report.update(budget.stats())
        atomic(args.output, report)
    print(json.dumps(report, sort_keys=True))
    return 0 if report['status'] in ('witness', 'exhausted') else 2

if __name__ == '__main__':
    raise SystemExit(main())
