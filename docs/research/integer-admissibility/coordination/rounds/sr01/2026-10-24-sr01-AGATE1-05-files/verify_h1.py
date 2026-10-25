"""Self-contained exact replay of the scoped H1 repair-language certificate.

Author: AGATE1. This is author validation, NOT noncoauthor review.
No producer import, ambient-carrier loop, or full-word enumeration.
Run: python -u verify_h1.py --output NEW_RECEIPT.json [--records NEW_ROWS.jsonl]
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path
import resource
import signal
import sys
import time


def check(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)


def memory_check() -> None:
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = peak if sys.platform == 'darwin' else peak * 1024
    check(peak_bytes <= 256 * 1024 * 1024, 'resident-memory ceiling')


def replay() -> tuple[dict, list[dict]]:
    started = time.monotonic()
    signal.alarm(30)
    memory_check()
    n, u, depth, horizon = 10456, 6597, 20, 64
    D = (1 << n) - 3**u
    power3, caps = 1, []
    for _ in range(u):
        caps.append(power3.bit_length() - 1)
        power3 *= 3
    weight, F = 3**(u - 1), 0
    for cap in caps:
        F += weight * (1 << cap)
        weight //= 3
    low = max(605, (F + 2*D - 1) // (2*D))
    high = min(960407, F // D)
    check(D > 0 and (1 << (n-1)) < power3, 'closest positive row')
    check(gcd(n,u) == 1, 'coprime row')
    check([low,high] == [479990,959978], 'exact H1 height bounds')
    check(caps[13] == 20 and caps[14]-1 >= 20, 'fourteen-slot coverage')
    check(sum(caps[t]-caps[t-1] == 2 for t in range(1,u)) == 3858, 'repair cube')

    # All possible first 20 bits of H1: only positions0,...,13 can enter.
    # This is 8192 displacement assignments, not the exponential full words.
    words = set()
    legal = 0
    for number, offsets in enumerate(itertools.product((0,1), repeat=13)):
        if number % 256 == 0:
            memory_check()
        positions = [0] + [caps[t]-offsets[t-1] for t in range(1,14)]
        if any(a >= b for a,b in zip(positions,positions[1:])):
            continue
        legal += 1
        occupied = {p for p in positions if p < depth}
        words.add(''.join('1' if j in occupied else '0' for j in range(depth)))
    admitted = {}
    modulus = 1 << depth
    for word in words:
        odds, translation = 0, 0
        for j, bit in enumerate(word):
            if bit == '1':
                translation = 3*translation + (1 << j)
                odds += 1
        address = (-translation * pow(3**odds,-1,modulus)) % modulus
        # modulus exceeds the entire upper height bound: at most one root.
        if low <= address <= high and address % 12 in (7,11):
            check(address not in admitted, 'duplicate entrance cylinder')
            admitted[address] = word
    check(legal == len(words) == 972, 'complete legal head set')
    check(len(admitted) == 298, 'complete native-root set')

    records = []
    mechanisms, boundaries = Counter(), Counter()
    native_steps = 0
    for m in sorted(admitted):
        memory_check()
        x, odds, multiplier, prefix = m, 0, 1, ''
        for j in range(depth):
            bit = x & 1
            prefix += str(bit)
            x = (3*x+1)//2 if bit else x//2
            odds += bit
            multiplier *= 3 if bit else 1
            native_steps += 1
        check(prefix == admitted[m], f'native prefix {m}')
        failure = None
        for j in range(depth,horizon):
            bit = x & 1
            reason = None
            if bit and multiplier >= (1 << (j+2)):
                reason = 'advance_at_least_two'
            elif bit and (1 << j) > multiplier:
                reason = 'late_odd_position'
            elif not bit and (1 << (j+1)) > multiplier:
                reason = 'missed_first_hit_deadline'
            y = (3*x+1)//2 if bit else x//2
            native_steps += 1
            if reason:
                failure = dict(m=m, boundary=j+1, source_position=j,
                               odds_before=odds, source=x, endpoint=y, reason=reason)
                mechanisms[reason] += 1
                boundaries[j+1] += 1
                records.append(failure)
                break
            x = y
            odds += bit
            multiplier *= 3 if bit else 1
        check(failure is not None, f'local survivor through64: {m}')
    check(dict(mechanisms) == {'missed_first_hit_deadline':218,'advance_at_least_two':80}, 'failure split')
    check(max(boundaries) == 39, 'last H1 failure boundary')
    check(max(r['boundary'] for r in records if r['reason']=='advance_at_least_two') == 35, 'last escape boundary')
    check(native_steps == 6932, 'validation operation count')
    raw = ''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in records)
    result = dict(status='PASS_SCOPED_H1_CERTIFICATE', author='AGATE1',
        independent_noncoauthor_review=False, row=[n,u], integer_interval=[low,high],
        slot_assignments=8192, legal_heads=len(words), native_roots=len(admitted),
        native_transitions=native_steps, failures=dict(mechanisms),
        failure_boundary_histogram=dict(sorted(boundaries.items())),
        last_boundary=39, last_advance_boundary=35,
        compact_records_sha256=hashlib.sha256(raw.encode()).hexdigest(),
        scope='H1 full-period-first-hit only; deeper repairs and other first-hit branches remain',
        elapsed_seconds=time.monotonic()-started)
    memory_check()
    result['peak_resident_kib'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    signal.alarm(0)
    return result, records


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--records', type=Path)
    args = parser.parse_args()
    receipt, rows = replay()
    with args.output.open('x', encoding='utf-8') as output:
        json.dump(receipt, output, indent=2)
        output.write('\n')
    if args.records is not None:
        with args.records.open('x', encoding='utf-8') as output:
            for row in rows:
                output.write(json.dumps(row,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(receipt,indent=2),flush=True)
