# DENALI01 bounded probe outcomes — exact inputs and archived summaries

Both runs occurred **after** their respective preregistration entries in [run.md](run.md) were published. Sources: [original probe](rp01_dense_nonunit_probe.py) and [exact variant builder](create_gadget_variant.py). The second executable is created using the builder and the first source in this folder.

Environment: Python 3.13.5, Linux 6.18.44 x86_64, Python standard library Decimal (70 digits for input selection), Fraction and exact integer arithmetic. No installations, external compute or new dependencies.

## Run 1 — upper continued-fraction convergent, three k values

The declared convergent scan found exactly one upper convergent in 100 <= u <= 5000: n=485,u=306,z=179, so there were three activated k checks. The floor(u/1000) gadget selector equals zero here; this run does **not** test distributed nonunit gadgets.

| n,u,z | k | M | T | inverse distance | gadgets | support | nonunit coefficients (actual) | max gap | rooted loss / mechanical numerator | preregistered upper bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 485,306,179 | 1 | 2 | 4 | 53 | 0 | 3 | 2 | 2 | 0.006030598123712284 | 0.039255794580251442 |
| 485,306,179 | 2 | 6 | 11 | 53 | 0 | 10 | 10 | 7 | 0.026587881653082778 | 0.130852648600838140 |
| 485,306,179 | 3 | 18 | 31 | 53 | 0 | 30 | 30 | 18 | 0.092865382674885121 | 0.392557945802514419 |

All passed exact legal gap sum, all nonnegative step constraints, protected internal high-q valuation equal to k, the strict rooted-loss bound and exact rational odd-phase recurrence closure back to x0=rho/D (306 rational steps). Every checked D divides rho test was false.

## Run 2 — coprime near-ceiling rows with distributed height-two gadgets

These rows are **not claimed to be upper convergents**. Chosen via n=ceil(u*log_2 3) on u=1009,2017,3001, filtered by gcd(n,u)=1. A distinct preregistration specified target floor(u/200) gadgets and the same legal/valuation/cost checks. No full rational recurrence check was required for u>500 (source reports rational_closed_exact=false), so that condition is analytically derived rather than experimentally certified here.

| n,u,z | k | M | T | inverse distance | gadgets | support | nonunit coefficients (actual) | max gap | rooted loss / mechanical numerator | preregistered upper bound |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1600,1009,591 | 1 | 2 | 4 | 70 | 5 | 13 | 12 | 2 | 0.006915950101371290 | 0.088056055587893105 |
| 1600,1009,591 | 2 | 6 | 11 | 70 | 5 | 20 | 20 | 7 | 0.011695318293496681 | 0.135470854750604777 |
| 1600,1009,591 | 3 | 18 | 31 | 70 | 5 | 40 | 40 | 18 | 0.027003785274836295 | 0.270941709501209554 |
| 3197,2017,1180 | 1 | 2 | 4 | 935 | 10 | 23 | 22 | 2 | 0.007870569068539265 | 0.049935257912433031 |
| 3197,2017,1180 | 2 | 6 | 11 | 935 | 10 | 30 | 30 | 7 | 0.010842456082533077 | 0.065132945103173519 |
| 3197,2017,1180 | 3 | 18 | 31 | 935 | 10 | 50 | 50 | 18 | 0.020485889836898015 | 0.108554908505289198 |
| 4757,3001,1756 | 1 | 2 | 4 | 323 | 15 | 33 | 32 | 2 | 0.006628900838769140 | 0.063403304833170741 |
| 4757,3001,1756 | 2 | 6 | 11 | 323 | 15 | 40 | 40 | 7 | 0.008381494084183178 | 0.076852490706873626 |
| 4757,3001,1756 | 3 | 18 | 31 | 323 | 15 | 60 | 60 | 18 | 0.014031967213169126 | 0.115278736060310438 |

All nine checks passed. Every checked D divides rho test was false. The tested bound is the declared conservative 4*Lambda*support/u (the analytic successor DENALI01/05 also gives the stronger 2*Lambda*support/u using a sharper omega upper bound).

## Evidence limitation and falsifiers

- These twelve checks are **finite corroboration** only, never a proof of the infinite family, an integer admissible bridge, or a primality supply. In every checked case, full-D integrality failed.
- The first run did not exercise gadget compatibility. That nonactivation was preserved and separately preregistered before the second run.
- The source raises an AssertionError at the first failure of legality, protected valuation, generator cardinality, exact rooted-cost bound or (where in scope) rational recurrence closure.
- The mathematical proof in [DENALI01/05](../2026-10-10-rp01-DENALI01-05-work.md) independently establishes the asymptotic result and retains full-D repayment as its exact missing attachment.
