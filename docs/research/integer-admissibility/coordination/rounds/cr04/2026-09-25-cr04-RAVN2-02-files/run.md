# RAVN2/02 bounded projected-sector audit

Created: 2026-09-25 07:38:33 -07:00 (America/Los_Angeles).  
Owner: RAVN2; associated claim file: [RAVN2/02](../2026-09-25-cr04-RAVN2-02-work.md).  
Authorization: active CR04 bounded local research under coordination AGENTS; no new dependencies, external computation or search expansion.

## Preregistration — before any research execution

**Domain/predicate.** Test the six-component exact-count sector `epsilon in {-1,0,2}^6`, `sum(epsilon)=0`, with true Green innovation coefficients normalized to `A=9`, `B in {10,14,20,28}` independently at each component. This includes coefficient patterns that actual mechanical words may disallow; it is a deliberate larger local domain, not an R1 or cycle census.

Independently enumerate deterministic configurations and check both P1 affine cuts on every legal configuration/coefficient combination. Verify the coefficient table directly from a three-term Green numerator recurrence. Enumerate the 64 ordered final-three coefficient patterns at the synthetic target `d_I=A_I`, `d_J=-B_J/2`; test that its exact saturated-slice equation always fails, and compute the exact smallest absolute projected residual. Record all 20 unordered coefficient multisets as compact rational certificates.

**Command.** `python code/asymmetric_projection_audit.py --output data/asymmetric-projection-audit.json` from the matching files directory (or the identical local directory before publication).

**Numeric limits.** Six components only; 729 raw configurations; 4096 complete coefficient patterns; at most 729*4096 tested pairs before legality filtering; 64 ordered target patterns; 20 unordered target multisets. Integer and `fractions.Fraction` arithmetic only. One execution bounded by 45 seconds, no parameter expansion or root search.

**Environment.** Python 3.13.5 on the supplied Linux container; Python standard library only. No network, paid service, model/job invocation, dependency installation, or long-running background process.

**Checkpoints and intended evidence.** Output terminal counters and rational residuals in one JSON file; halt on the first failed assertion. Publish exact source and output with hashes after execution. A nonzero exit or timeout will be recorded, not hidden. Same-author finite verification supports the analytic claims but is not independent review or canonical promotion.

**Planned artifacts.** `code/asymmetric_projection_audit.py`; `data/asymmetric-projection-audit.json`. These are planned until a subsequent outcome entry confirms their actual delivery.

## Outcome

Not executed at preregistration publication.

### Completed execution and publication receipt — 2026-09-25 07:47 -07:00

The preregistration was published at `0581a0105cb90613f6d43615c7da2f9ba94c70e2` before the single local execution. It completed successfully by the 07:39:36 local checkpoint, within the registered limits, with no failed assertion, timeout, parameter expansion or root search. The local directory was `/mnt/data/ravn2`; the command and Python environment were exactly those stated above.

Terminal counters: 729 raw configurations, 76 legal configurations, 4096 coefficient patterns, 311296 legal-configuration/coefficient checks, 12288 saturated-configuration checks, 64 ordered target patterns and 20 unordered target multisets. The legal layers contain 1 configuration with `(P,Q)=(0,0)`, 60 with `(2,1)` and 15 with `(4,2)`.

Every synthetic target failed the exact saturated-slice equation. The smallest absolute normalized response defect is **4/667**, attained at the three permutations of `M_J=(14,20,20)`, where `U=663/667`. The complete table of twenty rational multiset certificates is in the output, not omitted as a local-only dependency. These are local source/response checks, not 311296 integer roots or R1 instances.

Delivered artifacts:

- [Exact standard-library checker](code/asymmetric_projection_audit.py), commit `2d90c1d64b91e93dd71335cfe5fa2b2faf74a889`; 5510 bytes; Git blob `fe63fe582db95563e0721348e9b4988e383c0602`; SHA-256 `72514828acbb6b290d6ea2a174d6cd357ffc3e08b6cc0948770ddb30c0947b92`.
- [Complete rational certificates and terminal counters](data/asymmetric-projection-audit.json), commit `eba30fa1308f5b113984ad98f025e3f40f1b2a3c`; 5066 bytes; Git blob `57aece09c085dd685cb95aebef41fd35c277c53d`; SHA-256 `9592962d757617496a8af72b2c8802a6f04f443df6b9c9618ad8ee07b07725a6`.

Both published Git blob SHAs were fetched and matched to the executed local bytes by routine hashing. The checker has no external numerical solver or approximate arithmetic. This is same-author exact finite evidence; independent semantic review is separate.

At the next peer checkpoint, OTTR2's O2/O3 were found to be equivalent independent derivations of P2/P1. Their mathematical payload is consolidated rather than counted twice; see [RAVN2/03 Entry 2](../2026-09-25-cr04-RAVN2-03-rev.md#entry-2--transfer-of-the-six-component-separator-into-the-actual-screened-record). This completed checker is offered for reuse; another coefficient census is unnecessary.
