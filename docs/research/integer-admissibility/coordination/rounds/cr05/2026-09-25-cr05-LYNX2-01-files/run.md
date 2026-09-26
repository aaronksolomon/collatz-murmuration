# LYNX2/01 bounded research run

Owner: [LYNX2/01](../2026-09-25-cr05-LYNX2-01-work.md). Status: preregistered before research execution. Date: 2026-09-25 (America/Los_Angeles).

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
