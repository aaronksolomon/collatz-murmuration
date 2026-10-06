#!/usr/bin/env python3
"""Check the registered finite reset table and one nonperiodic local control."""
import argparse
import json
from pathlib import Path


def nu(n, p):
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n, v = abs(n), 0
    while n % p == 0:
        n //= p
        v += 1
    return v


ap = argparse.ArgumentParser()
ap.add_argument('--audit', type=Path, required=True)
ap.add_argument('--output', type=Path, required=True)
args = ap.parse_args()
table = json.loads(args.audit.read_text())['short_reset']['table']
rows = []
for item in table:
    b, e, d = item['B'], item['E'], item['d']
    v2, v3 = nu(b, 2), nu(b, 3)
    assert v2 <= 7 and v2 < e + 2
    assert v3 <= d - 2
    rows.append({'context': item['context'], 'K': item['K'], 'v2_B': v2, 'v3_B': v3})
state = 75643
states = [state]
exponents = [1, 2, 1, 2, 2]
for e in exponents:
    assert nu(3 * state + 1, 2) == e
    state = (3 * state + 1) // (2 ** e)
    assert state > 0 and state % 2 == 1 and state % 3 != 0
    states.append(state)
assert states == [75643, 113465, 85099, 127649, 95737, 71803]
rise_states = [states[i] for i in [0, 2, 5]]
assert all(r % 4 == 3 for r in rise_states)
signatures = [[nu(r + 5, 2), nu(r + 5, 3)] for r in rise_states]
assert signatures == [[7, 1], [4, 3], [7, 1]]
assert 256 * states[-1] == 243 * states[0] + 319
assert states[-1] != states[0]
result = {'all_assertions_passed': True, 'table_rows': len(rows), 'table': rows,
          'states': states, 'exponents': exponents, 'rise_valuations': signatures,
          'periodic_return': False,
          'scope': 'One open local integer control, not a full R1 witness or a (65,41) admissible root'}
args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
print('PASS', json.dumps({k: v for k, v in result.items() if k != 'table'}, sort_keys=True))
