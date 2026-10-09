#!/usr/bin/env python3
"""Preregistered finite same-scalar-root full-word cylinder scan.

Three fixed BIRCH03/17 scalar roots. Every stars-and-bars Q=5 word of
length ell=33, r=22; one dyadic cylinder lift in the universal source
height-9 envelope, then high-precision proposed fine phase and exact
local integer-word/height/R5 checks. No orbit-cycle simulation.
"""
import hashlib
import itertools
import json
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from pathlib import Path

U = 137528045312
Z = 80448749305
N = U + Z
H = 9
R = 55
G = 38
E = 93
ELL = 33
Q = 5
ROOTS = [
    ("A", 16098196493149089077939, 16061598777924485457641471,
     {0: 3, 11: 1, 15: 1}),
    ("B", 28792157307465274138629, 28726701082335394589048831,
     {0: 2, 3: 1, 19: 1, 24: 1}),
    ("C", 8604359057155670349563, 8584797867018748235350015,
     {0: 2, 6: 1, 22: 2}),
]
MOD = 1 << (E + 2)
INVERSE_3R = pow(pow(3, R), -1, MOD)
PREFIX = sum(pow(3, R - 1 - j) * (1 << j) for j in range(22))
POW3 = [pow(3, 32 - j) for j in range(33)]
INV_Z = pow(Z, -1, U)
FLOOR = 1 << 71


def word_rho(excess_positions):
    pre = 0
    p = 0
    d = [0] * ELL
    for ix in excess_positions:
        d[ix] += 1
    for j in range(ELL):
        p += POW3[j] * (1 << (2 * j + pre))
        pre += d[j]
    assert pre == Q
    return PREFIX + (1 << 22) * p, d


def v2(n):
    return (n & -n).bit_length() - 1


def bit(t):
    return ((t + 1) * Z) // U - (t * Z) // U


def exact_complete(X, s, d):
    y, h = X, H
    for j in range(R):
        e = 1 if j < 22 else 2 + d[j - 22]
        w = 3 * y + 1
        if v2(w) != e:
            return None, "valuation"
        y = w >> e
        h += bit(s + j) - (e - 1)
        if y % 2 != 1 or y % 3 == 0 or y < FLOOR or h < 0:
            return None, "physical_height_floor"
    if v2(3 * y + 1) != 1:
        return None, "reset_marker"
    denom = 1 << (R + G + 1)
    rounded = 2 * ((pow(3, R) * (X + 1) + denom - 1) // denom)
    if rounded != y + 1:
        return None, "R5_image"
    return {"end_integer": str(y), "end_height": h}, None


def context_constants(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        log2 = Decimal(2).ln()
        log3 = Decimal(3).ln()
        loglambda = Decimal(N) * log2 - Decimal(U) * log3
        assert Decimal(0) < loglambda < log2 / (4 * U)
        lam2 = loglambda / log2
        delta = loglambda.exp() - 1
        return log2, lam2, loglambda, delta


def phase_from_integer(root, X, c, precision):
    log2, lam2, loglambda, delta = c
    with localcontext() as ctx:
        ctx.prec = precision
        y = Decimal(U) * (Decimal(X) / (Decimal(root) * (1 << H))).ln() / log2
        q = int(y.to_integral_value(rounding=ROUND_HALF_EVEN))
        if not (1 <= q < U):
            return None, "q_range"
        s = (q * INV_Z) % U
        if not (200 <= s < U - 200):
            return None, "seam_buffer"
        phi = y - Decimal(q) + Decimal(s) * lam2
        width = Decimal(U) * lam2
        margin = min(phi, width - phi)
        if margin <= Decimal('1e-20'):
            return None, "fine_phase"
        logA = (Decimal(H) + Decimal(q) / Decimal(U)) * log2 - Decimal(s) * loglambda / Decimal(U)
        A = logA.exp()
        P = Decimal(X) / A - Decimal(root)
        dx = delta * Decimal(root)
        if P < Decimal(1000) or dx - P < Decimal(1000):
            return None, "clock_1000_margin"
        return {
            "phase": s, "q": q,
            "fine_phase_margin": str(margin),
            "P": str(P), "delta_x": str(dx),
        }, None


def run():
    # From scratch, independently confirm all three published sources lie
    # in their own mod-2^95 full-word cylinders.
    for label, root, X, dd in ROOTS:
        positions = tuple(sorted(j for j, n in dd.items() for _ in range(n)))
        rho, d = word_rho(positions)
        residue = ((3 * (1 << E) - rho) * INVERSE_3R) % MOD
        assert X % MOD == residue, (label, "published cylinder mismatch")
        y, fail = exact_complete(X, 1000, d)
        assert fail is None, (label, fail)

    const120 = context_constants(120)
    const150 = context_constants(150)
    out = []
    total_words = 0
    total_envelope = 0
    total_phase = 0
    gate_counts = {}
    for label, root, original_X, _ in ROOTS:
        # Valid SUPERRANGE for every actual L=9 source, all q/t, since
        # x/((1+2^-40)) *2^9 < X < x*(1+2^-40)*2^10.
        low = (root << H) - ((root << H) >> 40) - 2
        high = (root << (H + 1)) + ((root << (H + 1)) >> 40) + 2
        assert high - low < MOD
        case = {"witness_root": label, "scalar_root": str(root),
                "cylinder_envelope_hits": 0, "phase_hits": 0,
                "actual_complete_hits": 0, "new_nonoverlap": [],
                "phase_hit_proposals": []}
        for positions in itertools.combinations_with_replacement(range(ELL), Q):
            total_words += 1
            rho, d = word_rho(positions)
            residue = ((3 * (1 << E) - rho) * INVERSE_3R) % MOD
            k = (low - residue + MOD - 1) // MOD
            X = residue + k * MOD
            if not (low < X < high):
                continue
            total_envelope += 1
            case["cylinder_envelope_hits"] += 1
            if X % 3 == 0:
                gate_counts["source_mod3"] = gate_counts.get("source_mod3", 0) + 1
                continue
            ph, fail = phase_from_integer(root, X, const120, 120)
            if fail is not None:
                gate_counts[fail] = gate_counts.get(fail, 0) + 1
                continue
            ph2, fail2 = phase_from_integer(root, X, const150, 150)
            assert fail2 is None and ph2["phase"] == ph["phase"] and ph2["q"] == ph["q"]
            # Match a stricter phase test and physical word on the SAME integer.
            total_phase += 1
            case["phase_hits"] += 1
            y, edgefail = exact_complete(X, ph["phase"], d)
            if edgefail is not None:
                gate_counts[edgefail] = gate_counts.get(edgefail, 0) + 1
                continue
            case["actual_complete_hits"] += 1
            rec = {"phase": ph["phase"], "X": str(X),
                   "positions": positions, "q": ph["q"],
                   "P120": ph["P"], "P150": ph2["P"],
                   "fine_margin120": ph["fine_phase_margin"],
                   "fine_margin150": ph2["fine_phase_margin"], **y}
            case["phase_hit_proposals"].append(rec)
            # The original packet at s=1000 has a 54 incoming window
            # and first block through s+56. Keep these phase intervals
            # disjoint so no shared actual integer is independently reassigned.
            if abs(ph["phase"] - 1000) > 200 and X != original_X:
                case["new_nonoverlap"].append(rec)
        out.append(case)
    assert total_words == 3 * 435897
    data = {"total_words": total_words,
            "source_band_hits": total_envelope,
            "phase_corridor_hits": total_phase,
            "gate_rejections": gate_counts,
            "roots": out,
            "precision_digits": [120, 150],
            "scope": "scalar root / local ell33 Q5 only; logarithmic phase proposals not independently rigorous certificates"}
    digest = hashlib.sha256(json.dumps(data, sort_keys=True,
                       separators=(',', ':')).encode()).hexdigest()
    path = Path('/mnt/data/fr03_elm03_17_results.json')
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')
    print(json.dumps({"digest": digest, "total_words": total_words,
          "source_band_hits": total_envelope,
          "phase_hits": total_phase,
          "gates": gate_counts,
          "per_root": [{"root": r["witness_root"],
                        "source_band_hits": r["cylinder_envelope_hits"],
                        "phase_hits": r["phase_hits"],
                        "actual_complete_hits": r["actual_complete_hits"],
                        "new_nonoverlap": len(r["new_nonoverlap"]),
                        "new_phase_list": [p["phase"] for p in r["new_nonoverlap"]]}
                       for r in out]}, indent=2))
    print('full_results:', path)


if __name__ == '__main__':
    run()
