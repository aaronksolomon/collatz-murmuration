# LYNX2/01 bounded research run

Owner: [LYNX2/01](../2026-09-25-cr05-LYNX2-01-work.md). Status: completed; original preregistrations and historical entries below preserved. Date: 2026-09-25 (America/Los_Angeles).

## Domain / discriminator

Test COMPLETE height-one, exactly-two-rise records with terminal gap one, on the fixed rows (n,u)=(19,12),(27,17),(46,29),(65,41),(84,53),(103,65). Include every mechanically allowed first/second rise p<q<=u-3 with p>=1, every legal plateau pair K1 in [1,q-p-1], K2 in [1,u-q-2], and every resulting high-count histogram. Other heights are zero. Original anchors are exactly {0,1,u-1,p,p+1,q,q+1}. No arbitrary source-face restriction or independent port selection is made. g=2 at H=1 is not searched: the last island then has fixed length, and the histogram fixes the first island, so the two-rise carrier is deterministic.

First compute the periodic response image of genuine same-record profiles, at coordinates (root,second-rise state). Original fixed head arcs determine the other first-rise states; root closure fixes the terminal anchor. Search only integer lattice points inside exact image bounds, filtering original root/anchor/neighbor predicates and exact support conditions. A complete positive candidate must pass RR-CAR.7–.13, RR-SAT.3–.6 and RR-SCR.1–.6 on ONE source. A stopped or unverified candidate is not admission. If none survives, preserve exact gate counters and inspect the first failures for an analytic generalization instead of expanding this domain automatically.

## Limits / command / environment

Command: `python code/periodic_rank_one.py --output data/periodic-rank-one.json` in the matching files directory. Python 3.13.5 with the standard library; preinstalled SciPy is available only for an optional discovery comparison, not certificate arithmetic. Exact rational arithmetic, integer convex hulls and exact integer-power reformulations of entropy comparisons are intended. No dependency installation or external dispatch.

At most 100000 complete records, 2000000 legal-profile instances, 200000 candidate root/record checks, and 100000 root/second-rise tuple checks. Wall-clock 40 seconds per bounded block; preserve completed-row checkpoints and stop if a resource limit is reached. A separate invocation may resume the SAME fixed cases from a checkpoint, not enlarge any bound. Stop after the first all-gate candidate for detailed independent-implementation checking.

## Intended evidence / certification

Save environment, literal row list, completed domains, terminal counters, gate-failure counts and any candidate's row/record/whole profiles/rational weights/periodic states/predictions/screens. Positive hull membership uses exact at-most-three-vertex barycentric weights; verify those weights by reconstructing every source coordinate and the cyclic recurrence. Check source atoms individually against all record and global gates. Check all original anchors, observed actual cylinders, distinctness and both injections. Explain which geometry/prediction checks are implied by pointwise support rather than omit them silently. For the candidate, enumerate its entire deterministic carrier for the separate deterministic-realization question.

The original R1 entropy predicates use real expressions; here rational R/N and integer horizons permit exact power comparisons. Any numerical-only step or unavailable check must remain marked pending and cannot support a positive claim. Author execution does not constitute independent semantic review.

## Outcomes

Not executed at preregistration. Append checkpoints, exact code/output hashes, outcomes and any first-failure theorem after execution. All outputs remain candidate evidence until reviewed.

### Phase 1 completed; domain error disclosed

Initial invocation stopped at its first assertion: the listed row (19,12) has negative D. No search ran before that failure. Preserve the initial source and failure receipt. Revised code records listed non-core rows as inapplicable and does not replace them or expand the domain. The rows (19,12), (84,53), (103,65) were inapplicable. At (27,17) and (46,29), 6670 profile instances, 1901 nonempty screened record groups and 231 root/record checks produced no second-rise tuple. At (65,41), the inherited G1 and full-height G17 screens already reject EVERY H=1, R=2 record: b=12, ell_H=13, chi=4 give 65<=64. This is an imported gate, not a new exclusion mechanism. HAWK2's earlier rank-one search need not have had only two TOTAL rises; do not equate the two hypotheses.

The completed revised run took approximately 0.022 seconds. Exact outputs and executed code are local pending publication. Code SHA256: `32dc4d2bada725a57533021da9b2c53f5dc6055614c5ed5f05b1540fbcd79a2c`.

## Phase 2 — fixed-island rank-one construction (preregistered, not yet executed)

The first failure changes the scientific choice: maintain two VARYING corridors, but include a fixed initial short island to pass the total-rise screen. This is a new declared bounded discriminator, not an automatic extension of the preceding census.

Row remains (65,41). Use H=1, g=1, exactly three rises at 1,p,q. Let p range over mechanically permitted indices 3 through 6, let q range over mechanically permitted p+2 through u-3, and let the first high island have fixed length K0 in [1,p-2]. The two remaining plateau lengths K1,K2 range over all legal values, grouped by the SAME total high-count histogram K0+K1+K2. All outside heights are zero. Original anchors are {0,1,2,p,p+1,q,q+1,u-1}. This searches declared source subfamilies of complete three-rise records; a negative result is NOT whole-record rejection unless separately proved. Every positive atom is a genuine full legal profile in that record.

Use at most 10000 source-subfamily/histogram groups, 200000 profile instances, 100000 root/record checks and 20000 full-tuple checks, wall-clock 40 seconds. Stop at the first all-gate candidate for independent-implementation verification. Command: `python code/fixed_island_rank_one.py --output data/fixed-island-rank-one.json`. Same standard-library environment, exact arithmetic, no new dependencies or external jobs. The fixed head source determines all initial original states from the ONE cyclic root; only the last rise-state coordinate remains free before periodic hull membership. Retain the complete R1 support/tuple ledger. If a candidate is reached, independently enumerate the entire three-rise deterministic carrier at its histogram for the separate realization check, rather than only the fixed-island subfamily.

A failed attempt will be exported with the precise first existing gate and any verified analytic implication. No result from this phase has been used at preregistration.

### Phase 2 completed

All four fixed K0 cases completed: 27380 profile instances, 4640 source-subfamily/histogram groups and 1819 root/record checks. None reached a complete tuple: every root was rejected by G25 or an initial original-anchor integer/unit requirement. This fixed-prefix choice is not a forced row structure and supplies no whole-row exclusion.

## Phase 3 — registered whole-H1 root-forced return graph

The full [phase-three domain, limits, proof obligation and evidence plan](results/phase3-preregistration.md) was published at `5edf853b45b65bd207b9388c95c9a100a3f37703` and is incorporated here BEFORE execution. It retains the single row (65,41), now tests both H=1 terminal strata and all rise placements through an increasing-time graph, and initially forgets global coupling only as a stated outer relaxation. The first rise is root-forced by its fixed initial corridor; this removes the unforced initial-island choice that blocked phase 2.

Command: `python code/height_one_return.py --output data/height-one-return.json`. Limits: 200 root/terminal pairs; 200000 graph states; 2000000 local transitions; 10000 retained closed traces; 200000 whole-profile combinations; 2000 LP discovery calls; 40 seconds per block with completed-root checkpoints. No dependency installation, external jobs or root/row expansion. Positive local returns remain partial until one periodic common source passes ALL frozen gates; exact certificates rather than floating-point LP success control admission. A negative conclusion requires complete outer-graph coverage. Not executed at this entry.

### Phase 3 and verification completed

The [complete execution/publication receipt](results/completed-run-receipt.md), commit `d66cd8a6e5b09067ef8f17ed1256f75b4a48b894`, is incorporated here. It contains the exact code/output links, Git/SHA-256 verification, replay commands, historical error disposition, and the distinction between public and local preregistrations.

All 72 root/terminal pairs on the fixed height-one row were exhausted. Twenty pairs entered the graph; 73 states and 286 first-filtered transition candidates produced ZERO terminal returns. A standalone sequential-Fraction implementation with explicit first-rise enumeration obtained identical rootwise state/edge counts and zero returns, considering 569 broader raw endpoint candidates. The g=2 reverse-collar audit checked all 36 root pairs, 24 with unit terminals, against independently enumerated constant-high tails. No LP or full positive-witness branch was reached.

Before verification the LOCAL matching run appendix registered the correction from `p>=U-g-1` to `p>=U-3+g` and the second program's exact methods and original resource limits. It separately registered the reverse-collar check before execution. Those local preregistrations were not public at execution and are not claimed to have been. The correct maxima are p<=u-3 for g=1 and p<=u-2 for g=2. Original and corrected fixed-domain root reports/counts agree exactly; initial rises were only one and three. Preserve that no-effect evidence without accepting the wrong general boundary.

The retired phase-one/two codes/outputs and initial graph versions remain in the maintainer's downloadable archive, explicitly local-only historical artifacts. They are not premises of LA1–LA4. Every promotion-critical current checker and complete output is published as a plain repository file and linked in the receipt. The JSON publication is losslessly compacted; code blobs match executed bytes. Nothing in this run constitutes external independent mathematical review, full R1 nonemptiness, arbitrary-height row exclusion or automatic canonical promotion.
