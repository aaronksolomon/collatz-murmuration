# EXPR1 ternary-spacer checks — run record

Created: 2026-09-24, America/Los_Angeles. Status: completed; original preregistration and terminal receipt below.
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

Preregistered command from this files directory: `python3 code/check_spacer.py --out data`.
Preregistered artifacts: `code/check_spacer.py`, `data/rows.jsonl`, `data/summary.json`. At registration these were not yet present; all are now delivered. A flushed stdout/stderr stream is additionally retained as `data/progress.log`.

## Outcome routing

A violation preserves the exact row/profile and first failed identity, then repairs or withdraws the affected candidate. Agreement supports the analytic derivation only; it does not establish an infinite theorem, novelty, zero-parent realizability or canonical promotion. Empty small domains are reported as non-firing; the symbolic proof remains independently assessable. An enumeration cap preserves the exact DP size and labels that row's all-child check unexecuted.

## Terminal receipt — 2026-09-24

**Completed, no rerun.** Exact command: `python3 code/check_spacer.py --out data > data/progress.log 2>&1`, executed in the matching local artifact directory using CPython 3.13.5, standard library only. Recorded elapsed wall time: 0.443623 seconds; exit code 0. No mathematical or programming failure was encountered. Resource limits were set in the executable; there was no domain expansion, extra model call or paid service.

The 16 prescribed row candidates contain 15 with an admissible cutoff; (n,u)=(13,8) has q=1 and is explicitly non-firing. Seven complete small downsets were enumerated, with counts 42, 114, 594, 510, 10608, 9420 and 62298, totaling **83586 profiles**. Their phase maps had zero collisions; their independently counted DP cardinalities agree. The other eight retained rows received only the declared symbolic/fixture checks, not an all-child enumeration. Fifty-eight distinct fixed-mask parent fixtures passed. Some small fixtures have M=0; no exposure conclusion is inferred for them. All selected fixture tails happened to be 001; the analytic two-tail selector is not inferred from this finite observation.

Two material controls: on (65,41), ell=10, q=30 and the certified cube dimension is 16; the four checked masks have M=76,87,87,99. On (485,306), ell=14, q=291 and dimension 169; the four masks have M=8543,9953,9966,11376. These large cubes were **not** enumerated. The infinite family and full minimality claims depend on the analytic proof, not these checks.

### Delivered evidence

- [Exact executable](code/check_spacer.py): SHA-256 `837c698bda097fe2b8dccf2904eb9caf3cb2c9a9c4591f7812026b5394cba019`; Git blob `ab69760161349b83b02d83dfecbce3ebfc112675`.
- [Complete per-row receipts and exact fixtures](data/rows.jsonl): SHA-256 `8f0d62a58d2fbfed9a18f09dccff855a934d1630bf07b7f7981b7b8896888471`; Git blob `2d6a092029203ad2bc17ec58ebdb88df1afc08b3`.
- [Terminal summary](data/summary.json): SHA-256 `03bea538c2a012f380384f970642cda16b40383611bcabc190b9ab29f962f4e9`.
- [Progress stream](data/progress.log). No unavailable local stream is a proof premise.

The code and per-row receipt blobs were read back from GitHub and matched to the locally executed bytes. Reproduction writes deterministic `rows.jsonl`; elapsed time in `summary.json` and the final progress line will vary. The per-profile enumeration is summarized by deterministic SHA-256 accumulators and recreated by the executable; it is not a separately saved 83586-row dataset.

### Source identity and review boundary

Initial source baseline: `1d25b163a6a8ba41e8bd1e6ce8658128e818bb1e`. Preregistration commit: `701cdfadaf85ce2e72f52297bd86f1629c6f9673`. Execution preceded checker/data publication. Core consulted source blobs: RR results `88814b06fcd99454f7c043b0935653238832888c`; TRA phase-minimal results `28b01419bc7cc46e97b1512fb215ecfedcfd47f0`; DC work `62d9be123eb647e320b6448c25b5369c6914328a`. The only research delta used for this check was EXPR1's stated construction and executable; other agents' concurrent main-branch edits were not mathematical premises.

This is supporting evidence, not an empirical/theoretical promotion. Independent REX1 mathematical/overlap review and Codex reproduction remain pending. The analytic [candidate proof](results/spacer-proof.md) supplies the complete general derivations separately; no positive integer parent was constructed or assumed available for the finite checks.
