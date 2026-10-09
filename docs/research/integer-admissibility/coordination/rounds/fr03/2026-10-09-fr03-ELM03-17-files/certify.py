#!/usr/bin/env python3
"""Second preregistered proof audit: rational logarithm enclosures and exact words.

Inputs: the immutable 38 candidate tuples from the published bounded cylinder
scan. No new candidate enumeration. This script uses only Python exact integers
and Fraction for phase certificates, and exact accelerated odd-map iteration.
"""
import json
import hashlib
from fractions import Fraction
from pathlib import Path
from fr03_elm03_17_same_root import ROOTS, U, Z, H, R, Q, N, v2, bit, exact_complete

SCALE = 10**100
K = 120
MIN_P = 1000
SRC = Path('/mnt/data/fr03_elm03_17_results.json')
OUT = Path('/mnt/data/fr03_elm03_17_certify.json')


def log_ratio_bounds(a, b):
    """Rigorous integer enclosures for SCALE*ln(a/b), when 1<=a/b<=3.

    y=(a-b)/(a+b) <=1/2, ln(a/b)=2 sum_{j>=0} y^(2j+1)/(2j+1).
    The omitted tail is between 0 and
      8/[3(2K+1) 2^(2K+1)]   (for K=120).
    Each of K term floors costs strictly <1 unit of 1/SCALE.
    """
    assert a >= b > 0 and 2 * (a - b) <= a + b
    num, den = a - b, a + b
    n, d = num, den
    lo = 0
    for j in range(K):
        lo += (2 * n * SCALE) // ((2 * j + 1) * d)
        n *= num * num
        d *= den * den
    tail_d = 3 * (2 * K + 1) * (1 << (2*K + 1))
    tail_ceil = (8*SCALE + tail_d - 1) // tail_d
    hi = lo + K + tail_ceil + 1
    assert lo <= hi
    return lo, hi


def coarse_fraction(x):
    """String-safe, no floating point: integer interval floor representation."""
    return str(x.numerator // x.denominator)


def main():
    raw = SRC.read_bytes()
    original_digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw)
    assert data['total_words'] == 3*435897
    assert sum(len(r['new_nonoverlap']) for r in data['roots']) == 38
    ln2lo, ln2hi = log_ratio_bounds(2, 1)
    ln3lo, ln3hi = log_ratio_bounds(3, 1)
    assert ln2lo > 0 and ln3lo > 0
    # lambda=n-u*(ln(3)/ln(2)), in binary logarithm units.
    lambda_lo = Fraction(N) - U * Fraction(ln3hi, ln2lo)
    lambda_hi = Fraction(N) - U * Fraction(ln3lo, ln2hi)
    assert 0 < lambda_lo < lambda_hi < Fraction(1, 4*U)
    inv_z = pow(Z, -1, U)
    certified = []
    min_source_margin = None
    min_right_margin = None
    total = 0
    for root_rec in data['roots']:
        label = root_rec['witness_root']
        root = int(root_rec['scalar_root'])
        original_tuple = next(z for z in ROOTS if z[0] == label)
        assert root == original_tuple[1]
        existing = [(1000, original_tuple[2])]
        passed = []
        for rec in root_rec['new_nonoverlap']:
            X, s, q = int(rec['X']), int(rec['phase']), int(rec['q'])
            assert 200 <= s < U-200 and s != 1000
            assert (s*Z) % U == q and (q*inv_z) % U == s
            lo_lnr, hi_lnr = log_ratio_bounds(X, root << H)
            ylo = U * Fraction(lo_lnr, ln2hi)
            yhi = U * Fraction(hi_lnr, ln2lo)
            # Nearest-integer recovery must be forced by enclosure, not just
            # agreed Decimal runs. Every actual phase has q=round(Y).
            assert Fraction(q)-Fraction(1,4) < ylo <= yhi < Fraction(q)+Fraction(1,4)
            phi_lo = ylo - q + s * lambda_lo
            phi_hi = yhi - q + s * lambda_hi
            width_lo = U * lambda_lo
            assert phi_lo > 0, (label,s,'phase_lower')
            assert phi_hi < width_lo, (label,s,'phase_upper')
            assert phi_hi > phi_lo
            # P_t/x=exp((ln2)*phi/u)-1. Since exp(a)-1>=a and
            # exp(b)-exp(a)>=(b-a) for 0<a<b, these exact lower certificates
            # supply both >1000 positive P and >1000 unused delta*x.
            p_lower = Fraction(root*ln2lo, SCALE*U)*phi_lo
            right_lower = Fraction(root*ln2lo, SCALE*U)*(width_lo - phi_hi)
            assert p_lower > MIN_P and right_lower > MIN_P, (label,s,'clock_margin')
            if min_source_margin is None or p_lower < min_source_margin: min_source_margin = p_lower
            if min_right_margin is None or right_lower < min_right_margin: min_right_margin = right_lower
            excess = [0]*33
            for j in rec['positions']:
                assert 0 <= j < 33
                excess[j] += 1
            assert sum(excess)==Q
            y, fail = exact_complete(X, s, excess)
            assert fail is None, (label,s,fail)
            assert y['end_integer'] == rec['end_integer']
            assert y['end_height'] == rec['end_height']
            assert y['end_height'] >= 0
            # Every whole packet is root-correlated by the unique proven
            # nearest-integer phase; no state/word/reset input substitution.
            passed.append({
                'phase': s, 'q': q, 'X': str(X),
                'positions': list(rec['positions']), 'end_integer': y['end_integer'],
                'end_height': y['end_height'], 'certified': True,
                'P_lower_integer_floor':coarse_fraction(p_lower),
                'headroom_lower_integer_floor':coarse_fraction(right_lower),
            })
            existing.append((s,X))
        # Independently check every 110-phase local window is disjoint from
        # every other, including the original s=1000 [s-54,s+56].
        ordered = sorted(existing)
        min_phase_gap = min(ordered[i+1][0]-ordered[i][0]
                            for i in range(len(ordered)-1))
        assert min_phase_gap > 110, (label,'windows collide',min_phase_gap)
        assert len({a for a,b in ordered}) == len(ordered)
        assert len({b for a,b in ordered}) == len(ordered)
        # Local LG54 does not consume the other packets' phase windows.
        total += len(passed)
        certified.append({
            'witness_root':label, 'scalar_root': str(root),
            'original_s':1000, 'original_X':str(original_tuple[2]),
            'new_certified':len(passed), 'packets_including_original':len(passed)+1,
            'min_source_phase_separation':min_phase_gap,
            'new_packets':passed
        })
    assert total == 38
    payload = {
        'kind':'rational-phase complete-word & local-path certificates',
        'source_scan_sha256':original_digest,
        'log_enclosure':'120-term integer-floor artanh with tail 8/[3(2K+1)*2^(2K+1)]',
        'log_fixed_point_scale':str(SCALE), 'root_count':len(certified),
        'new_certified_total':total,
        'with_previous_original_total': total+3,
        'min_P_lower_floor':coarse_fraction(min_source_margin),
        'min_delta_x_minus_P_lower_floor':coarse_fraction(min_right_margin),
        'per_root': certified,
        'unverified':['licensed S129 root/head','original ARR population and compulsory mass',
                      'interpacket actual integer paths','global least-period integer closure'],
    }
    canonical = json.dumps(payload,sort_keys=True,separators=(',',':'))
    OUT.write_text(json.dumps(payload,sort_keys=True,indent=2)+'\n')
    print(json.dumps({
        'result':'CERTIFIED', 'new':total, 'including_original':total+3,
        'exact_phase_rejects':0,
        'min_P_lower_floor':coarse_fraction(min_source_margin),
        'min_delta_x_minus_P_lower_floor':coarse_fraction(min_right_margin),
        'roots':[{'label':z['witness_root'], 'new':z['new_certified'],
                  'all_local':z['packets_including_original'],
                  'min_phase_separation':z['min_source_phase_separation']}
                 for z in certified],
        'source_scan_sha256':original_digest,
        'certificate_canonical_sha256':hashlib.sha256(canonical.encode()).hexdigest(),
        'full_path':str(OUT)
    },indent=2))

if __name__=='__main__':
    main()
