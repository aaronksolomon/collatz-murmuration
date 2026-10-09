"""Preregistered small-block calibration of OTTER13's absorption marker word.
Standard library; fixed domains in run.md. No asymptotic or basin claim from this run.
"""
from __future__ import annotations
from decimal import Decimal, localcontext, ROUND_CEILING
from functools import reduce
from math import ceil, floor, gcd, log
from pathlib import Path
import json
import platform
import random
import sys
import time

K = 1 << 71
MAX_SECONDS = 30.0
MAX_PROFILES = 48
OUT = Path(__file__).resolve().parent / 'results.json'
sys.set_int_max_str_digits(20000)


def candidate_rows() -> list[dict]:
    rows: list[dict] = []
    with localcontext() as ctx:
        ctx.prec = 100
        theta = Decimal(3).ln() / Decimal(2).ln()
        alpha = 2 * theta
        value = alpha
        pm2, pm1, qm2, qm1 = 0, 1, 1, 0
        for _ in range(30):
            term = int(value)
            p, q = term * pm1 + pm2, term * qm1 + qm2
            pm2, pm1, qm2, qm1 = pm1, p, qm1, q
            eps = Decimal(p) - alpha * q
            if eps > 0:
                m = int((1 / (18 * q * eps)).sqrt().to_integral_value(rounding=ROUND_CEILING))
                u, n = 6 * m * q, 3 * m * p
                eta = Decimal(n) - u * theta
                if 30 <= u <= 5000 and 1 <= u * eta < 28:
                    assert n > u and (n-u) % 3 == 0
                    if all(r['u'] != u for r in rows):
                        rows.append(dict(u=u, n=n, k=(n-u)//3, eta=str(eta),
                                         u_eta=str(u*eta), cf_p=p, cf_q=q, scale=m))
                if len(rows) == 3:
                    break
            frac = value - term
            if frac == 0:
                break
            value = 1 / frac
    return rows


def numerator(exponents: list[int]) -> int:
    total, power = 0, 1
    for exponent in exponents:
        total = 3 * total + power
        power <<= exponent
    return total


def word(row: dict, block: int, seed: int) -> tuple[list[int], int]:
    u, k = row['u'], row['k']
    length = ceil(2.8 * log(u))
    b = [0] * u
    b[length] = 1
    b[-1] = k * (length + 1) // u
    start, end = length + 1, u - 1
    count = max(1, (end-start) // block)
    base, rem = divmod(end-start, count)
    rng = random.Random(seed)
    for j in range(count):
        stop = start + base + (j < rem)
        ones = k * stop // u - k * start // u
        letters = [1]*ones + [0]*(stop-start-ones)
        rng.shuffle(letters)
        b[start:stop] = letters
        start = stop
    assert start == end and sum(b) == k
    return b, length


def past(b: list[int], t: int, depth: int) -> tuple[int, ...]:
    u = len(b)
    return tuple(b[j % u] for j in range(t-depth, t))


def r4_check(b: list[int], heights: list[int], mech: int, determinant: int) -> dict:
    u = len(b)
    tested = []
    for h in sorted(set(heights)):
        depth, p3 = 1, 3
        threshold = (1 << (h+1)) * mech
        while p3 * determinant < threshold:
            depth += 1
            p3 *= 3
        if depth >= u:
            tested.append(dict(h=h, depth=depth, applicable=False))
            continue
        seen: dict[tuple[int, ...], int] = {}
        for t, ht in enumerate(heights):
            if ht > h:
                continue
            factor = past(b, t, depth)
            if factor in seen:
                return dict(pass_all=False, first_collision=dict(h=h, depth=depth,
                            t1=seen[factor], t2=t, factor=list(factor)), tested=tested)
            seen[factor] = t
        tested.append(dict(h=h, depth=depth, applicable=True, population=len(seen)))
    return dict(pass_all=True, tested=tested)


def local_arms(e: list[int], ordinary: list[int], rho: int, rho0: int,
               mech: int, determinant: int) -> dict:
    u = len(e)
    d = max(1, floor(log(u)/2))
    a = sum(e[:d])
    mod2, mod3 = 1 << (a+1), 3 ** (d+1)
    r2 = ((1 << a) - numerator(e[:d])) * pow(3**d, -1, mod2) % mod2
    suffix = e[-d-1:]
    r3 = numerator(suffix) * pow(pow(2, sum(suffix), mod3), -1, mod3) % mod3
    residue = r2 + mod2 * ((r3-r2) * pow(mod2, -1, mod3) % mod3)
    modulus = mod2 * mod3
    low = (rho0 + 4*determinant-1) // (4*determinant)
    high = rho0 // (2*determinant)
    first = residue + max(0, (low-residue+modulus-1)//modulus) * modulus
    count = max(0, (high-first)//modulus+1)
    result = dict(d=d, modulus=str(modulus), residue=str(residue), low=low, high=high,
                  root_count=count, pass_arms=False)
    for index in range(min(count, 32)):
        root = first + index*modulus
        forward = [root]
        for exponent in e[:d]:
            val = 3*forward[-1]+1
            assert val % (1 << exponent) == 0
            forward.append(val >> exponent)
        backward = [root]
        for exponent in reversed(suffix):
            val = (backward[-1] << exponent) - 1
            assert val % 3 == 0
            backward.append(val // 3)
        observations = [(j, v) for j, v in enumerate(forward)]
        observations += [(u-j, backward[j]) for j in range(1, d+1)]
        values = [v for _, v in observations]
        checks = dict(odd_integer=all(v > 0 and v % 2 == 1 for v in values),
                      prime_to_three=all(v % 3 != 0 for v in values),
                      distinct=len(set(values)) == len(values),
                      caps=all(v*determinant < (1 << (ordinary[t]+1))*mech
                               for t, v in observations), basin=all(v > K for v in values))
        defect = rho - determinant*root
        good = all(checks[key] for key in ('odd_integer','prime_to_three','distinct','caps'))
        if good and defect != 0:
            result.update(pass_arms=True, root=root, root_index=index, checks=checks,
                          defect=str(defect), observations=observations,
                          backward_guard=backward[-1])
            break
        if index == 0:
            result['first_root_failure'] = dict(root=root, checks=checks, defect=str(defect))
    return result


def evaluate(row: dict, block: int, seed: int) -> dict:
    u, n, k = row['u'], row['n'], row['k']
    b, length = word(row, block, seed)
    e = [1+3*x for x in b]
    determinant = (1 << n) - 3**u
    assert determinant > 0 and determinant % 7 == 0
    cumulative = 0
    H, ordinary = [], []
    for t, bt in enumerate(b):
        H.append(k*t//u-cumulative)
        ordinary.append(n*t//u-t-3*cumulative)
        cumulative += bt
    assert cumulative == k
    actual_gcd = reduce(gcd, b)
    record = dict(u=u, n=n, k=k, B=block, seed=seed, prefix_length=length,
                  marker=b[-1], exact_gap_gcd=3*actual_gcd,
                  legal=min(H) >= 0, Hmin=min(H), Hmax=max(H),
                  Lmax=max(ordinary), Q=7, C=7, R=1,
                  Cq=sum(H[t] != H[(t+1)%u] for t in range(u)),
                  p_length=len({past(b, t, length) for t in range(u)}),
                  word_prefix=''.join(map(str,b[:-1])), word_terminal_marker=b[-1])
    if not record['legal']:
        record['first_illegal_phase'] = next(t for t,h in enumerate(H) if h<0)
        return record
    services = [t+1 for t, bt in enumerate(b) for _ in range(bt)]
    record['max_service_delay'] = max(v-((j+1)*u+k-1)//k for j,v in enumerate(services))
    mech_e = [n*(t+1)//u-n*t//u for t in range(u)]
    base_e = [1+3*(k*(t+1)//u-k*t//u) for t in range(u)]
    rho, mech, rho0 = numerator(e), numerator(mech_e), numerator(base_e)
    assert rho % 7 == 0
    record['r4'] = r4_check(b, ordinary, mech, determinant)
    record['arms'] = local_arms(e, ordinary, rho, rho0, mech, determinant)
    state_num, minimum = rho, rho
    for exponent in e:
        next_num = 3*state_num+determinant
        assert next_num % (1 << exponent) == 0
        state_num = next_num >> exponent
        minimum = min(minimum, state_num)
    assert state_num == rho
    record.update(D=str(determinant), rho=str(rho), rho0=str(rho0), rho_mech=str(mech),
                  rational_min_numerator=str(minimum), rational_basin=minimum>K*determinant,
                  endpoint_integral=rho % determinant == 0)
    record['joint_except_basin'] = (record['r4']['pass_all'] and record['arms']['pass_arms']
                                     and record['exact_gap_gcd'] == 3 and b[-1] > 1)
    return record


def main() -> None:
    start = time.monotonic()
    rows = candidate_rows()
    records: list[dict] = []
    reason = 'declared domain exhausted'
    for row in rows:
        for block in (8, 16):
            for seed in range(8):
                records.append(evaluate(row, block, seed))
                if len(records) >= MAX_PROFILES or time.monotonic()-start >= MAX_SECONDS:
                    reason = 'preregistered profile/time cap reached'
                    break
            if reason != 'declared domain exhausted': break
        if reason != 'declared domain exhausted': break
    summary = dict(profiles=len(records), legal=sum(r['legal'] for r in records),
                   full_r4=sum(r.get('r4',{}).get('pass_all',False) for r in records),
                   arms=sum(r.get('arms',{}).get('pass_arms',False) for r in records),
                   joint_except_basin=sum(r.get('joint_except_basin',False) for r in records),
                   rational_basin=sum(r.get('rational_basin',False) for r in records),
                   integer_endpoint=sum(r.get('endpoint_integral',False) for r in records))
    result = dict(python=platform.python_version(), elapsed_seconds=time.monotonic()-start,
                  stop_reason=reason, rows=rows, summary=summary, profiles=records,
                  transfer='Small-block finite calibration only; no asymptotic threshold or K-basin transfer.')
    OUT.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:result[k] for k in ('python','elapsed_seconds','stop_reason','rows','summary')},indent=2))
    for label, pred in (('smallest_r4_failure',lambda r:not r.get('r4',{}).get('pass_all',True)),
                        ('smallest_joint_survivor',lambda r:r.get('joint_except_basin',False))):
        found = next((r for r in records if pred(r)), None)
        print(label, None if found is None else {k:found.get(k) for k in ('u','n','k','B','seed','Hmin','Hmax','Lmax','Cq','p_length','r4','arms')})

if __name__ == '__main__':
    main()
