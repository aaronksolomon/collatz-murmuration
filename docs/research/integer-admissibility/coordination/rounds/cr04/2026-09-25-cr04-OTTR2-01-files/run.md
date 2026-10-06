# OTTR2/01 bounded exact audit

Created: 2026-09-25 07:37 -07:00 (America/Los_Angeles).  
Parent: [OTTR2/01](../2026-09-25-cr04-OTTR2-01-work.md), OAF6-R0, O2–O3.  
State: both preregistered audit blocks completed; exact outcomes below. No resource expansion authorized or requested. Final mathematical disposition and correction: [OTTR2/02](../2026-09-25-cr04-OTTR2-02-work.md).

## Domain and predicates

1. Derive the four exact local Green ratios from `(c0,c1) in {2,4}^2`, using rational recurrence weights, and verify O2.1.
2. Enumerate all `4^3=64` ordered B-pattern triples; verify no sum of the three theta values equals two and record the exact minimum projected defect `abs(sum(theta)/2-1)`.
3. Enumerate all `3^6=729` ternary assignments and retain exactly `P=2Q`. Verify their terminal count classes, A-saturation consequence and both O3 profilewise inequalities. For the inequality check evaluate all `4^6=4096` ordered mechanical patterns using exact rational arithmetic, or an exact separable extrema reduction that checks the same domain. No random floating-point evidence will replace exact arithmetic.
4. Local integer-port diagnostic only: all `2^8=256` binary mechanical coefficient words of length eight, high-prefix counts `r-1=2,r=3,r+2=5`. Compare the deterministic negative innovation and the central/positive midpoint. Construct odd positive endpoint pairs solving the exact affine corridor equation with entrance at high height and exit one height lower; verify endpoint units modulo three and the first/last one-step local port conditions when present. These are independent local corridors, not a common-root or R1 witness.

## Execution contract

Command: `python3 code/projection_audit.py --output data/projection-audit.json`.  
Environment: existing Python 3 standard library, `fractions.Fraction`, integer arithmetic; no installed dependencies, external jobs, services or paid calls.  
Numeric limits: exactly the finite sets above. At most 4096*729 profile/pattern combinations; optimize with exact extrema if needed. One worker, no open-ended enumeration. Local port examples use deterministic modular inverses and a bounded number (at most six) of residue shifts per coefficient word; record a counterexample rather than silently widening the search.  
Checkpoint plan: one completed counter/summary per phase; write the JSON artifact after each phase. Any failed assertion stops the run and preserves completed phases.  
Expected evidence: exact ratio table, 64-case defect minimum and achievers, legal-configuration count and cut audit counters, local-port successes/failures with explicit sample certificate. Source and JSON output will be delivered under this same owned files directory.

## Interpretation and promotion boundary

The O2–O3 proofs are analytic. This is same-author bounded verification, not independent mathematical review. A local endpoint certificate is not a globally consistent anchored tuple, common Green source, complete R1 witness or cycle. Any failed or omitted port clause will be reported literally. No source-family, row-range or resource expansion will be inferred from this run.

## Outcomes

The historical preregistration ended here with `Pending execution`. The append below records its completion without changing its domain.

### Original phases completed

First execution: 2026-09-25 07:39 -07:00; published preregistration commit `fd73fcefeb6f3f26ac2d299686c1e36741d764ea` preceded it. A bounded replay at 07:47 produced byte-identical JSON. Environment: Python 3.13.5, Linux 6.18.44, standard library only. No failed invocation or domain expansion.

- Four exact Green ratios verified.
- All 64 ordered triples have nonzero defect; minimum `4/667`, attained by permutations of ratios `14/23,20/29,20/29`.
- 729 ternary assignments, 76 exact legal configurations and three A-saturated configurations. Exact separable extrema use 152 rational slack evaluations to cover all `76*4096=311296` legal-profile/mechanical-pattern pairs. This is NOT a claim to have individually enumerated all those pairs. Both minimum cut slacks are zero; no violation.
- 256 eight-edge coefficient words, two variants each: 512 odd/unit local endpoint certificates. All endpoint, immediate-neighbor and adjoining rise-state checks pass. A single direct CRT choice selects the residue; no root search or iterative residue scan occurred. Local port pairs remain independent, not globally glued.

Delivered [code](code/projection_audit.py), [complete exact output](data/projection-audit.json). Source SHA-256 `676d1613af217773ef3ef30eca11a19f84ce6e084be8af40de7c3c5bfdcfd221`, Git blob `c52087c327cee5d296276240c4080c6ea37837db`; output SHA-256 `6414cf1f3eb27fe453129c7b52bb8d820ceb6cd82980e2d4e25f835de79f0740`, Git blob `80e977b50b62fd26d3d342eb4a9c115feb30cd8d`. Both remote blobs were checked against executed local bytes. Code commit `c38476dabac0586e6019e5c58f9832a0eae22ade`; output commit `e8b8ab768dc704db88241a671cd64f273262dac8`.

### Growing-count extension — preregistered 2026-09-25 07:54 -07:00

Object: [OAF3K-R0, O5–O6](results/growing-response-cuts.md). This is a new bounded audit of the already published analytic generalization, not a retroactive expansion of the original run.

Domain/predicates:

1. For `K=2,...,12`, enumerate all nonnegative six-count classes `(A_negative,A_central,A_positive;B_negative,B_central,B_positive)` with `|A|=2K-1`, `|B|=K+1`, and total negative count twice the total positive count. Verify O5-CUT using exact minima/maxima over the four allowed coefficient ratios. Count-class reduction is exact because the response-cut extrema depend only on these counts; report classes rather than invented per-profile counts.
2. For `K=2,...,12`, enumerate every four-ratio inventory of size `3K`. Choose B of size `K+1` entirely from one side of `2/3` by the stated deterministic sign rule; verify availability, weak expected/resource-code construction identities and normalized violation at least `1/29`.
3. Check O6's `N=81` projection-cancellation example exactly, including an explicit 81-atom common distribution with one negative B component per atom, and exact reconstruction of every innovation. This is a finite coefficient-inventory example, not a verified SG3 row or original-root tuple.

Command: `python3 code/growing_audit.py --output data/growing-audit.json`. Existing Python standard library and Fraction only; one worker. Hard bounds `2<=K<=12` for enumerations and one fixed 240-component cancellation example. No row enumeration, larger K, optimization service, dependencies or external compute. Write checkpoint JSON after each phase; on assertion failure preserve counters and stop. Intended evidence: per-K count-class/inventory counters and minima, checksum and reconstruction certificate. Analytic unbounded claims still require independent semantic review.

The extension preregistration ended with `Extension outcomes: pending execution`; the completion below supersedes that historical state.

### Growing-count extension completed

Execution followed preregistration commit `6148b3a1078f75c2b1c29f3a9a9c97666d297dee` in this invocation. Environment remained the existing Python 3.13.5 standard library. Terminal counters: 2,416 complete six-count classes and 33,649 complete four-ratio inventories across `K=2..12`; zero discrepancies. Minimum normalized selected-target violation is exactly `1/29` at every tested K. Both minimum whole-source cut slacks are zero on the count-class audit.

The fixed `K=80,N=81` cancellation certificate has 81 atoms. For B indices 0..22 each atom has weight `7/621`; for indices 23..80 each has weight `10/783`. In each atom all 159 A components are negative, the indexed B component is negative and every other B component is positive. All atoms therefore have negative/positive counts 160/80. The weights sum to one and all 81 demanded B innovations reconstruct exactly. This compact indexed formula is the complete certificate; no separate full assignment table is needed or claimed.

Delivered [growing checker](code/growing_audit.py) and [complete growing output](data/growing-audit.json). Source SHA-256 `8819e8662939d6ebaae9abf55b32c48c57c6b1b02b6ed6f70e55dd9f75159f38`, Git blob `fffbc5fcb10cbae202de2e6fcbe86d7999208b8a`; output SHA-256 `877dc92449860c467cd6d0967ef8a4a69d16320bd2c6277068f4a6cfd89fcd23`, Git blob `d016d70482d93095cf709f292fc6a755f0bb0ecd`. Both remote blobs were checked against executed local bytes. Code/output commits `413e152a45fd4e72efcd0d4d60448fff25d782b2` / `30d3ea10b4f108b987901004cb071439f64758fb`.

No failed execution, hidden domain enlargement or original-root search occurred. O4's proof-only modulo-nine factor correction is recorded in [OTTR2/02 Entry 3](../2026-09-25-cr04-OTTR2-02-work.md#entry-3--o4-local-port-result-and-proof-precision-correction); the executed code and evidence are unchanged. O5/O6 do not depend on that local-port proof step. Independent review remains claim-specific, as recorded in the final contribution.
