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
