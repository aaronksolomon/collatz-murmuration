#!/usr/bin/env python3
"""Exact root-prefix rejection on the SG4 face; not a cycle or survivor oracle.

All arithmetic used to accept/reject a root is integral. The local relaxation
omits the common height count, so an empty result is sound for the full face.
Only Python's standard library is used.
"""
from __future__ import annotations
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import time
from zoneinfo import ZoneInfo

ALPHA = Fraction(24727, 15601)
MAX_CORRIDORS = 32
MAX_ROOT = 1 << 40
MAX_VISITS = 10_000_000
ROOT_MODULUS = 432
ROOT_RESIDUE = 415


def mechanical(alpha: Fraction, count: int) -> tuple[list[int], list[int]]:
    m = [(i * alpha.numerator) // alpha.denominator for i in range(count + 1)]
    return m, [m[i+1] - m[i] - 1 for i in range(count)]


def make_template(p: int, q: int, m: list[int], a: list[int]) -> dict[str, int | list[int]]:
    """x_q = (P*x_p + C_k)/Q for the three local deterministic sources."""
    constants = []
    for k in range(3):
        total = 0
        for i in range(p, q):
            h = int(i in (p+1, p+2) or (i == p+3 and k >= 1)
                    or (i == p+4 and k >= 2))
            twice_y = 1 if h else 2
            total += (1 << (m[i]-m[p])) * 3**(q-1-i) * twice_y
        constants.append(total)
    modulus = 1 << (3+a[q+1])
    # nu_2(9*x_q+5) = 2+a[q+1] at the next active island.
    residue = ((1 << (2+a[q+1]))-5) * pow(9, -1, modulus) % modulus
    return dict(p=p, q=q, P=2*3**(q-p), Q=1 << (m[q]-m[p]+1),
                Cs=constants, low=min(constants), high=max(constants),
                mod2=modulus, res2=residue, pre_multiplier=1 << (1+a[q-1]))


def advance(x: int, t: dict) -> int | None:
    """Unique endpoint having the prescribed 2-adic class, or rejection."""
    P, Q = t['P'], t['Q']
    low_num, high_num = P*x+t['low'], P*x+t['high']
    first = (low_num + Q - 1) // Q
    candidate = first + (t['res2'] - first) % t['mod2']
    if candidate <= 0 or Q*candidate > high_num:
        return None
    if (t['pre_multiplier']*candidate) % 9 not in (4, 7):
        return None
    return candidate


def direct_advance(x: int, t: dict, m: list[int], a: list[int]) -> int | None:
    """Independent Fraction implementation, iterating the source recurrence."""
    images = []
    p, q = t['p'], t['q']
    for k in range(3):
        v = Fraction(x)
        for i in range(p, q):
            h = int(i in (p+1, p+2) or (i == p+3 and k >= 1)
                    or (i == p+4 and k >= 2))
            v = (3*v + Fraction(1, 1 << h)) / (1 << (1+a[i]))
        images.append(v)
    lo, hi = min(images), max(images)
    first = -((-lo.numerator) // lo.denominator)
    last = hi.numerator // hi.denominator
    candidates = []
    for z in range(max(1, first), last+1):
        if z % 4 != 3 or z % 3 == 0:
            continue
        nxt = (3*z+1)//2
        v2_input = 3*nxt+1
        v2 = (v2_input & -v2_input).bit_length()-1
        if v2 != 1+a[q+1]:
            continue
        backnum = (1 << (1+a[q-1]))*z-1
        if backnum % 3:
            continue
        back = backnum//3
        if back <= 0 or back % 2 != 1 or back % 3 == 0:
            continue
        candidates.append(z)
    assert len(candidates) <= 1
    return candidates[0] if candidates else None


def row_check(n: int, u: int, interval: tuple[Fraction, Fraction], cap: int,
              max_used: int) -> dict:
    from math import gcd
    p3 = 3**u
    D = (1 << n)-p3
    rho = 0
    for t in range(u):
        rho = 3*rho + (1 << ((t*n)//u))
    positive = D > 1
    root_bound = rho//D if positive else None
    R = (u-9)//8
    active = 3*((R-1)//3)
    flag = positive and u >= 1024 and n*5 < 8*u and D*u <= p3
    in_interval = interval[0] <= Fraction(n,u) < interval[1]
    return dict(n=n, u=u, coprime=gcd(n,u)==1, D_positive_gt_one=positive,
                delta=float(Fraction(D,p3)), mechanical_root_floor=root_bound,
                SG3_parameters=flag, R=R, active_corridors=active,
                in_prefix_slope_interval=in_interval,
                all_face_roots_covered=bool(flag and gcd(n,u)==1 and in_interval
                    and active >= max_used+1 and root_bound <= cap))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    clock = time.monotonic()
    m, a = mechanical(ALPHA, 512)
    assert a[:3] == [0,1,0]
    rises = [next(t for t in (8*j+1,8*j+2) if a[t] == 1)
             for j in range(MAX_CORRIDORS+1)]
    assert rises[0] == 1
    templates = [make_template(rises[j], rises[j+1], m, a)
                 for j in range(MAX_CORRIDORS)]
    assert all(t['high']-t['low'] < 2*t['Q'] for t in templates)
    # The first endpoint is integral-affine under this root translation.
    t0 = templates[0]
    period = (1 << (m[t0['q']]+4))*27
    assert period <= (1 << 22)*27 and period % ROOT_MODULUS == 0
    endpoint_increment = 3**t0['q'] * period // (1 << m[t0['q']])
    assert endpoint_increment % (t0['mod2']*9) == 0
    residues: list[tuple[int, int]] = []
    raw_first = 0
    for root in range(ROOT_RESIDUE, period+1, ROOT_MODULUS):
        raw_first += 1
        endpoint = advance((3*root+1)//2, t0)
        if endpoint is not None:
            residues.append((root, endpoint))
    def number_lifts(cap: int) -> int:
        return sum(1+(cap-r)//period for r,_ in residues if r <= cap)
    cap = MAX_ROOT
    while number_lifts(cap) > MAX_VISITS:
        cap //= 2
    total_candidates = number_lifts(cap)
    counts = [total_candidates]+[0]*(MAX_CORRIDORS-1)
    survivors: list[dict] = []
    visited = 0
    # Deterministic reference checks cover residues, translated roots and rejects.
    samples = list(range(ROOT_RESIDUE, ROOT_RESIDUE+ROOT_MODULUS*128, ROOT_MODULUS))
    samples += [r for r,_ in residues[:128]]
    samples += [r+period*17 for r,_ in residues[:128] if r+period*17 <= cap]
    reference_checks = 0
    for root in samples:
        x = (3*root+1)//2
        for t in templates[:8]:
            z = advance(x,t)
            assert z == direct_advance(x,t,m,a), (root,t['p'],t['q'],z)
            reference_checks += 1
            if z is None:
                break
            x = z
    first_surviving_by_stage: dict[int, int] = {}
    for residue, initial_endpoint in residues:
        if residue > cap:
            continue
        lifts = 1+(cap-residue)//period
        for k in range(lifts):
            root = residue+k*period
            x = initial_endpoint+k*endpoint_increment
            visited += 1
            assert visited <= MAX_VISITS
            for j in range(1, MAX_CORRIDORS):
                z = advance(x,templates[j])
                if z is None:
                    break
                counts[j] += 1
                first_surviving_by_stage.setdefault(j+1,root)
                x = z
            else:
                if len(survivors) < 1000:
                    survivors.append(dict(root=root, final_endpoint=x))
        # Output goes to a file only on completion; exact terminal counters follow.
    assert visited == total_candidates
    first_zero = next((j+1 for j,c in enumerate(counts) if c == 0), None)
    used = first_zero or MAX_CORRIDORS
    last_index = rises[used]+2
    lower = max(Fraction(m[i],i) for i in range(1,last_index+1))
    upper = min(Fraction(m[i]+1,i) for i in range(1,last_index+1))
    assert lower <= ALPHA < upper
    rows = [row_check(n,u,(lower,upper),cap,used)
            for n,u in [(2024,1277),(24727,15601),(1054,665)]]
    result = dict(status='complete_empty_prefix' if first_zero else 'complete_with_local_survivors',
        started=started, completed=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
        python=platform.python_version(), elapsed_seconds=round(time.monotonic()-clock,3),
        code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        numeric_limits=dict(max_root=MAX_ROOT,max_visits=MAX_VISITS,max_corridors=MAX_CORRIDORS),
        alpha=str(ALPHA), root_class=dict(residue=ROOT_RESIDUE, modulus=ROOT_MODULUS),
        first_period=period, period_endpoint_increment=endpoint_increment,
        first_period_input_count=raw_first, first_period_accepted_count=len(residues),
        first_period_accepted_residues=[r for r,_ in residues],
        certified_root_ceiling=cap, visited_roots_after_first_sieve=visited,
        stage_survivor_counts=counts, first_empty_stage=first_zero,
        first_surviving_by_stage=first_surviving_by_stage,
        fraction_reference_checks=reference_checks, last_mechanical_index=last_index,
        prefix_slope_interval=dict(lower_inclusive=str(lower),upper_exclusive=str(upper)),
        rise_positions=rises[:used+1], mechanical_m=m[:last_index+1],
        templates=templates[:used], row_calibrations=rows,
        final_survivor_count=counts[-1], survivors=survivors,
        caveat='Pass means local relaxation only. Empty rejects R1 on SG4, not the entire record. No independent review.')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in
          ('first_period_accepted_residues','mechanical_m','templates','survivors')},indent=2))

if __name__ == '__main__':
    main()
