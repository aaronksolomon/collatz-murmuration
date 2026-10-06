#!/usr/bin/env python3
"""Finite topological certificate and sole auxiliary-loop source audit."""
from __future__ import annotations
import argparse
import base64
import hashlib
import heapq
import json
import struct
from fractions import Fraction
from pathlib import Path


def val2(n):
    return (n & -n).bit_length()-1


def odd(x):
    k = val2(3*x+1)
    return (3*x+1) >> k


def certificate():
    tags = [(x, b) for x in range(1, 100001, 2) if x % 3
            for b in (13, 17) if val2(9*x+b) in (5, 6)]
    lookup = {}
    for i, (x, _) in enumerate(tags):
        lookup.setdefault(x, []).append(i)
    target = tags.index((251, 13))
    adj, degree, removals = [[] for _ in tags], [0]*len(tags), 0
    paths, maxstate = 0, 0
    for i, (x, b) in enumerate(tags):
        y = (9*x+b) >> val2(9*x+b)
        seen = set()
        for _ in range(2000):
            paths += 1; maxstate = max(maxstate, y)
            assert y <= 10**9 and y not in seen
            seen.add(y)
            for j in lookup.get(y, ()):
                if i == j == target:
                    removals += 1
                else:
                    adj[i].append(j); degree[j] += 1
            if y == 1:
                break
            y = odd(y)
        else:
            raise AssertionError('step cap reached')
    heap = [i for i, d in enumerate(degree) if d == 0]
    heapq.heapify(heap)
    ranks = [None]*len(tags)
    count = 0
    while heap:
        i = heapq.heappop(heap)
        ranks[i] = count; count += 1
        for j in adj[i]:
            degree[j] -= 1
            if degree[j] == 0:
                heapq.heappush(heap, j)
    assert removals == 1 and count == len(tags)
    assert all(ranks[i] < ranks[j] for i, row in enumerate(adj) for j in row)
    raw = struct.pack('<'+'H'*len(ranks), *ranks)
    return {'vertices': len(tags), 'remaining_edges': sum(map(len, adj)),
            'removed_edge': [[251, 13], [251, 13]], 'removed_edge_count': removals,
            'eliminated_vertices': count, 'all_remaining_edges_increase_rank': True,
            'ordinary_iterations': paths, 'max_ordinary_state': maxstate,
            'certificate_order': 'x increasing odd units <=100000; b=13 then17; retain v2(9x+b) in {5,6}',
            'rank_encoding': 'base64 of little-endian unsigned 16-bit integers',
            'rank_sha256': hashlib.sha256(raw).hexdigest(),
            'ranks_base64': base64.b64encode(raw).decode()}


def source_audit():
    trace = [251, 71, 107, 161, 121, 91, 137, 103, 155, 233, 175, 263, 395, 593, 445, 167]
    exps = [val2(3*x+1) for x in trace[1:]]
    assert [odd(x) for x in trace[1:]] == trace[2:]+[251]
    assert (9*251+13) == 32*71
    aexp, bexp = [2,3]+exps, [4,1]+exps
    n, u = sum(aexp), len(aexp)
    assert (n, u) == (27,17) and sum(bexp) == n
    m = [t*n//u for t in range(u+1)]
    aa = [m[t+1]-m[t]-1 for t in range(u)]
    D = 2**n-3**u
    def scores(exponents):
        j, values = 0, []
        for t, e in enumerate(exponents):
            values.append(u*j-n*t); j += e
        return values
    sa, sb = scores(aexp), scores(bexp)
    ra, rb = max(range(u), key=sa.__getitem__), max(range(u), key=sb.__getitem__)
    assert (ra, rb) == (2, 1)
    rows = []
    for root in range(u):
        ea = aexp[root:]+aexp[:root]
        eb = bexp[root:]+bexp[:root]
        def height(e):
            total, ans = 0, []
            for t, k in enumerate(e):
                ans.append(m[t]-total); total += k
            return ans
        la, lb = height(ea), height(eb)
        if min(la+lb) < 0:
            continue
        ya, yb = [[Fraction(2)**(-h) for h in L] for L in (la,lb)]
        yy = [(x+y)/2 for x,y in zip(ya,yb)]
        v0 = sum(Fraction(2)**m[t]*3**(u-1-t)*yy[t] for t in range(u))/D
        vv = [v0]
        for t in range(u):
            vv.append((3*vv[-1]+yy[t])/2**(1+aa[t]))
        assert vv[-1] == v0
        oa = [t for t in range(u) if la[(t+1)%u] == la[t]+1]
        ob = [t for t in range(u) if lb[(t+1)%u] == lb[t]+1]
        anchors = sorted({0,1,u-1}|set(oa)|{(t+1)%u for t in oa})
        ports = {t:2**la[t]*vv[t] for t in anchors}
        failures = []
        for t, x in ports.items():
            if x.denominator != 1 or int(x) % 2 == 0 or int(x) % 3 == 0:
                failures.append({'kind':'anchor_odd_unit', 't':t, 'state':str(x)})
                continue
            predicted = la[t]+1+aa[t]-val2(3*int(x)+1)
            actual = [L[(t+1)%u] for L in (la,lb)]
            if any(h != predicted for h in actual):
                failures.append({'kind':'original_successor', 't':t, 'state':str(x),
                                 'predicted_height':predicted, 'support_next_heights':actual})
        rows.append({'unrotated_root_index':root, 'L_a':la, 'L_b':lb, 'a':aa,
                     'mean_y':[str(y) for y in yy], 'root':str(v0), 'D':D,
                     'O_a':oa, 'O_b':ob, 'same_rises':oa==ob,
                     'A':anchors, 'anchor_states':{str(t):str(x) for t,x in ports.items()},
                     'hist_a':{str(h):la.count(h) for h in set(la)},
                     'hist_b':{str(h):lb.count(h) for h in set(lb)},
                     'failures':failures})
    return {'n':n,'u':u,'D':D,'trace':trace,'expansion_a':aexp,'expansion_b':bexp,
            'score_a':sa,'score_b':sb,'canonical_root_a':ra,'canonical_root_b':rb,
            'roots_tested':u,'common_legal_roots':len(rows),'root_audits':rows,
            'legal_bridge_enumeration_performed':False,
            'boundary':'formal two-profile candidate only; no full R1 witness asserted'}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    result={'topological_certificate':certificate(), 'sole_loop_source_audit':source_audit()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'certificate':{k:v for k,v in result['topological_certificate'].items() if k != 'ranks_base64'},
                      'sole_loop_source_audit':result['sole_loop_source_audit']},indent=2))


if __name__=='__main__':
    main()
