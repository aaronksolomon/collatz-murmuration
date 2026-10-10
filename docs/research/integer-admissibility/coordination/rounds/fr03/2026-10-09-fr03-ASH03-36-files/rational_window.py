#!/usr/bin/env python3
"""ASH03: pure rational ln2/ln3 lower enclosure; no floating point for sign."""
import json
from fractions import Fraction
from decimal import Decimal, localcontext

N=80
n=217976794617
u=137528045312
xmin=2**71+3
B=Fraction(21218888209,10)

def series(z):
    return 2*sum((z**(2*k+1)/Fraction(2*k+1) for k in range(N)), Fraction(0))

def rem(z):
    return 2*z**(2*N+1)/(Fraction(2*N+1)*(1-z*z))

def display(q):
    with localcontext() as c:
        c.prec=54
        return str(Decimal(q.numerator)/Decimal(q.denominator))

def main():
    z2=Fraction(1,3)
    z3=Fraction(1,2)
    low_ln2=series(z2)
    upper_ln3=series(z3)+rem(z3)
    lower_h=n*low_ln2-u*upper_ln3
    difference=xmin*lower_h-B
    assert lower_h>0 and difference>0, "Exact lower bound does not fire"
    print(json.dumps({
        "method":"exact rational atanh N=80, no floats in sign",
        "series_terms_per_log":N,
        "ln2_lower_num":str(low_ln2.numerator),
        "ln2_lower_den":str(low_ln2.denominator),
        "ln3_upper_num":str(upper_ln3.numerator),
        "ln3_upper_den":str(upper_ln3.denominator),
        "h_lower_num":str(lower_h.numerator),
        "h_lower_den":str(lower_h.denominator),
        "difference_num":str(difference.numerator),
        "difference_den":str(difference.denominator),
        "difference_decimal":display(difference),
        "h_lower_decimal":display(lower_h),
        "B":"21218888209/10",
        "xmin":str(xmin),
        "proves_delta_xmin_greater_B":True,
    },sort_keys=True,indent=2))

if __name__=="__main__":
    main()
