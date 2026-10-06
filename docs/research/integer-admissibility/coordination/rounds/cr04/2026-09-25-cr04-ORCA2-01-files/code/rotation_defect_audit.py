#!/usr/bin/env python3
"""Bounded exact checks for CR04 ORCA2/01; limits are fixed in run.md.

No numerical approximations or external packages. A failure preserves the exact
input and completed phase counters in the requested JSON output, then exits 1.
These checks are author evidence, not an independent proof or cycle census.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import platform
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def words(length: int):
    return (''.join(bits) for bits in itertools.product('01', repeat=length))


def rho(word: str) -> int:
    result = 0
    for j, bit in enumerate(word):
        if bit == '1':
            result = 3 * result + (1 << j)
    return result


def denominator(word: str) -> int:
    return (1 << len(word)) - 3 ** word.count('1')


def core6(value: int) -> int:
    value = abs(value)
    if not value:
        raise ValueError('core6 is undefined at zero')
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


class AuditFailure(Exception):
    def __init__(self, label: str, context: dict):
        self.label = label
        self.context = context
        super().__init__(label)


def require(predicate: bool, label: str, **context):
    if not predicate:
        raise AuditFailure(label, context)


def phase_one() -> dict:
    counts = Counter()
    examples = []
    blocks = [word for length in range(1, 7) for word in words(length)]
    for A in blocks:
        p, a, ra = len(A), A.count('1'), rho(A)
        da = (1 << p) - 3 ** a
        for B in blocks:
            r, v, rb = len(B), B.count('1'), rho(B)
            db = (1 << r) - 3 ** v
            C = da * rb - db * ra
            require(rho(A + B) == 3 ** v * ra + (1 << p) * rb,
                    'concatenation', A=A, B=B)
            require(C == rho(A + B) - rho(B + A), 'commutator', A=A, B=B)
            require((C == 0) == (A + B == B + A), 'commutation-injectivity', A=A, B=B)
            for k in range(1, 7):
                W = A * k + B
                D, R = denominator(W), rho(W)
                counts['instances'] += 1
                require(da * R == ra * D + (1 << (k * p)) * C,
                        'one-defect-identity', A=A, B=B, k=k)
                shifted = W[p:] + W[:p]
                require(R - rho(shifted) == (1 << ((k - 1) * p)) * C,
                        'repeated-prefix-cancellation', A=A, B=B, k=k)
                if W.count('1') and D > 0:
                    counts['positive_denominator_instances'] += 1
                    require(math.gcd(D, R) == math.gcd(D, rho(shifted)),
                            'rotation-gcd', A=A, B=B, k=k)
                    if R % D == 0:
                        counts['integer_instances'] += 1
                        require(C % D == 0, 'necessary-commutator-divisibility', A=A, B=B, k=k)
                        if C:
                            require(core6(C) % D == 0, 'normalized-divisibility', A=A, B=B, k=k)
                    if math.gcd(da, D) == 1:
                        counts['exact_cofactor_instances'] += 1
                        require(math.gcd(D, R) == math.gcd(D, C),
                                'exact-cofactor', A=A, B=B, k=k)
                    if a and v:
                        counts['positive_block_weight_gcd_checks'] += 1
                        require(math.gcd(da, D) == math.gcd(da, db),
                                'fixed-gcd', A=A, B=B, k=k)
                        if abs(p * v - a * r) == 1:
                            counts['determinant_one_instances'] += 1
                            require(math.gcd(da, D) == 1, 'determinant-one-gcd', A=A, B=B, k=k)
                            require(math.gcd(len(W), W.count('1')) == 1,
                                    'determinant-one-core-row', A=A, B=B, k=k)
                    if (len(examples) < 8 and k == 3 and p >= 3 and r >= 3
                            and a and v and abs(p * v - a * r) == 1 and C
                            and len(W) < 2 * W.count('1') and D > core6(C)):
                        examples.append({'A': A, 'B': B, 'k': k, 'n': len(W),
                                         'u': W.count('1'), 'D': D, 'C': C,
                                         'core6_C': core6(C), 'rho': R,
                                         'gcd_D_rho': math.gcd(D, R)})
    require(counts['instances'] == 95256, 'phase-one-domain-count', counters=dict(counts))
    return {'counts': dict(counts), 'examples': examples}


def phase_two() -> dict:
    counts = Counter()
    for n in range(2, 15):
        seen: dict[tuple[int, int], str] = {}
        for W in words(n):
            u = W.count('1')
            if not 0 < u < n:
                continue
            counts['words'] += 1
            R, D = rho(W), denominator(W)
            key = (u, R % (1 << n))
            require(key not in seen, 'same-grade-numerator-injectivity', W=W, other=seen.get(key))
            seen[key] = W
            if math.gcd(n, u) == 1:
                counts['coprime_words'] += 1
                p = pow(u, -1, n)
                a = (u * p - 1) // n
                count_cut = any((W + W)[s:s+p].count('1') == a for s in range(n))
                require(count_cut, 'determinant-one-cyclic-cut', W=W, p=p, a=a)
            for shift in range(1, n):
                V = W[shift:] + W[:shift]
                if V == W:
                    counts['identity_rotations'] += 1
                    continue
                counts['nonidentity_rotations'] += 1
                left = 0
                while W[left] == V[left]:
                    left += 1
                right = n
                while W[right-1] == V[right-1]:
                    right -= 1
                A, B, suffix = W[left:right], V[left:right], W[right:]
                require(len(A) == len(B) and A.count('1') == B.count('1'),
                        'same-grade-difference-block', W=W, shift=shift)
                delta = rho(A) - rho(B)
                require(delta != 0, 'nonzero-local-defect', W=W, shift=shift)
                require(R - rho(V) == (1 << left) * 3 ** suffix.count('1') * delta,
                        'common-prefix-suffix-cancellation', W=W, shift=shift)
                ell, weight = len(A), A.count('1')
                bound = ((1 << (ell-weight)) - 1) * (3 ** weight - (1 << weight))
                require(0 < abs(delta) <= bound, 'local-defect-range', W=W, shift=shift)
                if D > 0 and R % D == 0:
                    counts['integer_rotation_checks'] += 1
                    require(core6(delta) % D == 0, 'integer-local-defect-divisibility', W=W, shift=shift)
    require(counts['words'] == 32738, 'phase-two-domain-count', counters=dict(counts))
    return {'counts': dict(counts)}


def phase_three() -> dict:
    counts = Counter()
    for n in range(2, 81):
        for u in range(1, n):
            D = (1 << n) - 3 ** u
            if math.gcd(n, u) != 1 or D <= 1:
                continue
            word = ['0'] * n
            for t in range(u):
                word[(t * n) // u] = '1'
            W = ''.join(word)
            counts['mechanical_rows'] += 1
            require(math.gcd(D, rho(W)) == 1, 'imported-mechanical-gcd', n=n, u=u)
    return {'counts': dict(counts)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result = {'owner': 'cr04/ORCA2/01', 'status': 'running',
              'started_utc': datetime.now(timezone.utc).isoformat(),
              'python': sys.version.split()[0], 'platform': platform.platform(),
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'limits': {'block_length': 6, 'repetition': 6, 'word_length': 14, 'mechanical_n': 80},
              'phases': {}}
    def checkpoint():
        args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    checkpoint()
    try:
        for name, function in [('one_defect', phase_one), ('rotation_defect', phase_two), ('mechanical_control', phase_three)]:
            result['phases'][name] = function()
            checkpoint()
            print(name, json.dumps(result['phases'][name]['counts'], sort_keys=True), flush=True)
    except AuditFailure as exc:
        result.update(status='failed', failure={'label': exc.label, 'context': exc.context})
        checkpoint()
        print(json.dumps(result['failure'], sort_keys=True), file=sys.stderr)
        return 1
    result.update(status='passed', failures=0, finished_utc=datetime.now(timezone.utc).isoformat())
    checkpoint()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
