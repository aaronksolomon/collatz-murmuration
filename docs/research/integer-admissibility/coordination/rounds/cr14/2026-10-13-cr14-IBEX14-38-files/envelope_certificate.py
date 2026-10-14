#!/usr/bin/env python3
"""IBEX14/38: exact fixed-source scalar-envelope certificates. Python 3.12+ stdlib.

This is a small fixed-case exact rational check, NOT a seed search or cycle proof.
The broad water-filling theorem is proved analytically in IBEX14/39.
"""
from __future__ import annotations

from fractions import Fraction as F
from math import prod
import json


def actual_e(x: int) -> int:
    if x <= 0 or not x % 2:
        raise ValueError("positive odd integer required")
    y = 3 * x + 1
    return (y & -y).bit_length() - 1


def geometry(word: tuple[int, ...]) -> tuple[F, list[F], list[int], int]:
    u, n = len(word), sum(word)
    d = (1 << n) - 3**u
    if d <= 0:
        raise ValueError("nonpositive determinant")
    h, e_prefix = [], 0
    for i, e in enumerate(word):
        if e < 1:
            raise ValueError("invalid exponent")
        l = (i * n) // u - e_prefix
        if l < 0:
            raise ValueError("word not canonical-legal at phase zero")
        h.append(l)
        e_prefix += e
    rho_mech = sum((1 << ((i * n) // u)) * 3**(u - 1 - i) for i in range(u))
    m = F(rho_mech, d)
    caps = [(1 << (height + 1)) * m for height in h]
    return m, caps, h, d


def bounds(word: tuple[int, ...], fixed: dict[int, int], *, strict_root: bool) -> dict:
    m, caps, heights, d = geometry(word)
    if strict_root:
        caps[0] = m
    for i, x in fixed.items():
        if not (x > 0 and x % 2 and x % 3 and F(x) < caps[i]):
            raise ValueError(f"invalid fixed physical integer {i}={x}")
        if actual_e(x) != word[i]:
            raise ValueError(f"fixed outgoing valuation mismatch {i}={x}")
    free1 = [i for i,e in enumerate(word) if e == 1 and i not in fixed]
    free2 = [i for i,e in enumerate(word) if e == 2 and i not in fixed]
    if not free1 or not free2 or any(e > 2 and i not in fixed for i,e in enumerate(word)):
        raise ValueError("all free exponents must be 1 or 2, both represented")
    a,b = len(free1),len(free2)
    mf = sum(((F(3,1 << word[i]) - 1) * x + F(1,1 << word[i])
              for i,x in fixed.items()), F(0))
    c = 4*mf + 2*a + b
    capsum1 = sum((caps[i] for i in free1), F(0))
    capsum2 = sum((caps[i] for i in free2), F(0))
    smax = min(capsum1, (capsum2 - c)/2)
    if not smax > max(F(0), -c/2):
        raise ValueError("moment-feasible group-sum interval empty")
    tmax = 2*smax + c
    pf = prod((F(3*x+1,x) for x in fixed.values()), start=F(1))
    pc = pf * prod((3+F(1)/caps[i] for i in free1+free2), start=F(1))
    jensen = pf * (3+F(a)/smax)**a * (3+F(b)/tmax)**b
    n=sum(word);target=1 << n
    return {
        "D":d,"M":m,"a":a,"b":b,"moment_fixed":mf,"C":c,
        "S1max":smax,"S2max":tmax,"PF":pf,
        "product_only_cap_inf":pc,"joint_jensen_inf_bound":jensen,
        "product_only_possible":pc < target,
        "joint_jensen_rejects":jensen >= target,
        "target":target,
    }


def main() -> None:
    mechanical = (1,2,1,2,2)
    weak = bounds(mechanical,{1:17},strict_root=False)
    strict = bounds(mechanical,{1:17},strict_root=True)
    assert weak["D"] == 13
    assert weak["product_only_possible"] and weak["joint_jensen_rejects"]
    assert not strict["product_only_possible"], "strong root cap kills weak mechanical example"
    assert weak["product_only_cap_inf"] == F(179254559409133,704160476228)
    assert weak["joint_jensen_inf_bound"] == F(220040458053325,854950434833)
    assert actual_e(17)==2
    assert actual_e((3*17+1)//4)==3  # actual next type, template next type 1

    c1 = (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
    fixed = {9:445,12:41,13:31,14:221,16:125}
    cert = bounds(c1,fixed,strict_root=True)
    assert cert["D"] == 5077565
    assert cert["M"] == F(548440271,5077565)
    assert (3*41+1)//4==31 and actual_e(41)==2 and actual_e(31)==1
    assert cert["moment_fixed"]==-488 and cert["C"]==-1931
    assert (cert["a"],cert["b"])==(9,3)
    assert cert["S1max"]==F(18579822351,10155130)
    assert cert["S2max"]==F(8775044336,5077565)
    assert cert["PF"]==F(125415215104,504018125)
    assert cert["product_only_possible"] and cert["joint_jensen_rejects"]
    assert cert["product_only_cap_inf"] < (1<<27)-131102
    assert cert["joint_jensen_inf_bound"] > (1<<27)+218582

    q27 = (1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
    assigned = (7,11,47,71,107,161,121,175,263,395,593,445,167,251,
                377,283,481,361,271,143,215,323,485,221,83,125,17)
    passing = {i:assigned[i] for i,e in enumerate(q27) if e>=3}
    passing[0]=7
    qcheck = bounds(q27,passing,strict_root=True)
    assert qcheck["product_only_possible"] and not qcheck["joint_jensen_rejects"]

    output={
        "status":"fixed_exact_rational_arithmetic_pass",
        "mech5_original_caps_product_only":weak["product_only_possible"],
        "mech5_strict_root_product_only":strict["product_only_possible"],
        "mech5_joint_reject":weak["joint_jensen_rejects"],
        "c1_fixed":dict(sorted(fixed.items())),
        "c1_true_indexed_edge":"12:41 -> 13:31",
        "c1_strict_root_product_only":cert["product_only_possible"],
        "c1_joint_reject":cert["joint_jensen_rejects"],
        "c1_product_only_margin_gt":131102,
        "c1_jensen_rejection_margin_gt":218582,
        "c1_moment_C":cert["C"],
        "c1_free_counts":[cert["a"],cert["b"]],
        "q27_saved_joint_scalar_control_passes":True,
        "integer_cycle_exclusion":False,
        "unavoidable_fixed_phase_selector_proved":False,
    }
    print(json.dumps(output, sort_keys=True, indent=2))


if __name__=="__main__":
    main()
