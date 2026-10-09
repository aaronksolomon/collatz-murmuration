#!/usr/bin/env python3
"""Exact rational mechanical-phase/terminal-height stopped-code capacity.

Bounded selected-population audit; not a simulation of Collatz cycles.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
import json
from pathlib import Path

U = 137528045312
Z = 80448749305
S55 = Fraction(1046, 25)
MASS_FLOOR = Fraction(583575000, 68)
PRECISION = 10**7
LN2_LO = 2 * sum(
    (Fraction(1, (2*j+1)*3**(2*j+1)) for j in range(5)), Fraction()
)
CUTS = sorted({(k*Z) % U for k in range(-1, 55)})
assert len(CUTS) == 56 and CUTS[0] == 0
CELLS = tuple(zip(CUTS, CUTS[1:] + [U]))


def ceil_div(x: int, y: int) -> int:
    return -((-x) // y)


@lru_cache(None)
def phase_weight_upper(q: int) -> Fraction:
    """Upward rational bound on 2^(-q/U), including equality at q=0."""
    assert 0 <= q < U
    y = LN2_LO * Fraction(q, U)
    poly = sum(((-y)**j / factorial(j) for j in range(7)), Fraction())
    scaled = poly * PRECISION
    return Fraction(ceil_div(scaled.numerator, scaled.denominator), PRECISION)


@lru_cache(None)
def high_q_cell_upper(R: int) -> Fraction:
    rem = (R * Z) % U
    assert rem != 0
    cutoff = U-rem
    retained = sum(
        (phase_weight_upper(max(a, cutoff))
         for a, b in CELLS if b > cutoff), Fraction()
    )
    return min(S55, retained)


@lru_cache(None)
def all_cell_upper() -> Fraction:
    return min(S55, sum((phase_weight_upper(a) for a, _ in CELLS), Fraction()))


def stopped_codes(L: int, Q: int) -> int:
    total = 0
    for j in range(ceil_div(L-Q, 2), (L+1)//2+1):
        if j < 1:
            continue
        cap = min(Q, L-2*j+1)
        if cap >= 0:
            total += comb(cap+j-1, j-1)
    return total


def fraction_dict(n: Fraction) -> dict:
    return {"numerator": n.numerator, "denominator": n.denominator,
            "approximate": float(n)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    rows = []
    for ell in range(50, 64):
        Qmax = (170-2*ell)//5
        totals = {}
        max_j = 0
        for Q in range(Qmax+1):
            cost = Fraction()
            rmin = max(1, ceil_div(2*ell+5*Q-29, 3))
            for r in range(rmin, 48):
                R = r+ell
                mechanical_min = (R*Z)//U
                for h in range(10):
                    need = ell+Q-h
                    if need <= mechanical_min:
                        cell_mass = all_cell_upper()
                    elif need == mechanical_min + 1:
                        cell_mass = high_q_cell_upper(R)
                    else:
                        continue
                    L = h+70-r
                    if L < 1:
                        continue
                    max_j = max(max_j, (L+1)//2)
                    cost += Fraction(stopped_codes(L,Q), 2**h) * cell_mass
            totals[Q] = cost
        total = sum(totals.values(), Fraction())
        rows.append({"ell":ell, "Qmax":Qmax,"max_stop_index":max_j,
                     "full_cap":fraction_dict(total),
                     "cap_by_Q":{str(q):fraction_dict(t) for q,t in totals.items()},
                     "below_mass": total < MASS_FLOOR})
        print(ell, Qmax, max_j, round(float(total), 4), total < MASS_FLOOR)
    output = {"fixed_row": {"u":U, "z":Z},
              "cell_count":len(CELLS),"q_0_boundary":"weak phase bound at q=0; actual source weight strictly below",
              "ln2_lower":str(LN2_LO), "all_cell_upper":fraction_dict(all_cell_upper()),
              "S55_upper":"1046/25","compulsory_floor":"583575000/68",
              "rows":rows,
              "candidate_excluded_ell":[r["ell"] for r in rows if r["below_mass"]]}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print('candidate excluded selected lengths:',output['candidate_excluded_ell'])


if __name__ == '__main__':
    main()
