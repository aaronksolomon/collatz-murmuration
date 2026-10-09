"""WILLOW03/14: code-conditioned actual ARR source weight caps at H85.

All arithmetic exact and bounded. Pre-execution design is in owned run.md.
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


def count_N(L: int, q: int) -> int:
    ans = 0
    for j in range(ceildiv(L-q, 2), (L+1)//2+1):
        cap = min(q,L-2*j+1)
        ans += comb(cap+j-1,j-1)
    return ans


def row(ell: int) -> dict:
    per_r=[]
    total_codes=0
    total_baseline=Fraction(0)
    total_terminal=Fraction(0)
    total_joint=Fraction(0)
    for r in range(ceildiv(2*ell-29,3),48):
        qmax=(3*r+29-2*ell)//5
        if qmax<0:continue
        L=85-r
        assert r+2*ell>85
        hbase=max(0,ell-ceildiv((r+ell)*Z,U))
        cend=ceildiv((r+ell)*Z,U)
        cnt=0
        wterm=Fraction(0)
        wjoint=Fraction(0)
        positive_reductions=[]
        for j in range(ceildiv(L-qmax,2),(L+1)//2+1):
            assert 2<=j<ell
            sc=max(-1,min(qmax,L-2*j+1))
            cstop=ceildiv((r+j)*Z,U)
            for s in range(sc+1):
                mult=comb(s+j-2,j-2)
                qmin=max(s,L-2*j)
                assert 0<=qmin<=qmax
                hterm=max(0,ell+qmin-cend)
                hjoint=max(hterm,j+qmin-cstop)
                assert hterm>=hbase
                wt=Fraction(mult,2**hterm)
                wj=Fraction(mult,2**hjoint)
                wterm+=wt
                wjoint+=wj
                cnt+=mult
                if hjoint>hterm:positive_reductions.append((j,s,hterm,hjoint,mult))
        assert cnt==count_N(L,qmax),(ell,r,cnt,count_N(L,qmax))
        total_codes+=cnt
        total_baseline+=Fraction(cnt,2**hbase)
        total_terminal+=wterm
        total_joint+=wjoint
        per_r.append(dict(r=r,qmax=qmax,code_count=cnt,hbase=hbase,
                          terminal=str(wterm),joint=str(wjoint),
                          crossing_refinements=sum(x[-1] for x in positive_reductions)))
    assert total_joint<=total_terminal<=total_baseline
    return dict(ell=ell,code_count=total_codes,
                coarse=str(total_baseline),
                prefix_terminal_exact=str(total_terminal),
                prefix_and_crossing_exact=str(total_joint),
                terminal_approx=float(total_terminal),joint_approx=float(total_joint),
                terminal_excludes=total_terminal<LOWER,
                joint_excludes=total_joint<LOWER,
                renewal_rows=per_r if ell>=55 else None)


def main():
    assert count_N(41,7)==353630
    assert count_N(41,8)==843944
    rows=[row(ell) for ell in range(45,60)]
    print(json.dumps(dict(row=(U+Z,U,Z),lower=str(LOWER),rows=rows,
                          scope='actual compulsory selected ARR, one source/code, no cyclic closure'),indent=2))


if __name__=='__main__':main()
