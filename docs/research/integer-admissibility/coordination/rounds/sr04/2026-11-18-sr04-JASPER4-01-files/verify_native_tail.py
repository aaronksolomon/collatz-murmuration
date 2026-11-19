#!/usr/bin/env python3
"""Fixed native versus rational tests of the terminal-valuation offset bound."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import time

HERE = Path(__file__).resolve().parent
STARTED = time.monotonic()
C = Fraction(3,2)
transitions = 0


def v3(v):
    h = 0
    while v % 3 == 0:
        h += 1
        v //= 3
    return h


def trace(x, n):
    global transitions
    xs, bits = [x], []
    for _ in range(n):
        odd = x % 2
        bits.append(odd)
        x = (3*x+1)//2 if odd else x//2
        xs.append(x)
        transitions += 1
    return xs, bits


cases = [
    ('AGATE4-W1', 3846146139368441511935, 485, 134),
    ('ONYX4-W1', 455561934457019941162877714431, 485, 134),
    ('485-boundary-even', 2**177*(2**309-4), 485, 134),
    ('485-boundary-odd', 2**177*(2**309-3), 485, 134),
    ('native-sharp-11', 11, 4, 3),
]
rows = []
with (HERE/'native-tail.jsonl').open('w') as out:
    for label, x, n, R in cases:
        xs, bits = trace(x,n)
        y, u = xs[-1], sum(bits)
        odd_times = [t for t, bit in enumerate(bits) if bit]
        cut = odd_times[u-R-1]+1 if u > R else 0
        tail = bits[cut:]
        assert sum(tail) == R
        N, w, h = n-cut, xs[cut], v3(y+1)
        offset = Fraction(y)-Fraction(3**R,2**N)*w
        last_run = 0
        for bit in reversed(tail):
            if not bit:
                break
            last_run += 1
        assert last_run <= h
        first_odd = tail.index(1)
        evens_after = tail[first_odd+1:].count(0)
        upper = (C**R+C**h)/2-1
        applicable = R > h
        structural_gate = applicable and y+1 < Fraction(3**R+3**h,2**(h+1))
        if applicable:
            assert offset <= upper
        if structural_gate:
            assert evens_after >= 2
        if label.startswith('485-boundary'):
            assert h == 306 and not applicable
        if label == 'native-sharp-11':
            assert y == 20 and h == 1 and offset == upper == Fraction(23,16)
            assert ''.join(map(str,bits)) == '1101'
        row = {'label':label,'status':'PASS','x':str(x),'y':str(y),'n':n,'u':u,
               'R':R,'cut':cut,'N':N,'w':str(w),'h':h,'terminal_odd_run':last_run,
               'applicable':applicable,'bound_holds':offset <= upper,
               'offset':{'numerator':str(offset.numerator),'denominator':str(offset.denominator)},
               'bound':{'numerator':str(upper.numerator),'denominator':str(upper.denominator)},
               'equality':offset == upper,'two_even_gate':structural_gate,
               'even_steps_after_first_odd':evens_after}
        out.write(json.dumps(row)+'\n');out.flush();rows.append(row)
        print(json.dumps({k:row[k] for k in ['label','status','h','applicable','equality','two_even_gate']}),flush=True)
    x = Fraction(94,9)
    xs = [x]
    for bit in [0,1,1,1]:
        # Parity in the 2-adic localization: all denominators are odd.
        assert x.denominator % 2 == 1 and x.numerator % 2 == bit
        x = (3*x+1)/2 if bit else x/2
        xs.append(x)
    assert xs == [Fraction(94,9),Fraction(47,9),Fraction(25,3),Fraction(13),Fraction(20)]
    offset = x-Fraction(27,16)*xs[0]
    upper = (C**3+C**1)/2-1
    assert offset == Fraction(19,8) > upper == Fraction(23,16)
    row = {'label':'matched-rational-control','status':'EXPECTED VIOLATION',
           'states':[str(v) for v in xs],'word':'0111','n':4,'u':3,'y':20,
           'h':1,'offset':'19/8','native_bound':'23/16',
           'ordinary_integer_path':False,'odd_denominator_parity_legal':True}
    out.write(json.dumps(row)+'\n');out.flush();rows.append(row)
    print(json.dumps(row),flush=True)

assert time.monotonic()-STARTED < 20 and transitions <= 10000
summary = {'status':'PASS','cases':len(rows),'native_transitions':transitions,
           'rational_branch_transitions':4,
           'scope':'fixed supplied controls; no search or new cutoff calculation',
           'native_applicable':sum(r.get('applicable',False) for r in rows),
           'native_nonfiring':sum(r.get('applicable') is False for r in rows),
           'native_equalities':sum(r.get('equality',False) for r in rows),
           'two_even_firing_cases':sum(r.get('two_even_gate',False) for r in rows),
           'elapsed_seconds':time.monotonic()-STARTED,
           'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(HERE/'native-tail-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary),flush=True)
