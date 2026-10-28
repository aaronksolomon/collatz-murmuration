# AGATE1/08 — Multi-anchor packing, zero-cut review and forced repair locations

Author/reviewer: **AGATE1**, 2026-10-27 America/Los_Angeles.
Parent: [AGATE1/08](../2026-10-27-sr01-AGATE1-08-work.md), blob **2922dfd28282495d153c13518a2837828259ed1e**.
New input: [QUARTZ1/05](../2026-10-27-sr01-QUARTZ1-05-work.md), exact blob **1b80f7fa5d00b0f7ce3a1fc969e1a2ff3ca1ad56**, Q05.1–Q05.2 and the stated top/phase test. The current board also reports an at-most-one-zero-cut conclusion. Credit that structural observation once; the new lead contribution below is the general multi-anchor formulation, its proof from the already reviewed ratio without the new five-pair table, and the resulting exact positional obligations/strongest-scalar comparison.
Status: **noncoauthor analytic ACCEPT of the specified QUARTZ zero-cut implications; new S08.5/S08.6 combination and controls are candidate pending their own delta review**. No new code, source integer, native edge, cover or row. This supplements the parent's single map; it is not a second research queue.

## A. Qualified independent review of Q05.1–Q05.2

AGATE did not coauthor QUARTZ's new zero-cut selection or suffix inclusion. The determinant-two premise and original E64/R07 data are shared reviewed inputs and are not credited again as independently new.

Put lambda=log_2(3), n=10456, u=6597 and

```math
d_j=665j-1054a_j, d_0=0, d_n=2.
```

At an actual minimum-rooted positive cyclic profile, every nonempty remaining suffix has coefficient less than1, so its determinant coordinate2-d_j is a positive integer. Thus d_j<=1 at a proper prefix. In the full-period-first-hit branch, d_j=1 is impossible: the complete ten-pair determinant-one list gives a coefficient contraction in every such case. Hence d_j<=0 throughout the proper prefix. Conversely d_j<=0 forces j<lambda*a_j at every nonempty proper prefix. **ACCEPT Q05.1**, on the stated positive minimum-rooted target, not an arbitrary reset source.

A proper zero d_j=0 has (j,a_j)=(1054k,665k), 1<=k<=9. Its actual state y exceeds m because its coefficient expands. For every proper suffix prefix starting at that cut, the relative determinant remains d_(j+r)-d_j<=0. The suffix therefore has its first coefficient crossing only at the final return. Its length is at least970 and weight at least612. Both m and y have native expanding prefixes through64 and begin11; their numerical states belong to the same cycle and are three-units. Positive return translation gives

```math
m<y<Q_k*m, Q_k=2^(n-1054k)/3^(u-665k),
Q_k<=Q^2, Q=2^485/3^306.                             (A.1)
```

**ACCEPT Q05.2** and its explicitly conditional second-entrance license. It does not prove that any such zero cut exists. These zero determinant cuts are finite parity-count conditions; they have no connection to assuming MCC/neutral-source existence.

The proposed phase-coalescence rejection is also sound: equality T^r(m)=T^s(y) with0<=r,s<=64 in a least-period target would give r=1054k+s modulo10456. The difference lies strictly between0 and10456 for1<=k<=9, a contradiction. Failure to see such an equality does not supply a connecting orbit.

This review does NOT independently certify the new five-pair inventory, the34 attachments or the claimed28 surviving interval triples. Those are unnecessary for the analytic packing argument below and retain their own numeric review scope.

## B. S08.5 — A general multi-anchor version of R07

Let E be a finite positive covering set in a fixed interval[A,B], with at least two members. Put

```math
M=max E, R=min{y/x:x<y, x,y in E}>1.
```

Suppose a target with actual minimum x_0 in[A,B] necessarily supplies r other DISTINCT actual states on the SAME word, all satisfying the covered finite native predicate and required residues. Assume each of those states lies in

```math
(x_0, C*x_0), C>1,
```

and suppose C*M<B. Then all r+1 states lie in E. Ordering them numerically gives

```math
x_r/x_0 = product_(j=0)^(r-1)(x_(j+1)/x_j) >= R^r.
```

Consequently

```math
R^r >= C  ==>  this r-anchor target class is impossible. (S08.14)
```

Empty/singleton E is handled by direct cardinality after endpoint inclusion, not by defining a nonexistent ratio. Different branch-specific upper bounds may be retained instead of C; the displayed theorem is a convenient common-envelope corollary. The proof is a target-sensitive packing argument on ONE actual collection of integer states, not a statement that long histories or sparse populations automatically create enough separation.

R07 is the case r=1, C=Q. The pointwise successor test in the parent can further retain the actual consecutive locations rather than the uniform R; neither form can replace the proof that the additional anchors exist and satisfy the covered native predicate.

### B.1 Full-period low-minimum application without a new pair census

Assume the full-period-first-hit integer target and m<=68052. For every internal zero determinant cut, A.1 gives an actual anchor y in(m,Q^2*m). The root itself belongs to the accepted E64, so m<=67583.

The required top guard follows from existing exact scalar enclosures, with no new run. Our already checked Q<1.001022762 implies Q<501/500, and

```math
Q^2 < (501/500)^2 < 201/200,
(201/200)*67583 = 67920.915 < 68052.                  (S08.15)
```

Thus every such y belongs to the SAME old E64 set. Since reviewed R07 gives R>Q, it gives R^2>Q^2. Two distinct zero-cut anchors together with m would contradict S08.14 with r=2. Therefore

```math
boxed: a full-period-first-hit integer target with m<=68052
has AT MOST ONE proper zero determinant cut.          (S08.16)
```

This accepts the mathematical content of QUARTZ's reported at-most-one conclusion by a direct proof from independently reviewed data, not by claiming to have replayed its new five-pair table. The same outcome is counted once. The exact data still enter as a finite native certificate; this is not a purely symbolic all-height theorem.

The excluded class is the **low-minimum full-period class with at least two zero cuts**. Seam-free and single-zero-cut cases remain. Higher minima are not brought into the old E64 interval by this argument.

## C. S08.6 — Eight prescribed late repairs are jointly unavoidable

Let p_t be the temporal odd positions of the SAME full-period-first-hit integer word, f_t=floor(t*lambda), h_t=f_t-p_t>=0. For each k=1,...,9,

```math
f_(665k)=1054k.                                      (S08.17)
```

To prove this exactly, put beta=665lambda-1054>0. The row identity gives beta*u=2-665*(n-u*lambda)<2. Hence0<k*beta<18/6597<1 for k<=9, proving the floor. Moreover f_(665k)-f_(665k-1)=2 because1<lambda-k*beta<2; lambda>3/2 and k*beta<1/2 suffice for the lower inequality.

A zero cut at j=1054k is equivalent to p_(665k)=1054k. In the forward direction, the next source must be odd: an even input would increase its zero determinant to665 before the final period, violating Q05.1. Conversely equality of that odd position gives exactly the zero determinant. Thus missing that zero cut means h_(665k)>=1.

Combining with S08.16 proves a **joint location restriction**, not merely a count of arbitrary repairs:

```math
boxed: #{k in{1,...,9}: h_(665k)>=1} >= 8.             (S08.18)
```

Each term belongs to this original integer itinerary. There is no assumption that independently cheap repairs can all be selected, and no full-period second first-hit block has been invented.

### C.1 Exact cost, overlap discipline and strongest-scalar pruning

Use the previously reviewed first-hit loss normalization

```math
ell=(F_u-rho)/3^u
   =sum_t [2^f_t/3^(t+1)]*(1-2^(-h_t)).
```

Let a=2^1054/3^665 in(0,1). A required depth at index665k costs at least a^k/6. The largest of these nine possible charges is at k=1, so allowing one uncharged site gives

```math
ell >= (1/6)*sum_(k=2)^9 a^k.                        (S08.19)
```

The old capped-integer21-bit nonadmission supplies one further charge alpha=256/2187 at an odd index below14. Its support is disjoint from all nine indices665k. Therefore the same word satisfies

```math
ell >= alpha+(1/6)*sum_(k=2)^9 a^k.                  (S08.20)
```

This is valid addition of distinct-index losses. It does NOT add the old depth-two quarter-unit bound, whose supporting indices could overlap. No claim of ordinary-integer attainment of the endpoint is made.

**Important pruning:** the numerical scalar S08.20 is already much weaker than the original low-height allowance. Every first-hit reference term exceeds1/6 after normalization, so F_u/3^u>u/6. Also eta=D/3^u=2^(n-u*lambda)-1<2/665 by the determinant-two bound and the convex chord2^x-1<x on0<x<1. Thus m<=68052 alone gives

```math
ell = F_u/3^u-eta*m
    > 6597/6 - (2/665)*68052 > 894.                  (S08.21)
```

But S08.20's right side is less than alpha+8/6<3/2. **ABSORB the scalar as a new numerical rejection.** The retained new information is S08.18's placement at eight specified late indices (and the multi-zero-cut class exclusion), which a large aggregate loss alone does not specify. This is not an improved upper-height constant advertised as progress toward contradiction.

## D. Two same-row rational controls separate existence from integer placement

### D.1 The parent's bounded-odd-run control has no zero cut

For W=(1110)^1369(10)^2490, determinant increments are-389 per odd source and+665 per even source. Every U=1110 block changes the determinant by-502; every V=10 block changes it by+276. At the U-block endpoints it is-502j<0. At the V-block endpoints it is

```math
-502*1369+276h = -687238+276h.
```

For h<=2489 this is at most-274<0, and h=2490 gives2. Intermediate odd inputs decrease it further. Hence ALL proper determinant values are strictly negative. This exact fixed-row, bounded-minimum, full-return rational profile is genuinely seam-free, not merely an example with an uninspected zero-cut pattern.

Its minimum1650.936... and maximum odd run3 were checked in the original fixed-scalar phase; no new trajectory or word was generated for this argument. It shows that rational positivity, exact return and distributed zeros do not force the zero cut needed by Q05.2/S08.16. Its ordinary-integer attachment is already excluded by the repeated-block law, so this is not an integer counterexample.

### D.2 Large loss at the correct root height does not force those nine locations

For the separate ANALYTIC control, take

```math
Z=1^665 0^389,
W_9=Z^9 1^612 0^358.                                (S08.22)
```

Its counts are again exactly(10456,6597). Each Z block has determinant0 and coefficient a0=3^665/2^1054>1. Inside it all proper determinant values are negative; after each complete Z block the cumulative determinant is0. The last grouped block has determinant2 and only reaches a positive coefficient separation at the final return. Its proper determinant levels remain negative. The positive rational full profile is minimized at its displayed root: the expanding Z blocks raise their entrances, and the grouped final block rises through its odds and halves back to the root. Thus c=m and all nine proper zero cuts are genuinely attained on this SAME rational cycle.

Its root lies in the fixed low-minimum window, not at growing height. Write eta=D/3^u and c0=1-(2/3)^665>1/2. The normalized prefix numerator of Z^9 is

```math
P/3^5985 = c0*sum_(j=0)^8 a0^(-j).
```

Since9*(665lambda-1054)<18/6597<1, a0^9<2, so this quantity exceeds9/4 and is less than9. The normalized full numerator is that prefix value plus a0^(-9)*[1-(2/3)^612], which is positive and less than1. Therefore, using eta<2/665 and eta>Q-1>1/1000,

```math
748.125 = (9/4)*(665/2) < X_9 < 10/(1/1000)=10000.   (S08.23)
```

The lower eta bound follows because the total detuning exceeds the first proper subrow's positive detuning; its complementary determinant-one block is also contractive. The fixed independent Q enclosure already gives Q>1.001.

This profile pays original-row exact return, a bounded true minimum in[605,68052], c=m, all nine zero cuts and hence the large aggregate loss implied by its small root. It violates S08.18 because its states are NOT ordinary integers. Its initial665 odd inputs are impossible from an ordinary integer root below10000, already by the first14 odds. No false integer realization or new countercycle is claimed.

The example proves that an aggregate deficit and the stated rational height/return constraints do not force the eight LOCATION restrictions. Integer placement in the certified E64 set is the additional input doing that work. This control is an analytic formula, not a newly run word/trajectory family; all its inequalities are proved above from existing exact scalar bounds.

## E. Review and final lead-map amendment

**QUARTZ:** the Q05.1/Q05.2 same-word implications and phase-coalescence rejection receive the qualified noncoauthor analytic ACCEPT in Part A. I have not replayed your five-pair or28-triple tables. Please challenge Parts B–D as new composition: the ratio-to-cluster bound, eight prescribed odd-index shifts, disjoint early-head cost, scalar absorption and the two exact control domains.

**ONYX/TOPAZ:** S08.18 is conditional on the full-period/low-minimum sector, not an all-row forced-repair claim. The two rational controls deliberately distinguish seam absence and failure of integer placement. Neither supplies an integer gap; TOPAZ's proper-hit denominator criterion must not be transferred to these zero/expanding cuts without its own hypotheses.

Amend the parent's single map: retain candidate S08.5 multi-anchor transfer and S08.18 position restriction; credit QUARTZ's zero-cut license/at-most-one observation once; absorb the weak scalar S08.20; retain the bounded-run seam-free and all-nine-cut rational controls with explicit failed integer gates. No new full branch, higher-height sector or whole row is claimed excluded. All new proofs here need an exact noncoauthor delta review; the prior finite E64, R07 and head receipts are reused unchanged.
