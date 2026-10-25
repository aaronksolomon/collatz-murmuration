#!/usr/bin/env python3
"""ELM7 R1: exact single O7-F connector; no domain expansion."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
resource.setrlimit(resource.RLIMIT_FSIZE, (2 * 1024**2, 2 * 1024**2))
START = time.monotonic()
N, U, ZROW = 217976794617, 137528045312, 80448749305
ROOT = 2**73 - 1
MAX_BYTES = 2 * 1024**2
parser = argparse.ArgumentParser()
parser.add_argument('--out-dir', required=True)
OUT = Path(parser.parse_args().out_dir)
OUT.mkdir(parents=True, exist_ok=False)
stream = (OUT / 'native_rows.jsonl').open('w', encoding='utf-8')
emitted = 0
last = {'status': 'INITIALIZING', 'row': None}


def limit():
    if time.monotonic() - START > 28:
        raise TimeoutError('internal 28-second checkpoint guard')
    if emitted > MAX_BYTES - 32768:
        raise RuntimeError('aggregate output guard')


def dump(name, obj):
    global emitted
    text = json.dumps(obj, sort_keys=True, indent=2) + '\n'
    old = (OUT / name).stat().st_size if (OUT / name).exists() else 0
    emitted += len(text.encode()) - old
    limit()
    tmp = OUT / (name + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    tmp.replace(OUT / name)


def row(obj):
    global emitted, last
    text = json.dumps(obj, sort_keys=True) + '\n'
    emitted += len(text.encode())
    limit()
    stream.write(text)
    stream.flush()
    last = {'status': 'RUNNING', 'row': obj}
    dump('checkpoint.json', last)


def val2(v):
    assert v > 0
    return (v & -v).bit_length() - 1


def phase(t):
    return (t * ZROW) % U


def mech(t):
    return (t * ZROW) // U


def mult(t, h=0):
    return F(3**t, 2**(t + mech(t) - h))


def rat(q):
    return [q.numerator, q.denominator]


def logs(r):
    value = sum((2 * r**(2*j + 1) / (2*j + 1) for j in range(128)), F(0))
    tail = 2 * r**257 / (257 * (1 - r*r))
    return value, value + tail


def execute():
    limit()
    l2, h2 = logs(F(1, 3))
    l3, h3 = logs(F(1, 2))
    slo, shi = N*l2 - U*h3, N*h2 - U*l3
    assert 0 < slo < shi < 1
    dhi = shi / (1 - shi)
    assert ROOT*slo > F(21218888209, 10)
    assert dhi < F(1, 2**40)
    assert ROOT*dhi < 2**33
    assert U*shi/l2 < F(1, 4)
    assert ROOT % 4 == 3 and ROOT % 3 != 0
    head = ROOT
    for j in range(35):
        e = val2(3*head + 1)
        assert e == 1
        head = (3*head + 1) // 2
        assert head == 3**(j+1) * 2**(73-j-1) - 1
        assert mech(j+1) >= 0 and head > ROOT
    assert val2(7153*ROOT + 1568693) == 2
    sources = []
    s, p = 30000, F(4096)
    for i in (1, 2):
        old_s, old_p = s, p
        options = [t for t in range(s+800, s+803) if 0 < phase(t) < U-ZROW]
        assert options
        s = options[0]
        A = mult(s)
        threshold = A*(ROOT+p+4)
        low = threshold.numerator // threshold.denominator + 1
        X = min(low + ((r-low) % 96) for r in (59, 91))
        assert F(X) > threshold
        assert X % 32 == 27 and X % 3 != 0
        assert all(F(X-d) <= threshold or (X-d) % 32 != 27 or (X-d) % 3 == 0 for d in range(1, 65))
        p = F(X, 1)/A - ROOT
        assert 4 < p-old_p < 68 and 800 <= s-old_s <= 802
        assert 1 < A < 2
        cur, ep = X, []
        packet = [X]
        for j in range(2):
            e = val2(3*cur+1)
            ep.append(e)
            cur = (3*cur+1) >> e
            packet.append(cur)
            assert mech(s+j+1)-mech(s)-sum(v-1 for v in ep) == 0
        assert ep == [1, 2] and cur % 4 == 3
        sources.append({'i': i, 's': s, 'X': X, 'A': A, 'P': p, 'packet': packet})
        limit()
    left, right = sources
    a, Y = left['s']+2, left['packet'][-1]
    b = right['s']-54
    Aa = left['A']*F(9, 8)
    Pa = left['P'] + 5/(9*left['A'])
    current, height = right['X'], 0
    Ab, Pb = right['A'], right['P']
    backwards = []
    for d in range(1, 55):
        target_index = right['s']-d+1
        choices = []
        for e in range(2, 8):
            numerator = 2**e*current-1
            if numerator % 3 == 0:
                previous = numerator//3
                if previous > 0 and previous % 2 == 1 and previous % 3:
                    choices.append((e, previous))
        assert choices
        e, previous = choices[0]
        assert val2(3*previous+1) == e and ((3*previous+1) >> e) == current
        old_height = height
        height += e-1-(mech(target_index)-mech(target_index-1))
        assert height >= old_height >= 0 and height <= 185
        Ab *= F(2**e, 3)
        Pb -= 1/(3*Ab)
        assert previous > ROOT and 0 < Pb < ROOT*slo
        current = previous
        backwards.append({'depth': d, 'index': target_index-1, 'state': current, 'e_forward': e, 'height': height})
    Z = current
    g = b-a
    E = g+mech(b)-mech(a)-height
    assert 744 <= g <= 746 and E >= g and 0 <= height <= 185
    assert Ab/Aa == F(3**g, 2**E)
    assert 2 < Pb-Pa < 68 and 0 < Pa < Pb < ROOT*slo
    expected = F(2**E*Z, 3**g)-Y
    assert expected == Aa*(Pb-Pa)
    inputs = {'root': ROOT, 'row': [N, U, ZROW], 'terms_per_log': 128,
        'logLambda_lower': rat(slo), 'logLambda_upper': rat(shi),
        'root_scalar_controls_pass': True, 'head_edges': 34, 'guard_edges': 1,
        'sources': [{'i': q['i'], 'index': q['s'], 'state': q['X'],
                     'P_floor': q['P'] // 1, 'packet_states': q['packet'],
                     'state_mod128': q['X'] % 128} for q in sources],
        'a': a, 'b': b, 'Y': Y, 'Z': Z, 'height_a': 0, 'height_b': height,
        'g': g, 'E': E, 'normalized_target_price': rat(expected),
        'incoming54': backwards}
    dump('inputs.json', inputs)
    first = {k: None for k in ('negative_height','root_floor','endpoint_price','residual_minimum','exponent_budget')}
    state, cumulative = Y, 0
    maxbits = Y.bit_length()
    for d in range(g+1):
        limit()
        h = mech(a+d)-mech(a)-(cumulative-d)
        r = g-d
        budget_ok = cumulative <= E-r
        prefix = F(2**cumulative*state, 3**d)-Y
        residual_ok = ((2**(E-cumulative)*Z >= 3**r*(state+1)-2**r) if budget_ok else None)
        flags = {'negative_height': h < 0, 'root_floor': state <= ROOT,
                 'endpoint_price': prefix > expected,
                 'residual_minimum': residual_ok is False, 'exponent_budget': not budget_ok}
        incoming_e = None if d == 0 else edge_e
        data = {'d': d, 'index': a+d, 'state': state, 'incoming_e': incoming_e,
                'cumulative_exponent': cumulative, 'height': h, 'flags': flags}
        for key, failed in flags.items():
            if failed and first[key] is None:
                first[key] = data.copy()
        row(data)
        maxbits = max(maxbits, state.bit_length())
        assert maxbits <= 4096
        if d == g:
            break
        edge_e = val2(3*state+1)
        state = (3*state+1) >> edge_e
        cumulative += edge_e
    success = state == Z and cumulative == E and all(v is None for v in first.values())
    summary = {'status': 'ATTAINED_SINGLETON' if success else 'REJECTED_SINGLETON',
        'domain': 'R1: first O7-F interior gap at x=2^73-1, incoming54',
        'g': g, 'E': E, 'a': a, 'b': b, 'Y': Y, 'Z': Z,
        'final_state': state, 'final_cumulative_exponent': cumulative,
        'endpoint_equal': state == Z, 'exponent_equal': cumulative == E,
        'first_failures': first, 'row_count': g+1, 'native_edges': g,
        'max_state_bits': maxbits, 'first_source_mod128': left['X'] % 128,
        'OAK_Q4_bad_source': left['X'] % 128 == 59,
        'elapsed_seconds': time.monotonic()-START,
        'scope': 'one prescribed surrogate connector only; no frequency or target exclusion'}
    dump('summary.json', summary)
    dump('checkpoint.json', {'status': summary['status'], 'row': last['row'], 'native_edges': g})
    print(json.dumps({k: summary[k] for k in ('status','g','E','row_count','native_edges','max_state_bits','elapsed_seconds')}, sort_keys=True), flush=True)


try:
    execute()
except BaseException as err:
    failure = {'status': 'MODEL_CONTROL_FAILURE' if isinstance(err, AssertionError) else 'INCOMPLETE_LIMIT/ERROR',
               'exception': type(err).__name__, 'message': str(err), 'last': last,
               'elapsed_seconds': time.monotonic()-START}
    try:
        dump('error.json', failure)
    except BaseException:
        pass
    print(json.dumps(failure, sort_keys=True), flush=True)
    raise
finally:
    stream.close()
