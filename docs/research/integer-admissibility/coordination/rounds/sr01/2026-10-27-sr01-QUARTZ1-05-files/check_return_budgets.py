#!/usr/bin/env python3
"""QUARTZ1/05 phase B: fixed saved heads, exact connector and return hulls.
Reads phase-A result.json; does not evaluate a Collatz transition.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

N, U, P, Q, H = 10456, 6597, 1054, 665, 64
INPUT_SHA = '4f9e6e4900017b43c87d8374b92f00004d1feed3699b478f63038464f392b186'


def fingerprint(x: int) -> dict:
    data = str(x).encode()
    return {'sign':(x > 0)-(x < 0), 'bits':abs(x).bit_length(),
            'sha256_decimal':hashlib.sha256(data).hexdigest()}


def main() -> None:
    started = time.perf_counter()
    resource.setrlimit(resource.RLIMIT_AS,(128*1024**2,128*1024**2))
    raw = Path(__file__).with_name('result.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == INPUT_SHA, 'input identity'
    source = json.loads(raw)
    assert source['status'] == 'PASS_STATIC_AND_BOUNDED_REPLAY'
    p3 = [1]
    for _ in range(U):
        p3.append(3*p3[-1])
    caps = [p3[t].bit_length()-1 for t in range(U)]
    F = [0]
    for t in range(U):
        F.append(3*F[-1]+(1 << caps[t]))
    heads = {}
    for root, word in source['words'].items():
        assert len(word) == H and set(word) <= {'0','1'}
        pos = [i for i,b in enumerate(word) if b == '1']
        a = len(pos)
        assert all(j <= caps[t] for t,j in enumerate(pos))
        heads[int(root)] = (a,source['paths'][root][H])
    evaluations = 0
    def check_segment(length: int, weight: int, x: int, z: int) -> dict:
        nonlocal evaluations
        evaluations += 1
        a,x64 = heads[x]
        v,r = weight-a,length-H
        assert 0 <= v <= r and a <= weight and caps[weight-1] < length
        assert v == 0 or H <= caps[a]
        low = p3[v]-(1 << v)
        ufull = F[weight]-p3[v]*F[a]
        assert ufull % (1 << H) == 0
        high = ufull >> H
        needed = (1 << r)*z-p3[v]*x64
        verdict = 'PASS_HULL' if low <= needed <= high else ('LOWER_MISS' if needed < low else 'UPPER_MISS')
        return {'length':length,'weight':weight,'start':x,'end':z,'head_odd_count':a,
                'head_state':x64,'remaining_length':r,'remaining_weight':v,'verdict':verdict,
                'needed_minus_lower':fingerprint(needed-low),
                'upper_minus_needed':fingerprint(high-needed)}
    results = []
    for pair in source['pair_results']:
        m,y = pair['m'],pair['y']
        for k in pair['allowed_seam_k_after_scalar_guards']:
            connector = check_segment(P*k,Q*k,m,y)
            returning = check_segment(N-P*k,U-Q*k,y,m)
            passed = connector['verdict'] == returning['verdict'] == 'PASS_HULL'
            results.append({'m':m,'y':y,'k':k,'passed_both':passed,
                            'connector':connector,'returning':returning})
    assert len(results) == 34 and evaluations == 68
    remaining = [{'m':d['m'],'y':d['y'],'k':d['k']} for d in results if d['passed_both']]
    out = {'status':'PASS_FIXED_INPUT_RETURN_BUDGET_CHECK',
           'input_sha256':INPUT_SHA,
           'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'reference_odd_indices':U,'stored_powers':len(p3),'segment_tests':evaluations,
           'attachments_checked':len(results),'attachments_retained':len(remaining),
           'remaining':remaining,'results':results,'native_transitions':0,
           'new_roots':0,'prefix_cover_nodes':0,'python':sys.version,
           'elapsed_seconds':time.perf_counter()-started,
           'maxrss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
           'interpretation':'Author-only exact arithmetic; passing hull does not supply discrete attainment.'}
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__ == '__main__':
    main()
