#!/usr/bin/env python3
"""Bounded exact-symbolic r-specific mechanical height transfer audit."""
from fractions import Fraction
from math import comb
import json
from pathlib import Path


N_U = 137528045312
N_Z = 80448749305
S55 = Fraction(1046, 25)  # strict source phase-cell sum bound (FR02-R6.6)
REQUIRED = Fraction(583575000, 68)  # strict accepted original ARR weight floor


def cdiv(a: int, b: int) -> int:
    return -((-a) // b)


def inventory(L: int, Q: int) -> int:
    """Accepted R6.3 closed terminal-saturation inventory (0 for empty)."""
    s = 0
    for j in range(cdiv(L - Q, 2), (L + 1) // 2 + 1):
        if j < 1:
            continue
        qcap = min(Q, L - 2 * j + 1)
        if qcap < 0:
            continue
        s += comb(qcap + j - 1, j - 1)
    return s


def fmt(q: Fraction) -> dict:
    return dict(numerator=q.numerator, denominator=q.denominator,
                approximate=float(q))


def main() -> None:
    rows = []
    for ell in range(53, 64):
        C = cdiv((47 + ell) * N_Z, N_U)
        Qmax = (3 * 47 + 29 - 2 * ell) // 5
        totals = {}
        max_stopping_j = 0
        for Q in range(Qmax + 1):
            rmin = max(1, cdiv(2 * ell + 5 * Q - 29, 3))
            tally = Fraction()
            for r in range(rmin, 48):
                C_r = cdiv((r + ell) * N_Z, N_U)
                H = max(0, ell + Q - C_r)
                for h in range(H, 10):
                    L = h + 70 - r
                    if L < 1:
                        continue
                    max_stopping_j = max(max_stopping_j, (L + 1) // 2)
                    tally += Fraction(inventory(L, Q), 2 ** h)
            totals[Q] = S55 * tally
        whole = sum(totals.values(), Fraction())
        low = sum((totals[q] for q in range(min(5, Qmax) + 1)), Fraction())
        hi = whole - low
        rows.append({
            "ell": ell, "C_ell": C, "Q_max_cone": Qmax,
            "max_saturation_j": max_stopping_j,
            "low_Q_le_5_capacity": fmt(low),
            "full_cone_capacity": fmt(whole),
            "high_Q_ge_6_capacity": fmt(hi),
            "all_Q_below_compulsory": whole < REQUIRED,
            "low_Q_below_compulsory": low < REQUIRED,
            "capacities_by_Q": {str(k): fmt(v) for k,v in totals.items()}
        })
    summary = {
        "domain": "genuine ARR ell=53..63; r=1..47; Q>=0 in original cone; h>=ell+Q-ceil((r+ell)z/u); exact R6.3 and R6.6",
        "source_constants": {"n_u":N_U,"n_z":N_Z,"S55_upper":"1046/25","ARR_strict_floor":"583575000/68"},
        "rows": rows,
        "ell_below_compulsory": [a["ell"] for a in rows if a["all_Q_below_compulsory"]]
    }
    Path("2026-10-09-fr03-WILLOW03-08-files/summary.json").write_text(
        json.dumps(summary, indent=2)+"\n", encoding="utf8")
    for a in rows:
        print(a["ell"], a["Q_max_cone"], a["max_saturation_j"],
              round(a["low_Q_le_5_capacity"]["approximate"],2),
              round(a["full_cone_capacity"]["approximate"],2),
              a["all_Q_below_compulsory"])
    print("potential eliminated lengths:",summary["ell_below_compulsory"])


if __name__=="__main__":
    main()
