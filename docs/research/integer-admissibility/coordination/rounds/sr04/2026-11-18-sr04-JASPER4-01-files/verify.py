#!/usr/bin/env python3
"""Fixed native-path checks for the JASPER4 endpoint-rank theorem."""
from pathlib import Path
import hashlib
import json
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
STARTED = time.monotonic()
TRANSITIONS = 0


def integer(value):
    return int(value, 0) if isinstance(value, str) else int(value)


def walk(x, n):
    global TRANSITIONS
    states, word = [x], []
    for _ in range(n):
        parity = x % 2
        word.append(parity)
        x = (3*x+1)//2 if parity else x//2
        states.append(x)
        TRANSITIONS += 1
        if TRANSITIONS > 100000 or time.monotonic()-STARTED > 20:
            raise RuntimeError('Preregistered resource ceiling reached')
    return states, word


def rank(y):
    q, threshold = 0, 2
    while threshold * 3 <= y:
        threshold *= 3
        q += 1
    return q


def exceptional_power(y):
    v = y+1
    if v % 2:
        return None
    v //= 2
    a = 0
    while v > 1 and v % 3 == 0:
        v //= 3
        a += 1
    return a if v == 1 else None


def check(case):
    x, n, u = case['x'], case['n'], case['u']
    states, word = walk(x, n)
    y = states[-1]
    assert sum(word) == u, ('odd count', case)
    assert y == case['y'], ('endpoint', case)
    if 'word' in case:
        assert ''.join(map(str, word)) == case['word'], ('word', case)
    remaining = u
    for t, v in enumerate(states):
        N = n-t
        assert v // (1 << N) == y // 3**remaining, ('quotient', case, t)
        if t < n:
            remaining -= word[t]
    assert x+1 < 1 << (n+1) and y+1 > 6, ('cut guards', case)
    k = next(t for t, v in enumerate(states) if v+1 >= 1 << (n-t+1))
    assert 0 < k < n
    N, q, w = n-k, sum(word[k:]), states[k]
    ell = w // (1 << N)
    assert 2*3**q <= y+1 <= 6*3**q, ('endpoint band', case, k)
    assert ell == y // 3**q
    crossing = 'odd' if word[k-1] else 'even'
    if crossing == 'even':
        assert w == (1 << (N+1))-1
        assert q == N and word[k:] == [1]*N
        assert y == 2*3**N-1 and ell == 1
    else:
        assert 2 <= ell <= 5
        assert 2*3**q <= y < 6*3**q
        assert q == rank(y)
    a = exceptional_power(y)
    if a is None:
        assert crossing == 'odd' and q == rank(y)
        p = u-q
        odd_times = [t for t, bit in enumerate(word) if bit]
        assert k == odd_times[p-1]+1
    else:
        assert q in {a-1, a}
    if case.get('pair_kind') == 'even':
        assert k == 2 and q == case['a'] and crossing == 'even'
    if case.get('pair_kind') == 'odd':
        assert k == 1 and q == case['a']-1 and crossing == 'odd'
    return {
        'label': case['label'], 'x': str(x), 'n': n, 'u': u,
        'y': str(y), 'minimum': str(min(states)),
        'k': k, 'N': N, 'q': q, 'p': u-q, 'w': str(w),
        'ell': ell, 'crossing': crossing, 'exceptional_power': a,
        'quality_gt_point1': abs(y-x)**10 < x**9,
        'quotient_checks': n+1, 'status': 'PASS'
    }


def main():
    inputs, cases, seen = {}, [], set()
    for rel in ['data/sr-sawtooth-returns/witnesses.json',
                'data/sr-return-controls/witnesses.json']:
        path = ROOT / rel
        raw = path.read_bytes()
        inputs[rel] = hashlib.sha256(raw).hexdigest()
        for rec in json.loads(raw)['witnesses']:
            if (rec['n'], rec['u']) != (485, 306):
                continue
            x = integer(rec['start'])
            if (x, rec['n']) in seen:
                continue
            seen.add((x, rec['n']))
            cases.append({'label': rel+':'+str(rec.get('id', rec.get('label'))),
                          'x': x, 'n': rec['n'], 'u': rec['u'],
                          'y': integer(rec['end']), 'word': rec['word']})
    for a in [2, 3, 10, 62, 100]:
        for kind, delta in [('even', 4), ('odd', 3)]:
            cases.append({'label': f'boundary-a{a}-{kind}',
                          'x': (1 << (a+3))-delta, 'n': a+2, 'u': a,
                          'y': 2*3**a-1, 'a': a, 'pair_kind': kind})
    assert 2*3**63 > (1 << 100)+(1 << 90)+1
    assert 3**12 > 2**19
    results = []
    with (HERE / 'checks.jsonl').open('w') as out:
        for case in cases:
            try:
                result = check(case)
            except Exception as exc:
                failure = {'status': 'FAIL', 'case': case, 'error': repr(exc)}
                out.write(json.dumps(failure)+'\n'); out.flush()
                print(json.dumps(failure), flush=True)
                raise
            out.write(json.dumps(result)+'\n'); out.flush()
            results.append(result)
            print(json.dumps({'label': result['label'], 'status': 'PASS',
                              'k': result['k'], 'q': result['q']}), flush=True)
    summary = {'status': 'PASS', 'scope': 'fixed saved controls and prescribed boundary family only',
               'python': sys.version, 'input_sha256': inputs,
               'cases': len(results), 'native_transitions': TRANSITIONS,
               'quotient_checks': sum(r['quotient_checks'] for r in results),
               'elapsed_seconds': time.monotonic()-STARTED,
               'integer_63_odd_bound': True,
               'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / 'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
