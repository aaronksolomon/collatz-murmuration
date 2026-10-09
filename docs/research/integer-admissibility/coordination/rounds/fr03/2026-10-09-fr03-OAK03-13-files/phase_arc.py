#!/usr/bin/env python3
"""OAK03/13: certified common phase-arc upper bound for one original ARR code face.

No floats/log libraries, trajectories, sampled roots, or unbounded searches.
All source classes, phase brackets and final inequalities use exact integers.
"""
from fractions import Fraction as F
from itertools import combinations
from hashlib import sha256
from pathlib import Path
from math import comb
import json

U = 137528045312
H = 85
MOD = 1 << H
INV3 = pow(3, -1, MOD)
RESET_BACK = pow((2 * INV3) % MOD, 47, MOD)
P = 60
T = 160
SCALE = 1 << T
THRESH2 = SCALE << 1
PHMOD = 1 << P
WIDTH = (PHMOD >> 2) + U
MASS = F(145893750, 17)
CODE_COUNT = comb(22, 14)
F8 = min(F(1), F(3**94, 2**149))
NC47_REGRESSION = F(
    98364933254824358543730625386330794967033101785906813,
    11417981541647679048466287755595961091061972992,
)


def codes():
    ds = [0] * 14
    out = []
    def visit(i, budget):
        if i == 14:
            x = (-INV3) % MOD  # saturated last positive edge, before exponent
            for d in reversed(ds):
                x = (((x << (2 + d)) - 1) * INV3) % MOD
            source = (RESET_BACK * (x + 1) - 1) % MOD
            assert source & 1
            out.append(source)
            return
        for d in range(budget + 1):
            ds[i] = d
            visit(i + 1, budget - d)
    visit(0, 8)
    assert len(out) == CODE_COUNT, (len(out), CODE_COUNT)
    assert len(set(out)) == CODE_COUNT, "parity codes collide at H85"
    return out


def log_fraction_lower(x):
    """Certified floor(2**P * fractional(log2 x)); None if ambiguous.

    Represent normalized 1 <= mantissa < 2 by outward integer intervals at
    T fixed-point bits. Rounding at every square is outward, never heuristic.
    """
    k = x.bit_length() - 1
    lo = hi = x << (T - k)
    val = 0
    for i in range(P):
        lower_sq = (lo * lo) >> T
        upper_sq = (hi * hi + SCALE - 1) >> T
        if lower_sq >= THRESH2:
            lo = lower_sq >> 1
            hi = (upper_sq + 1) >> 1
            bit = 1
        elif upper_sq < THRESH2:
            lo, hi = lower_sq, upper_sq
            bit = 0
        else:
            return None
        val = (val << 1) | bit
        assert SCALE <= lo <= hi <= THRESH2, (i,lo,hi)
    return val


def max_arc_count(phases):
    phases.sort()
    n = len(phases)
    extended = phases + [z + PHMOD for z in phases]
    j = 0
    max_count = 0
    start = None
    for i in range(n):
        if j < i:
            j = i
        while j < i + n and extended[j] - extended[i] <= WIDTH:
            j += 1
        count = j - i
        if count > max_count:
            max_count = count
            start = extended[i] % PHMOD
    return max_count, start


def N(L,q):
    if q < 0: return 0
    return sum(comb(min(q,L-2*j+1)+j-1,j-1)
               for j in range(max(1,(L-q+1)//2), (L+1)//2+1))


def nc47():
    total = F(0)
    for r in range((2*47-29+2)//3,48):
        limit = (3*r+29-2*47)//5
        for q in range(limit+1):
            delta = N(H-r,q) - N(H-r,q-1)
            assert delta >= 0
            total += delta * min(F(1), F(3**(r+47),2**(r+94+q)))
    assert total == NC47_REGRESSION, "NC85 regression failed"
    assert N(38,8)-N(38,7)==CODE_COUNT
    return total


def main():
    a = codes()
    points = []
    ambiguities = 0
    for residue in a:
        # Deliberately include BOTH possible lifts, even ones impossible
        # in any licensed root interval. This can only enlarge capacity.
        for x in (residue, residue+MOD):
            b = log_fraction_lower(x)
            if b is None:
                ambiguities += 1
            else:
                points.append((U*b) % PHMOD)
    max_window, start = max_arc_count(points)
    max_with_ambiguous = max_window + ambiguities
    eligible = min(CODE_COUNT, max_with_ambiguous)
    nc = nc47()
    adjusted = nc - (CODE_COUNT - eligible) * F8
    payload = {
        "identity":"OAK03/13 certified phase arc, original ARR ell47 r47 b8",
        "source_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
        "row": [217976794617,U,80448749305],
        "codes":len(a), "unique_source_residues":len(set(a)),
        "positive_candidate_lifts":2*len(a),
        "log_phase_bits":P, "fixed_point_bits":T,
        "maximum_approx_arc_width_numerator": WIDTH,
        "phase_denominator":PHMOD,
        "max_recorded_lifts_in_arc":max_window,
        "ambiguous_lifts_charged_globally":ambiguities,
        "max_eligible_codes_conservative":eligible,
        "max_arc_start_numerator":start,
        "code_weight_f8":str(F8),
        "nc47_total":str(nc),
        "lower_mass":str(MASS),
        "old_stratum_code_count":CODE_COUNT,
        "old_stratum_weight":str(CODE_COUNT*F8),
        "joint_phase_stratum_weight_bound":str(eligible*F8),
        "adjusted_upper_exact":str(adjusted),
        "adjusted_upper_ceiling":(adjusted.numerator+adjusted.denominator-1)//adjusted.denominator,
        "strictly_below_original_mass": adjusted<MASS,
        "margin_or_excess":str(MASS-adjusted),
        "status":"certified one-face necessary upper bound; no genuine-cycle realization or full-row exclusion",
    }
    print(json.dumps(payload,indent=2))


if __name__ == "__main__":
    main()
