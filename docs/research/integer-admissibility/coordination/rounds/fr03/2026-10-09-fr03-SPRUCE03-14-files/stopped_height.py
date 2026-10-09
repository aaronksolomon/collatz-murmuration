#!/usr/bin/env python3
"""SPRUCE03/14: exact bounded genuine-ARR source-code × exit-height inventory.

Prerecord: 2026-10-09-fr03-SPRUCE03-14-files/run.md.
This enumerates small parameter strata and evaluates the ACCEPTED FR02-R6.3
closed inventory formula; it does NOT enumerate Collatz trajectories.
"""
import argparse
import json
from fractions import Fraction
from math import comb

N_ROW = 217976794617
U = 137528045312
Z = 80448749305
H = 85
R_MAX = 47
H_MAX = 9
MANDATORY = Fraction(583575000, 68)


def ceildiv(a: int, b: int) -> int:
    return -(-a // b)


def stopped_N(L: int, q: int) -> int:
    """Exactly the FR02-R6.3 complete-prefix stopped-code inventory."""
    if L <= 0 or q < 0:
        return 0
    lo = max(1, ceildiv(L - q, 2))
    hi = (L + 1) // 2
    total = 0
    for j in range(lo, hi + 1):
        t = min(q, L - 2 * j + 1) + j - 1
        if t >= j-1:
            total += comb(t, j - 1)
    return total


def run(ell_min: int, ell_max: int) -> dict:
    assert stopped_N(41, 8) == 843944
    assert stopped_N(40, 9) == 1580345
    assert stopped_N(38, 10) == 2153308
    assert N_ROW == U+Z
    assert 2*Z > U and 5*Z < 3*U
    rows = []
    for ell in range(ell_min, ell_max + 1):
        weighted = Fraction(0)
        raw = 0
        uncovered = []
        strata = []
        maximum_N = 0
        for r in range(1, R_MAX + 1):
            cone = (3*r + 29 - 2*ell)//5
            if cone < 0:
                continue
            R = r+ell
            Cmax = ceildiv(R*Z, U)
            L = H-r
            raw += stopped_N(L, cone)
            for h in range(H_MAX+1):
                qcap = min(cone, h+Cmax-ell)
                if qcap < 0:
                    continue
                if r+2*ell < H:
                    uncovered.append([r,h,qcap,r+2*ell])
                    continue
                count = stopped_N(L, qcap)
                maximum_N = max(maximum_N, count)
                weighted += Fraction(count, 1 << h)
                strata.append([r,h,qcap,count])
        row = {
            "ell":ell,
            "strata":len(strata),
            "uncovered_capture":uncovered,
            "unweighted_global_stopped_count":raw,
            "weighted_numerator":weighted.numerator,
            "weighted_denominator":weighted.denominator,
            "weighted_decimal_approx":str(round(float(weighted),5)),
            "capacity_below_threshold":(not uncovered and weighted <= MANDATORY),
            "max_single_inventory":maximum_N
        }
        if not uncovered and weighted <= MANDATORY:
            row["full_exact_strata"] = strata
        rows.append(row)
    return {
        "meta":{
            "project":"SPRUCE03/14",
            "row":[N_ROW,U,Z],
            "ell_min":ell_min,
            "ell_max":ell_max,
            "root":"all licensed, one fixed genuine root per target",
            "bound":"same actual source; FR02 global H85 stopped-code × own endpoint legal-height Qcap",
            "mandatory_mass":{"numerator":MANDATORY.numerator, "denominator":MANDATORY.denominator},
            "prior_checksum":{"N_41_8":stopped_N(41,8),"N_40_9":stopped_N(40,9),"N_38_10":stopped_N(38,10)}
        },
        "rows":rows,
        "excluded_lengths":[r["ell"] for r in rows if r["capacity_below_threshold"]],
        "uncovered_lengths":[r["ell"] for r in rows if r["uncovered_capture"]]
    }


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--ell-min",type=int,default=36)
    parser.add_argument("--ell-max",type=int,default=59)
    args=parser.parse_args()
    assert 36<=args.ell_min<=args.ell_max<=59
    result=run(args.ell_min,args.ell_max)
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
