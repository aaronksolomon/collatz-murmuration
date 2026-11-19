#!/usr/bin/env python3
"""Preregistered joined controls and exact finite-envelope discriminators."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import time
import verify

HERE = Path(__file__).resolve().parent
STARTED = time.monotonic()
THETA = Fraction(3**306, 2**485)
M_CERT = 2256663
F_CERT = 78457189112
A_CERT = 1 + Fraction(1, 3*M_CERT)
C = Fraction(3, 2)


def main():
    cases = [
        {'label': 'AGATE4-W1', 'x': 3846146139368441511935,
         'y': 3842216467152293957969, 'n': 485, 'u': 306,
         'expect_quality': True, 'first_descent': 485},
        {'label': 'ONYX4-W1', 'x': 455561934457019941162877714431,
         'y': 455096479164449038872094717496, 'n': 485, 'u': 306,
         'expect_quality': True, 'first_descent': 479},
        {'label': '485-boundary-even', 'x': 2**177*(2**309-4),
         'y': 2*3**306-1, 'n': 485, 'u': 306,
         'word': '0'*179+'1'*306, 'expect_quality': False,
         'expect_k': 179, 'expect_q': 306},
        {'label': '485-boundary-odd', 'x': 2**177*(2**309-3),
         'y': 2*3**306-1, 'n': 485, 'u': 306,
         'word': '0'*177+'100'+'1'*305, 'expect_quality': False,
         'expect_k': 178, 'expect_q': 305},
    ]
    rows = []
    with (HERE/'followup.jsonl').open('w') as out:
        for case in cases:
            try:
                row = verify.check(case)
                states, word = verify.walk(case['x'], case['n'])
                assert min(states) > 2
                assert row['quality_gt_point1'] == case['expect_quality']
                first_descent = next((j for j, v in enumerate(states[1:], 1)
                                      if v < case['x']), None)
                if 'first_descent' in case:
                    assert first_descent == case['first_descent']
                if 'expect_k' in case:
                    assert row['k'] == case['expect_k']
                    assert row['q'] == case['expect_q']
                K = next(t for t, v in enumerate(states)
                         if v >= 2**(case['n']-t+1))
                qK = sum(word[K:])
                assert qK == verify.rank(case['y'])
                assert K == row['k']+(row['crossing'] == 'even')
                odd_times = [t for t, bit in enumerate(word) if bit]
                assert K == odd_times[case['u']-qK-1]+1
                m = min(v for v in states[:-1] if v % 2)
                am = 1+Fraction(1, 3*m)
                envelope_results = []
                for R in [0, 1, 61, 131, 134, 306]:
                    upper = THETA*case['x']*am**(306-R)+C**R-1
                    assert case['y'] <= upper, ('envelope', case['label'], R)
                    envelope_results.append({'R': R, 'valid': True})
                row.update({'K': K, 'qK': qK, 'pK': 306-qK,
                            'wK': str(states[K]), 'minimum_odd': str(m),
                            'first_descent': first_descent,
                            'word': ''.join(map(str, word)),
                            'envelope_checks': envelope_results})
            except Exception as exc:
                failed = {'status': 'FAIL', 'case': case, 'error': repr(exc)}
                out.write(json.dumps(failed)+'\n'); out.flush()
                print(json.dumps(failed), flush=True)
                raise
            out.write(json.dumps(row)+'\n'); out.flush()
            rows.append(row)
            print(json.dumps({k: row[k] for k in ['label', 'status', 'k', 'q',
                                                 'K', 'qK', 'quality_gt_point1']}), flush=True)
    canonical_ratio = THETA*A_CERT**245*(1+Fraction(1, 3*2**61))**61
    X = 1005**10
    split_ratio = THETA*A_CERT**172+(C**134-1)/X
    arithmetic = {
        '6_times_3pow60_lt_2pow98': 6*3**60 < 2**98,
        '1015pow10_gt_2pow99': 1015**10 > 2**99,
        'canonical_ratio_lt_1014_over_1015': canonical_ratio < Fraction(1014,1015),
        '1005pow10_gt_2pow99': X > 2**99,
        '1005pow10_lt_2pow100': X < 2**100,
        'theta_times_X_gt_F': THETA*X > F_CERT,
        'split_R134_ratio_lt_1004_over_1005': split_ratio < Fraction(1004,1005),
    }
    # Numerators/denominators are defined exactly above; bounded decimal
    # descriptors are non-decisive and their comparison booleans are exact.
    summary = {
        'status': 'COMPLETE', 'path_checks': 'PASS', 'cases': len(rows),
        'native_transitions': verify.TRANSITIONS,
        'quotient_checks': sum(r['quotient_checks'] for r in rows),
        'envelope_checks': sum(len(r['envelope_checks']) for r in rows),
        'arithmetic': arithmetic,
        'descriptive_ratios': {'canonical': float(canonical_ratio),
                               'split_R134': float(split_ratio)},
        'M': M_CERT, 'F': F_CERT, 'R': 134, 'quality_cap_base': 1005,
        'quality_cap': str(X),
        'elapsed_seconds': time.monotonic()-STARTED,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'initial_checker_sha256': hashlib.sha256((HERE/'verify.py').read_bytes()).hexdigest(),
    }
    assert time.monotonic()-STARTED <= 20
    (HERE/'followup-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary),flush=True)


if __name__ == '__main__':
    main()
