"""AGATE2/05: preregistered saved-boundary and fixed-row arithmetic.
No native Collatz transitions are executed; original E64 coverage is imported.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import platform
import resource
import signal
import sys
import time
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

EXPECTED_INPUT_BLOB = '2e6fa6dcaa0c720aaa8062e1c0f1515f0006ea98'
N, U, H = 10456, 6597, 64


def git_blob(b: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()


def frac_hex(q: Fraction) -> dict[str, str]:
    return {'numerator_hex': hex(q.numerator), 'denominator_hex': hex(q.denominator)}


def dec(q: Fraction) -> str:
    with localcontext() as ctx:
        ctx.prec = 50
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def alarm_handler(_signal: int, _frame: object) -> None:
    raise TimeoutError('30-second registered wall limit reached')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    resource.setrlimit(resource.RLIMIT_AS, (384 * 1024**2, 384 * 1024**2))
    resource.setrlimit(resource.RLIMIT_CPU, (25, 25))
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(30)
    started = time.monotonic()
    raw = args.input.read_bytes()
    assert git_blob(raw) == EXPECTED_INPUT_BLOB, 'Input differs from published CSV'
    rows = list(csv.DictReader(raw.decode('utf-8').splitlines()))
    assert len(rows) == 70
    D = 2**N - 3**U
    eta = Fraction(D, 3**U)
    assert 0 < eta < Fraction(1, 604)
    results = []
    old_rejected, new_rejected = [], []
    for row in rows:
        m, a, y = (int(row[k]) for k in ('m', 'a', 'endpoint64'))
        rho = int(row['rho_head_hex'], 16)
        assert 3**a * m + rho == 2**H * y
        s = (y & -y).bit_length() - 1
        core = y >> s
        assert core > 0 and core % 2 == 1
        v, length = U - a, N - H
        assert 0 < v <= length - s
        lower_old = 3**v * rho + 2**H * (3**v - 2**v)
        lower_new = 3**v * rho + 2**(H+s) * (3**v - 2**v)
        old_margin, new_margin = D*m-lower_old, D*m-lower_new
        old_ceiling = (lower_old + D-1)//D
        new_ceiling = (lower_new + D-1)//D
        assert old_ceiling == int(row['lower_root_ceiling'])
        assert (old_margin > 0) - (old_margin < 0) == int(row['margin_sign'])
        assert new_margin <= old_margin
        if old_margin < 0: old_rejected.append(m)
        if new_margin < 0: new_rejected.append(m)
        results.append({
            'm':m, 'h':H, 'a':a, 'endpoint':y, 'rho_head_hex':hex(rho),
            'forced_initial_even_count':s, 'endpoint_odd_core':core,
            'old_lower_root_ceiling':old_ceiling, 'new_lower_root_ceiling':new_ceiling,
            'old_margin_sign':(old_margin>0)-(old_margin<0),
            'new_margin_sign':(new_margin>0)-(new_margin<0),
            'new_margin_hex':hex(new_margin),
        })
    assert [r['m'] for r in results] == sorted(set(r['m'] for r in results))
    assert old_rejected == [703,1055,1583]
    # Twelve alternating terms enclose log(1+eta): even truncation below,
    # odd truncation above. The next positive term supplies the upper bound.
    partial = Fraction(0)
    power = Fraction(1)
    for k in range(1,13):
        power *= eta
        partial += (1 if k%2 else -1)*power/k
    E_lo = partial
    E_hi = partial + power*eta/13
    assert 0 < E_lo < E_hi < eta < 1
    linear_lo, linear_hi = Fraction(U,3)/E_hi, Fraction(U,3)/E_lo
    # For t=E/u, t < exp(t)-1 < t/(1-t), so H_log lies between
    # H_linear-1/3 and H_linear. These bounds are strict.
    log_activation_lo = linear_lo-Fraction(1,3)
    log_activation_hi = linear_hi
    safe2_cap = Fraction(4*960407-1,3)
    mismatch = log_activation_lo > safe2_cap
    assert mismatch
    assert linear_lo > 1328196
    payload = {
        'status':'PASS_FIXED_DOMAIN', 'preregistration_commit':'3ae0fae48dba4e6bc6d7a033f9ca15a6e6c1f8a0',
        'python':platform.python_version(), 'input_git_blob':git_blob(raw),
        'input_sha256':hashlib.sha256(raw).hexdigest(),
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'domain':{'rows':70,'saved_head_horizon':64,'new_native_updates':0,'count_row':[N,U]},
        'old_rejected':old_rejected,'new_rejected':new_rejected,
        'additional_rejections':sorted(set(new_rejected)-set(old_rejected)),
        'first_not_rejected':next(r['m'] for r in results if r['new_margin_sign']>=0),
        'per_root':results,
        'scale':{
            'eta':frac_hex(eta),'E_lower':frac_hex(E_lo),'E_upper':frac_hex(E_hi),
            'E_lower_decimal':dec(E_lo),'E_upper_decimal':dec(E_hi),
            'linear_activation_lower_decimal':dec(linear_lo),
            'linear_activation_upper_decimal':dec(linear_hi),
            'exact_log_activation_lower_decimal':dec(log_activation_lo),
            'exact_log_activation_upper_decimal':dec(log_activation_hi),
            'depth_two_safe_cap':str(safe2_cap),'exact_log_demand_still_outside_safe_cap':mismatch,
        },
        'elapsed_seconds':time.monotonic()-started,
        'limits':{'wall_seconds':30,'cpu_seconds':25,'virtual_MiB':384,'max_output_bytes':2097152},
    }
    output = (json.dumps(payload, indent=2)+'\n').encode()
    assert len(output) < 2*1024**2
    args.output.write_bytes(output)
    signal.alarm(0)
    print(json.dumps({k:payload[k] for k in ('status','old_rejected','new_rejected','additional_rejections','first_not_rejected','elapsed_seconds')}, indent=2))
    print('2111:',json.dumps(next(r for r in results if r['m']==2111) | {'new_margin_hex':'see receipt'},indent=2))
    print('pressure-scale:', {k:v for k,v in payload['scale'].items() if not isinstance(v,dict)})
    print('receipt_bytes',len(output))

if __name__ == '__main__':
    try:
        main()
    except BaseException as exc:
        print(f'FAILED: {type(exc).__name__}: {exc}',file=sys.stderr)
        raise
