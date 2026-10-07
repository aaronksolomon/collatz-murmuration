# OTTER12/02 — narrow MAPLE14 interface audit

Private independent analytic receipt by identity_check. No remote edits, identity claim, research computation, or unrelated intake.

## Sources and verdict

At main fb2cff1ec6569d6e4ba1f522b4e0596c839efab5, I read:

- MAPLE02/14 work, blob b60a7d31420ba89bec8c5b32b75be18ddcfff3eb;
- its published independent-audit-14.md, blob 17cbbfda95d74d011bb13e277e5c5f0402a963c3.

The source paths are docs/research/integer-admissibility/coordination/rounds/fr02/2026-10-06-fr02-MAPLE02-14-work.md and docs/research/integer-admissibility/coordination/rounds/fr02/2026-10-06-fr02-MAPLE02-14-files/independent-audit-14.md.

The new selected-length calculation and renewal-corridor interface are accepted with their stated population, actual-carrier, and shared-phase qualifications. This is a narrow audit; older PC-r1, ARR10/PT matching inputs, and the FR target constants retain their cited prior audit status.

## 1. Selected length: accepted only for the stated heavy population

For the same ARR10/ARR11 population, the inherited weight exceeds 583575000/68. Under ell*>=68, the cone gives 36<=r<=47 and Q<=6. The chosen unfinished prefix lengths obey 11<=K<=16 and k(h)<=K+ceil(h/2)<=21<ell*.

The successive binomial ratios are at most 3/2, so the height sum is bounded by
~~~math
\sum_{h=0}^9 2^{-h}\binom{k(h)+Q}{Q}
<
\left[1+3\sum_{j\ge1}(3/8)^j\right]\binom{K+Q}{Q}
=\frac{14}{5}\binom{K+Q}{Q}.
~~~
The four coarse renewal groups give 765+9180+12376+24752=47073. Multiplying the weaker factor 3 and all 56 mechanical cells gives 7,908,264, below the compulsory weight. Thus ell*<=67 on this population.

This does not bound every positive run of the actual cycle. It removes the cited high-ell selector branches only when they retain this same population. It does not identify an independently selected CF39 packet with that population.

## 2. Endpoint corridors: exact telescope and seam pass

The canonical relations give e0=1-L1>=1, hence L1=0 and e0=1, and e_(u-1)=2+L_(u-1)>=2. Therefore the canonical root is a reset without a minimum-root assumption.

For an actual reset chain v0=t,v1,..., hold its actual phases, heights, weights, and homogeneous scales fixed. For arbitrary real defects D_i in [1/2,2), the candidate recurrence gives exactly
~~~math
T_j=3\left[w_t+\sum_{i<j}D_iw_{v_i}+(D_j-1)w_{v_j}\right].
~~~
At nonroot endpoints, all weights are less than one, giving
~~~math
-3/2<T_j<6j.
~~~
If the first root occurred at v_j=u with j<=m, its chronological weight is one. Substitution of the actual defects would force R_t<6j<=6m, contradicting R_t>=6m+1. The root-reset seam ensures the chronological reset chain cannot skip that first root.

Thus all first m endpoints are nonroot. The exact margins P_t+T_j and R_t-T_j are positive because t>=2 gives P_t>=5/(3Lambda)>3/2. Every vector in the real defect box therefore passes every endpoint corridor along this one fixed actual chain. Later renewal lengths need no separate bound.

This constructs candidate endpoint values only. It does not construct intermediate nonreset states, exact valuations, odd-integer words, or a legal word realizing an arbitrary defect.

## 3. Reselection and counts

The bad nonroot phases t<2 or R_t<6m+1 have total weight below 6m+2. Every low phase has weight greater than 1/(1024Lambda). With the licensed small Lambda-1, integrality gives at most 1024(6m+2) bad low phases.

Because the starting matching is endpoint-disjoint, each bad phase removes at most one pair. The checked arithmetic is:

- m=13: loss at most 81,920; 3,284,633 retained pairs exceed three times the 1,094,240 earlier-label inventory, giving four repeated-earlier-label pairs.
- m=37: loss at most 229,376; 2,037,617 retained pairs exceed six times the 339,360 inventory, giving seven such pairs on the Q>=3, ell*>=33 branch.

The latter branch is now 33<=ell*<=67. All fourteen endpoints retain Q>=3. The earlier-start aggregate is synchronized; partners keep their own actual labels.

The pairs are selected again after this trimming. They need not be pairs named at an earlier checkpoint. Endpoint disjointness suffices for the loss count; disjoint renewal interiors are neither needed nor established.

## 4. Shared-phase consistency is necessary, not an intersection theorem

If two candidate chains reach the same actual reset phase, telescoping their weighted Z equations requires
~~~math
w_s(X_s+1)+\sum_iD_iw_{v_i}
=
w_{s'}(X_{s'}+1)+\sum_iD'_iw_{v'_i}.
~~~
This equality is correct. The source does not prove that the retained finite chains meet, or that arbitrary vectors on overlapping chains satisfy it.

Consequently the endpoint-box theorem is uniform within each anchored chain. It is not a simultaneous Cartesian-product realization of all defect choices across all selected starts. A proved overlap or interleaving, compatible integer words, and one value at each shared phase remain additional obligations. Any claimed independent budget from their agreement must also be compared with the already used global clock.

## 5. Exact OTTER CF/R1 interface

OTTER CF/R1 retains its original OAK low-reset packet P, its fixed labels, incoming39 address diversity, quadratic ordered-pair weight, and first-past-forcing transport on one common field. MAPLE14 retains the explicitly identified ARR10/ARR11 heavy population and reselects finite endpoint-disjoint matched families after clock trimming.

The sources read here do not establish:

- that the MAPLE pairs lie in CF's original packet P;
- that MAPLE's reselection preserves CF's incoming39 address-atom bound or its quadratic pair mass;
- that the thirteen or thirty-seven renewal chains intersect the CF first-forcing events;
- or that those renewal counts replace CF's bounded shared-past depth or its gain and multiplicity costs.

MAPLE's renewal endpoints and CF's general shared-past forcing sources also have different local roles. A general first-forcing source need not be a reset, and its intervening arbitrary word does not automatically carry the renewal defect interval [1/2,2).

The legitimate transfer is a strengthened prior boundary: many endpoint-corridor tests still leave the stated coarse defect boxes unpruned on reselected actual carriers. It reinforces the need for a same-carrier integer word image and proved shared-phase consistency. It neither proves the needed population intersection nor strengthens CF/R1's weight-transfer inequality by itself.

No change to the previously audited CF/R1 domain or to its unresolved common-field capacity predicate follows automatically.

