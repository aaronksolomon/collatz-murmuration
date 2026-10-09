#!/usr/bin/env python3
"""Independent exact modular verifier of the PINE03/09 two-defect experiment.

Original-row ell=42, Q=5, support<=2. Uses backward initial-state -1
and forward 3-adic transformations, *not* the numerator/inverse formula
used in the first local probe. Outputs only deterministic exact certificates.
"""
from hashlib import sha256

ell, q = 42, 5
M = 3**69
N = 3 * 2**111 * 3**ell
D = 4**ell
inv = {e: pow(2**e, -1, M) for e in range(2, 8)}

def words():
    for i in range(ell):
        yield ((i, 5),)
    for i in range(ell):
        for j in range(i+1, ell):
            for a in range(1, 5):
                yield ((i, a), (j, 5-a))

def endpoint_tag(defects):
    excess = dict(defects)
    state = M-1  # X_s = -1 modulo 3^27: 42 transitions erase lift
    for j in range(ell):
        state = ((3*state+1)*inv[2+excess.get(j, 0)]) % M
    return state

digest = sha256()
count = 0
minimum = M
argmin = None
admitted = []
for defects in words():
    count += 1
    t = endpoint_tag(defects)
    label = ';'.join(f'{i}:{v}' for i,v in defects)
    digest.update(f'{label}|{t}\n'.encode('ascii'))
    if t < minimum:
        minimum, argmin = t, defects
    if 1 < t and (t-1)*D < N:
        admitted.append((defects,t))

assert count == 3486
assert not admitted, admitted
assert minimum > 1 + (N-1)//D
print('count=', count)
print('smallest_endpoint_tag=', minimum, 'at', argmin)
print('max_admissible_endpoint=', 1+(N-1)//D)
print('sha256_ordered_tags=', digest.hexdigest())
print('gate_admitted=',len(admitted))
