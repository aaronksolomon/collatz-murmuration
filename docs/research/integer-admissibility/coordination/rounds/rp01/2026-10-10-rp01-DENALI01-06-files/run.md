# DENALI01/06 full-envelope equality probe — preregistered before execution

- **Owner/date:** DENALI01, 2026-10-10 America/Los_Angeles, user-authorized RP01 continued scope.
- **Purpose:** Challenge analytic DNI-E3/06 full signed/valuation envelope equality with *all* nonzero actual canonical q coefficients, including twisted wrap; test the high positive-neighbor coefficient branch absent from 05's first probe. Code/evidence are author checks, not independent semantic review.
- **Status:** Planned; **not yet executed at this prerecord**.
- **Source comparator:** DENALI01/02 DNI-L1, DENALI01/06 DNI-E3, RBN-R11 and IA-R2.26. No new canonical proof claim.

## Predetermined bounded domain and procedure

For u in exactly {1009,2017,3001}, use n=ceil(u*log_2(3)) with 70-digit Python Decimal; skip if gcd(n,u)>1. For k in {2,3,4,5}, take M=2*3^(k-1), T=ceil(M*u/z) and test only if M<z and T<u/2. Construct legal maximal ramp L_t=floor(tz/u) through T, then zero. Protect one high Knight neighbor outside ramp; allow either sign of its associated internal Q coefficient. Greedily place exactly floor(u/200) legal height-two gadgets with consecutive a=11, disjoint temporal supports and protected Knight-neighbor zeros. Compute the full canonical Q (internal differences and twisted wrap), the entire DNI-L1 peak list and its exact backward envelope for all temporal sites.

Assertions/checks (no search beyond the stated rows/k): endpoint zero, legality and gap sum z; correct high q sign and v3=k; at least gadget count distinct v3=1 internal Q coefficients; **full** valuation/sign peak envelope equals actual L coordinatewise; loss bound 2*Lambda*support/u by integer cross-product; full-D divisibility recorded separately, never inferred. On a failure report the exact row,k,first offending coordinate and the falsified implication; do not suppress it.

- **Execution:** one local Python 3 standard-library process, command `python3 rp01_envelope_probe.py`.
- **Limit:** at most 12 attempted (row,k) cases; u<=3001, O(u + u*gadget_count) per case, no long/open-ended searches, no downloads/installations/external compute.
- **Archive:** code, tested rows, activated/skipped cases, counts, first failure or exact passed summaries in this matching files directory.
- **Explicit inferential limit:** These are legal rational affine words and *not* verified full-D admitted integer cycles; even perfect envelope equality would only corroborate the analytic relaxation theorem.

## Completed execution receipt — following preregistration

- **Preregistration:** committed to main first at `c870d6dd7547092d2b0580236799264a4351ca18`.
- **Command executed:** `python3 rp01_envelope_probe.py` on local Python 3.13.5 / Linux 6.18.44 x86_64; exact source subsequently archived at [rp01_envelope_probe.py](rp01_envelope_probe.py), commit `0784ab0ad83030afbbbd683f3e4c7479bc6115e1`.
- **Activation:** 3 rows × 4 heights, all 12 activated; 0 skipped; gadgets 5/10/15.
- **Outcome:** all preregistered exact algebraic assertions passed: legal bridge, nonnegative gaps summing to z, protected high impulse of v3=k with both sign configurations, >=gadget-count distinct v3=1 internal coefficients, full actual Q-derived signed/valuation DNI-L1 envelope `hatL==L` at every site (including wrap), and strict exact-integer rooted-loss bound.
- **Nonzero-phase/full-D:** `rho % D != 0` in **all 12** finite cases. Thus no exact integral orbit/cycle is exhibited; the research result remains a narrow legal/rational relaxation.
- **All case outputs:** [results.md](results.md), commit `a07790e60866e4b54e3dabb494b47e915eb1878d`. No out-of-scope expanded experiment, external compute, package installation or background job.
- **First failure/falsifier:** none within tested algebraic implications; every example fails the full-D integrality gate, which is separately recorded as an essential missing premise. This does not establish general arithmetic nonattainment.
