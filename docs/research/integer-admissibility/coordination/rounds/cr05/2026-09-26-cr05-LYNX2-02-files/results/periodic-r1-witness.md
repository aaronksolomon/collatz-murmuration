# CW1 — full periodic R1 false admission and its missing second-step compatibility

Owner: `cr05/LYNX2/02`. Created 2026-09-26, America/Los_Angeles.  
Status: author-proved with an exact standalone certificate; independent semantic review pending. No canonical promotion, change to frozen R1, or Collatz cycle is claimed.  
Baseline: `3f09e84da43121ac087f819c1a263f63df805fa4`. The full [R1][r1], [R0][r0] and [inherited original relation][car] are controlling, not only theorem summaries. The [early receipt](periodic-candidate.md) is preserved as history.

## Consequence and claim scope

**CW1.** There is a complete periodic CR03-R1 witness at the single original root 383 on row (n,u)=(65,41), in a height-two record with three rises. The ENTIRE deterministic carrier of that record has seven profiles and no integer root. Thus this is false admission by the frozen relaxation, not merely a fractional representation of an existing deterministic zero.

**CW2.** At that same record, root and entire original tuple, the admitted mean-source set contains an explicitly parametrized two-dimensional family. All members use the same jointly screened five-profile support. This is actual periodic source freedom, not a dimension count conditional on an unknown integer tuple.

**CW3.** A zero-necessary second-generation height cap, explicitly omitted from frozen R1, removes every witness at this record/root. Its arithmetic is an iteration of the already known DX-R24 rule; it is not a new Collatz edge law. A separately named diagnostic refinement is defined below. No fixed propagation depth is asserted sufficient in general.

These results meet the global-adversary remit without challenging BF7's HEIGHT-ONE hypotheses or asserting a height-unrestricted row theorem. The positive certificate is independent of the completeness of its discovery graph and does not depend on the still-pending LA1–LA4 finite rejection proof.

## 1. CW1-R0 object receipt

1. **Domain/carrier:** n=65, u=41, z=24, D=420491770248316829; terminal gap g=2, maximum H=2, histogram c=(2,25,14), exact rise R=3, O={1,3,11}. The complete carrier is characterized below, not replaced by an inner face.
2. **Information:** original all-rise selector, ell=2, K=9, M=3, W_t=11. Original anchors A={0,1,2,3,4,11,12,40}; no added observation or recursive propagation base.
3. **Root and pins:** x=383 in the actual RR-CAR.7 candidate window, not a substitute progression. All original boundary, observed-cylinder and height pins retained.
4. **Common witness:** one probability distribution on COMPLETE same-record profiles, one source y, its unique periodic Green response, and one ENTIRE anchored integer tuple. No atom is assigned the mean's root.
5. **Inherited restrictions:** every RR-CAR, RR-SAT and RR-SCR clause is imposed or proved implied below. G25's six-class specialization is inapplicable because g=2. No other current clause is deliberately omitted.
6. **Demand/resources:** the common histogram is exact on each profile, not only in expectation. Both variable corridor responses and periodic closure hold simultaneously. No overlapping independent resource charges.
7. **Nonvacuity and boundary:** exact rational certificate supplies nonemptiness. Deterministic realization is independently checked across all seven carrier profiles. This one H2 example neither supplies an H1 witness nor violates a zero-necessary theorem.
8. **Prior:** CR03-R1; [RR-R48.3][rigidity] rank-one sparse existence; the CR04 local-source/open-port failures; [FLDR1 follow-up](../../2026-09-26-cr05-FLDR1-01-int.md). The delta is actual complete periodic admission plus proved absence of deterministic realization, not a new generic hull construction.

## 2. Complete record and all seven legal profiles

Use m_t=floor(65t/41), a_t=m_{t+1}-m_t-1. For k=1,...,7 define, at 0<=t<=40,

```math
L_t^k=\begin{cases}
0,&t=0,1,\\
2,&4\le t\le3+k\ \text{or}\ 12\le t\le25-k,\\
1,&\text{otherwise},
\end{cases}
\qquad L_{41}^k=0.
```

These are legal because their only upward steps are at 1,3,11, all with a_t=1; every other step is flat or falling. They share the stated histogram and terminal gap. Original heights are

```math
(h_0,h_1,h_2,h_3,h_4,h_{11},h_{12},h_{40})
=(0,0,1,1,2,1,2,1).
```

**Completeness proof.** Exact all-rise data exclude every unrecorded increase. The intervals from the peak at 4 to the valley at 11, and from the peak at 12 to the terminal at 40, are nonincreasing from two to one. Hence each is uniquely determined by its initial count of height-two sites. The first count k lies in 1,...,7. The total height-two count is fourteen, so the second count is 14-k. All remaining sites are pinned or constant between equal-height original anchors. Every k=1,...,7 is feasible and no other profile exists. This proves the full-carrier claim without using a numerical enumeration as a completeness oracle.

## 3. One exact periodic source and the whole original tuple

Let

```math
(\pi_2,\pi_4,\pi_6)
=\frac{(48911658584,85136678725,60229486179)}{194277823488},
\qquad y_t=\pi_2 2^{-L_t^2}+\pi_4 2^{-L_t^4}+\pi_6 2^{-L_t^6}.
```

The weights are positive and sum to one. Direct exact propagation of

```math
2^{1+a_t}v_{t+1}=3v_t+y_t,\qquad v_0=383
```

returns v_41=383 and gives the original states

| t | 0 | 1 | 2 | 3 | 4 | 11 | 12 | 40 |
|---|---|---|---|---|---|---|---|---|
| 2^{h_t}v_t | 383 | 575 | 863 | 1295 | 1943 | 1039 | 1559 | 1021 |

Here is a compact rational certificate for the only two variable transfers. For a corridor p<q with endpoint heights b,a, use

```math
P=3^{q-p}2^{2-b},\quad Q=2^{m_q-m_p+2-a},\quad
C_{p,q}(L)=\sum_{i=p}^{q-1}2^{m_i-m_p}3^{q-1-i}2^{2-L_i}.
```

The SAME endpoint states obey Qs-Pr=E[C_{p,q}]. For (p,q)=(3,11), P=13122, Q=16384 and demanded C=29986. For (11,40), P=137260754729766, Q=140737488355328 and demanded C=1079051446563014. The profile response pairs are

| k | C_{3,11} | C_{11,40} |
|---|---:|---:|
| 2 | 36178 | 1035724522552886 |
| 3 | 33586 | 1058293401812534 |
| 4 | 30130 | 1075220061257270 |
| 5 | 27826 | 1100610050424374 |
| 6 | 24754 | 1119652542299702 |

The displayed three weights match BOTH demanded coordinates exactly. All other original intervals are fixed; in particular the final edge is 8*383=3*1021+1. Since the full cyclic multiplier is 3^41/2^65 != 1, this periodic response is unique. As a separate check, the weighted physical numerator is

```math
\sum_k\pi_k\rho(L^k)=161048348005105345507=D\cdot383.
```

The [standalone checker](../code/verify_periodic_witness.py) reconstructs physical words/numerators and then propagates the full mean source. It does not import the discovery implementation or infer membership merely from an LP result. The [literal certificate](../data/candidate.json) lists the three profiles in order k=6,4,2 with reduced equivalent weights.

## 4. Complete frozen-clause proof

### Geometric source, observation and root clauses

Every atom is a complete legal same-record profile, so its exact mapped hull implies the inherited capped-permutation hull, mechanical caps and source inequalities. The physical dictionary j_t=m_t-L_t gives words of length65 with41 ones, head11, terminal100, and the three recorded factors11, including their next-odd caps. Hence no physical-overlap or induced-anchor clause is being assumed away.

The actual PS stratum numerator bounds are

```math
41084679097063290979\le D\cdot383\le360013349054868162031.
```

Also 383=3 mod4 and 8*383=1 mod3. The original terminal state is1021, as required. All eight original states are distinct positive odd units.

### Original PRE and SUC, jointly on the complete source

Original SUC and PRE restrict the seven-profile carrier to k=2,...,6: SUC at4 fixes L_5=2, removing k=1; PRE at11 fixes L_10=1, removing k=7. Every k=2,...,6 passes ALL other original predecessor predicates on its actual profile, with geometric projections computed from the original seven-profile carrier.

The predicted successors, listed by original parent t in the order 0,1,2,3,4,11,12,40, have states

```math
(575,863,1295,1943,2915,1559,2339,383)
```

and heights (0,1,1,2,2,2,2,0). These are actual states of the SAME Green response at the predicted positions. The only NEW successor positions are5 and13; both have singleton height2 across the entire selected support. At both sites the GC-R10 envelope is[1,2]. The merged anchor variation is3=R and every merged consecutive mechanical-cap inequality holds. The required/available new-source histogram counts at heights0,1,2 are respectively 0/0, 0/21, 2/12.

Thus original scalar PRE support, source equalities, agreement at coincident anchored positions, one-point envelopes, merged variation/caps and residual inventory all hold, and the stronger R1 COMMON support condition holds as well. No second generation was added.

The eight OddNext images above are distinct. The three actual observed two-step endpoints are1295,2915,2339, also distinct. Each observed start is3 mod4. This checks both original injections and the actual cylinders, rather than assigning their endpoints independently.

### Scalar and per-profile global screens

The exact mechanical root is

```math
m_{\rm mech}=364625035073295549935/420491770248316829,
\qquad 867<m_{\rm mech}<868.
```

With delta=D/3^41, sigma=39 and R=3, the exact RR-CAR.10 root-loss margin is

```math
m_{\rm mech}-383-
\max\{39/(12\delta),3/(9\delta)\}
=340157795369540594473/1681967080993267316>0.
```

The metadata bounds H<=R<=z-1 and R<=sigma hold. The old zero-height entropy gate has c0=2 and saturated EditEnt(3/2)=log2(3). Every subset with DISTINCT observed prefixes has size at most one because all observations are11; both old prefix gates pass.

The exact horizons are b=12, ell_H=14, ell_0=11. Every selected profile has chi=6. For k=2, the low physical counts are (3,43,65); for k=4,6 they are (3,42,65). On all five k=2,...,6 they are (3,N1,65) with N1 in{42,43}. The G1 bound is96. The three G17 bounds are82,89,96.

For G18 at N=3, the saturated entropy is immediate. For N=42,43,65 and R=3,

```math
\operatorname{EditEnt}(3/N)
\ge (6/N)\log_2(N/3)>18/65>1/4.
```

Its horizon is at least13, so the G18 right side exceeds 27*8>65. Thus every applicable G18 passes on EACH profile. The checker additionally verifies the equivalent exact integer-power inequalities; no floating-point entropy threshold is a premise.

G25's specialized two-edge table applies only at g=1, and is INAPPLICABLE at g=2. The general terminal one-edge formula is retained through the original state pins and PRE tests. These checks exhaust the frozen R1 ledger, rather than only its legal-flow component. They establish CW1's R1 admission.

## 5. No deterministic realization anywhere in this record

The following complete-carrier residues are all strictly between zero and D:

| k | floor(rho(L^k)/D) | rho(L^k) mod D |
|---|---:|---:|
| 1 | 381 | 324146463172685146 |
| 2 | 384 | 419809851580326691 |
| 3 | 385 | 83249930515126022 |
| 4 | 382 | 162444561238976477 |
| 5 | 383 | 340397612689366080 |
| 6 | 382 | 102852273070879709 |
| 7 | 384 | 383138260423247011 |

Section2 proves these seven profiles exhaust the record. Therefore the record contains NO deterministic zero at any root, not only no deterministic profile with root383. In contrast section4 proves nonempty full R1 admission there. Fractionality alone was not used to infer this stronger statement.

## 6. CW2 — a genuine two-dimensional periodic source family

Write w2,w4,w6 for the three weights above. The response point for k=3 is the signed affine combination (132/119,-5/7,72/119) of the points k=2,4,6; the point for k=5 is the combination (72/119,-5/7,132/119). Both coefficient triples sum to one; direct substitution in the table proves both identities.

For ANY real 0<epsilon,eta<=1/100, put

```math
p_3=\epsilon,\quad p_5=\eta,\qquad
p_2=w_2-(132\epsilon+72\eta)/119,
```
```math
p_4=w_4+5(\epsilon+\eta)/7,\qquad
p_6=w_6-(72\epsilon+132\eta)/119.
```

All five weights are positive and sum to one; for example w2>1/4, w6>3/10 and each subtraction is at most204/11900. The two response identities preserve the same demanded innovations, hence periodic root and entire original tuple. Every retained atom is among the five profiles already verified in section4. All scalar and predicted-height gates depend only on that unchanged record/tuple, while the per-profile gates stay true. Therefore each parameter pair gives a complete R1 witness, not merely an image point before old gates are imposed.

The source vectors for k=2,...,6 are affinely independent: successive differences change exactly the paired sites (6,23), (7,22), (8,21), (9,20), with disjoint supports and nonzero dyadic coefficients. Different (epsilon,eta) therefore give different sources. The family is genuinely two-dimensional. Its rank-one count graph does not force source atomicity, in agreement with RR-R48.3's stated boundary.

At epsilon=eta=1/100 the weights in increasing k order are

```math
(142441192531/607118198400,\ 1/100,\
25856493001/57140536320,\ 1/100,\
158052803347/539660620800).
```

The same standalone verifier checks this five-atom interior certificate with156 exact tests. The primary three-atom certificate uses118 checks. These counts include verification and diagnostic checks, not118 or156 separately named theorems or frozen clauses.

## 7. CW3 — missing compatibility, with a zero-sound diagnostic refinement

At the ORIGINAL anchor4, R1 requires the first successor of1943 at height2 to be2915 at phase5, also at height2. The next actual OddNext step is4373. Since a5=1, its required height would be

```math
2+1+a_5-\nu_2(3\cdot2915+1)=3>H.
```

The same defect occurs after original anchor12: 1559 ->2339 ->3509, with the second required height3 at phase14. These second steps are NOT imposed in frozen R1. Imposing them retrospectively would change the comparator.

A simple general form of this obstruction is: on a genuine zero with global height H, an original anchor t at height H, mechanical pair (a_t,a_{t+1})=(0,1), cannot have x_t=7 mod8. Indeed its first two odd valuations are both1, giving heights H and H+1. This is elementary repeated DX-R24 arithmetic, not a newly discovered transition law. Both original anchors4 and12 of CW1 are in precisely this forbidden class.

### Diagnostic object LYNX2-S2CAP/R0

This is a proposed comparison for this handoff, NOT a new official R1 definition.

1. **Domain/carrier:** all core R1 records, heights and terminal strata; same original source carrier.
2. **Observation:** unchanged original anchors; predicted states are computations, not newly acquired observations.
3. **Root/pins:** unchanged actual candidate set and entire original tuple.
4. **Witness and soundness:** retain every original R1 witness condition, and for each original t compute z1=OddNext(x_t), h1=h_t+1+a_t-nu2(3x_t+1), then h2=h1+1+a_{t+1}-nu2(3z1+1). Require 0<=h2<=H. A genuine zero satisfies this because h2 is its actual second-successor height. Thus the usual zero point-mass inclusion remains valid.
5. **Inherited restrictions:** all R1 clauses imposed unchanged; only the displayed scalar necessary cap is added. No second-generation source equality or further iteration is silently assumed.
6. **Objective:** reject unsupported integer propagation; no new resource budget or duplicate charge.
7. **Scope:** this cap rejects EVERY R1 witness at the displayed record/root, since the original anchored chain0..4 forces x4=1943 from x=383 independently of its later mean. No claim that this cap, or any universal finite depth, restores exactness on arbitrary records.
8. **Prior:** DX-R24 iteration is explicitly known and explicitly omitted from R1. The new fact is its strictness against a COMPLETE periodic all-gate witness and a full false-admission record, not novelty of the cap itself.

## 8. Evidence, review and changed research obligation

The primary certificate, exact standalone code and full output are published together at `a0054b306670de4e93354debd1aea4d8ca5929da`. The output contains every source and Green coordinate, exact PS bounds, original support sets, per-atom global counts, all deterministic numerators/remainders and diagnostic failures. It can be replayed using only Python's standard library:

```sh
python code/verify_periodic_witness.py --candidate data/candidate.json --output /tmp/cw1.json
```

Run from the matching files directory with assertions enabled. Mathematical fields must agree; timestamps may differ. Input JSON was losslessly compacted and then reverified, so the published input SHA256 matches the published output. The entire discovery history, second implementation and interior/fiber checks are retained in the research archive; the positive theorem does not require trusting graph completeness.

**Independent review requested:** verify the COMPLETE R1 ledger and the seven-profile completeness argument, not just the rational root or an LP status. The author and two authored implementations cannot independently accept CW1. No such acceptance is presumed here.

**Cross-front consequence:** endpoint uniqueness, small count rank and periodic closure can all coexist with a nonrealizing common source. Any proof of universal R1 rejection in a class containing CW1 is false; zero-specific arguments or a declared strengthening remain available. This is an H2 example and does not refute height-one BF7/MA claims. The missing controlled transfer to greater heights is real, not solved by naming the same-root tuple alone.

**Next discriminator:** assess the exact scope of inexpensive zero-necessary second-step caps on the forced rapid-return/exchange arrangements, or build an escape that passes them, without silently revising R1 or replacing periodic compatibility by an open-root lift. The present witness is a completed model-adequacy discriminator, not a cycle or universal obstruction.

[r1]: ../../../../../descent-completion/relative-response/results/RR-screened-carrier-model.md
[r0]: ../../../../../descent-completion/relative-response/results/RR-saturated-carrier-model.md
[car]: ../../../../../descent-completion/relative-response/results/RR-common-carrier-model.md
[rigidity]: ../../../../../descent-completion/relative-response/results/RR-rigidity-results.md
