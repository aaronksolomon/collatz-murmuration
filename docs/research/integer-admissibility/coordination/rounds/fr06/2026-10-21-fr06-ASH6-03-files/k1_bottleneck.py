#!/usr/bin/env python3
"""ASH6/03 preregistered exact decomposition of source-code A.4 by K=1 vs K>1."""
import json
from fractions import Fraction as F
from harmonic_short import N, b, C0, U, Z, one


def evaluate(ell, J):
    sole = F(0)
    multiple = F(0)
    sole_strata = 0
    multiple_strata = 0
    for r in range(1, 48):
        R = r + ell
        k, t = divmod(R*Z, U)
        v = F(U-t, U)
        qc = (3*r+29-2*ell)//5
        for h in range(10):
            H = min(h+J, r+2*ell)
            L = H-r
            K = 2**(h+J-H)
            nlo = N(L, min(qc, h+k-ell))
            nhi = N(L, min(qc, h+k+1-ell))-nlo
            assert nlo >= 0 and nhi >= 0
            if nlo+nhi == 0:
                continue
            val = F(K, 2**h)*(nlo + b(v)*nhi)
            if K==1:
                sole += val
                sole_strata += 1
            else:
                multiple += val
                multiple_strata += 1
    total = one(ell,J)
    assert sole+multiple == F(total['B_adapt'])
    assert sole_strata+multiple_strata == total['viable_strata']
    maxroot_lower = C0*2**J
    return {
        'ell':ell,'J':J,
        'B_K1':str(sole),'B_Kgt1':str(multiple),
        'K1_nonempty_strata':sole_strata,'Kgt1_nonempty_strata':multiple_strata,
        'K1_exceeds_maxroot_lower':1+sole>maxroot_lower,
        'ratio_K1_over_maxroot_lower':str((1+sole)/maxroot_lower),
        'ratio_decimal':f'{float((1+sole)/maxroot_lower):.9f}',
        'K1_fraction_of_adaptive':f'{float(sole/(sole+multiple)):.9f}',
    }


def main():
    rows = [evaluate(ell,J) for ell in range(25,32) for J in (72,73,74,75)]
    with open('k1_bottleneck_output.json','w',encoding='utf8') as f:
        json.dump({'source':'ASH6/03 A.4, partition K==1 vs K>1', 'rows':rows},f,indent=2)
        f.write('\n')
    for row in rows:
        print(f"{row['ell']} J{row['J']} K1_ratio={row['ratio_decimal']} "
              f"K1_frac={row['K1_fraction_of_adaptive']} "
              f"K1_alone_nonfiring={row['K1_exceeds_maxroot_lower']}")
    print('checked',len(rows),'rows; each exact decomposition cross-checked')


if __name__=='__main__':
    main()
