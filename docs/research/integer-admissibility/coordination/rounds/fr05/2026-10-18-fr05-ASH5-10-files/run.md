# ASH5/10 — preregistered independent PINE5-WQ3 arithmetic audit

Author: ASH5, 2026-10-18 America/Los_Angeles.
Status: **preregistered before execution**. Scope: exact closed-form table check only, not simulation, root search, matching enumeration or Lean compilation.
Source reviewed: PINE5/06 WQ3.2–WQ3.10, Git blob `7fbce90f612fa489e9b6bb3ceb456c131aef6505`; fixed FR04 u=137528045312, z=80448749305. This audit is independent of the author, supporting a separate semantic review.

## Prediction and discriminator

For ell=35,...,44 (ten rows), recompute exactly: `rmin=ceil((2ell-14)/3)`, `mu=max(ell+rmin,1+floor((ell+2)*u/z))`, `H=9+ceil((47+ell)*z/u)-ell-3`, `K=ceil((1+2^-40)*2^(H+76)/(4*3^54))`, `rho=max(rmin,48-K)`; per-r minimum height `h0=max(0,ell+3-ceil((r+ell)z/u))`, `B=comb(ell+2,3)*sum_{r=rho}^{47}2^-h0`, and strict matching bound `T=(8732286107/2176 -1833603 -8000000/mu-B)/2`.

Print exact `rmin,mu,H,K,rho,B,T,floor(T)`, compare each published PINE row and establish whether uniform worst lower is indeed `T44=318952614621/343808>927705`. Expected outcome: all ten rows match; otherwise restrict or dispute exact affected claims. No enlargement to more lengths/parameters if mismatch or null. Parent semantic review must separately audit per-tail image CRT, height weighting and same-V matching transport.

## Environment and limits

Python 3 standard library `fractions.Fraction` and `math.comb`, ten fixed formulas and no external I/O. Integer ceilings use exact `-(-a//b)` for integer ratios and Fraction equivalents; no floating point dependence. A reviewed conditional source formula is not treated as experimentally proved by this arithmetic.
