#!/usr/bin/env python3
"""WILLOW03/22: two genuine reset-height cuts on one H85 stopped source code."""
from __future__ import annotations
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

U, Z, H = 137528045312, 80448749305, 85
THRESHOLD = F(583575000, 68)
LN2LOW = 2 * sum((F(1, (2 * k + 1) * 3 ** (2 * k + 1)) for k in range(5)), F())
ROUND = 10**7

def ceildiv(a: int, b: int) -> int:
    return -(-a // b)

@lru_cache(None)
def cap(q: int) -> F:
    if q == 0:
        return F(1)
    assert 0 < q < U
    y = LN2LOW * F(q, U)
    p = sum(((-y) ** k / factorial(k) for k in range(7)), F())
    v = p * ROUND
    ans = F(ceildiv(v.numerator, v.denominator), ROUND)
    assert F(1, 2) < ans <= 1
    return ans

def dct(x: F) -> dict[str, str]:
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}

def inventory(L: int, Q: int) -> int:
    return sum(comb(min(Q, L - 2 * j + 1) + j - 1, j - 1)
               for j in range(max(2, ceildiv(L - Q, 2)), (L + 1) // 2 + 1)
               if min(Q, L - 2 * j + 1) >= 0)

def single(ell: int) -> dict:
    baseline = terminal_only = two_cut = F(0)
    ncode = impacted = cutoff = maxj = 0
    by_r = []
    strongest = []
    for r in range(max(1, ceildiv(2 * ell - 29, 3)), 48):
        Qcap = (3 * r + 29 - 2 * ell) // 5
        if Qcap < 0:
            continue
        L = H - r
        R2 = r + ell
        f2, rem2 = divmod(R2 * Z, U)
        assert rem2 > 0
        tau2 = U - rem2
        lowmax = F(0)
        tmax = F(0)
        bmax = F(0)
        rcode = 0
        for j in range(max(2, ceildiv(L - Qcap, 2)), (L + 1) // 2 + 1):
            assert j < ell, (ell, r, j)
            maxj = max(maxj, j)
            R1 = r + j
            f1, rem1 = divmod(R1 * Z, U)
            assert rem1 > 0
            tau1 = U - rem1
            amax = min(Qcap, L - 2 * j + 1)
            for a in range(amax + 1):
                n = comb(a + j - 2, j - 2)
                rcode += n
                ncode += n
                qmin = max(a, L - 2 * j)
                kcross = max(j + a, L - j)
                gterm = ell + qmin
                min_h = max(0, gterm - (f2 + 1))
                orig = F(n, 1 << min_h)
                baseline += orig
                lowmax += orig
                prior = (F(0) if min_h > 9 else
                         F(n, 1 << min_h) * (cap(tau2) if gterm > f2 else F(1)))
                terminal_only += prior
                tmax += prior
                best = F(0)
                for q in sorted({0, tau1, tau2}):
                    h = max(0, kcross - f1 - int(q >= tau1),
                            gterm - f2 - int(q >= tau2))
                    if h <= 9:
                        best = max(best, cap(q) / (1 << h))
                new = n * best
                two_cut += new
                bmax += new
                if new < prior:
                    impacted += n
                    strongest.append((prior - new, r, j, a, qmin, n, tau1, tau2))
                if best == 0:
                    cutoff += n
        assert rcode == inventory(L, Qcap), (ell, r, rcode, inventory(L, Qcap))
        by_r.append({"r":r,"Qcap":Qcap,"codes":rcode,
                     "baseline":dct(lowmax),"terminal":dct(tmax),"two_cut":dct(bmax),
                     "reduction":dct(tmax-bmax)})
    assert two_cut <= terminal_only <= baseline
    if ell == 47:
        assert baseline == F(184674607,16), baseline
        assert terminal_only == F(5513559526970769,640000000), terminal_only
    strongest.sort(reverse=True)
    return {"ell":ell,"codes":ncode,"maxj":maxj,"impacted_codes":impacted,
            "infeasible_codes":cutoff,"QH47_baseline":dct(baseline),
            "terminal_only":dct(terminal_only),"two_cut":dct(two_cut),
            "terminal_to_two_cut_saving":dct(terminal_only-two_cut),
            "compulsory_minus_two_cut":dct(THRESHOLD-two_cut),
            "candidate_excluded":two_cut<THRESHOLD,
            "top_reductions":[{"r":r,"j":j,"a":a,"Qmin":qmin,"codes":n,
                               "tau1":tau1,"tau2":tau2,"loss":dct(loss)}
                              for loss,r,j,a,qmin,n,tau1,tau2 in strongest[:12]],
            "by_r":by_r}

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, required=True)
    p = ap.parse_args()
    assert LN2LOW < F(7,10)
    rows = [single(e) for e in (46,47,48)]
    for r in rows:
        fmt = lambda name: F(int(r[name]['numerator']),int(r[name]['denominator']))
        print(r['ell'], "codes",r['codes'],"baseline",fmt('QH47_baseline'),
              "terminal",fmt('terminal_only'),"two_cut",fmt('two_cut'),
              "saving",fmt('terminal_to_two_cut_saving'),
              "floor-minus-two-cut",fmt('compulsory_minus_two_cut'),
              "excluded",r['candidate_excluded'],flush=True)
    p.output.parent.mkdir(parents=True,exist_ok=True)
    p.output.write_text(json.dumps({"fixed_u":U,"fixed_z":Z,
        "source":"WILLOW03/22 two-cut same-code upper",
        "threshold":"583575000/68","rows":rows},indent=2)+"\n",encoding='utf8')

if __name__ == '__main__':
    main()
