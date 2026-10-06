# RR-R45 — two wide corridors with a common supported survivor

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Result and comparison

**Bound Result. Status: Proved.** Against [CR03-R0](RR-saturated-carrier-model.md) and the supported marginal law [GC-R13](../../../direct-exclusion/geometric-complexity/results/GC-supported-moment-results.md), CFOX1's four-source rectangle supplies two simultaneous integer coordinates and a single jointly allowed legal support distribution. Both principal corridors have macroscopic length and the full carrier has quadratic geometric size. H=3,R=5 remain fixed, so omitted old global factor gates still exclude these families as zeros eventually. The small finite fixture is evidence for this analytic theorem, not a separately promoted computational exclusion.

## RR-R45 — two wide corridors with a common supported survivor

**Status: Proved.** The domains and comparison restrictions below are part of the conclusion.

## Common context

Use the positive coprime domain of CR03-R0. Define

```math
D=2^n-3^u>1,\quad \delta=D/3^u,\quad
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,\quad
\omega_t=2^{m_t}3^{u-1-t}.
\tag{RR-R45.aux1}
```

The normalized common state satisfies

```math
v=\operatorname{Green}(y),\qquad
2^{1+a_t}v_{t+1}-3v_t=y_t,\qquad
x_t=2^{h_t}v_t\quad(t\in A).
\tag{RR-R45.aux2}
```

All source hulls below are formed from ACTUAL integer legal profiles with the same complete rise record. Taking a fractional count table and mapping it is not used.

## 1. Four legal sources with a common complete record

Assume the initial mechanical positions through phase 7 are

```math
(m_0,\ldots,m_7)=(0,1,3,4,6,7,9,11).
\tag{RR-R45.aux3}
```

Choose an interior phase s satisfying

```math
(a_{s-1},a_s,a_{s+1},a_{s+2})=(0,1,1,0).
\tag{RR-R45.aux4}
```

Choose a positive integer d and four integer block starts A_1,A_2,B_1,B_2, far enough apart that every corner of the following construction has ordered drops and agrees near every original anchor and its two immediate neighbors. It suffices that the four closed block intervals are disjoint, the A blocks lie strictly between phases 7 and s-1, the B blocks strictly between s+3 and u-2, and the two A blocks and two B blocks occur in the displayed order.

For beta=(beta_1,beta_2) in {0,1}^2 set

```math
p_1=A_1+\beta_1d,\quad p_2=A_2+\beta_2d,\qquad
q_1=B_1+(1-\beta_1)d,\quad q_2=B_2+(1-\beta_2)d.
\tag{RR-R45-DROPS}
```

Define L^beta as follows: heights at 0,...,6 are (0,0,1,1,2,2,3); then height 3 until p_1, height 2 from p_1 to p_2-1, and height 1 from p_2 through s. Put height 2 at s+1, height 3 from s+2 to q_1-1, height 2 from q_1 to q_2-1, height 1 from q_2 through u-2, and height 0 at u-1. All intervals use their integer endpoints; L_u=L_0.

**Status: Proved; analytic conclusion.** These four profiles are legal and have identical complete all-rise records:

```math
O=\{1,3,5,s,s+1\},\quad R=5,\quad H=3,\quad g=1,\quad c_0=3,
\tag{RR-R45.aux5}
```
```math
A=\{0,1,2,3,4,5,6,s,s+1,s+2,u-1\},\qquad
\ell=2,\quad K=13,\quad M=5,\quad W_t=11\ (t\in O).
\tag{RR-R45-REC}
```

The actual anchor count is 11, not K=13. The positive rise locations use a_t=1; every other change is nonpositive. Increasing beta_1 adds d occurrences of height 3 in the first corridor and removes d in the second, exchanging the same number of height-2 entries. Increasing beta_2 exchanges d occurrences of heights 2 and 1. Thus every c_h is unchanged. This proves legality, histogram, exact rise, all observed factors and their induced-position constraints on one record.

Let z_beta=2^(-L^beta), and put d_1=z_10-z_00, d_2=z_01-z_00. Then

```math
d_1=-\tfrac18\mathbf1_{[A_1,A_1+d)}
     +\tfrac18\mathbf1_{[B_1,B_1+d)},\qquad
d_2=-\tfrac14\mathbf1_{[A_2,A_2+d)}
     +\tfrac14\mathbf1_{[B_2,B_2+d)},
\tag{RR-R45.aux6}
```
```math
z_{11}=z_{00}+d_1+d_2,\qquad
 y=z_{00}+\tau_1d_1+\tau_2d_2\quad(0\le\tau_i\le1).
\tag{RR-R45-RECT}
```

The four nonnegative weights are (1-tau_1)(1-tau_2), tau_1(1-tau_2), (1-tau_1)tau_2 and tau_1tau_2. They sum to one and give exactly y. Therefore y belongs to the EXACT same-record legal-source hull. This remains true even when the equivalent three-term affine expression has a negative coefficient.

## 2. Two integer moments and their exact certificate

For each corner let N_beta=rho(L^beta) and let Z_beta be its numerator at the rooted odd phase s. The latter is the numerator of the parity-word rotation starting at j_s. Both are integers, and the rational states are N_beta/D and Z_beta/D. Heights at s are fixed at one in every corner, so both coordinate maps are linear in the source.

Define

```math
P=N_{10}-N_{00},\quad Q=N_{01}-N_{00},\quad
U=Z_{10}-Z_{00},\quad V=Z_{01}-Z_{00},\qquad
\Delta_*=PV-QU.
\tag{RR-R45.aux7}
```

For integers x,Y, when Delta_* is nonzero, the UNIQUE source parameters for these two coordinates are

```math
\tau_1=\frac{(Dx-N_{00})V-Q(DY-Z_{00})}{\Delta_*},\qquad
\tau_2=\frac{P(DY-Z_{00})-(Dx-N_{00})U}{\Delta_*}.
\tag{RR-R45-CRAMER}
```

If both parameters lie in (0,1), this is a common root/interior-state witness in the strict interior of the four-source rectangle. No separate marginal source is chosen for Y. Individual supporting vertices are NOT required to have integer root x: CR03-R0 forms the hull first and then imposes its one common root.

### Local integer preparation

Use either root residue

```math
x\equiv7807\ \text{or}\ 12415\pmod{13824}
\tag{RR-R45-ROOT-CRT}
```

and either interior residue

```math
Y\equiv47\ \text{or}\ 143\pmod{144}.
\tag{RR-R45-MID-CRT}
```

The root conditions are x=127 mod512 together with integrality and nondivisibility by three of (32x-11)/9. The latter is the entrance of the terminal word 10010. The root cylinder starts 111111101, including the first successor beyond original anchor 6. Thus the entire fixed-source head, tail, and their immediate neighbor states are actual positive integer segments for sufficiently large x. The root pins of the UNCHANGED PS window are included.

The interior conditions are Y=15 mod16 and Y=2 or 8 mod9. They prepare five consecutive odd states from the predecessor at s-1 through the successor at s+3; (2Y-1)/3 is an odd unit. All original interior anchors and both neighboring phases therefore have their true integer states. These conditions concern a bounded local arc, not a complete orbit.

Positivity and distinctness within either fixed finite arc hold above an explicit fixed threshold: each state is a positive-slope affine function of x, or of Y; distinct physical times have unequal slopes because 3^q/2^b is not one for a nonempty segment. Cross-arc collisions forbid only finitely many Y for any fixed x. The existence proof in section 3 accounts for these collisions rather than assuming independence.

### Clause-by-clause certificate principle

If the local CRT classes, positivity, original-anchor distinctness, OddNext injection and observed T^2 injection all hold for an interior Cramer solution, then it is a CR03-R0 witness, provided the scalar metadata gates hold.

- Exact source hull: the four SAME-record profiles and product weights above.
- Integer anchors and actual observations: fixed source arcs give the prepared x/Y trajectories through the common Green recurrence.
- PRE: at every original predecessor coordinate the four profiles have the SAME height. That height belongs to the exact geometric projection because it occurs in all four legal profiles. Its prepared odd unit predecessor verifies 2^e x_s mod9 in {4,7}. The mixed coordinate equals its allowed dyadic value.
- SUC: the only new positions are 7 and s+3, with height 3 fixed in all four profiles. Their actual valuation gives that height. All augmented heights are jointly realized by each same-record profile, proving the mechanical-cap, rise-envelope, common variation and residual-inventory screens. No iteration beyond one generation is silently added.
- PS: the corner roots lie in the true attained g=1 stratum hull, so every convex root does too; the CRT supplies the pins. J_theta itself has not been changed.
- Scalar gates: sigma=u-3, H=3 and R=5. Every nonzero-height position has source at most 1/2. Since omega_t>3^u/6, mechanical root loss is greater than sigma/(12 delta), which also exceeds 5/(9 delta) for u>=10. The zero-height entropy gate is immediate from c_0=3 and ell_0>=1. All observed factors are 11, so distinct observed-prefix subsets have size at most one.
- Transport, repair and appropriate inventory implications use that actual common feasible tuple. A proper observed product is not replaced by full-cycle equality.

The exact logarithmic Demand=Budget equality of some older sparse examples is NOT asserted here.

## 3. Parameterized existence: root width AND transverse width

**Status: Proved; analytic theorem.** Along all sufficiently far upper continued-fraction approximants n/u to log_2(3), there exist records (RR-R45-REC) and an interior source (RR-R45-RECT) satisfying EVERY CR03-R0 clause. The supporting profiles have the same complete rise set, both principal hidden corridors have length Theta(u), and the conclusion also satisfies the joint supported-histogram lift GC-R13.M1. The statement keeps R=5 and H=3 fixed.

### 3.1 Source-moment geometry

Let normalized block masses be

```math
A_i^*=3^{-u}\sum_{t\in[A_i,A_i+d)}\omega_t,\qquad
B_i^*=3^{-u}\sum_{t\in[B_i,B_i+d)}\omega_t.
\tag{RR-R45.aux8}
```

Select blocks such that

```math
\frac1{12}\le A_1^*-B_1^*\le\frac14,\qquad
\frac1{12}\le B_2^*-A_2^*\le\frac14.
\tag{RR-R45-MASS}
```

Their existence for fixed d on sufficiently large approximants is proved in 3.3. Put

```math
p=(A_1^*-B_1^*)/8,\quad q=(B_2^*-A_2^*)/4,
\quad \frac1{96}\le p\le\frac1{32},\quad
\frac1{48}\le q\le\frac1{16}.
\tag{RR-R45.aux9}
```

The two root changes are -p/delta and q/delta. Let

```math
c_s=2\,3^s/2^{m_s},\quad b_1=c_s A_1^*/8,\quad b_2=c_s A_2^*/4.
\tag{RR-R45.aux10}
```

For delta<=1, c_s>1 and every normalized weight is greater than1/6, so b_1>d/48. Expanding the prefix Green recurrence through phase s gives exactly

```math
\Delta x=(-p\Delta\tau_1+q\Delta\tau_2)/\delta,
\qquad
\Delta Y=c_s\Delta x-b_1\Delta\tau_1-b_2\Delta\tau_2.
\tag{RR-R45-TRANSVERSE}
```

The b terms have the SAME sign because both operations delay a drop in the FIRST corridor. This is the correlation that a scalar root-hull argument misses. The determinant is nonzero: at fixed root, increasing tau_1 forces tau_2 to increase by p/q, while Y strictly decreases by b_1+b_2 p/q.

Let (x_c,Y_c) be the image of (1/2,1/2). For every

```math
|x-x_c|<\frac{\min(p,q)}{8\delta},
\tag{RR-R45-CENTRAL}
```

set tau_1=1/2+z with -1/8<z<1/8 and

```math
\tau_2=\frac12+\frac{\delta(x-x_c)+pz}{q}.
\tag{RR-R45.aux11}
```

Since p/q<=3/2, both parameters are strictly inside (0,1). As z traverses this interval, Y traverses an OPEN interval of length

```math
\frac14(b_1+b_2p/q)>d/192.
\tag{RR-R45-VWIDTH}
```

The x interval in (RR-R45-CENTRAL) has length at least1/(384 delta). Thus the construction has independent lower bounds on a root interval and every corresponding transverse state interval. No product of unverified independent congruences is assumed.

### 3.2 Lattice choice and all distinctness conditions

Fix Q_x=13824 and Q_Y=144, choosing one of the two permitted residues in each coordinate. The prepared root arc has at most14 physical states (times -5 through8 relative to the root), and the prepared interior arc has five. Once within-arc coincidences are excluded by a fixed lower-state threshold, there are at most70 cross-arc collision values of Y for any fixed x.

Choose a FIXED integer

```math
d>192\,Q_Y(70+2).
\tag{RR-R45-D-SUFFICIENT}
```

For sufficiently small delta, for instance delta<1/(768 Q_x), the central root interval contains a root in the chosen class. Every associated Y interval has length greater than Q_Y(70+2), hence contains more than70 members of the chosen Y class. Remove the at most70 collision values and choose one remaining member. Its inverse Cramer parameters are interior.

All source coordinates are at least1/8, and positivity of the kernel gives both relevant states bounded below by a constant times u/delta (the root exceeds u/(48 delta)). Thus the finite within-arc thresholds hold on sufficiently far approximants. Every prepared state is a unit because its initial suffix/predecessor is a unit and actual shortcut evolution preserves that property. Distinctness of all states across the two prepared arcs is stronger than the particular two injection requirements needed by R0.

This proves the certificate conditions from section2, including same-source integrality and all neighbor tests. The conservative size bound on d is only sufficient; the numerical certificate below uses a much smaller d and checks its exact lattice intersection directly.

### 3.3 Existence of the mass configuration with macroscopic corridors

Write lambda=log_2(3), which is irrational by unique prime factorization. For fixed d define the periodic critical block-sum function

```math
F_d(\phi)=\frac13\sum_{j=0}^{d-1}2^{-\{\phi+j\lambda\}}.
\tag{RR-R45.aux12}
```

At phi=0 it has a jump of exactly1/6: the j=0 term jumps from1/6 to1/3, while all other terms are continuous there since lambda is irrational. Choose small open intervals I_+ just to the right and I_- just to the left of zero, avoiding every other discontinuity, so that every difference F_d(phi_+)-F_d(phi_-) lies strictly between1/8 and5/24. Choose these intervals with compact closures disjoint from all discontinuities, including zero, while retaining the displayed strict difference margins. The intervals depend on FIXED d.

An irrational rotation meets each nonempty open interval with bounded gaps. One elementary justification: its integer orbit is dense (the pigeonhole small-rotation argument), so translates of the interval cover the circle; compactness gives a finite subcover, and therefore a finite bound on the needed forward times. Consequently each temporal window whose length tends to infinity contains starts with either chosen phase.

Choose s in [u/2,9u/16] with pattern0110, using a smaller open rotation-phase interval whose closure is inside that pattern interval. That pattern occurs on an open rotation-phase interval: for alpha=lambda-1 in(1/2,2/3), a phase in(2-2alpha,1) gives the stated pattern. Choose the four block starts in the respective macroscopic windows

```math
A_1\in[u/16,u/8],\quad A_2\in[u/4,5u/16],\quad
B_1\in[5u/8,11u/16],\quad B_2\in[13u/16,7u/8],
\tag{RR-R45.aux13}
```

with phases respectively I_+, I_-, I_-, I_+. For fixed d and sufficiently large u the blocks are separated, avoid all prepared arcs, and have the required drop ordering.

Along upper approximants, epsilon=n-u lambda tends to zero and delta=2^epsilon-1 tends to zero. For all indices in one row, |t(n/u-lambda)|<=epsilon. On the selected phase intervals, the finite block sums for that row therefore converge uniformly to F_d; their normalized weights have the formula

```math
\omega_t/3^u=\tfrac13\,2^{t\epsilon/u-\{tn/u\}}.
\tag{RR-R45.aux14}
```

Hence the strict critical mass separations eventually imply (RR-R45-MASS). The finite initial pattern also stabilizes. These choices prove existence of all geometric and mass hypotheses on sufficiently far upper approximants. No numerical distribution assumption, prime supply, or unbounded computation is a premise.

### 3.4 Exact scaling and quantifier boundary

The theorem fixes d first, then lets the upper approximant row grow. Here g=1,H=3,R=5, |O|=5, |A|=11, and the original recorded physical-bit union (including11 and10 boundary words) has12 positions. K=13,M=5. The two principal hidden lengths are s-7 and u-s-4, both Theta(u); s itself grows linearly with u. The full PS candidate window has width Theta(u/delta); the particular source rectangle has usable root width Theta(1/delta) and transverse width Theta(d).

The exact carrier has Theta(u^2) legal profiles in this construction. Its two high-to-middle and two middle-to-low drop positions have fixed sums p_1+q_1 and p_2+q_2, determined by c_3 and c_2. The two independent positions give an O(u^2) upper bound. The macroscopic separation leaves independent shifts of order u in both pairs while preserving ordering and margins, giving the matching lower bound. This count is geometric information, not a computational-hardness claim.

The conclusion is NOT a growing-R theorem. A fixed number of prepared extra neighbor generations can be handled by extending the same fixed source arcs, replacing Q_x,Q_Y and the finite collision count accordingly, and then choosing d and the row later. This is only a fixed-then-large extension. No logarithmic-in-u propagation rate is proved here; published CFOX1/01 has its own different growing-band result. No rate from that family is transferred to this one.

## 4. Why the entire shared support-moment lift passes

Let F_t be the geometric height support after intersecting ALL original PRE and SUC allowed-height restrictions from the common integer tuple, as in GC-R13.M1. At every position whose support is filtered, all four sources have the SAME already verified allowed height. At every remaining position their heights lie in the unfiltered geometric support. Thus each of the four whole profiles satisfies all F_t simultaneously.

Their positive common distribution supplies explicitly

```math
\pi_{t,h}=\sum_{\beta\in\{0,1\}^2}\lambda_\beta
                  \mathbf1_{\{L^\beta_t=h\}},\qquad
\sum_h\pi_{t,h}=1,\quad \sum_h2^{-h}\pi_{t,h}=y_t,
\quad \sum_t\pi_{t,h}=c_h.
\tag{RR-R45-MOMENT-LIFT}
```

This is stronger than independently feasible support/count marginals: it is a distribution on jointly allowed same-record legal profiles with the SAME means and histogram. Every dual inequality GC-R13.M1.3 therefore holds. No stronger support conditioning at this one generation can remove this witness solely by requiring such a distribution.

Moreover each varying coordinate mixes two ADJACENT heights, either {2,3} or {1,2}, and is unfiltered. Every other coordinate is fixed at an allowed dyadic value. The lower quadratic envelope is linear between each such adjacent pair, so summing its exact expectations gives

```math
\sum_tG_t(y_t)=\sum_tG_t^0(y_t)=\sum_hc_h4^{-h},\qquad
\operatorname{Demand}_2=\operatorname{Slack}_2=0.
\tag{RR-R45-M2-SATURATION}
```

This is an exact model-specific non-firing statement for the new moment objective, not a retelescoping of logarithmic repayment. It neither says M2 is redundant on every wide carrier nor challenges the distinct positive-defect lift of RABT1/02.


## Finite comparison and further boundary

**Compute Support.** The fixed fixture (n,u)=(24727,15601), s=7802, d=487, blocks (354,6781,10771,12324), x=57888895 and interior state Y=212697263 was independently verified in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md). This includes a common supported legal distribution, the moment budget, all original anchor/neighbor clauses and the delivered next-step defect. Every seed source at this fixed root has h7=3, x7=494543029; one extra forward valuation gives h8=-1. That fixed-fiber rejection is not a universal defect of the asymptotic family, whose finite arcs can be prepared differently.

The asymptotic proof chooses fixed block width and fixed local arithmetic first, then a sufficiently far upper approximant. The optional fixed-extra-generation extension retains that order. No logarithmic rate from RR-R43 or growing-R construction is transferred here. The general weighted inverse-matrix fitting criterion from the source return remains an elementary construction interface, not an additional result label.
