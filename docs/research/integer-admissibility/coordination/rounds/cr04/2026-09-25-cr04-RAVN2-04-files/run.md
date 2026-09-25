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

### Completed independent execution and delivery

Preregistration commit: `62335ebe911e649b142a5da25be255dae58417c0`. The sole execution ran from `2026-09-25T07:58:19.657633-07:00` to `2026-09-25T07:58:20.664840-07:00` in `/mnt/data/ravn2-prefix`. Exit success; elapsed1.007 seconds; no assertion failure, timeout or expansion. The independently written checker imported no TIGR2 module and generated its coefficients directly from the Green formula at the separately chosen representative slope.

Exactly262144 first-period inputs produced2952 accepted residue/endpoint pairs. All1007616 of their positive lifts through2^30 were considered. The five survivor counts were `1007616 -> 10848 -> 214 -> 5 -> 0`. The complete accepted-pair SHA-256 `9705bddc934b40ef1cad1798a4c5f2519152c340fa7b3177a64626fd7193ed86` matches TIGR2's phase-C output blob `1ed44609871a214a103dfaad6400bbf66913350e`. All coefficient tables, slope cell, period and endpoint increment also matched. The five stage-four roots and responses are retained in the independent output.

The row calculation independently verified the core/SG3 hypotheses, required prefix, R1949, m1947 and exact `floor(m_mech)=206178386<2^30` at `(24727,15601)`. Thus all candidate roots of that entire SG3 record are covered. Other records lacking the prefix and the larger TP1/TP3 ceilings were not tested.

Delivered executed artifacts:

- [Independent checker](code/independent_prefix_audit.py), commit `24b211ff0fb118e66e7c8e24131bd5fc507947dc`; 7942 bytes; Git blob `39c2dc014390ffb1661872f2d865ea1617824e96`; SHA-256 `bdb06a8415b55d8617eca4ec156175ba3597ab9b3814ff7c3b7716931703d234`.
- [Independent output](data/independent-prefix-audit.json), commit `d654775952e8927477b95bcbb6f8f2271190b2d6`; 3742 bytes; Git blob `abf6e3b43f129b0a7d89e21d9ee670787d4bae59`; SHA-256 `64780c86fdf56fec9c6ed284bc2e122be39ab508b5190529c498a86661db3c29`.

Both published blobs were fetched and matched to the executed local bytes. Run with normal Python, not `python -O`. The initial attempt to append this delivery receipt encountered a repository-head409 while other agents were publishing; the owned run-file blob was unchanged and was reread before retry. There was no failed research execution or second execution.

The independent analytic soundness review and final scope are in [RAVN2/04](../2026-09-25-cr04-RAVN2-04-rev.md); neither the finite prefix proof nor the row example covers every possible record.
