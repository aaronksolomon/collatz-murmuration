#!/usr/bin/env python3
"""Exact ternary-atom transport flow; fixed retained CR-01 calibration only."""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

from transport_probe import ROWS, DEPTHS, canonical, check, cylinder, floor_profile, legal_positions

# Domain is (ternary depth, residue, ceiling, optional excluded child cylinder).
Domain = tuple[int, int, int, tuple[int, int] | None]
Node = tuple[int, int]


def contained(inner: Node, outer: Node) -> bool:
    return inner[0] >= outer[0] and inner[1] % (3 ** outer[0]) == outer[1]


def count_cylinder(node: Node, bound: int) -> int:
    modulus = 3 ** node[0]
    first = node[1] if node[1] else modulus
    return max(0, 1 + (bound - first) // modulus)


def permitted(atom: Node, domain: Domain) -> bool:
    q, e, _, forbidden = domain
    return contained(atom, (q, e)) and (forbidden is None or not contained(atom, forbidden))


def transport_flow(domains: list[Domain]) -> dict:
    n = len(domains)
    nodes = {(0, 0)} | {(q, e) for q, e, _, _ in domains}
    nodes.update(forbidden for _, _, _, forbidden in domains if forbidden is not None)
    children: dict[Node, list[Node]] = {v: [] for v in nodes}
    for v in nodes - {(0, 0)}:
        parent = max((w for w in nodes if w != v and contained(v, w)), key=lambda w: w[0])
        children[parent].append(v)

    def atom_count(v: Node, bound: int) -> int:
        return count_cylinder(v, bound) - sum(count_cylinder(w, bound) for w in children[v])

    cutoffs = [0] + sorted({bound for _, _, bound, _ in domains if bound > 0})
    bins = []
    for v in sorted(nodes):
        for lower, upper in zip(cutoffs, cutoffs[1:]):
            capacity = atom_count(v, upper) - atom_count(v, lower)
            check(capacity >= 0, 'negative ternary atom count')
            if capacity:
                bins.append((v, upper, capacity))
    source, sink = n + len(bins), n + len(bins) + 1
    graph: list[dict[int, int]] = [dict() for _ in range(sink + 1)]

    def edge(a: int, b: int, capacity: int) -> None:
        graph[a][b] = capacity
        graph[b].setdefault(a, 0)

    for i, domain in enumerate(domains):
        edge(source, i, 1)
        for j, (v, upper, _) in enumerate(bins):
            if upper <= domain[2] and permitted(v, domain):
                edge(i, n + j, n + 1)
    for j, (_, _, capacity) in enumerate(bins):
        edge(n + j, sink, capacity)
    flow = 0
    while True:
        parent = {source: -1}
        queue = deque([source])
        while queue and sink not in parent:
            a = queue.popleft()
            for b, capacity in graph[a].items():
                if capacity > 0 and b not in parent:
                    parent[b] = a
                    queue.append(b)
        if sink not in parent:
            break
        value = sink
        while value != source:
            previous = parent[value]
            graph[previous][value] -= 1
            graph[value][previous] += 1
            value = previous
        flow += 1
    witness = sorted(i for i in range(n) if i in parent)
    union = sum(atom_count(v, max((domains[i][2] for i in witness if permitted(v, domains[i])), default=0))
                for v in nodes)
    if flow < n:
        check(union < len(witness), 'failed compressed Hall certificate')
    return {'feasible': flow == n, 'flow': flow, 'atoms': len(nodes), 'bins': len(bins),
            'deficient_indices': witness if flow < n else [], 'union_count': union if flow < n else None}


def enumerated_domains(domains: list[Domain]) -> list[set[int]]:
    result = []
    for q, e, bound, forbidden in domains:
        first = e if e else 3 ** q
        values = set(range(first, bound + 1, 3 ** q)) if first <= bound else set()
        if forbidden is not None:
            values = {x for x in values if x % (3 ** forbidden[0]) != forbidden[1]}
        result.append(values)
    return result


def direct_matching(domains: list[set[int]]) -> bool:
    owner: dict[int, int] = {}

    def augment(i: int, seen: set[int]) -> bool:
        for value in sorted(domains[i]):
            if value in seen:
                continue
            seen.add(value)
            if value not in owner or augment(owner[value], seen):
                owner[value] = i
                return True
        return False
    return all(augment(i, set()) for i in range(len(domains)))


def entrance(items: list[tuple[int, int, int, int]], ell: int, unit: bool) -> list[int] | None:
    groups: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for i, (r, _, _, bound) in enumerate(items):
        groups[r].append((bound, i))
    result = [0] * len(items)
    for r, group in groups.items():
        k = 0
        for bound, i in sorted(group):
            while unit and (r + (1 << ell) * k) % 3 == 0:
                k += 1
            value = r + (1 << ell) * k
            if value > bound:
                return None
            result[i] = value
            k += 1
    return result


def image_domains(items: list[tuple[int, int, int, int]], ell: int, unit: bool) -> list[Domain]:
    result = []
    for r, e, q, bound in items:
        cap = (bound - r) // (1 << ell)
        forbidden = None
        if unit:
            kappa = (-r * pow(1 << ell, -1, 3)) % 3
            forbidden = (q + 1, e + (3 ** q) * kappa)
        result.append((q, e, e + (3 ** q) * cap, forbidden))
    return result


def main() -> None:
    started = time.process_time()
    out = Path(sys.argv[1]) if len(sys.argv) == 2 else Path('data')
    out.mkdir(parents=True, exist_ok=True)
    records = {'status': 'active', 'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'retained': [], 'fixed_fixtures_checked': 0, 'endpoint_values_checked': 0}

    def save() -> None:
        temporary = out / 'flow.tmp'
        temporary.write_text(json.dumps(records, indent=2, sort_keys=True) + '\n')
        temporary.replace(out / 'flow.json')

    def audited(domains: list[Domain]) -> dict:
        answer = transport_flow(domains)
        sets = enumerated_domains(domains)
        records['endpoint_values_checked'] += sum(map(len, sets))
        check(records['endpoint_values_checked'] <= 100000, 'endpoint validation ceiling')
        check(answer['feasible'] == direct_matching(sets), 'compressed/direct matching discrepancy')
        if not answer['feasible']:
            union = set().union(*(sets[i] for i in answer['deficient_indices']))
            check(len(union) == answer['union_count'], 'direct deficient-union count discrepancy')
        return answer

    try:
        fixtures: list[list[Domain]] = [
            [(1, 1, 7, None), (2, 1, 10, None), (1, 2, 8, None)],
            [(1, 1, 4, None)] * 3,
            [(1, 1, 10, (2, 4)), (2, 1, 10, None)],
            [(1, 1, 1, None), (2, 1, 1, None)],
            [(2, 2, 20, None), (1, 2, 11, (2, 5)), (0, 0, 3, None)],
            [(1, 1, 0, None), (1, 2, 2, None)],
        ]
        for fixture in fixtures:
            audited(fixture)
            records['fixed_fixtures_checked'] += 1
        save()
        for n, u in ROWS:
            determinant = (1 << n) - 3 ** u
            for positions in legal_positions(n, u):
                one_set = set(positions)
                bits = tuple(int(j in one_set) for j in range(n))
                check(canonical(bits, n, u), 'noncanonical regeneration')
                rho = sum((1 << pos) * 3 ** (u - 1 - t) for t, pos in enumerate(positions))
                numerators = floor_profile(bits, rho, determinant)
                for ell in DEPTHS:
                    if ell >= n:
                        continue
                    items = []
                    for pos in positions:
                        r, e, q, _ = cylinder(tuple(bits[(pos + j) % n] for j in range(ell)))
                        items.append((r, e, q, numerators[pos] // determinant))
                    old = entrance(items, ell, False)
                    if old is None:
                        continue
                    unit = entrance(items, ell, True)
                    regular_domains = image_domains(items, ell, False)
                    unit_domains = image_domains(items, ell, True)
                    regular_flow, unit_flow = audited(regular_domains), audited(unit_domains)
                    check(not unit_flow['feasible'] or unit is not None, 'unit-flow without entrance witness')
                    row = {'n': n, 'u': u, 'ell': ell, 'word': ''.join(map(str, bits)),
                           'rho': rho, 'D': determinant, 'odd_positions': positions, 'items': items,
                           'entrance_witness': old, 'unit_entrance_witness': unit,
                           'image_domains': regular_domains, 'unit_image_domains': unit_domains,
                           'full_image_hall': regular_flow, 'unit_full_image_hall': unit_flow}
                    records['retained'].append(row)
                    save()
                    print(json.dumps({'stage': 'retained', 'n': n, 'u': u, 'ell': ell,
                                      'full_hall': regular_flow['feasible'], 'unit_entrance': unit is not None,
                                      'unit_hall': unit_flow['feasible']}), flush=True)
            check(time.process_time() - started < 110, 'phase-4 CPU ceiling')
        check(len(records['retained']) == 23, 'retained-instance count mismatch')
        records['summary'] = {'retained_instances': len(records['retained']),
            'full_image_survivors': sum(row['full_image_hall']['feasible'] for row in records['retained']),
            'unit_entrance_survivors': sum(row['unit_entrance_witness'] is not None for row in records['retained']),
            'unit_full_image_survivors': sum(row['unit_full_image_hall']['feasible'] for row in records['retained'])}
        records['status'] = 'complete'
    except BaseException as error:
        records['status'] = 'partial_or_failed'
        records['error'] = f'{type(error).__name__}: {error}'
        raise
    finally:
        records['cpu_seconds'] = round(time.process_time() - started, 6)
        save()
        print(json.dumps({'stage': 'terminal', 'status': records['status'],
                          'cpu_seconds': records['cpu_seconds'], 'summary': records.get('summary')}), flush=True)


if __name__ == '__main__':
    main()
