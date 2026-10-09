#!/usr/bin/env python3
"""PINE03/10: preregistered bounded same-word-source / closure-phase hard-face capacity.

Only (r,ell,Q)=(20,33,4) from original FR03 ARR high-Q return face.
Full-word source residue arithmetic exact; fractional phase arcs Decimal(100),
EXPLORATORY until independent interval certification.
"""
from decimal import Decimal, localcontext
from itertools import combinations_with_replacement

U = 137528045312
R, E, MOD = 53, 90, 1 << 92
LOW, HIGH = 1 << 76, (1 << 85) + (1 << 45)

def word_source_residues():
    inv = pow(pow(3, R), -1, MOD)
    out = []
    for positions in combinations_with_replacement(range(33), 4):
        extra = [0] * 33
        for j in positions:
            extra[j] += 1
        exps = [1] * 20 + [2 + d for d in extra]
        rho = 0
        b = 0
        for e in exps:
            rho = 3 * rho + (1 << b)
            b += e
        assert len(exps) == R and b == E
        X = ((3 << E) - rho) * inv % MOD
        out.append((X, positions))
    assert len(out) == 58905
    assert len(set(X for X, _ in out)) == 58905, "word cylinders collide"
    return out

def logarithmic_phase(x, lu, log_two):
    # x=2^k*m, 1<=m<2; only the fractional part of u log_2(m)
    # is needed because u*k is an integer.
    k = x.bit_length() - 1
    m = Decimal(x) / Decimal(1 << k)
    q = lu * m.ln() / log_two
    return q % 1

def arc_peak(items):
    """(largest count, list of (source, position-vector), arc-span)."""
    z = sorted(((frac, x, pos) for x, frac, pos in items), key=lambda item: item[0])
    n = len(z)
    if n == 0:
        return 0, [], Decimal(0)
    doubled = z + [(frac + 1, x, pos) for frac, x, pos in z]
    j = 0
    best = (0, [], Decimal(0))
    for i in range(n):
        j = max(i, j)
        while j < i + n and doubled[j][0] - doubled[i][0] < Decimal("0.25"):
            j += 1
        count = j - i
        if count > best[0]:
            sl = doubled[i:j]
            best = (count, [(x, pos) for _, x, pos in sl],
                    (sl[-1][0] - sl[0][0]) if count > 1 else Decimal(0))
    return best

def main():
    residues = word_source_residues()
    cand = sorted((X, pos) for X, pos in residues if LOW < X < HIGH)
    print("all_words", len(residues), "unique_mod_2pow92", len(residues))
    print("global_rough_range", (LOW, HIGH), "global_candidate_count", len(cand))
    with localcontext() as ctx:
        ctx.prec = 100
        log_two = Decimal(2).ln()
        lu = Decimal(U)
        phase = {X: logarithmic_phase(X, lu, log_two) for X, _ in cand}
        for h in range(6, 10):
            lo = (1 << (71 + h)) - (1 << (31 + h))
            hi = (1 << (76 + h)) + (1 << (36 + h))
            a = [(X, pos) for X, pos in cand if lo < X < hi]
            B = (1 << (75 + h)) // 34 + 1
            j = 0
            bestwidth = (0, [])
            bestjoint = (0, [], Decimal(0))
            for i in range(len(a)):
                if j < i:
                    j = i
                while j < len(a) and a[j][0] - a[i][0] < B:
                    j += 1
                subset = a[i:j]
                if len(subset) > bestwidth[0]:
                    bestwidth = (len(subset), subset)
                if len(subset) >= bestjoint[0]:
                    local = arc_peak([(X, phase[X], pos) for X, pos in subset])
                    if local[0] > bestjoint[0]:
                        bestjoint = local
            print("HEIGHT", h, "eligible", len(a), "max_span", B,
                  "max_width_only", bestwidth[0], "max_joint_arc", bestjoint[0])
            print("  width_witness_X", [X for X, _ in bestwidth[1]])
            print("  joint_X", [X for X, _ in bestjoint[1]])
            print("  joint_positions", [list(pos) for _, pos in bestjoint[1]])
            print("  phase_arc_span", str(bestjoint[2]))
        print("END: numeric phase-arc comparisons remain exploratory until rigorous interval review")

if __name__ == "__main__":
    main()
