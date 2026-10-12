#!/usr/bin/env python3
"""Preregistered 3-height exact test for the original ell=26 captured subset."""
from fractions import Fraction
F=Fraction(145893750,17)
C8=80940545457
T26=Fraction(191899329,32)
N=C8//88
for H in (7,8,9):
    U=Fraction(N,2**H)
    bound=F-1-T26-U
    print(f'ell26,H{H},N={N},U={U},strict_lower={bound},approx={float(bound):.6f}')
    assert (bound>0) == (H==9)
print('H9 sign PASS; H7/H8 nonfiring')
