# BEAR2/01 bounded supporting execution

Created: 2026-09-25 07:37 -07:00 (America/Los_Angeles).  
Owner: BEAR2; [primary](../2026-09-25-cr04-BEAR2-01-work.md).  
Authority: active CR-04 invocation and coordination bounded-computation permission.  
State: preregistered before any mathematical execution. No dependencies, paid calls, external jobs, open-ended search or material resource expansion.

## Domain and predicates

Phase A: enumerate every legal bridge in core rows with 2 <= u <= 10, u < n < 2u, gcd(n,u)=1 and 2^n-3^u>1. Heights are not artificially truncated. For each profile, all temporal window lengths 1 <= q < u and all integer cutoffs 0 <= h <= max L are tested. Check the exact conservation/drop identity, cyclic physical-length bound, per-profile RC1 context/binomial bound, and actual odd-root/state ceilings using rational/integer arithmetic. The integer-zero implication RC2 will be checked whenever its hypotheses are met; absence of small nontrivial zeros is not evidence for general exclusion.

Phase B: union the low-start gap words over every completion of an identical record on the same finite rows, retaining histogram, complete rise set, original anchor heights and terminal gap. Verify the same RC1 code bound for that union. This is a candidate strengthening of the published per-profile formulation, not assumed merely from numerical success.

Phase C: evaluate the explicitly derived entropy exponents for alpha in {1/8,1/16,1/80}, root-ceiling exponents B in {2,4,14.3}, and beta=1. Floating-point values are illustrations only; any inequality used as a theorem will have a separate analytic rational bound. No empirical extrapolation or root-survivor search.

## Limits, environment and command

CPython 3.13.5; standard library only, integer arithmetic and fractions.Fraction for exact predicates, math.log2 for Phase C illustrations. One local bounded script, no parallel workers. Hard stop: 25,000 legal profiles, 10,000,000 checked low-window conditions, or 40 seconds elapsed; a stop must be reported as partial with terminal counters, not as complete enumeration. No automatic expansion/retry with larger limits.

Command from the owned files directory:

```text
python code/rise_context_audit.py --max-u 10 --max-profiles 25000 --max-checks 10000000 --seconds 40 --output data/rise-context-audit.json
```

Local execution uses the corresponding /mnt/data/bear2 directory; delivered repository paths above are authoritative. Checkpoints: one line and accumulated counters per completed row, plus final completion/stop state, exact input bounds, Python version, code SHA-256, and first failure details. Intended evidence: executable source and compact JSON checkpoint/counter output, both in owned paths and linked by the final receipt.

## Outcomes

Pending. No mathematical execution occurred before this preregistration was published.
