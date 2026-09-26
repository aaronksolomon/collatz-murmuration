# RABT3/01 bounded verification record

Preregistered: 2026-09-25T22:27:00-07:00 (America/Los_Angeles); before research execution.
Owner: RABT3; contribution ../2026-09-25-cr05-RABT3-01-work.md.

## Domain, predicates and limits

1. Check the FOX2 short-gap and RABT3 exceptional-gap rational generating functions against direct enumeration of ALL binary height words with q=0,...,16 edges. No mechanical or arithmetic admissibility is inferred from this language check.
2. Check both cyclic incidence identities on ALL binary cycles of u=1,...,11 sites and every 1<=q<u, including wrapping and one-rise cycles.
3. Check the auxiliary-anchor/conservative-rank inequality on ALL binary legal bridges with L0=L1=0 on core rows 3<=u<=14, u<n<2u, gcd(n,u)=1 and 2^n-3^u>1. No R1 witness or genuine zero is asserted; these are geometric controls.
4. Check all displayed rational constants exactly. Decimal density constants are descriptive only.

Environment: Python 3.13.5, standard library only. No installation, network, external jobs, paid calls or expansion beyond these numeric limits.
Command, from this directory: python code/check_renewal.py > outcomes/verification.json
Timeout: 45 seconds; no automatic resource expansion or repeat search. Program prints one final JSON after all assertions; failures abort without a success certificate.
Checkpoints: deterministic subtest counters in final JSON; compact run, no resumable long search.
Intended evidence: exact code, terminal counts, rational comparisons, SHA-256 of compact enumerated summaries. This verifies finite cases, not a substitute for the analytic proofs or an independent review of RABT3's extension.

## Outcome

Pending execution at this preregistration.
