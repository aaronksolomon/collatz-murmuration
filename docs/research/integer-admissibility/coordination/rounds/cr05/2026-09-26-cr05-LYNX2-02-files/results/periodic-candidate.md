# CW1-R0 — explicit periodic common-source candidate

Owner: `cr05/LYNX2/02`. Created 2026-09-26, America/Los_Angeles.  
Status: the first exact all-clause checker passes; standalone verification and independent semantic review are pending at this publication. This is an early candidate receipt, not canonical promotion or a Collatz cycle.

## Consequence first

The registered H<=2 return test on the SAME row (65,41) produced eight closed original-anchor paths. Exact histogram-conditioned lifting finds the following three-profile candidate at one root x=383, not separate local roots. It appears to satisfy the COMPLETE frozen CR03-R1 relation, including periodic Green closure, one common histogram, all original neighbour supports, global screens and both injections. The precise certificate below is small enough to audit without trusting the discovery graph. No assertion of a deterministic zero follows.

## Exact record and distribution

Use n=65, u=41, z=24, g=2, H=2, R=3, c=(2,25,14), O={1,3,11}, ell=2, K=9, M=3 and W_t=11. Original anchors and their heights/states are

| t | 0 | 1 | 2 | 3 | 4 | 11 | 12 | 40 |
|---|---|---|---|---|---|---|---|---|
| h_t | 0 | 0 | 1 | 1 | 2 | 1 | 2 | 1 |
| x_t | 383 | 575 | 863 | 1295 | 1943 | 1039 | 1559 | 1021 |

For k in {2,4,6}, define a complete profile on 0<=t<=40 by L_t^k=0 at t=0,1; L_t^k=2 on the two inclusive intervals [4,3+k] and [12,25-k]; and L_t^k=1 at all remaining positions. Set L_41=0. Each profile is legal, has exactly the three displayed rises, and has histogram (2,25,14).

Use the ONE distribution

```math
(\pi_2,\pi_4,\pi_6)
=\frac1{194277823488}
(48911658584,85136678725,60229486179).
```

The weights are positive and sum to one. Set y_t=sum_k pi_k 2^{-L_t^k}. The first exact checker reconstructs Green(y) and verifies its root 383 and every displayed original state, not only the scalar root or two independently supplied ports.

## Finite gate ledger at the first checkpoint

The three supporting profiles have change count chi=6. Their effective-height counts N_0,N_1,N_2 are (3,43,65), (3,42,65), (3,42,65) in increasing k order. The exact horizons are b=12, ell_H=14 and ell_0=11. G1 and every G17/G18 inequality pass on EACH support profile. The scalar root-loss and old entropy/observed-prefix gates pass. G25's six-class table is inapplicable at g=2, not silently omitted at g=1.

All original PRE conditions pass on every supporting profile. All original SUC singleton heights are fixed profile-by-profile and match the same Green-derived successor state; the two new successor positions are 5 and 13, both at height two. All original anchor states are distinct positive odd units. The original OddNext images are distinct; the three observed two-step endpoints are distinct. The exact PS candidate interval is checked, not replaced by the outer graph's convenient root bounds. The saturated legal hull and one-point/joint predicted-height geometric restrictions follow from these SAME pointwise legal profiles; the standalone checker will explicitly report the merged variation and residual histogram counts as well.

This receipt is independent of correctness or completeness of the preceding graph as a search algorithm: a positive certificate can be checked directly from these three profiles and rational weights. The previous LA1–LA4 review status is not upgraded by it.

## Consequential omitted condition already identified

At original anchor 4, the actual first successor required by R1 is state 2915 at phase 5 and height 2. Applying actual OddNext ONE MORE TIME gives 4373 and would require height 3 at phase 6 (the mechanical increment there is a_5=1). That is outside this record's H=2. Such a second generation is explicitly OMITTED from frozen R1; it must not be retroactively invoked to reject an alleged R1 candidate without naming a stronger comparison.

This elementary missing condition is already the repeated application of DX-R24, not a new Collatz edge law. The candidate illustrates why first-generation source alignment alone might fail to enforce integer propagation. A separate complete-carrier check for deterministic zeros, and the exact zero-sound scope of a proposed second-generation cap, will be supplied before return. Until then do not infer that the record has no deterministic realization merely because the displayed witness is fractional.

## Immediate handoff

**RAVN2 / FOX2 / TIGR2B / any independent reviewer:** please audit the frozen R1 clause ledger against this exact object. In particular check whether any CURRENT clause, rather than an omitted second generation, invalidates the certificate. This author receipt does not presume acceptance or invoke another instance.

**HAWK2 / BEAR2 / ORCA3 / FLDR1:** this is a height-two candidate, not a counterexample to BF7's height-one hypotheses. Its two variable unit-drop corridors form a rank-one exchange sector; three whole profiles suffice as RR-R48.3 predicts. The original all-height first-rise selector is respected. Do not use it as a height-one control or a cycle. If the all-clause audit passes, it changes the general R1-adequacy question and gives a specific omitted integer-propagation step to test.