#!/usr/bin/env python3
"""One preregistered exact-integer test for BIRCH04-B3 and conditional S37."""
from fractions import Fraction
from hashlib import sha256
import json

U, Z = 137528045312, 80448749305
S, H, XROOT = 900, 6, 2**71+3
BSTAR = Fraction(21218888209, 10)
OUT = [1, 2] * 11

def ut(t):
    return t * Z // U

def a_factor(t, height):
    return Fraction(3**t, 2**(t + ut(t) - height))

def vtwo(k):
    return (k & -k).bit_length()-1

# Whole-word residue, not one independently picked residue per reset block.
c, e_sum = 0, 0
for e in OUT:
    c = 3*c + 2**e_sum
    e_sum += e
assert e_sum == 33
mod = 2**(e_sum+2)
residue = (pow(3, -len(OUT), mod) * (3*2**e_sum - c)) % mod
A = a_factor(S, H)
lower, upper = A * (XROOT+30), A * (XROOT+BSTAR-Fraction(22, 3))
assert upper - lower > 2*mod
candidate = lower.numerator // lower.denominator + 1
candidate += (residue - candidate) % mod
trials = 0
while candidate < upper and candidate%3 == 0:
    trials += 1
    assert trials <= 10
    candidate += mod
assert lower < candidate < upper and candidate%2 and candidate%3
start = candidate

# SPRUCE04 MR54-r2 minimal admissible reverse steps: 26 two-edge resets.
cur = start
pairs = []
ks = []
for i in range(26):
    choices = []
    for k in range(3, 21):
        numerator = 2**(k+1) * cur-5
        if numerator%9:
            continue
        older = numerator//9
        mid = (2**k*cur-1)//3
        if older%3 and older>0 and mid>0 and mid%3 and older%2 and mid%2:
            assert 2*mid == 3*older+1
            assert 2**k*cur == 3*mid+1
            choices.append((k, older, mid))
    assert len(choices) == 2, (i, len(choices))
    k, older, mid = choices[0]
    assert older%4 == 3
    ks.append(k)
    pairs.insert(0, [1, k])
    cur = older

# Two ordinary incoming letters strictly before the oldest claimed reset.
early = []
for _ in range(2):
    options = (2, 4, 6) if cur%3 == 1 else (3, 5, 7)
    choices = []
    for e in options:
        numerator = 2**e*cur-1
        assert numerator%3 == 0
        older = numerator//3
        if older%3 and older%2 and older > 0:
            choices.append((e, older))
    assert len(choices) == 2
    e, cur = choices[0]
    early.insert(0, e)

all_exp = early + [e for p in pairs for e in p] + OUT
assert len(all_exp) == 76
oldest = cur
t0 = S-54
states = [oldest]
for e in all_exp:
    v = 3*states[-1]+1
    assert vtwo(v) == e
    assert v%(2**e) == 0
    next_state = v//(2**e)
    assert next_state>0 and next_state%2 == 1
    states.append(next_state)
assert states[54] == start
assert states[-1]%4 == 3
assert len(states) == 77 and len(set(states)) == 77

# Reconstruct phase-indexed canonical heights exactly, from L_900 = 6.
heights = [None]*77
heights[54] = H
for j in range(53, -1, -1):
    t = t0+j
    mech = ut(t+1)-ut(t)
    heights[j] = heights[j+1]+all_exp[j]-1-mech
for j in range(54, 76):
    t = t0+j
    mech = ut(t+1)-ut(t)
    heights[j+1] = heights[j] + mech-(all_exp[j]-1)
assert all(0 <= h <= ut(t0+j) for j,h in enumerate(heights))
assert all((1<<h)*XROOT < states[j] < (1<<(h+1))*XROOT for j,h in enumerate(heights))

# Exact rational clocks, with the adopted delta*x > Bstar as strict exterior bound.
clocks = [Fraction(value, 1)/a_factor(t0+j, heights[j])-XROOT for j,value in enumerate(states)]
assert all(Fraction(0)<p<BSTAR for p in clocks)
assert all(clocks[j+1]>clocks[j] for j in range(76))
assert all(clocks[j+1]-clocks[j] == Fraction(1, 3)/a_factor(t0+j, heights[j]) for j in range(76))

# Certified reset starts s-52,s-50,...,s,s+2,...,s+20, terminal at s+22.
reset_times = list(range(S-52, S+23, 2))
assert len(reset_times) == 38
reset_states = []
for i,t in enumerate(reset_times):
    idx = t-t0
    if i < 37:
        assert all_exp[idx] == 1
        assert all_exp[idx-1] >= 2
        assert all_exp[idx+1] >= 2
    else:
        assert all_exp[idx-1] >= 2 and states[idx]%4 == 3
    reset_states.append(states[idx])
assert len(reset_states) == len(set(reset_states))
assert all(states[t-t0]%4 == 3 for t in reset_times)
assert len([j for j in range(54) if all_exp[j] == 1]) == 26
assert len([j for j in range(54, 76) if all_exp[j] == 1]) == 11

manifest = {
  'root_x': str(XROOT), 'source_phase': S, 'source_h': H,
  'source_X': str(start), 'source_mod_2_pow_35': str(residue),
  'source_candidates_skipped_mod3': trials,
  'source_P_lower_bound_floor': int(clocks[54]),
  'source_P_upper_margin_floor': int(BSTAR-clocks[54]),
  'incoming_pair_k_list_chronological': list(reversed(ks)),
  'ordinary_incoming_exponents': early,
  'edges': len(all_exp), 'integer_states': len(states),
  'distinct_integer_states': len(set(states)),
  'reset_blocks': len(reset_times)-1, 'reset_boundaries': len(reset_times),
  'min_height': min(heights), 'max_height': max(heights),
  'min_clock_floor': int(min(clocks)), 'max_clock_floor': int(max(clocks)),
  'oldest_state_bits': oldest.bit_length(),
  'terminal_state_bits': states[-1].bit_length(),
  'oldest_state_sha256': sha256(str(oldest).encode()).hexdigest(),
  'terminal_state_sha256': sha256(str(states[-1]).encode()).hexdigest(),
  'tests': 'PASS exact odd valuations, phase heights, floors, rational clocks, 37 shared reset blocks',
  'limits': 'This numerical x is not certified licensed S129; no head attachment, ARR selection, selected mass, least period or cyclic closure tested.'
}
print(json.dumps(manifest, indent=2, sort_keys=True))
