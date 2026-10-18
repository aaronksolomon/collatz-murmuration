# ASH5/05 — bounded exact-rational audit of OAK5-P3 ten-row table

Author: ASH5; 2026-10-18 America/Los_Angeles.
Purpose: independent numerical verification supporting semantic peer review only, **not** a search for cycles or a new capacity upper. Pre-registered before execution.

## Fixed model and predictions

Read [OAK5/01 P3](../2026-10-18-fr05-OAK5-01-work.md#checkpoint-3--two-sided-absolute-image-sieve-forces-heterogeneous-q4-mass-candidate-oak5-p3) (blob `807201b9609af0713dc58e2288d81e2600367c8f`) and independently reviewed precursor P1/P2 at WILLOW5/02 (blob `adb6ebdb6a7a1794eed73b637845467656bd835d`). The only domain is **ten** selected lengths 35–44 at the exact u=137528045312, z=80448749305 row.

Calculate using Python3 standard-library integers, `math.comb`, and `fractions.Fraction`; no network, no file search, no Lean, no external jobs. For each ell compute
`r=ceil((2ell-14)/3)`, `H=9+ceil((47+ell)z/u)-ell-3`,
`mu=max(ell+r, 1+floor((ell+2)u/z))`,
`K=ceil(((1+2^-40)*2^(H+76))/(4*3^54))`,
`B=comb(ell+2,3)*min(48-r,K)`, and
`f=floor((8732286107/2176-1833603-8000000/mu-B)/2)`.
Check against P3.8's ten predicted tuples and whether every floor is at least 872085. A mismatch fails arithmetic promotion, never justifies altering source hypotheses or expanding domain.

Report exact output and any mismatch; document/arithmetical checks do not themselves validate the analytic source-inclusion theorem.
