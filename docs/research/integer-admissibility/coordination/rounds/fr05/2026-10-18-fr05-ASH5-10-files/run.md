# ASH5/10 — preregistered independent PINE5-WQ3 arithmetic audit

Author: ASH5, 2026-10-18 America/Los_Angeles.
Status: **preregistered before execution**. Scope: exact closed-form table check only, not simulation, root search, matching enumeration or Lean compilation.
Source reviewed: PINE5/06 WQ3.2–WQ3.10, Git blob `7fbce90f612fa489e9b6bb3ceb456c131aef6505`; fixed FR04 u=137528045312, z=80448749305. This audit is independent of the author, supporting a separate semantic review.

## Prediction and discriminator

For ell=35,...,44 (ten rows), recompute exactly: `rmin=ceil((2ell-14)/3)`, `mu=max(ell+rmin,1+floor((ell+2)*u/z))`, `H=9+ceil((47+ell)*z/u)-ell-3`, `K=ceil((1+2^-40)*2^(H+76)/(4*3^54))`, `rho=max(rmin,48-K)`; per-r minimum height `h0=max(0,ell+3-ceil((r+ell)z/u))`, `B=comb(ell+2,3)*sum_{r=rho}^{47}2^-h0`, and strict matching bound `T=(8732286107/2176 -1833603 -8000000/mu-B)/2`.

Print exact `rmin,mu,H,K,rho,B,T,floor(T)`, compare each published PINE row and establish whether uniform worst lower is indeed `T44=318952614621/343808>927705`. Expected outcome: all ten rows match; otherwise restrict or dispute exact affected claims. No enlargement to more lengths/parameters if mismatch or null. Parent semantic review must separately audit per-tail image CRT, height weighting and same-V matching transport.

## Environment and limits

Python 3 standard library `fractions.Fraction` and `math.comb`, ten fixed formulas and no external I/O. Integer ceilings use exact `-(-a//b)` for integer ratios and Fraction equivalents; no floating point dependence. A reviewed conditional source formula is not treated as experimentally proved by this arithmetic.

## Execution and exact table

Executed exactly ten closed-form rows with Python 3
`fractions.Fraction`, `math.comb`, integer quotient/ceiling
only. No trajectories, roots, source codes or counterexamples
were searched. Main calculation:

```python
from fractions import Fraction
from math import comb, floor
u,z=137528045312,80448749305
ceildiv=lambda x,y:-(-x//y)
ceilfrac=lambda f:-(-f.numerator//f.denominator)
for ell in range(35,45):
    rmin=ceildiv(2*ell-14,3)
    mu=max(ell+rmin,1+((ell+2)*u)//z)
    H=9+ceildiv((47+ell)*z,u)-ell-3
    K=ceilfrac(Fraction((2**40+1)*2**(H+76),2**40*4*3**54))
    rho=max(rmin,48-K)
    B=comb(ell+2,3)*sum(
        (Fraction(1,2**max(0,ell+3-ceildiv((rr+ell)*z,u)))
        for rr in range(rho,48)),Fraction(0))
    T=(Fraction(8732286107,2176)-1833603-Fraction(8000000,mu)-B)/2
    print(ell,rmin,mu,H,K,rho,str(B),str(T),floor(T))
```

Observed exact results:

| ell | rmin | mu | H | K | rho | B (source-weight upper) | T exact | floor(T) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 35 | 19 | 64 | 19 | 171 | 19 | 5178705/32 | 4118214039/4352 | 946280 |
| 36 | 20 | 65 | 19 | 171 | 20 | 2752245/16 | 53303188567/56576 | 942151 |
| 37 | 20 | 67 | 19 | 171 | 20 | 2878785/16 | 274099031673/291584 | 940034 |
| 38 | 21 | 69 | 18 | 86 | 21 | 1488175/8 | 281885184151/300288 | 938716 |
| 39 | 22 | 71 | 18 | 86 | 22 | 3051425/16 | 289835424709/308992 | 938003 |
| 40 | 22 | 72 | 17 | 43 | 22 | 400365/2 | 36584919731/39168 | 934051 |
| 41 | 23 | 74 | 17 | 43 | 23 | 13192529/64 | 150167339741/161024 | 932577 |
| 42 | 24 | 76 | 17 | 43 | 24 | 3354043/16 | 77086106489/82688 | 932252 |
| 43 | 24 | 77 | 16 | 22 | 26 | 872685/4 | 311199151103/335104 | 928664 |
| 44 | 25 | 79 | 16 | 22 | 26 | 3563505/16 | **318952614621/343808** | **927705** |

All row labels, per-tail weighted bounds and floor values
match PINE5/06 WQ3.2–WQ3.10 exactly. The minimum
(strict matching lower) occurs at ell44 and is
`318952614621/343808>927705`.
This *validates substitutions*, not the analytic
source/word or target-inclusion proof; those remain
the separate independent semantic review obligation.
