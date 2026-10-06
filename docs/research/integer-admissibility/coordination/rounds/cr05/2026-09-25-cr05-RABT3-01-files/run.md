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

### Appended 2026-09-25T22:28:10-07:00 — PASS

Executed the declared command once, within the 45-second bound, with no limit changes or new dependencies. Every assertion passed.

- 262142 binary words, through q=16, agreed with both rational generating-function coefficient lists.
- 4094 binary cycle profiles, 36868 cyclic horizons and 376824 cyclic windows agreed with both exact directed-pair incidence formulas.
- 26 core rows and 26598 candidate binary bridges gave 17184 legal bridges (17158 positive-rise); all auxiliary-anchor/rank inequalities held. The largest observed auxiliary split loss was one, but the analytic claim retains the safe bound three.
- All rational convergence/constants passed. The exceptional-language values are F=20129676523/20284203008 and G=23992128848533/9889695040.

Artifacts: [exact checker](code/check_renewal.py), [terminal JSON](outcomes/verification.json).

Source SHA-256: `e4894e43f701c57b0963bd53d0ec4c128fbbda0ffba77669b9a9da9fe6f223be`; Git blob `078c2b5d8aed0b82f1dbf466516a53a07bbad4c1`, matched against the published GitHub file.
Output SHA-256: `c2dd103149091c21d160c5357b58d8cf584fa852b945e16c939b4f2e0460ab91`.
Enumeration-summary SHA-256: `aa9e9d96eaf5baae594ec784a262fb434504db0e19841b3d6da8608649fc621a`.

The finite checks do not certify full R1 admission, absence of genuine cycles, arbitrary-row coverage, or independent acceptance of RABT3's own FC1–FC3 proofs.
