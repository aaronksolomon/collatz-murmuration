#!/usr/bin/env python3
"""QUARTZ1/05: preregistered static E64 placement and bounded native replay.
No cover reconstruction, new input root, or transition beyond boundary 64.
The completeness of E64 is an explicitly reused independently reviewed input.
"""
from __future__ import annotations
import hashlib
import itertools
import json
from pathlib import Path
import resource
import sys
import time

N, U, P, Q, H, LOW, HIGH = 10456, 6597, 1054, 665, 64, 605, 68052
SOURCE_BLOB = '0ff9ac4570d6b42358b1564791f16f13b3cc6537'
E = [703,1055,1583,2111,4255,4591,6383,7279,7963,8959,10087,11291,
     12703,13439,14695,15055,15131,17023,17647,18599,19055,20327,22559,
     24091,25535,26471,26623,27103,27367,28783,31343,31847,31903,32027,
     33019,34279,37147,38303,40655,40703,41407,41791,42463,42703,43007,
     43175,45055,45127,45307,47015,47771,47855,50815,50971,51071,51359,
     54271,54511,56095,56255,57115,57343,60415,61055,62687,63695,64255,
     64511,64763,67583]


def native_next(x: int) -> int:
    return (3*x+1)//2 if x & 1 else x//2


def verify_trace(root: int, states: list[int]) -> str:
    assert states[0] == root and len(states) == H+1
    odd = rho = 0
    bits = []
    for j, (x, y) in enumerate(zip(states, states[1:])):
        bit = x & 1
        assert y == native_next(x), ('native transition', root, j)
        odd += bit
        rho = (1+2*bit)*rho + bit*(1 << j)
        assert (1 << (j+1))*y == 3**odd*root + rho, ('affine identity', root, j)
        assert (1 << (j+1)) < 3**odd, ('coefficient expansion', root, j)
        bits.append(str(bit))
    return ''.join(bits)


def phase_ok(r: int, s: int, seam: int) -> bool:
    return (r-seam-s) % N == 0


def main() -> None:
    started = time.perf_counter()
    resource.setrlimit(resource.RLIMIT_AS, (128*1024**2, 128*1024**2))
    assert len(E) == len(set(E)) == 70 and E == sorted(E)
    assert all(LOW <= x <= HIGH and x % 4 == 3 and x % 3 for x in E)
    assert max(E) == 67583
    assert Q*N-P*U == 2 and 2**P < 3**Q
    qnum, qden = 2**970, 3**612
    assert qnum > qden
    margin = qden*HIGH-qnum*max(E)
    assert margin > 0, 'top-of-domain guard'
    pairs = []
    comparisons = 0
    for m, y in itertools.combinations(E, 2):
        comparisons += 1
        if qden*y < qnum*m:
            pairs.append((m, y))
    assert comparisons == 2415
    clusters = [[y for y in E if m <= y and qden*y < qnum*m] for m in E]
    max_cluster = max(map(len, clusters))
    endpoints = sorted({x for pair in pairs for x in pair})
    partial = {'status': 'STATIC_COMPLETE_REPLAY_LIMIT', 'pairs': pairs,
               'endpoint_count': len(endpoints), 'maximum_cluster': max_cluster}
    if len(pairs) > 10 or len(endpoints) > 20:
        print(json.dumps(partial, indent=2, sort_keys=True))
        return
    paths = {}
    words = {}
    native_evaluations = 0
    for root in endpoints:
        states = [root]
        for _ in range(H):
            states.append(native_next(states[-1]))
            native_evaluations += 1
        words[root] = verify_trace(root, states)
        paths[root] = states
    assert native_evaluations <= 1280
    pair_results = []
    equalities_checked = 0
    for m, y in pairs:
        allowed = []
        for k in range(1, 10):
            j, a = P*k, Q*k
            length, weight = N-j, U-a
            pref = 2**j*y-3**a*m
            if 3**weight*y < 2**length*m and pref >= 3**a-2**a:
                allowed.append(k)
        hits = []
        for r, xr in enumerate(paths[m]):
            for s, ys in enumerate(paths[y]):
                equalities_checked += 1
                if xr == ys:
                    hits.append({'r': r, 's': s, 'state': xr})
        earliest = min(hits, key=lambda h: (h['r']+h['s'], max(h['r'],h['s']))) if hits else None
        phase_rejections = {}
        for k in allowed:
            phase_rejections[str(k)] = bool(hits) and any(not phase_ok(h['r'],h['s'],P*k) for h in hits)
        pair_results.append({'m':m, 'y':y, 'allowed_seam_k_after_scalar_guards': allowed,
                             'common_states': hits, 'earliest_common_state': earliest,
                             'rejected_k_by_common_state': phase_rejections})
    assert equalities_checked <= 42250
    root = endpoints[0] if endpoints else E[0]
    tamper_rejected = None
    if endpoints:
        bad = paths[root].copy()
        bad[-1] += 1
        try:
            verify_trace(root, bad)
        except AssertionError:
            tamper_rejected = True
        else:
            raise AssertionError('corrupted transition accepted')
    assert phase_ok(P+3,3,P)
    assert not phase_ok(3,3,P)
    exact_input = (json.dumps(E,separators=(',',':'))+'\n').encode()
    Path(__file__).with_name('input-e64.json').write_bytes(exact_input)
    out = {
        'status':'PASS_STATIC_AND_BOUNDED_REPLAY',
        'source_blob':SOURCE_BLOB,
        'input_sha256':hashlib.sha256(exact_input).hexdigest(),
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'python':sys.version,
        'set_size':len(E), 'maximum':max(E),
        'qstar_formula':'2^970 / 3^612',
        'top_guard_cross_product_margin':str(margin),
        'qstar_times_max_floor':qnum*max(E)//qden,
        'unordered_pair_comparisons': comparisons,
        'maximum_multiplicative_cluster':max_cluster,
        'all_maximal_size_clusters':[c for c in clusters if len(c)==max_cluster],
        'pair_count':len(pairs), 'endpoint_count':len(endpoints),
        'native_transition_evaluations':native_evaluations,
        'native_transition_validation_checks':native_evaluations,
        'coefficient_and_affine_checks_each':native_evaluations,
        'state_equality_comparisons':equalities_checked,
        'pair_results':pair_results,
        'paths':{str(k):v for k,v in paths.items()},
        'words':{str(k):v for k,v in words.items()},
        'negative_controls':{'corrupt_transition_rejected':tamper_rejected,
                             'aligned_phase_accepted':True,'misaligned_phase_rejected':True},
        'elapsed_seconds':time.perf_counter()-started,
        'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'scope':'author check; reused E64 coverage; no new root, extended path, or cover reconstruction',
    }
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__ == '__main__':
    main()
