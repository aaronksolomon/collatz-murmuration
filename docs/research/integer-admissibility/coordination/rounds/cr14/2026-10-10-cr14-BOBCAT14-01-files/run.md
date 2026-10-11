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

Not yet run.
