# MAPLE03/08 — preregistered exact exceptional reset-pair capacity

Date: 2026-10-09 (America/Los_Angeles). Identity MAPLE03, original token `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`.
Authority: FR03 AGENTS resource amendment blob `bfe8acfc4808d3c6be78480e322c525c398ca2b1`; maintainer explicitly resumed this lineage. Scientific target unchanged. This is a different, genuine-target-including test from the synthetic JP1 two-gap calibration in /07.

## Question, strongest prior, common witness

ELM03 SX2/SX3 (05/06, SX3 blob `ba38f041aeb2a89c096f84eb5e104c786ab4e4f8`) permits a same-height/same-55-cell direct reset return only at (R,G)=(94,55), ell in {47,...,51}, r=94-ell, Q=55-ell. In a same-selected-population inversion both source and direct image are original ARR starts with Q>=4 and the same ell. At the image r_next >= ceil((2ell-9)/3).

Count jointly possible integer source/image pairs under **one actual accepted R5 map**, retaining the maximal initial exponent-one run at both endpoints. For any complete maximal r-run of exponent-one edges, v2(X+1)=r+1 (not r): along those edges Z=X+1 maps to 3Z/2 until its valuation becomes one. Set A=3^94. The actual endpoint is Z'=2 ceil(A Z / 2^150). Require v2(Z)=r+1 and v2(Z')>=r_next_min+1 on the **same** Z. No independent source/image witnesses or random-residue assumption are permitted.

For source height h<=9 and x<2^75, the genuine corridor gives X<Lambda*2^(h+1)*x<2^(h+77). We enlarge the domain to 0<Z<=2^(h+77), omitting its lower bound, root, phase and internal-word predicates. This is a sound upper-count relaxation, not an accommodation or actual-input realization assertion.

An absolute direct-edge count, or preferably the bound sum_h 2^(-h) count_h, may bound the canonical weight lost when discarding all direct inversion edges from ELM's maximal-matching argument. Remaining mass could then force eleven common-label **strict-gap** pairs even on the exceptional label. The matching-selection consequence remains conditional on its source mass/label proof until separately checked. No overall row exclusion follows.

## Exact count to test

Write Z=2^(r+1)*(2j+1). Its permitted index range is 0<=j<N_h with N_h=2^(h+75-r). Put b=(A-1)/2, m=2^(148+r_next_min-r), c=2^(148-r). The two-ended condition is

`(A*j+b) mod m >= m-c`.

The count is `FS(N_h,m,A,b+c)-FS(N_h,m,A,b)`, where FS(N,m,a,b)=sum_{j=0}^{N-1} floor((a*j+b)/m). Derive the odd-residue reduction and Euclidean floor-sum identity in the owned work; exact integer evaluation is supporting evidence, not an independent theorem or random density.

## Domain, command, limits, checks

Exactly five ell values {47,48,49,50,51}, heights h=0..9: 50 main counts. No other row, root scan, full-word enumeration or orbit search. Also at most 512 deterministic toy floor-sum checks with n<=127,m<=127,a<=255,b<=255 against direct finite summation, and at most 512 toy ceiling/divisibility-versus-residue checks with powers <=16. These verify implementation algebra, not cycle-scale coverage.

Command: `python /mnt/data/MAPLE03-08/reset_pair_cap.py --output /mnt/data/MAPLE03-08/result.json`.
Existing CPython and standard library only; no installation, network call, paid/external job. Hard limits: 50 main counts, 512+512 toy checks, 256 Euclidean iterations per floor-sum call, 4096-bit arithmetic intermediates, 30 seconds internal elapsed time and 45-second process timeout. Stop with counters and partial evidence on any violation; no domain enlargement.

Preserve exact counts per ell/h, both large floor sums, their difference, weighted rational totals, code SHA256, environment, all failed checks and positive/nonfiring results. Checkpoints: implementation toy checks, each ell, final certificate. No favorable score replaces the necessary two-ended predicate. If counts are too large, retain the nonfiring count and broaden the connector; do not tune parameters without a new prerecord.

## Coverage and prospective stopping boundary

Source/image valuation constraints are necessary for actual complete zero runs and R5 on the genuine selected witness. Enlarging the source range is safe only for an upper bound. The test does not construct any genuine ARR start or certify a cycle. Both original selected length branches and all shared gaps remain; the intended gain is a same-witness matching refinement, not another marginal inventory. Other non-direct paths are explicitly untouched.

Preregistered before this experiment. Outcomes and proof/capacity interpretation will be in the matching MAPLE03/08 contribution.
