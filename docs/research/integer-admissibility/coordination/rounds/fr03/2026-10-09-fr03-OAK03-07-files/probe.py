#!/usr/bin/env python3
"""OAK03/07: bounded exact-rational PH85 versus GCW85 capacity certificates.

Theory prerequisite: accepted FR02 R6 stopped-code inventory, original ARR
same-source cone, and candidate BIRCH03/12 global H=85 injection.
The resulting numbers are upper envelopes, not cycle enumerations.
No network, no non-stdlib dependencies and no stochastic sampling.
"""
from fractions import Fraction
from math import comb
from hashlib import sha256
from pathlib import Path

U = 137528045312
Z = 80448749305
THRESHOLD = Fraction(145893750, 17)
LO, HI = 36, 63


def stopped_inventory(L: int, Q: int) -> int:
    """Exactly the accepted FR02-R6.3 N(L,Q) formula."""
    lower = (L - Q + 1) // 2
    upper = (L + 1) // 2
    if lower < 1:
        raise ValueError(f"outside tested stopping-code domain: L={L}, Q={Q}")
    return sum(
        comb(min(Q, L - 2*j + 1) + j - 1, j - 1)
        for j in range(lower, upper + 1)
    )


def ell_capacity(ell: int):
    old_total = Fraction()
    new_total = Fraction()
    terms = []
    r_min = (2 * ell - 29 + 2) // 3
    for r in range(max(1, r_min), 48):
        q_max = (3*r + 29 - 2*ell) // 5
        R = r + ell
        M, rem = divmod(R * Z, U)
        assert 0 < rem < U
        frac = Fraction(rem, U)
        L = 85-r
        for Q in range(q_max+1):
            E = r+2*ell+Q
            if E < 85:
                raise ValueError(f"crossing after full word at ell={ell},r={r},Q={Q}")
            N = stopped_inventory(L,Q)
            T = ell+Q
            h_minus = max(0, T-M)
            h_plus = max(0,T-M-1)
            old_per = Fraction(1,2**h_plus)
            new_per = Fraction(1) if h_minus == 0 else Fraction(1+frac,2**h_minus)
            assert 0 < new_per <= old_per
            old = N*old_per
            new = N*new_per
            old_total += old
            new_total += new
            terms.append((new,r,Q,N,h_minus,str(frac),old,new))
    return old_total,new_total,terms


def main():
    contents = Path(__file__).read_bytes()
    print(f"source_sha256={sha256(contents).hexdigest()}")
    print(f"U={U}, Z={Z}, ell=[{LO},{HI}], threshold={THRESHOLD}")
    table={}
    for ell in range(LO,HI+1):
        old,new,terms=ell_capacity(ell)
        table[ell]=(old,new,terms)
        print(
            f"ell={ell:2d} "
            f"old={float(old):.6f} new={float(new):.6f} "
            f"new_below_mass={new<THRESHOLD} "
            f"gain={float(old-new):.6f} "
            f"strata={len(terms)}"
        )
    assert table[49][0] == Fraction(190107935,16), table[49][0]
    assert table[50][0] == Fraction(1073201355,128), table[50][0]
    print("PEER_REGRESSIONS_PASS")
    eligible=[ell for ell in range(LO,HI+1) if table[ell][1]<THRESHOLD]
    print("PH85_STRICT_LENGTHS="+",".join(map(str,eligible)))
    if eligible:
        first=eligible[0]
        old,new,terms=table[first]
        print(f"FIRST_STRICT ell={first} new_exact={new} margin_exact={THRESHOLD-new}")
    remaining=[ell for ell in range(LO,HI+1) if table[ell][1]>=THRESHOLD]
    if remaining:
        last=remaining[-1]
        old,new,terms=table[last]
        print(f"LAST_NONFIRING ell={last} new_exact={new} excess_exact={new-THRESHOLD}")
        for term in sorted(terms,reverse=True)[:12]:
            newpart,r,Q,N,h,frac,oldpart,_=term
            print(
                f"  r={r},Q={Q},N={N},h_minus={h},f={frac},"
                f"old_contrib={oldpart},new_contrib={newpart}"
            )
    else:
        print("ALL_IN_DOMAIN_STRICT")
    print("CHECKPOINT_END: exact-rational completed")


if __name__ == "__main__":
    main()
