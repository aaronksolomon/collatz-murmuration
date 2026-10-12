#!/usr/bin/env python3
"""RP01 EIGER01/09: single preregistered dyadic-prefix legal bridge audit.

Fixed domain and predicates in 2026-10-12-rp01-EIGER01-09-files/run.md.
No network, packages, adaptive search or variant row selection.
"""
import json
import platform
from hashlib import sha256
from pathlib import Path

U, Z, N = 306, 179, 485
SEED, PREFIX_BITS, MAX_HEIGHT, GADGETS = 27, 32, 6, 3
assert U + Z == N
assert __import__('math').gcd(N, U) == 1
A = [((t + 1) * Z // U) - (t * Z // U) for t in range(U)]
assert set(A) <= {0, 1}
D = 2**N - 3**U
assert D > 1

def forward_bits(x, steps):
    bits = []
    for _ in range(steps):
        bits.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return bits

def full_odd_gap(x):
    assert x % 2 == 1
    y = (3 * x + 1) // 2
    gap = 0
    while y % 2 == 0:
        y //= 2
        gap += 1
    return gap, y

odd_gaps = []
x, phys = SEED, 0
while phys < PREFIX_BITS:
    assert len(odd_gaps) < 64 and phys < 100, 'predeclared prefix cap hit'
    gap, x = full_odd_gap(x)
    odd_gaps.append(gap)
    phys += 1 + gap

L = [0] * (U + 1)
for t, gap in enumerate(odd_gaps):
    L[t+1] = L[t] + A[t] - gap
    assert L[t+1] >= 0, ('illegal prefix', t, gap, L[t+1])

start = len(odd_gaps)
assert L[start] <= MAX_HEIGHT, 'prefix height above declared H'
t = start
while L[t] < MAX_HEIGHT and t < 100:
    L[t+1] = L[t] + A[t]
    t += 1
assert t < 100 and L[t] == MAX_HEIGHT, 'ramp cap failed'
peak = t
L[peak+1] = 0
bump_end = peak + 1
s = pow(Z, -1, U)
assert s == 53
assert L[(peak-s) % U] == 0
assert 1 <= (peak*Z) % U < U-1

tops = []
for cand in range(100, U-10):
    if len(tops) == GADGETS:
        break
    if not (A[cand-2] == A[cand-1] == 1):
        continue
    if any(L[k] != 0 for k in (cand-2, cand-1, cand, cand+1)):
        continue
    trial = L.copy()
    trial[cand-1] = 1
    trial[cand] = 2
    if not all(trial[(q-s)%U] == 0 for q in [peak, *tops, cand]):
        continue
    if not all(1 <= (q*Z)%U < U-1 for q in [peak, *tops, cand]):
        continue
    L = trial
    tops.append(cand)

assert L[0] == L[U] == 0
assert min(L) == 0 and max(L) == MAX_HEIGHT
G = [A[t] + L[t] - L[t+1] for t in range(U)]
assert min(G) >= 0 and sum(G) == Z
word = []
for gap in G:
    word.append(1)
    word.extend([0]*gap)
assert len(word) == N and sum(word) == U
expected_bits = forward_bits(SEED, PREFIX_BITS)
assert word[:PREFIX_BITS] == expected_bits, 'prescribed first P physical bits differ'

mechanical_rho = sum(2**(t + (t*Z//U)) * 3**(U-1-t) for t in range(U))
rho = sum(2**(t + (t*Z//U)-L[t]) * 3**(U-1-t) for t in range(U))
assert mechanical_rho > rho > 0
B = 0
while (2**B)*D <= mechanical_rho:
    B += 1
assert B <= PREFIX_BITS
assert SEED < 2**B and SEED*D <= mechanical_rho

def cylinder_residue(bits):
    q, count = 0, 0
    for j,bit in enumerate(bits):
        if bit:
            q = 3*q + 2**j
            count += 1
    return (-q * pow(pow(3,count,2**len(bits)), -1, 2**len(bits))) % 2**len(bits)

r_B = cylinder_residue(word[:B])
r_P = cylinder_residue(word[:PREFIX_BITS])
assert r_B == SEED and r_P == SEED

M = max(L)
knight = [0]*U
for t in range(U):
    knight[(t*Z)%U] = L[t]
v = [2**(M-h) for h in knight]
q = [2*v[0] - v[-1]] + [v[r] - v[r-1] for r in range(1,U)]

def valuation3(y):
    if y == 0:
        return None
    x = abs(y)
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k

peak_rank = (peak*Z)%U
q_peak = q[peak_rank]
assert q_peak == 1 - 2**M and valuation3(q_peak) == 2
q_gadgets = []
for top in tops:
    r = (top*Z)%U
    assert L[(top-s)%U] == 0 and L[top] == 2
    qi = q[r]
    assert qi == -3*2**(M-2)
    assert valuation3(qi) == 1
    q_gadgets.append([r,qi])

all_q = [(r, q[r], valuation3(q[r])) for r in range(U) if q[r] != 0]
result = {
  'domain': {'n':N, 'u':U, 'z':Z, 'seed':SEED, 'prefix_bits':PREFIX_BITS,
             'planned_gadgets':GADGETS, 'bump_target_height':MAX_HEIGHT},
  'machine': {'python':platform.python_version()},
  'prefix': {'first_odd_gaps':odd_gaps, 'completed_prefix_physical_length':phys,
             'completed_prefix_odd_gaps':start, 'first_32_bits': ''.join(map(str,word[:PREFIX_BITS])),
             'greedy_initial_L_at_T':L[start], 'first_odd_terminal':x},
  'bridge': {'legal':True, 'max_height':M, 'spike_time':peak, 'bump_end':bump_end,
             'knight_inverse':s, 'gadget_tops':tops, 'first_40_heights':L[:40],
             'gap_max':max(G), 'support':sum(h>0 for h in L[:-1]),
             'temporal_variation':sum(abs(L[t+1]-L[t]) for t in range(U)),
             'word_length':len(word), 'word_weight':sum(word)},
  'cylinder': {'least_B':B, 'original_R_B':r_B, 'original_R_32':r_P,
               'root_27_below_mechanical_ceiling':SEED*D <= mechanical_rho,
               'floor_mechanical_root':mechanical_rho // D,
               'B_parity_matches_27':word[:B] == forward_bits(SEED,B)},
  'knight': {'peak_rank':peak_rank, 'peak_q':q_peak, 'peak_v3':valuation3(q_peak),
             'gadget_rank_q':q_gadgets, 'gadget_count':len(tops),
             'nonzero_coefficient_count':len(all_q),
             'nonunit_coefficient_count':sum(v3 is not None and v3>0 for _,_,v3 in all_q)},
  'full_D': {'rho_mod_D':str(rho % D), 'admissible': rho % D == 0,
             'D_digits':len(str(D)), 'rho_digits':len(str(rho)),
             'root_floor':rho // D},
  'source_note': 'Candidate is original-root 32-bit cylinder compatible, NOT a full-D cycle.'
}
output = Path('/mnt/data/eiger01_prefix_result.json')
output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n', encoding='utf8')
print(json.dumps(result,indent=2,sort_keys=True))
