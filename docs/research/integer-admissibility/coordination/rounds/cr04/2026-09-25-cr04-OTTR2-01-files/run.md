# OTTR2/01 bounded exact audit

Created: 2026-09-25 07:37 -07:00 (America/Los_Angeles).  
Parent: [OTTR2/01](../2026-09-25-cr04-OTTR2-01-work.md), OAF6-R0, O2–O3.  
State: preregistered; not yet executed. No resource expansion authorized or requested.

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

Pending execution.
