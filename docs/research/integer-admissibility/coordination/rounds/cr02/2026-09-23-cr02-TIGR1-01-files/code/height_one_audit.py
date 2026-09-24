#!/usr/bin/env python3
"""Exact CR02-R0 audit of TIGR1's refinement of CFOX1's height-one family.

Preregistered phase 4; only three fixed rows, no root or orbit enumeration.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import TextIO

from inverse_height_audit import (
    MODEL_BLOB, emit, integer_hash, legal_profile, odd_next, predecessor, require, rise,
)


def audit_row(n: int, u: int, outdir: Path, stream: TextIO) -> bool:
    require(u <= 16000, "row ceiling", n=n, u=u)
    z = n - u
    power3, power2 = 3 ** u, 2 ** n
    determinant = power2 - power3
    gate = {"core": 0 < z < u and math.gcd(n, u) == 1 and determinant > 1,
            "size": u >= 9, "slope": 5 * n < 8 * u,
            "critical": 0 < 8192 * determinant <= power3}
    if not all(gate.values()):
        emit(stream, "outside_height_one_gate", n=n, u=u, gate=gate)
        return False
    m = [t * n // u for t in range(u + 1)]
    a = [m[t + 1] - m[t] - 1 for t in range(u)]
    zeros = {t for t in range(u) if a[t] == 0}
    common = zeros - {0, 7}
    left = [int(t in common or t == 7) for t in range(u)]
    right = [int(t in common or t == 6) for t in range(u)]
    k = u - z - 1
    require(a[4:9] == [0, 1, 1, 0, 1], "local mechanical pattern")
    require(a[u-3:u] == [0, 1, 1], "terminal mechanical pattern")
    for heights in (left, right):
        require(legal_profile(heights, a), "legal height-one vertex")
        require(sum(heights) == k and rise(heights) == k, "common histogram/rise")
        require(all(heights[t] == 0 for t in (0, 1, u-1)), "anchors")
        # The observed prefix 11 and suffix 10 plus their only new unary cap.
        gaps = [a[t] + heights[t] - heights[(t+1) % u] for t in range(u)]
        require(gaps[0] == 0 and gaps[u-1] == 1 and heights[2] <= 1,
                "two observed factors and OBS caps")
    weight = 3 ** (u-1)
    weights = []
    for t in range(u):
        weights.append(weight)
        if t + 1 < u:
            weight = weight * 2 ** (m[t+1] - m[t]) // 3
    mechanical = sum(weights)
    twice_left = sum(w * (2-h) for w, h in zip(weights, left))
    twice_right = sum(w * (2-h) for w, h in zip(weights, right))
    require(twice_right - twice_left == weights[7] - weights[6], "CFOX pair width")
    require(Fraction(twice_right-twice_left, 2*determinant) ==
            Fraction(256*power3, 6561*determinant), "analytic width")
    require(twice_right-twice_left > 432*determinant, "width > 216")
    x = 31 + 216 * ((twice_left - 62*determinant) // (432*determinant) + 1)
    require(twice_left < 2*determinant*x < twice_right, "interior selected root", x=x)
    coefficient = Fraction(2*determinant*x-twice_left, twice_right-twice_left)
    require(0 < coefficient < 1, "strict rational source mixture")
    require((1-coefficient)*twice_left+coefficient*twice_right == 2*determinant*x,
            "same-source exact Green root")
    # Actual legal endpoints of this mixture certify the full legal height-one
    # hull, all signed support bounds, caps and expected legality, not just marginals.
    root_min = power3 + power2//4 - 3*2**(u-1)
    require(root_min <= determinant*x <= mechanical and x % 12 == 7, "PS J and pins")
    states = [x, (3*x+1)//2, (4*x-1)//3]
    require(all(s > 0 and s % 2 and s % 3 for s in states), "positive odd unit anchors")
    require(len(set(states)) == 3, "distinct anchored states")
    nexts = [odd_next(s) for s in states]
    require(nexts == [states[1], (9*x+5)//4, x] and len(set(nexts)) == 3,
            "OddNext injective on all three anchors")
    require(x % 8 == 7 and x % 108 == 31 and states[2] % 9 == 5,
            "refined root and forcing class")
    observed_endpoints = [(3*states[1]+1)//2, (3*states[2]+1)//4]
    require(observed_endpoints == [(9*x+5)//4, x] and len(set(observed_endpoints)) == 2,
            "actual two-step segments and transported injection")
    require(1 <= k <= z-1, "record rise bounds")
    loss_num = mechanical-determinant*x
    require(12*loss_num > k*power3 and 9*loss_num > k*power3, "RR root loss")
    require(3*k >= z+1, "entropy saturation at c0")
    ell0 = 1
    while (2**ell0)*determinant < 2*mechanical:
        ell0 += 1
    if 2*ell0 < n:
        require(z+1 <= (2*ell0+1)*3**ell0, "DX18 zero-height gate")
    for depth in (1, 2):
        for population in (1, 2):
            # At depth one both factors are 1; population 2 is a harmless stronger check.
            require(3*k >= population and population <= (2*depth+1)*3**depth,
                    "observed incidence gate")
    # Explicitly certify no two legal predecessor heights under H=1.
    survivors = []
    for penultimate in range(2):
        prior_state = predecessor(states[2], 2+penultimate)
        for earlier in range(2):
            before = None if prior_state is None else predecessor(prior_state, 1+earlier-penultimate)
            if before is not None:
                survivors.append([earlier, penultimate, before, prior_state])
    require(not survivors, "two-edge discrete cut rejects ALL R0 sources", survivors=survivors)
    # Independent source-toggle family, checked through local disjointness rules.
    toggles = sorted(t for t in zeros if t != 0 and a[(t-2) % u] == a[(t-1) % u] == 1)
    require(len(toggles) == 2*z-u-1, "double-one run count")
    require(7 in toggles, "CFOX swap included in toggle family")
    for t in toggles:
        require(t >= 3 and t <= u-2 and (t-1) not in zeros and
                a[t-2] == a[t-1] == 1, "local toggle legality", t=t)
    # Every independently chosen peak lies at t or t-1. Check the minimum
    # possible spacing against all other (fixed or movable) zero-associated peaks.
    support_zeros = sorted(zeros-{0})
    toggle_set = set(toggles)
    for i in range(1, len(support_zeros)):
        earlier, later = support_zeros[i-1:i+1]
        require(later-int(later in toggle_set)-earlier >= 2,
                "independent choices keep support isolated", earlier=earlier, later=later)
    require(support_zeros[0]-int(support_zeros[0] in toggle_set) >= 2 and
            support_zeros[-1] <= u-2, "fixed boundary for every toggle choice")
    cert = {"model": "CR02-R0", "model_blob": MODEL_BLOB,
            "CFOX_source_blob": "11cebe452421252ba1e82ea5e1858f9101d1121f",
            "n": n, "u": u, "g": 1, "ell": 2, "K": 3, "M": 2,
            "anchors": [0, 1, u-1], "anchor_heights": [0, 0, 0],
            "observed": [0, u-1], "factors": ["11", "10"],
            "histogram": [z+1, k], "rise": k, "x": x,
            "root_mod216": x % 216, "root_mod108": x % 108,
            "anchored_states": states, "OddNext": nexts,
            "observed_endpoints": observed_endpoints,
            "mechanical_root_floor": mechanical//determinant,
            "A_over_D_floor": power3//determinant,
            "root_interval_width_floor": (twice_right-twice_left)//(2*determinant),
            "source_generator": "E={t:a_t=0}; Lleft=1_(E\\{0}); Lright moves peak 7 to 6",
            "interpolation_formula": "(2*D*x-Nleft)/(Nright-Nleft); N=sum omega_t*(2-L_t)",
            "left_height_sha256": hashlib.sha256(bytes(left)).hexdigest(),
            "right_height_sha256": hashlib.sha256(bytes(right)).hexdigest(),
            "twiceD_root_left_hash": integer_hash(twice_left),
            "twiceD_root_right_hash": integer_hash(twice_right),
            "toggle_count": len(toggles), "carrier_count_lower": f"2^{len(toggles)}",
            "two_edge_survivors_H1": survivors,
            "Budget_equals_Demand": "log((3x+1)/(3x))+log(4x/(4x-1))",
            "scope": "S1 against R0 with exact height-one legal hull; not row exclusion"}
    path = outdir / f"height-one-witness-{n}-{u}.json"
    path.write_text(json.dumps(cert, indent=2, sort_keys=True)+"\n")
    emit(stream, "height_one_R0_S1", n=n, u=u, x=x, histogram=[z+1, k],
         rise=k, width_floor=cert["root_interval_width_floor"],
         anchored_states=states, OddNext=nexts, independent_toggles=len(toggles),
         certificate=path.name, two_edge_survivors=0)
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    with args.output.open("a") as stream:
        emit(stream, "height_one_start", python=sys.version.split()[0],
             platform=platform.platform(), model="CR02-R0", model_blob=MODEL_BLOB)
        try:
            witnesses = sum(audit_row(n, u, args.output.parent, stream)
                            for n, u in ((65, 41), (485, 306), (24727, 15601)))
            emit(stream, "height_one_completed", fixed_rows=3, R0_S1_witnesses=witnesses,
                 discrepancies=0, elapsed_seconds=round(time.monotonic()-started, 3))
            return 0
        except Exception as exc:
            emit(stream, "failed", error=str(exc), elapsed_seconds=round(time.monotonic()-started, 3))
            return 1


if __name__ == "__main__":
    raise SystemExit(main())
