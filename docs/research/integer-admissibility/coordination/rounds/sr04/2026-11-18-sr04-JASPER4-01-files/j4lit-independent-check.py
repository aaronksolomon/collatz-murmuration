"""Portable independent fixed verification; no producer/checker imports.

Run from any cwd. All mathematical inputs are fixed below. The reviewed source
hash and commit are immutable provenance, not a test against a mutable work file.
"""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import hashlib
import json
import platform
import time
import traceback

OUT = Path(__file__).resolve().parent
REVIEWED_SOURCE_SHA256 = '7d454b675a8f957e8502eb5b406ae13d8a68bc750a8dee8b0b1643022a69cabf'
REVIEWED_SOURCE_COMMIT = '0c30b0f02e965ec830ecd845f2645cd3a5d72987'
STARTED = time.monotonic()
TRANSITIONS = 0
CHECKS = []
RECEIPT = {'reviewer': 'J4LIT', 'status': 'running', 'python': platform.python_version(),
           'reviewed_source_sha256': REVIEWED_SOURCE_SHA256,
           'reviewed_source_commit': REVIEWED_SOURCE_COMMIT,
           'million_seed_envelope_replayed': False, 'cases': []}


def limits() -> None:
    assert time.monotonic() - STARTED < 20, '20-second ceiling'
    assert TRANSITIONS <= 100000, 'transition ceiling'
    if (OUT / 'j4lit-independent-checks.jsonl').exists():
        assert (OUT / 'j4lit-independent-checks.jsonl').stat().st_size < 1024**2


def check(name: str, predicate: bool, **evidence: object) -> None:
    limits()
    row = {'name': name, 'pass': bool(predicate), **evidence}
    CHECKS.append(row)
    with (OUT / 'j4lit-independent-checks.jsonl').open('a') as f:
        f.write(json.dumps(row) + '\n')
        f.flush()
    print(name, 'PASS' if predicate else 'FAIL', flush=True)
    assert predicate, name


def rational(q: Fraction) -> dict[str, str]:
    return {'numerator': str(q.numerator), 'denominator': str(q.denominator)}


try:
    # A reproduction run replaces only its own portable receipt/check log.
    (OUT / 'j4lit-independent-checks.jsonl').write_text('')
    M, F, X = 2256663, 78457189112, 1005**10
    theta = Fraction(3**306, 2**485)
    A = Fraction(3*M+1, 3*M)
    c = Fraction(3, 2)
    cutoff_ratio = theta * A**172 + (c**134-1)/X
    canonical_ratio = theta * A**245 * Fraction(3*2**61+1, 3*2**61)**61
    check('J4.19', cutoff_ratio < Fraction(1004, 1005),
          left=rational(cutoff_ratio), right=rational(Fraction(1004, 1005)),
          positive_margin=rational(Fraction(1004, 1005)-cutoff_ratio))
    check('J4.21', canonical_ratio < Fraction(1014, 1015),
          left=rational(canonical_ratio), right=rational(Fraction(1014, 1015)),
          positive_margin=rational(Fraction(1014, 1015)-canonical_ratio))
    guards = [
        ('X_decimal', X == 1051140132040790642597666015625),
        ('theta_X_gt_F', theta * X > F),
        ('X_lt_previous_cutoff', X < 2**100),
        ('canonical_lower_endpoint', theta * 2**99 > 2**98),
        ('endpoint_above_envelope', 2**98 > F),
        ('canonical_q61_guard', 6*3**60 < 2**98),
        ('canonical_threshold_above_2pow99', 1015**10 > 2**99),
        ('lambda_lt_8over5', 3**5 < 2**8),
        ('canonical_q62_guard', 2*3**63 > 2**100+2**90+1),
    ]
    for name, value in guards:
        check(name, value)

    cases = [
        {'id': 'AGATE4-W1', 'x': 3846146139368441511935,
         'y': 3842216467152293957969, 'k': 408, 'q': 44, 'ell': 3,
         'cut_state': 589598387984109121724105},
        {'id': 'ONYX4-W1', 'x': 455561934457019941162877714431,
         'y': 455096479164449038872094717496, 'k': 376, 'q': 61, 'ell': 3,
         'cut_state': 2322610928040844327323793332297392},
    ]
    for spec in cases:
        xs = [spec['x']]
        bits = []
        for _ in range(485):
            v = xs[-1]
            odd = v % 2
            bits.append(odd)
            xs.append((3*v+1)//2 if odd else v//2)
            TRANSITIONS += 1
            limits()
        x, y, u = xs[0], xs[-1], sum(bits)
        suffix = [0] * 486
        for j in range(484, -1, -1):
            suffix[j] = suffix[j+1] + bits[j]
        k = next(t for t in range(486) if xs[t]+1 >= 2**(486-t))
        K = next(t for t in range(486) if xs[t] >= 2**(486-t))
        q, N = suffix[k], 485-k
        ell = xs[k] // 2**N
        rank = 0
        while 2*3**(rank+1) <= y:
            rank += 1
        ident = spec['id']
        check(ident+'_native_target', y == spec['y'] and u == 306 and min(xs) > 2)
        check(ident+'_strict_quality', 0 < abs(y-x)**10 < x**9,
              error=str(abs(y-x)))
        check(ident+'_canonical_cut', k == spec['k'] and q == spec['q']
              and ell == spec['ell'] and xs[k] == spec['cut_state'])
        check(ident+'_all_cut_quotients', all(
            xs[t] // 2**(485-t) == y // 3**suffix[t] for t in range(486)),
            comparisons=486)
        check(ident+'_endpoint_band', 2*3**q <= y+1 <= 6*3**q)
        check(ident+'_companion_rank', suffix[K] == rank and sum(bits[:K]) == u-rank
              and xs[K]//2**(485-K) == y//3**rank)
        check(ident+'_cut_relation', K == k if bits[k-1] else K == k+1)
        if bits[k-1]:
            check(ident+'_odd_crossing_rank', q == rank and 2 <= ell <= 5)
        else:
            check(ident+'_even_crossing_boundary', q == N and y == 2*3**N-1)

        floor = min(v for v, odd in zip(xs, bits) if odd)
        floor_A = Fraction(3*floor+1, 3*floor)
        for R in (0, 1, 61, 131, 134, 306):
            bound = theta * x * floor_A**(u-R) + c**R - 1
            check(ident+'_J4.14_R'+str(R), y <= bound)
            if c**R * (floor+1) <= y+1:
                true_correction_product = Fraction(y, 1) / (theta*x)
                cap = floor_A**(u-R) * Fraction(y, 1) / (y+1-c**R)
                check(ident+'_guarded_J4.17_R'+str(R), true_correction_product <= cap)
        RECEIPT['cases'].append({
            'id': ident, 'x': str(x), 'y': str(y), 'n': 485, 'u': u,
            'word': ''.join(map(str, bits)), 'all_states_above_two': min(xs)>2,
            'minimum': str(min(xs)), 'minimum_odd_source': str(floor),
            'first_below_source': next((j for j in range(1,486) if xs[j]<x), None),
            'k': k, 'K': K, 'N': N, 'q': q, 'p': u-q, 'ell': ell,
            'cut_state': str(xs[k]), 'endpoint_rank': rank,
            'states_sha256': hashlib.sha256(json.dumps(xs).encode()).hexdigest(),
        })
    RECEIPT.update(status='PASS', native_transitions=TRANSITIONS,
                   checks=len(CHECKS), passed=sum(r['pass'] for r in CHECKS),
                   elapsed_seconds=time.monotonic()-STARTED)
except BaseException as exc:
    RECEIPT.update(status='FAIL', exception=repr(exc),
                   native_transitions=TRANSITIONS, checks=len(CHECKS),
                   elapsed_seconds=time.monotonic()-STARTED)
    traceback.print_exc()
    raise
finally:
    RECEIPT['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (OUT / 'j4lit-independent-receipt.json').write_text(json.dumps(RECEIPT, indent=2)+'\n')
    print('Receipt:', RECEIPT['status'], 'checks:', RECEIPT.get('checks'),
          'transitions:', TRANSITIONS, flush=True)
