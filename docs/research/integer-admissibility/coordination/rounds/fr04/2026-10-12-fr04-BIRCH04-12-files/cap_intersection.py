#!/usr/bin/env python3
"""Preregistered exact FR03 captured / ELM original-union intersection arithmetic."""
from fractions import Fraction

F = Fraction(145893750, 17)
C8 = 80940545457
T = {
    26: Fraction(191899329,32),
    27: Fraction(3952293,4),
    28: Fraction(602147,4),
    29: Fraction(328891,16),
    30: Fraction(38691,16),
    31: Fraction(234),
    32: Fraction(35,2),
    33: Fraction(115,128),
    34: Fraction(3,128),
}
T.update({k:Fraction(0) for k in range(35,45)})
rows=[]
for ell in range(26,45):
    U=Fraction(C8 // (ell+62),128)
    lower=F-U-T[ell]-1
    rows.append((ell,U,T[ell],lower))
assert all(rows[i][3]<=rows[i+1][3] for i in range(len(rows)-1))
assert rows[0][3]<0
assert all(r[3]>0 for r in rows[1:])
assert rows[1][3]==min(r[3] for r in rows[1:])
print("ell | U_ell,7 | T_ell | F - U_ell,7 - T_ell - 1 | approximate")
for ell,u,t,l in rows:
    print(f"{ell:>2} | {u} | {t} | {l} | {float(l):.3f}")
print(f"min ell27..44: {rows[1][3]} = {float(rows[1][3]):.6f}")
print(f"at ell26: {rows[0][3]} = {float(rows[0][3]):.6f}")
print(f"F={F}; C8={C8}")
