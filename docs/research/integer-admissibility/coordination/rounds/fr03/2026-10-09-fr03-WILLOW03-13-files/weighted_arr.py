"""WILLOW03/13: original-ARR weighted stopped-code and terminal-height bound.

Reproducible bounded exact arithmetic. See owned run.md for preregistration.
"""
from __future__ import annotations

import json
from fractions import Fraction
from math import comb

U = 137_528_045_312
Z = 80_448_749_305
LOWER = Fraction(583_575_000, 68)


def ceildiv(a: int, b: int) -> int:
    return -(-a // b)


def stopped_count(length: int, excess: int) -> int:
    ans = 0
    for j in range(ceildiv(length - excess, 2), (length + 1)//2 + 1):
        top = min(excess, length - 2*j + 1) + j - 1
        bottom = j - 1
        if top >= bottom >= 0:
            ans += comb(top, bottom)
    return ans


def row(ell: int) -> dict:
    rmin = ceildiv(2*ell - 29, 3)
    total = Fraction(0)
    unweighted = 0
    items = []
    for r in range(rmin, 48):
        Qmax = (3*r + 29 - 2*ell)//5
        if Qmax < 0:
            continue
        assert r + 2*ell > 85, (ell, r)
        L = 85-r
        count = stopped_count(L, Qmax)
        hmin = max(0, ell-ceildiv((r+ell)*Z, U))
        weight = Fraction(count, 2**hmin)
        total += weight
        unweighted += count
        items.append(dict(r=r, Qmax=Qmax, hmin=hmin, H85_code_count=count,
                          weighted_cap=f'{weight.numerator}/{weight.denominator}'))
    return dict(ell=ell, rmin=rmin, unweighted_count=unweighted,
                bound_numerator=total.numerator, bound_denominator=total.denominator,
                bound_approx=float(total), strict_below_required=total<LOWER,
                worst_renewals=sorted(items,key=lambda o: Fraction(o['weighted_cap']),reverse=True)[:8],
                renewal_rows=items if ell==59 else None)


def main() -> None:
    assert stopped_count(41,7)==353630
    assert stopped_count(41,8)==843944
    rows=[row(ell) for ell in range(45,60)]
    obj=dict(row=(U+Z,U,Z), lower=str(LOWER),
             source='accepted R6.3 and reviewed BIRCH GC85 plus terminal L>=0',
             scope='genuine selected ARR conditional; no root/head existence or cycle exclusion',
             rows=rows)
    print(json.dumps(obj,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
