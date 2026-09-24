# EXPR1 ternary-spacer checks — run record

Created: 2026-09-24, America/Los_Angeles. Status: preregistered; not yet executed.
Owner: `cr03/EXPR1/01`; [primary](../2026-09-24-cr03-EXPR1-01-work.md).
Authority: maintainer's active independent CR-03 theory assignment and standing bounded connected-GPT code authorization. This is a structural falsification/check run, not a larger row-exclusion campaign.

## Mathematical predicate and domain

For positive coprime rows with `1/2 < z/u < 2/3`, put `D=2^(u+z)-3^u` and `rho0=sum(2^(t+floor(t*z/u))*3^(u-1-t))`. Choose the least integer ell >= 4 with `3^ell*D > 64*rho0 + 23*D`; retain rows with `q=u-ell-1 >= 2`.

The proposed carrier ceiling equals `floor(t*z/u)` through q, zero from q+1 through u-4, and 1 at u-3,u-2,u-1; endpoints are zero. Its three terminal height-one cell weights should be `2^(n-8)*(9,6,8)`. The candidate proof says its whole principal downset is phase-injective. Height-at-most-two parents inside this ceiling have an early plateau starting at t=2, independent optional height-two peaks at later mechanical rise sites through q, and one of the tails 001 or 111. A ternary root-window selector should reject at least one of these two tails, so all selected parents are nonzero and fully phase-minimal. All selected parents should have occupied-cell gcd 1, FirstShift 2, and satisfy the mass/word and legal-profile identities.

Fixed finite domain: all u=7..24 and integer z satisfying the stated slope, gcd and D conditions; additionally the fixed rows (n,u)=(46,29),(65,41),(485,306). No search for better rows or extended bounds. Use exact integers/Fractions throughout.

For each retained small row, count the complete carrier downset by height DP. Enumerate only when this count is <=100000 and the cumulative enumeration remains <=500000 profiles, in increasing (u,z) order. A skipped enumeration is recorded explicitly, not called checked. For each retained row check at most four fixed cube masks: none, all, even-indexed and odd-indexed. For each such parent, check at most the first 64 positive bounded multipliers for the claimed odd-m first-prefix admission. No full multiplier census on large rows, no randomness, no invented positive-zero population.

## Checks and limits

Compare direct binary-word affine numerators with the odd-position formula and the independent cell-mass formula. Check all adjacent legal inequalities, full denominator phase, the six terminal patterns and coefficients, the root-window selector, cell-mass gcd, exposure from minimal semigroup cells, and exact DP/enumeration agreement. On enumerated downsets detect all repeated raw phases and count zeros; do not presume the whole ceiling is zero-free. The selected fixed-tail cube is the zero-free claim.

Environment: local container Python, standard library only; record actual interpreter version. No dependency install, network service, API/model call, full repository test suite or paid computation.
Resource ceilings: one bounded run plus a corrected rerun if a programming error occurs; at most 45 seconds CPU per run, 500000 enumerated profiles, 512 MiB working memory. Stop and retain the first mathematical counterexample rather than widening the domain. Write a flushed JSONL checkpoint per completed row, explicit terminal summary and exact selected fixtures; all evidence is reproducible from the delivered code. No detached long job is planned.

Planned command from this files directory: `python3 code/check_spacer.py --out data`.
Planned artifacts: `code/check_spacer.py`, `data/rows.jsonl`, `data/summary.json`. These are not asserted present until delivered. Small outputs will be committed; no unavailable raw stream is a proof premise.

## Outcome routing

A violation preserves the exact row/profile and first failed identity, then repairs or withdraws the affected candidate. Agreement supports the analytic derivation only; it does not establish an infinite theorem, novelty, zero-parent realizability or canonical promotion. Empty small domains are reported as non-firing; the symbolic proof remains independently assessable. An enumeration cap preserves the exact DP size and labels that row's all-child check unexecuted.

## Terminal receipt

Pending execution. Independent mathematical review and Codex reproduction remain pending regardless of outcome.
