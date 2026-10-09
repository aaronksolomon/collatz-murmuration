"""WILLOW03/24: exact formal distinct mechanical-phase occupancy bound.

Prerecorded before execution in the owned 2026-10-09-fr03-WILLOW03-24-files/run.md.
No source integers or odd Collatz trajectories are generated.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, gcd
import json

U = 137_528_045_312
Z = 80_448_749_305
ELL = 44
COMPULSORY = Fraction(583_575_000, 68)
CHORD = Fraction(634391158453785979889, 61612564299776)


def code_inventory(L: int, q: int) -> int:
    if q < 0:
        return 0
    total = 0
    for j in range(-(-(L - q) // 2), (L + 1) // 2 + 1):
        cap = min(q, L - 2*j + 1)
        if cap >= 0 and j >= 1:
            total += comb(cap + j - 1, j - 1)
    return total


def main() -> None:
    assert gcd(U,Z) == 1
    assert 0 < CHORD
    assert Fraction(6,7) * CHORD > COMPULSORY
    rs=[]
    nlow=0
    nhigh=0
    M=0
    Tmax=1
    for r in range(1,48):
        qcone=(3*r+29-2*ELL)//5
        if qcone<0:continue
        R=r+ELL
        t=(R*Z)%U
        assert t != 0
        tau=U-t
        k=(R*Z)//U
        for h in range(10):
            lo=min(qcone,h+k-ELL)
            hi=min(qcone,h+k+1-ELL)
            L=h+75-r
            assert hi>=lo
            Nlo=code_inventory(L,lo)
            Nhi=code_inventory(L,hi)
            assert Nhi>=Nlo
            if Nhi:
                M+=Nhi
                nlow+=Nlo
                nhigh+=Nhi-Nlo
                if Nhi-Nlo:Tmax=max(tau,Tmax)
                rs.append(dict(r=r,h=h,qcone=qcone,lo=lo,hi=hi,
                               tau=tau,Nlo=Nlo,Nhi=Nhi,high_only=Nhi-Nlo))
    assert M==nlow+nhigh
    avail=U-1-(Tmax+M)
    factor=(1-Fraction(1,2**40))*(1-Fraction(M+1,U))
    bound=factor*Fraction(6,7)*CHORD
    def sample_rows(rows):
        return sorted(rows, key=lambda v:v['Nhi'], reverse=True)[:12]
    data={
      'row':dict(u=U,z=Z,ell=ELL),
      'fixed_chord':str(CHORD),'compulsory':str(COMPULSORY),
      'M_total_code_labels':M,'low_labels':nlow,'high_only_labels':nhigh,
      'Tmax_high_region_lower_bound':Tmax,
      'phase_slack_u_minus_one_minus_Tmax_plus_M':avail,
      'phase_assignment_sufficient':avail>=0,
      'rational_loss_factor':str(factor),
      'formal_weight_lower_bound':str(bound),
      'formal_weight_lower_decimal':float(bound),
      'margin_vs_compulsory':str(bound-COMPULSORY),
      'positive_margin':bound>COMPULSORY,
      'num_r_h_groups':len(rs),'top_groups_by_count':sample_rows(rs),
      'r_summaries':[dict(r=r,low_count=sum(v['Nlo'] for v in rs if v['r']==r),high_only_count=sum(v['high_only'] for v in rs if v['r']==r)) for r in sorted({v['r'] for v in rs})]
    }
    print(json.dumps(data,indent=2,sort_keys=True))

if __name__=='__main__':main()
