# DENALI01/06 — full signed/valuation envelope exact bounded checks

- Identity: DENALI01; 2026-10-10 (America/Los_Angeles).
- Source: [rp01_envelope_probe.py](rp01_envelope_probe.py).
- Preregistration: [run.md](run.md), published as commit `c870d6dd7547092d2b0580236799264a4351ca18` **before execution**.
- Environment: Python 3.13.5, Linux-6.18.44-x86_64-with-glibc2.41; standard library Decimal, exact Python integers.
- Command: `python3 rp01_envelope_probe.py`.
- Numerical scope: only u=1009,2017,3001 and k=2,3,4,5 (12 activated cases). n=ceil(u log_2 3), gcd(n,u)=1. Every case has M=2*3^(k-1), a legal full-ascent ramp and exactly floor(u/200) nonoverlapping height-two gadgets, with one protected high Knight neighbor and all designated gadget neighbors.
- Checks: zero endpoints; step legality and sum of gaps; primitive coprime row; actual signed canonical polynomial; protected q coefficient and exact v3; at least target number of distinct nonunit internal coefficients; **all** full signed/valuation backward envelope coordinates `hatL[s]==L[s]` including twisted wrap; exact integer-cross-product bound `Delta/rho_mech < 2*Lambda*support/u`; `rho%D==0` reported separately.

| (n,u,z) | k | M | T | High-q sign | Gadgets | Active support | Actual nonunit q | Max gap | Delta/rho_mech | Full envelope = L | D divides rho? |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|---|
| 1600,1009,591 | 2 | 6 | 11 | negative | 5 | 20 | 20 | 7 | 0.011695318293497 | yes | **no** |
| 1600,1009,591 | 3 | 18 | 31 | negative | 5 | 40 | 40 | 18 | 0.027003785274836 | yes | **no** |
| 1600,1009,591 | 4 | 54 | 93 | **positive** | 5 | 102 | 80 | 55 | 0.075588980381751 | yes | **no** |
| 1600,1009,591 | 5 | 162 | 277 | **positive** | 5 | 286 | 78 | 162 | 0.229044154336397 | yes | **no** |
| 3197,2017,1180 | 2 | 6 | 11 | negative | 10 | 30 | 30 | 7 | 0.010842456082533 | yes | **no** |
| 3197,2017,1180 | 3 | 18 | 31 | negative | 10 | 50 | 50 | 18 | 0.020485889836898 | yes | **no** |
| 3197,2017,1180 | 4 | 54 | 93 | negative | 10 | 112 | 110 | 54 | 0.049864968330438 | yes | **no** |
| 3197,2017,1180 | 5 | 162 | 277 | negative | 10 | 296 | 294 | 162 | 0.137752347709138 | yes | **no** |
| 4757,3001,1756 | 2 | 6 | 11 | negative | 15 | 40 | 40 | 7 | 0.008381494084183 | yes | **no** |
| 4757,3001,1756 | 3 | 18 | 31 | negative | 15 | 60 | 60 | 18 | 0.014031967213169 | yes | **no** |
| 4757,3001,1756 | 4 | 54 | 93 | negative | 15 | 122 | 120 | 55 | 0.031187540671920 | yes | **no** |
| 4757,3001,1756 | 5 | 162 | 277 | negative | 15 | 306 | 304 | 162 | 0.083420035982879 | yes | **no** |

All 12 activated cases passed the preregistered assertions; no cases were skipped. **Two positive-high-q-sign cases** passed full-envelope equality, so the selected high-peak argument does not depend on forcing a negative impulse.

Important finite/analytic distinction: these three rows are near-ceiling positive coprime rows, **not** necessarily the asymptotic upper-convergent sequence used to prove DNI-E3. For finite u and k=5 the ramp is proportionately much taller than in the asymptotic fixed-c=eta=1/1000 construction, and the probe deliberately uses a larger density floor(u/200); the 0.229 largest finite loss is not a counterexample to DNI-E3's asymptotic <0.008 bound.

These observations check the exact signed-envelope algebra for specific legal **rational affine** words and do not independently review the analytic proof. Every checked bridge has nonzero distinguished phase `rho%D`; no full-D integral repayment, integer phase consistency, prime-D supply or cycle exclusion is claimed. The first genuinely missing attachment remains the full-D target on the **same** legal bridge.
