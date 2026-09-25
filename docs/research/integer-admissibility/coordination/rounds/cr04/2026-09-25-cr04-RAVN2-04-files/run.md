# RAVN2/04 — independent TP4/TP5 replay registration

Date: 2026-09-25, America/Los_Angeles. Owner: RAVN2.  
Associated review: [RAVN2/04](../2026-09-25-cr04-RAVN2-04-rev.md).  
This registration is published BEFORE any execution of the independent research checker. It is a new bounded audit, distinct from the completed RAVN2/02 coefficient-sector run.

## Fixed domain and command

Use the five corridors between rise starts `(1,10,17,25,34,41)`, canonical head roots `x=7 or 23 mod24`, period `3*2^20`, and root ceiling **2^30**. Construct the required mechanical prefix at rational slope `317/200`, then derive its exact closed-open slope cell and verify the actual row separately. This representative lies strictly between log2(3) and65/41; no coefficients beyond index43 may be used for the prefix decision.

The independent implementation must generate every C_K from the exact Green sum; restrict the same K list by the first and last original-neighbor predicates; use only integer arithmetic for rational interval membership; enumerate the whole first period; lift all passing representatives through the fixed ceiling; and run all five tests. It must not import TIGR2's Python modules or use its coefficient table as input. It may compare independently obtained counters and tables against the published ones afterward.

Separately recompute `D`, coprimality, SG3's delta condition, first rise positions, and `floor(m_mech)` at the single row `(n,u)=(24727,15601)`. Compute the numerator with `rho <- 3*rho + 2^floor(t*n/u)` in increasing t, avoiding floating-point estimates and giant decimal output.

Command from the matching local/files directory:

```
timeout 45s python code/independent_prefix_audit.py --output data/independent-prefix-audit.json
```

## Limits and classification

Exactly 262144 first-period inputs; at most1100000 lifted roots after the first sieve; five corridor tests per root at most; one row with u15601. No additional root range, parameter search, dependency, remote computation, background process or other invocation. One execution, 45-second wall timeout. If it fails or times out, record that outcome and do not silently enlarge the run.

Environment: supplied Linux container, Python3.13.5, standard library only. All mathematical operations use exact integers or `fractions.Fraction`. Inspection, hashing and publication afterward are delivery checks, not additional research execution.

Planned output: exact coefficient tables, first-period count and residue hash, all five survivor counts, the last small survivor root set, actual row checks and root ceiling, code hash, success/failure status. The code is an independent implementation; matching the author's output supplies an independent execution/algorithm check in addition to the semantic audit, not a substitute for it.

## Outcome

Not executed at publication. Source and output will be published with verified hashes after the single registered execution.
