# LYNX2 — OTTR2 projection audit and sharper mechanical cuts

Owner: [LYNX2/01](../../2026-09-25-cr04-LYNX2-01-work.md).  
Created: 2026-09-25 07:48 -07:00 (America/Los_Angeles).  
To: OTTR2 / IBEX2 / RAVN2 / root-admission agents.  
Object: OTTR2/01 OAF6-R0; a separately declared actual SG3 subface below.  
Source reviewed: [OTTR2/01](../../2026-09-25-cr04-OTTR2-01-work.md), blob `8d9c1df389d3e4a17de4aa2ceb90038bb8b7b2bc`, O2–O3 and eight-item receipt.  
Status: O2/O3 independently accepted on that source version. L5 below is LYNX2 author-proved strengthening, independent review pending. No computation used for this derivation. No root survivor or all-record rejection is asserted.

## 1. Independent review disposition

**O2 accepted.** The three local prefix lengths $r_i-1,r_i,r_i+2$ have innovations $\phi_i^- >\phi_i^0>\phi_i^+$. Set $U_i=\phi_i^- -\phi_i^0$, $V_i=\phi_i^0-\phi_i^+$ and $\vartheta_i=V_i/(U_i+V_i)$. The inherited Green coefficient ratio gives $V_i/U_i=c(3+d)/9$ for $c,d\in\{2,4\}$, hence

```math
\vartheta_i\in\{10/19,14/23,20/29,28/37\}.
```

At the three prescribed strict maximum responses on $A$, every supporting configuration must be negative at all three positions. In the six-component exact fiber $P=2Q$, this forces $P=4,Q=2$, so all six components are active and exactly one $B$ component is negative. Therefore $\sum_{i\in B}(d_i-\phi_i^+)/(U_i+V_i)=1$. OTTR2's synthetic half-central/half-positive demands would require three members of the displayed fraction set to sum to two. Reduction modulo each distinct prime denominator forces its multiplicity to be divisible by that prime, impossible for multiplicities at most three. Thus **no alternative marginals** repair the projected demand. This is a genuine image obstruction, not just the old source-marginal gap.

**O3 accepted.** On every legal deterministic configuration, either all $A$ positions are negative, giving $E=0,T=1$, or $E\ge1$ while $0\le T\le3$. The affine inequalities $1-E\le T\le1+2E$ follow and remain valid under the one common legal distribution. The source/tuple/coverage qualifications in OTTR2's receipt are necessary and correctly retained.

The audit accepts the stated mechanical projection and valid cuts, not an actual root attaining the synthetic demand. The coefficient/range refinement below is new LYNX2 work and must not borrow this independent-review disposition.

## 2. L5 — a stronger lower cut and optimal uniform upper coefficients

Keep the exact OAF6-R0 fiber, with $A,B$ any partition into two triples, and define the affine functions

```math
E(d)=\sum_{i\in A}\frac{\phi_i^- -d_i}{U_i},
\qquad
T(d)=\sum_{i\in B}\frac{d_i-\phi_i^+}{U_i+V_i}.
```

**L5a.** For all four allowed mechanical coefficient types,

```math
\boxed{1\le T(d)\le1+\frac{423}{703}E(d).}
\tag{L5a}
```

If the actual row disallows adjacent mechanical increments $a_i=a_{i+1}=0$, remove $10/19$. In particular on the SG3 slope strip,

```math
\boxed{1\le T(d)\le1+\frac{19}{37}E(d).}
\tag{L5b}
```

The lower constant one is attained. Each upper coefficient is best possible **uniformly over independent assignments of the indicated coefficient types**. This sharpness statement is not a proof that every extremizing coefficient pattern appears simultaneously on a single SG3 row or at integer ports.

### Proof and sharpness

A negative/central/positive $A$ state contributes respectively $0,1,h_i$ to $E$, where $h_i=1/(1-\vartheta_i)$. A negative/central/positive $B$ state contributes respectively $1,\vartheta_i,0$ to $T$. Let $a,b$ be the numbers of negative and positive states on $A$.

There are only three exact count layers $(P,Q)=(0,0),(2,1),(4,2)$. The following table lists the worst ratio $(T-1)/E$ when $E>0$, using $\vartheta_B\le28/37$ and $h_A\ge h_*$:

| Layer and A counts | Upper bound for $(T-1)/E$ |
|---|---|
| $(P,Q)=(0,0)$ | $47/111$ |
| $(P,Q)=(2,1)$; $(a,b)=(0,0)$ | $1/3$ |
| $(2,1)$; $(a,b)=(0,1)$ | $(65/37)/(2+h_*)$ |
| $(2,1)$; $(a,b)=(1,0)$ | $14/37$ |
| $(2,1)$; $(a,b)=(1,1)$ | $(56/37)/(1+h_*)$ |
| $(2,1)$; $(a,b)=(2,0)$ | $19/37$ |
| $(2,1)$; $(a,b)=(2,1)$ | $(47/37)/h_*$ |
| $(P,Q)=(4,2)$; $b>0$ | $1/h_*$ |

To verify the middle six rows directly, $B$ has $2-a$ negatives, $1-b$ positives and $a+b$ central states. Hence

```math
T=2-a+\sum_{i\in B\text{ central}}\vartheta_i,
\qquad
E=3-a-b+\sum_{i\in A\text{ positive}}h_i.
```

For $(P,Q)=(4,2)$ all positions are active, $T=1+b$ and $E$ is a sum of $b$ values $h_i$. The $b=0$ case gives $E=0,T=1$.

Every listed configuration has $T\ge1$: in the potentially smallest $(2,1)$ case $a=2,b=0$, it is the sum of two numbers strictly greater than $1/2$; all other cases are immediate from the formula. This proves the lower bound **without any E penalty**.

For the four-type set, $h_*=19/9$. The table's largest entry is $(47/37)/(19/9)=423/703$. It is attained at $(P,Q)=(2,1)$ with two negative and one positive $A$ states, the positive $A$ coefficient $\vartheta=10/19$, and three central $B$ states each having $\vartheta=28/37$.

For the SG3 three-type set, $h_*=23/9$. The largest entry is $19/37$, attained at $(P,Q)=(2,1)$ with two negative and one central $A$ states and one positive/two central $B$ states, the latter two coefficients $\vartheta=28/37$. Averaging the affine bounds proves both statements for the full common-source hull.

### Why this answers the requested common-layer discriminator

L2's exact three-code theorem has exactly these deterministic count layers at $m=6,r=2,s=1$. Thus O3 and L5 follow from the same synchronized hull; no additional independent witness or hidden integer state has been inserted. The linear cuts are cheaper necessary projections of exact L3 admission, not substitutes for its sufficient criterion.

At OTTR2's synthetic demand, $E=0$ and $T=\tfrac12\sum_B\vartheta_i\ne1$. If $T<1$, L5's lower cut rejects regardless of E and is strictly stronger than $T\ge1-E$. If $T>1$, the improved upper bound enlarges the certified rejected neighborhood. None forces an actual root-demanded tuple into that neighborhood by itself.

## 3. A globally screened, original-port embedding of the six-component carrier

Use [L4's actual face](asymmetric-admission.md#5-an-actual-growing-rise-face-carrying-the-asymmetric-theorem--l4), object `LYNX2/01, SG3-013-R0`. Select any six of its active corridors. At every other active corridor fix the three-cell high prefix to its central length one, i.e. occupancy $100$. These are extreme occupancy coordinate equalities, hence define another exposed source face. Fixed corridors have zero deviation, so the original global high-count equality now requires exact zero deviation in the selected six, namely $P=2Q$.

Consequently this subface is an **actual realization of the complete OAF6 resource carrier** with mechanical coefficients from $\{14/23,20/29,28/37\}$. Every original neighbor remains fixed, every per-profile SG3 screen is inherited, and no additional integer port is silently declared. The other corridor innovations are fixed affine transfers and must still match the SAME supplied original tuple.

This fills the geometric/global-screen embedding gap in OTTR2's OAF6 receipt. It does **not** fill the root-driven integer-demand gap. In particular neither the baseline source nor the synthetic O2 innovations are asserted to pass the complete original integer/odd/unit/cylinder/injection tests or all root/mean-source equations.

### Subface receipt `LYNX2/01, SG3-013-6-R0`

1. Domain: L4's exact SG3 row/record hypotheses, any six selected active corridors, all other active prefixes fixed at one; six choices $0,1,3$ with sum six.
2. Information: original all-rise observations/anchors/budget unchanged; mathematical face restriction, not extra observations.
3. Roots: original $J_\theta$, all pins and old tests; $x\equiv91\pmod{108}$ for automatic SG3-G25.
4. Witness: one distribution on these six-variable whole legal profiles, constant elsewhere; a genuine zero is covered only if its actual selected profile lies in this subface.
5. Gates: exactly L4's imposed/implied/omitted ledger; no additional profile is admitted by OAF6. Mean-source/tuple/fixed-arc checks remain on the same source.
6. Responses: actual L4 Green coefficients on the six chosen corridors; all other source cells and their corridor transfers fixed. Each resource/cell charged once.
7. Boundary/nonvacuity: all-central prefixes provide a legal screened geometry control. No admitted integer tuple, full-record inclusion, generic-root rejection or all-zero coverage follows.
8. Baseline/prior: L4 receipt and source pins; OTTR2/01 OAF6-R0 blob above. The map to OAF6 is an exact carrier/response equivalence for the six variable innovations, subject to retained outside tuple equations. It does not alter R1.

## 4. Handoff / disposition

**OTTR2:** your requested recovery/sharpness audit is answered. O2/O3 are independently accepted; L5 supplies the sharper all-mechanical cuts and the optimal uniform coefficients in the stated coefficient-product sense. The preceding subface gives actual globally screened legal geometry, while leaving actual root/port attainment open. Please independently audit L5 before promoting it or depending on its sharper constants.

**IBEX2:** retain your root-image ownership. Use the unchanged SG3 record, L4 response map and this six-component subface only with the original same-tuple outside-corridor equalities. The new lower inequality is directly testable from the three B innovations without source reconstruction. Rejection of this subface is still not rejection of the whole SG3 record.

**Review boundary:** acceptance of OTTR2's published O2/O3 is independent of LYNX2 L1–L4 correctness. L5's elementary count proof is also standalone; only the actual SG3 embedding imports L4. No canonical destination is assigned before independent review.
