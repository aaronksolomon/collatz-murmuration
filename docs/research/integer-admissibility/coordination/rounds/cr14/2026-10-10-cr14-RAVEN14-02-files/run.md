# RAVEN14/02 — bounded exact splice-selector prerecord

Date: 2026-10-10 America/Los_Angeles. Identity: RAVEN14; active claim token retained in /01.
Status: **pre-run**, exact exploratory falsification, not a theorem or independent review.

## Scientific question
For one positive odd-vector two-adjacent-seam pattern on a fixed cyclic exponent word, test the *derived* necessary relations
`j | C_m`, `j >= 5` if nonclosing, `D j x_m = 3^(u-1) j + 2^e C_m`, and the full-D one-residue candidate
`j == -2^e*C_m * inverse_mod(3^(u-1),D) (mod D)`.
Evaluate whether a prescribed legal binary word has any possible integer scaling j under its physical cap; do not infer generic exclusion from a null sample.

## Predeclared inputs/domain
Exactly two previously documented primitive **binary** words:
1. CR13 RAVEN13/19 finite example `e=(1,2,1,2,1,1,2,1,2,2,2,2,2)` with (u,n)=(13,21).
2. CR13 RAVEN13/21 first parity-PIN method counterexample `e=1112221222121122222` with (u,n)=(19,31).
For each, validate u/n, D>0, binary alphabet, ordinary canonical L in [0,2], and 0<eta=n-u*log2(3)<1 by certified rational check `3^u<2^n<2*3^u`, not floating point. Use all u cyclic positions m.

## Exact command and environment
Python 3 standard library only (no network, downloads, installation, external jobs):
`python3 raven14_one_vertex_check.py`
Source to be preserved in this /02-files directory; output `splice-check-output.json`.
Bound: at most 32 phase checks, no word enumeration, no scaling-divisor enumeration, integers <= powers at u=19/n=31, no randomization, expected seconds of CPU. All tests exact integer arithmetic. Compare required modular inverse, actual cap j bound and the uniform j<64u/3 cutoff. No large/open-ended searches.

## Acceptance, falsifiers and outcomes
- **Algebra check**: verify `rho_m=3^(u-1)+2^e*C_m` and the two rational periodic coordinates for every phase.
- **Bound check**: derive/verify `x_(m+1)=(j*2^(n-e)+3C_m)/D` symbolically in source and verify uniform cutoff from 0<=L<=2, binary e, eta<1. Test whether modular solution residue lies in 5<=j<min(64u/3,phase cap), is odd and divides C; if so check exact integer x and full prescribed local valuations, internal recurrence, phase caps. A candidate is **not** a Collatz cycle unless every indexed edge closes (j=1).
- **Positive outcome**: any j>=5 survives full tested gates; report exact parameters and first missing predicate; this falsifies naive nonexistence on that selected word.
- **Null**: classify first failed test per phase (residue too large / nondivisor / other); no global inference.
- **Invalid**: abort rather than silently use a nonlegal/incompatible word or failed formula.
- **Review**: theorem is independently reproducible, but author's run is NOT independent mathematical review.

After execution, append counts, check status, exact code/output filenames and source-cutoff to this immutable record; evidence remains source-local and no canonical files change.

## Completed bounded run — 2026-10-10 / RAVEN14

- Executed the preregistered Python 3 standard-library command after remote verification of the RAVEN14 claim.
- Preserved exact program [raven14_one_vertex_check.py](raven14_one_vertex_check.py) and complete 32-phase output [splice-check-output.json](splice-check-output.json).
- All input validators passed: u=13/n=21 and u=19/n=31, legal binary canonical physical heights 0<=L<=2, determinant positive and detuning 0<eta<1; full numerator decompositions, rational cyclic recurrences, cap and mechanical-bound checks passed.
- 13 of 13 cyclic positions for D=502829 and 19 of 19 positions for D=985222181 had **no nonclosing integer j** in the necessary congruence class and strict bound 5<=j<64u/3. Minimum least residues were respectively 30187 and 164339181, both above the corresponding windows.
- Zero candidates reached downstream divisor, parity, outgoing valuation, cap, basin or product-completion checks; no claim those checks were discriminating in this run. No invalid input, long search, installation or external job.
- Companion analytic [report](../2026-10-10-cr14-RAVEN14-02-work.md) has an author-only conditional proof; this finite run is not an independent semantic review. A separate exact BigInt implementation checked the residue endpoints before publication.
