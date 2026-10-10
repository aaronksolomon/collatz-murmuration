#!/usr/bin/env python3
"""ASH03 independent local-scalar delta*x_min audit (no trajectory enumeration)."""
import json
from decimal import Decimal, localcontext

N=217976794617
U=137528045312
B=Decimal(21218888209)/Decimal(10)
XMIN=2**71+3
XMAX=2**75-1

def check(prec):
    with localcontext() as ctx:
        ctx.prec=prec
        h=Decimal(N)*Decimal(2).ln()-Decimal(U)*Decimal(3).ln()
        delta=h.exp()-Decimal(1)
        assert delta>0
        below=delta*Decimal(XMIN)
        above=delta*Decimal(XMAX)
        threshold=B/delta
        r=dict(precision=prec,
               h=str(h),delta=str(delta),
               delta_xmin=str(below),delta_xmax=str(above),
               bound_B=str(B),
               margin_min=str(below-B),margin_max=str(above-B),
               xmin_implies_B=bool(below>B),
               xmax_implies_B=bool(above>B),
               threshold=str(threshold),
               xmin=str(XMIN),xmax=str(XMAX))
        return r

def main():
    rows=[check(60),check(90),check(120)]
    assert len(set((r["xmin_implies_B"],r["xmax_implies_B"]) for r in rows))==1
    print(json.dumps({"rows":rows,"agreement_all_precisions":True},indent=2,sort_keys=True))

if __name__=="__main__":
    main()
