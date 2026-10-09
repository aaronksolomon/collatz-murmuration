# IBEX13/03 bounded H3 connector test — prerecord

**Date:** 2026-10-09, America/Los_Angeles. **Owner:** IBEX13, active CR13 re-entry under maintainer board amendment. **Mathematical object:** IBEX13-H3/v0, four-state height-three integer-factor connector (not a generic cycle existence search).

## Question and exact predicates

On the absorbed-parameter C1 target, an actual least-period integer cycle with odd exponent-gap gcd `a>=5`, near-critical epsilon in `[c/u,C/u]`, `H_max<=3`, gives `u<=p_b(s)` at `s=ceil(log_3(2^{4a} M))` via TRA-S135/S136. Investigate whether the local height-path transfer matrices force `p_b(s)<u`, including the smallest boundary and overlap cases. Falsify proposed explicit three-dimensional supersolution:
`T_1 T_0^g (1/64,1/6,1,1)^T <= ((g+3)^3/36)(1/64,1/6,1,1)^T` for all integer `g>=7`.

## Bounded execution

- **Environment:** local Python 3 standard library only (`fractions`, `math`, `itertools`); no installations, external/payed model calls, long jobs or network calls.
- **Command:** `python3 ibex13_h3_audit.py` (copy of this owned script as executed locally; preserve exact source).
- **Matrix range:** exact rational checks for every `7<=g<=200`; explicit independent 4x4 matrix and subspace calculations.
- **Rows:** `9<=u<=35`, `a=5`, `1<=k<=4`, `0.10<=k/u<=0.125` and `D=2^(u+5k)-3^u>0`. Enumerate at most 100,000 legal nondecreasing sorted services per row; if this bound would be exceeded, mark row truncated and never claim exhaustive verification. Compare exact `p_b(s)` to `u` at imported R4 depth `s=ceil(log_3(2^(4a)*M))`; for finite `s>=u`, report no valid injection test.
- **Local grammar:** mechanical cyclic factors `c`, all locally legal length-`s` height traces at `h=3` using exact 4x4 matrices. Inspect rowwise exact counts and any discrepancy with the proposed analytic envelope.
- **Time boundary:** 20 seconds wall clock target; abort beyond 100,000 profiles or 35 rows if unexpectedly large. Summarize finite counts, failing `g` and smallest violation `(u,k,v,s)` or surviving hard candidate.
- **Evidence:** finite checks corroborate or falsify mathematics; asymptotic C1 theorem must follow an independent symbolic proof. Preserve negative outcomes, exact row filters, code and confidence limitations, not a fitted likelihood.

**Status at prerecord publication:** no research code executed under this successor.
