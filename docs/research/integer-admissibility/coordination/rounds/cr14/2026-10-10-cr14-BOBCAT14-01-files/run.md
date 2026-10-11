# BOBCAT14/01 — preregistered bounded two-seam audit

- Author: BOBCAT14; date 2026-10-10 (America/Los_Angeles); invocation/claim verified on `main` at `e90d0fb44399e90f24ca3837a4f5b40255e63cde`.
- Purpose: falsify or restrict an independent two-cut **exact product-balanced** integer skeleton lemma, compared against AOP-R53/R54 and IAHS-R4. This is a bounded exploratory diagnostic, not a proof of absence or global cycle claim.
- Environment: Python 3 standard library, local ephemeral sandbox; no external programs, packages, network, parallel jobs, or paid calls.
- Command: `python3 two_seam_search.py`. Preserve the executed script in this directory, and append exact totals, examples, falsifiers and result status below.
- Finite domain: `5 <= u <= 9`; each `e_t in {1,2,3}`; `u < n=sum(e) < 2u`, `2**n>3**u`, `gcd(u,n-u)=1`; canonical maximum-walk word `E_t<=floor(t*n/u)` for `0<=t<=u`; each cut `1<=p<u`.
- Exact enumeration: form positive odd block numerators `B_1,B_2` and totals `A,B`; factor `N=2**n * B_1 * B_2` by bounded trial division and enumerate signed divisor pairs `(F,G)` with `FG=N`. Reconstruct start candidates `x_0=(F+3**(u-p)*B_1)/D`, `x_p=(G+3**p*B_2)/D`. If these are positive odd integers, follow exactly `p` and `u-p` accelerated steps and retain only correct `nu2(3x_t+1)=e_t`, all odd selected states `>1`, `3\nmid x_t`, distinct, all indexed non-seam edges true and both seam equations false. Enforce exact product identity arithmetically.
- Resource boundary: at most 9 phases, at most `sum_{u=5}^9 3**u * (u-1)` candidate word-cut pairs before legality filters, at most finitely many divisors of explicit `N` per pair. Cancel if runtime exceeds ~30 seconds; report truncation. No scaling inference.
- Gate ledger: report (1) balance with two broken seams and correct outgoing valuations, (2) distinctness and 3-coprimality, (3) strict phase cap `x_t < 2**(L_t+1)*rho_mech/D`, (4) basin threshold `>2**71` (all sample rows plainly fail). Record first exact witness satisfying each stage or zero, not just aggregate counts. The full word, root, vector and endpoint defect are required for a witness.
- Falsifiers: any two-seam exact-product profile with a nonzero seam establishes that product + all outgoing valuations + `u-2` exact indexed edges does **not** force the last two edges on this finite word; conversely no examples on this finite panel prove no uniform absence. Failure of caps/basin or root endpoint excludes hard-domain promotion. An accidental fully closing profile would be a separate genuine-cycle claim requiring immediate exact verification, not an escape result.

## Outcome (append after execution)

Completed 2026-10-10 after verified prerecord. Python 3 standard library;
the bounded script took 1.03 seconds and **did not truncate**. Exact executed
script: [two_seam_search.py](two_seam_search.py), Git blob
`da6f39473b9d603ead68e72908a630a8d8617f21` (checked against local
`git hash-object`). A normalized JSON transcription of machine output is
[results.json](results.json); normalization changes whitespace only.

| Gate | Finite count |
|---|---:|
| Root-canonical legal words after all row/word filters | 894 |
| Word-cut pairs | 6,661 |
| Signed divisor factor pairs tried | 1,530,746 |
| Positive odd integral block starts | 60 |
| Both block exponent valuations exact | 5 |
| Both intended seams false | 5 |
| Same vector pairwise distinct and 3-coprime | 5 |
| All phase physical caps | **0** |

All five retained controls lie on the small prime-detuning row `(u,n,D)=(5,8,13)`;
they are different word/cut choices, not five independent hard family witnesses.
Example: `e=(1,2,1,2,2)`, `p=2`,
`x=(11,17,299,449,337)`,
`T(x)=(17,13,449,337,253)`:
`13*253=11*299=3289`, three true edges, two broken; full product holds,
`rho-D*x0=176`, and all five states are odd, greater than 1,
3-coprime and pairwise distinct. The word is canonical mechanical,
gap gcd 1, `D=13` prime, `a=1,R=1`. However `U_t=638/13<50` at
every phase, so the large selected states violate caps, and all states
also violate the `>2**71` basin floor. For the other four records see
the result JSON. One matches the preexisting OTTER13/11 §5 witness; the
others are further finite controls, **not** fresh generic obstructions.

The exhaustive claim is only within the preregistered finite alphabet/row/cut
class, conditional on correctness of the published executable. Zero capped
survivors does **not** prove a uniform two-seam cap obstruction, and nonclosing
product-balance controls do not disprove integer-cycle exclusion. Algebraic
classification is separately author-proved by KITE14/02; this run tests,
but cannot independently prove, the theorem. No additional experiment or
resource expansion was performed.
