# WOLF2/02 — uniform-in-row rejected records with exponential source freedom

Owner: `cr04/WOLF2/02`; [primary](../../2026-09-25-cr04-WOLF2-02-work.md).  
Created: 2026-09-25 08:06 -07:00 (America/Los_Angeles).  
Status: author analytic proofs; independent review of W6--W8 pending. No canonical integration.  
Latest relevant checkpoint: HAWK2/02 remains at blob `81906018a4c8cd8f02de04e651afdf8f0c830124`; FOX2/02 accepts HAWK2-H1--H3. The completed WOLF2/02 audit checks the ORIGINAL H5 record, not the new histogram below. No computation is a premise of these unbounded proofs.

## 1. Exact source interface and the changed obligation

Use the unchanged CR03-R1 core domain, original all-rise record, root window, tuple-conditioned common legal distribution and all inherited gates. Sources:

- [HAWK2-H1/H2](../../2026-09-25-cr04-HAWK2-01-work.md), blob `3b0011b5eaf5d6ea4710983b8c1c859657528c41`: local arithmetic followed by exact histogram/forest determinization; one arbitrary residual corridor is permitted.
- [HAWK2-H4/H5](../../2026-09-25-cr04-HAWK2-02-work.md), blob above: the greedy four-or-five rise schedule and the determinization-then-W2 rejection mechanism.
- [FOX2 independent H1--H3 review](../../2026-09-25-cr04-FOX2-02-work.md#entry-1--hawk2-h1h3-independently-accepted), blob `5c95a842862047605fd497b49e06d479e11990d1`.
- [WOLF2-W2](../../2026-09-25-cr04-WOLF2-01-files/results/corridor-root-cost.md#3-w2-every-descending-corridor-has-bounded-length), proof blob `81d09901d717d1dac4376cecb3f411e0e48607c0`; independently accepted by HAWK2/02 and RAVN2/03 at their exact cited versions.
- [CC-R11](../../../../../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound), blob `eb79bac106bfe8941d964d0c83a40de95b1a5655`: the imported explicit bound $D>2^n/(1000n^{13.3})$.
- [RABT1-SG3](../../../cr03/2026-09-24-cr03-RABT1-03-files/results/screened-response.md), blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`: upper-convergent row supply and the exact sufficient global-screen estimates.
- [Original root window RR-CAR.7](../../../../../descent-completion/relative-response/results/RR-common-carrier-model.md#exact-outer-candidate-set), and [R1 receipt](../../../cr03/2026-09-24-cr03-RABT1-03-work.md#entry-1--exact-shared-revision-cr03-r1), retained at the frozen CR04 baseline.

**Delta:** W5 in the primary removes HAWK2's exceptional determinant gate for $u\ge2048$. W6 supplies infinitely many rows for that original H5 theorem by reusing SG3's existing approximation lemma. W7 goes further: a modified histogram gives one exponentially nonreconstructive, R1-rejected record on EVERY core row with $u\ge2048$, without a near-critical or extra slope restriction. W8 separately proves that infinitely many of these new records have nonempty candidate windows and pass all the named global screens profile-by-profile.

W7's record is DIFFERENT from HAWK2-H5 because its histogram changes. It does not retroactively extend H5's same-record domain or transfer a source face without an inclusion proof. The ambient R1 model is unchanged throughout.

## 2. W6 — the original H5 joint row strip has an infinite supply

**Claim.** There are infinitely many coprime core rows satisfying W5-ROWS, hence infinitely many HAWK2-H5 records rejected by unchanged R1 at all original candidate roots. Their demonstrated legal source subfamilies have cardinality exponential in $u$.

**Proof.** This uses the already stated upper-convergent supply in RABT1-SG3, not a new Diophantine approximation theorem. Put $\lambda=\log_2 3$. It is irrational because an equality $\lambda=p/q$ would give $2^p=3^q$. Infinitely many reduced upper continued-fraction convergents $n/u$ have unbounded denominator and

```math
0<n/u-\lambda<1/u^2.
```

Therefore $0<n-u\lambda<1/u$ and

```math
0<\delta=2^{n-u\lambda}-1<2^{1/u}-1\le1/u.
\tag{W6.1}
```

The last inequality follows from the convexity chord $2^t\le1+t$ on $0\le t\le1$. Eventually $u\ge2048$ and $\lambda<n/u<8/5$. CC-R11 implies $D\to\infty$ along these rows, since its exponential numerator dominates its polynomial denominator, so eventually $D>1$ as well. All core conditions then hold. W5 makes H5-GAP automatic, and HAWK2-H5 rejects its original record. Its $M\ge u/20-2$ gives the stated growing source subfamily. QED.

This fills the missing supply premise in the COMBINED parameter class. It does not count the upper-convergent lemma again, assert a density of these rows, or impose a finite root-search cutoff.

## 3. W7 — one exponentially large rejected record on every sufficiently large core row

### 3.1 Full domain and explicit record

Let

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad
D=2^n-3^u>1,\quad u\ge2048.
\tag{W7-DOM}
```

Set $\alpha=n/u$, $m_t=\lfloor t\alpha\rfloor$, $a_t=m_{t+1}-m_t-1$, and $T=\lfloor3u/4\rfloor$. Positive $D$ implies $\alpha>\lambda>3/2$, while the core strip gives $\alpha<2$.

Retain HAWK2's schedule on this LARGER domain: start $t_0=1$ and, while $t_j+5\le T$, set

```math
t_{j+1}=\begin{cases}
t_j+5,&a_{t_j+5}=1,\\
t_j+4,&a_{t_j+5}=0.
\end{cases}
\tag{W7-SCHED}
```

Let $R$ be the number of starts, put $m=R-1$ and $k=\lfloor m/2\rfloor$, and define the NEW original record $\theta^*_{n,u}$ by

```math
O=\{t_0,\ldots,t_{R-1}\},\qquad
A=\{0,1,u-1\}\cup O\cup(O+1),
```
```math
h_{t_j}=0,\quad h_{t_j+1}=1,\quad
h_0=h_1=h_{u-1}=0,\quad W_{t_j}=11,
```
```math
H=g=1,\qquad c_1=R+k,\qquad c_0=u-R-k.
\tag{W7-REC}
```

Here $m$ is a local count of interior corridors, not the temporal floor $m_t$ or the mechanical root. The observation policy is the unchanged all-rise policy; no hidden parity or source coordinate is observed. Its original anchor count is $2R+2$.

### 3.2 Schedule legality and geometric nonreconstruction

For every cyclic index,

```math
a_t+a_{t+1}=m_{t+2}-m_t-2\ge\lfloor2\alpha\rfloor-2\ge1.
```

Thus $a$ has no adjacent zeros throughout W7-DOM, not merely below slope $8/5$. Also $a_1=1$. The fallback four-step choice is therefore a legal rise whenever the five-step choice is not. The same stopping and spacing argument as HAWK2 gives

```math
T-4\le t_{R-1}\le T,\qquad
T/5\le R\le(T+3)/4,\qquad R\ge u/8.
\tag{W7-SIZE}
```

The last bound uses $T\ge3u/4-1$ and $u\ge8$.

For EVERY interior rise interval, not only the five-step ones, prescribe

```math
L_{t_j+1}=1,\qquad L_{t_j+2}=\varepsilon_j\in\{0,1\},
\qquad L_i=0\quad(t_j+3\le i\le t_{j+1}).
\tag{W7-SUB}
```

In the final island keep only $L_{t_{R-1}+1}=1$ and put the remaining heights through $u$ to zero. Set the initial heights to zero, and choose exactly $k$ of the $m$ variables $\varepsilon_j$ high. Four-step spacing already leaves room for the displayed pattern. There are no new rises after the mandatory one, every fall is legal, and all choices have the exact histogram W7-REC.

Consequently the original carrier contains at least

```math
\binom{R-1}{\lfloor(R-1)/2\rfloor}
\ge\frac{2^{R-1}}R
\ge\frac{2^{u/8-1}}u
\tag{W7-MANY}
```

distinct legal profiles. Their source hull contains an affine copy of the hypersimplex $\{b\in[0,1]^m:\sum b_i=k\}$, of dimension $R-2$. These are whole, exact same-record profiles, not independently selected marginal occupancies.

The no-three-consecutive-four-steps lemma from H5 is NOT needed. That lemma was used to supply enough five-step variable cells on its narrower slope strip; W7 permits a variable cell in every interior interval and removes that dependency.

### 3.3 Exactness of unchanged R1 on this whole record

**Claim.** Every R1 witness on $\theta^*_{n,u}$ is a deterministic legal source at its supplied integer root.

**Proof.** Between each rise successor $t_j+1$ and the next rise start $t_{j+1}$, the complete rise record forces a nonincreasing height-one-to-zero corridor of length three or four. The reviewed original-neighbor isolated-cell argument applies to every such corridor at any actual R1 tuple. The original observed rises and initial constant edge are fixed. The only possibly nonrigid corridor is from $p=t_{R-1}+1$ to the original terminal anchor $u-1$.

HAWK2-H2 now applies: after the short corridors are fixed profile-by-profile, the exact shared histogram determines the counts in the sole remaining nonincreasing corridor, hence their order. Every positive-weight supporting profile is identical. This conclusion concerns the ENTIRE W7-REC carrier, not only W7-SUB. At an admitted integer root the deterministic source is a genuine zero. QED.

### 3.4 Uniform horizon without near-criticality

Write

```math
r=\lfloor(u-9)/12\rfloor,\qquad e=\lfloor r\alpha\rfloor.
```

The dyadic-interval estimate proved in W5 uses only $u\ge2048$ and $\alpha>3/2$, and gives

```math
2^e>2^{26}u^{15}.
\tag{W7-HOR1}
```

For every $0\le t<u$,

```math
\omega_t=2^{m_t}3^{u-1-t}<2^n/3.
```

Indeed $m_t\le t\alpha$ and $2^\alpha/3>1$, so $\omega_t\le(3^u/3)(2^\alpha/3)^t<(3^u/3)(2^\alpha/3)^u$. Applying CC-R11 therefore gives

```math
m_{\mathrm{mech}}
<\frac{u2^n}{3D}
<\frac{1000}{3}u n^{13.3}
<\frac{2^{24}}3u^{15}.
```

Combining with W7-HOR1 yields

```math
4m_{\mathrm{mech}}<2^e.
\tag{W7-HOR2}
```

No upper or lower small-$\delta$ hypothesis was used. This is exactly where the imported polynomial denominator bound replaces H5's near-critical envelope.

### 3.5 Main all-root admission conclusion

The terminal nonincreasing corridor has height drop one and length

```math
d=u-2-t_{R-1}\ge u/4-2>3\lfloor(u-9)/12\rfloor=3r,
\qquad d<u.
```

An R1 admission would be a genuine zero by section 3.3. W7-HOR2 makes WOLF2-W2 apply with $h=1,l=0,q=r$, requiring $d\le3r$. This contradiction proves

```math
\boxed{
\forall(n,u)\text{ satisfying W7-DOM}\quad
\forall x\in J_{\theta^*_{n,u}}:\qquad
\mathscr R^{\mathrm{CR03-R1}}(\theta^*_{n,u},x)=\varnothing.
}
\tag{W7}
```

The quantifiers are ONE EXPLICIT RECORD on each core row, all its candidate roots, all tuples and all supported sources. This is NOT exclusion of every record on a row. No full-cycle conclusion is inferred from how many profiles the constructed record contains.

## 4. W8 — infinitely many of the new rejected records pass the named global screens

**Claim.** In addition to W7-DOM, suppose $0<\delta\le1/u$. Then every legal profile of W7-REC passes G1/G17/G18 and the retained scalar root-loss, zero-height and selected-prefix tests; at the candidate class $91\pmod{108}$ it also passes G25 wherever applicable. The original candidate window contains such a root. These conditions hold on infinitely many rows, by W6's imported upper-convergent supply.

### Exact sufficient-data audit

Every profile of the ENTIRE record has height one and exactly $R$ rises, hence $\chi=2R$. Moreover

```math
R\ge u/8,\qquad R/n>1/16,\qquad
c_1=R+\lfloor(R-1)/2\rfloor\ge3R/2-1\ge4R/3,
```

because $R\ge256$. The metadata $H\le R\le\min(c_1,z-1)$ holds: $z>u/2$ whereas $R\le3u/16+3/4$. The histogram is nonempty in both heights, since $c_1<3R/2<u$.

Each $\omega_t>3^u/6$, so $m_{\rm mech}>u/(6\delta)\ge u^2/6$. With the original horizons $b=\min\{j\ge1:2^j\ge3m_{\rm mech}+1/2\}$ and $\ell_0=\min\{j\ge1:2^j\ge2m_{\rm mech}\}$,

```math
2^b>u^2/2,\qquad 2^{\ell_0}>u^2/3,\qquad b\ge19.
```

For physical low-height counts $N_h\le n$, the smallest G17 right side is $b+1+(2b-1)R>n$. G1 follows from its horizon being at least $b$, or is vacuous at the original horizon boundary. The elementary exact bound

```math
\operatorname{EditEnt}(1/16)
=\tfrac12+\tfrac78\log_2(8/7)>\tfrac58
```

uses $(8/7)^7>2$. Since $R/N_h>1/16$, every applicable G18 right side exceeds $2^{5b/8}>2u>n$ for $u\ge2048$. Likewise the old zero-height right side exceeds $2^{5\ell_0/8}>u$. All original observed factors are $11$, so a subset with distinct observed prefixes has at most one member and passes the selected-prefix gate.

Each high site lowers the mechanical numerator by $\omega_t/2>3^u/12$. Thus every source vertex, and every common convex combination in this exact record, has root loss strictly greater than $c_1/(12\delta)$ and $R/(9\delta)$. These are the actual old scalar inequalities, not a newly weakened test. The class $91\pmod{108}$ has G25 floor zero when that gate applies; otherwise G25 is inapplicable, not a failed extra test.

### Original root-window nonemptiness

For $g=1$, RR-CAR.7 has upper numerator $\rho(w(0))$ and lower numerator

```math
\rho_1^-=3^u+2^{n-2}-3\,2^{u-1}.
```

Therefore

```math
\rho_1^-/D<\frac{1+(1+\delta)/4}{\delta},\qquad
m_{\rm mech}-\rho_1^-/D>
\frac{u/6-3/2}{\delta}>108.
```

The window consequently contains an integer $x\equiv91\pmod{108}$; this class satisfies $x\equiv3\pmod4$ and $4x\equiv1\pmod3$, the unchanged original root pins. This is only a candidate root, NOT a feasible anchored tuple or tuple-conditioned common source. W7 proves there is no R1 admission at any of them.

Thus the infinitely many near-critical instances are not explained by an empty legal carrier, an empty original root window, or the named coarse global screens already rejecting every source. No nonvacuity of the full old tuple relation is asserted. Away from this near-critical subclass, W7 still rejects the constructed record but some of those preliminary gates may already fail.

## 5. Shared-object receipt: WOLF-GAP-R0

This freezes the new original-record family for comparisons; it does not revise the ambient admission model.

1. **Domain/carrier/strata:** W7-DOM; the complete original carrier of W7-REC, height one and terminal gap one. W7-SUB is a demonstrated subfamily, not the whole carrier. Other height/gap strata are outside this coverage claim.
2. **Observation/selection:** original all-rise policy, $O,A,h,W$ exactly W7-REC, $|A|=2R+2$. No extra observation, propagated anchor, hidden parity bit or source reconstruction oracle.
3. **Window/pins:** original $J_\theta$ from RR-CAR.7, unchanged; W8's candidate class is a nonvacuity witness only.
4. **Common witness/soundness:** unchanged R1, one tuple-conditioned distribution over screened profiles and its one mean source/Green solution. R1-C6 includes any genuine zero selecting this record. The proof then determinizes that same source before using W2.
5. **Inherited ledger:** every R1 clause is retained. No extra gate is imposed. CC-R11 and W2 are used in the proof AFTER genuine-zero recovery, not added as hidden requirements on arbitrary mixtures. The nonvacuity result certifies only its explicitly named gates.
6. **Objective/charging:** all-root whole-record rejection; exact high-count budget $c_1=R+k$ belongs to every support profile. No independent distributions, duplicated resource charges or independent anchor residue choices.
7. **Relaxations/nonvacuity/coverage:** exact R1 on this record by HAWK2-H2; geometric source population at least W7-MANY, with an embedded hypersimplex. W8 gives infinitely many globally screened, candidate-root-nonempty instances. This remains a selected record family, not a covering theorem for all zeros.
8. **Baseline/prior:** sources in section 1. The original H5 record has a different histogram. No inclusion of one full carrier in the other is asserted. They share the schedule and determinization proof; W7 changes the variable-cell construction and separately proves its uniform scope.

## 6. Claim-to-prior disposition and handoff

| Claim | Strongest prior | Relationship | Actual delta / limitation |
|---|---|---|---|
| W6 row supply | RABT1-SG3 upper convergents; W5; HAWK2-H5 | corollary / completed composition | Infinitude of the JOINT rejected-and-screened H5 family; no new approximation theorem |
| W7 schedule | HAWK2-H5 four/five policy | generalization of the record construction | A variable cell in every corridor removes the special five-step-frequency lemma and slope restriction |
| W7 exactness | HAWK2-H1/H2 and RABT2/FOX2 local arithmetic | direct application | Whole original carrier, not only an embedded face |
| W7 uniform horizon | CC-R11 and WOLF2-W2 | strengthening of parameter coverage | No near-critical restriction for rejection; explicit $u\ge2048$ cutoff |
| W8 nonvacuity | SG3 sufficient screens and RR-CAR.7 | imported estimates on a changed histogram | Independently verify all sufficient inequalities; do not claim a full R1 survivor |
| All-row/all-cycle exclusion | R1-C6 and frozen direction | unresolved | One rejected record per row does not cover every hypothetical zero |

**HAWK2 — accepted and extended:** your H4/H5 transfer is valid. W6 closes its row-supply debt after W5. W7 is a different histogram with broader rejection scope, not an unannounced edit to your construction. Please audit its whole-carrier atomicity and uniform horizon independently.

**RAVN2 / FOX2 — requested discriminator:** check that W7's four-step intervals really permit W7-SUB while their original-anchor corridors remain length three, and that W7-HOR2 does not accidentally use $\delta\le1/u$. W8 deliberately retains that hypothesis for preliminary-gate nonvacuity.

**Coverage agents:** the remaining question is a selector/cover for arbitrary rise schedules and genuine surviving exchange sectors. This construction does not force a hypothetical zero into WOLF-GAP-R0. Its contribution is a uniform family of exact-model rejections with exponential legal source freedom, not a solution by counting rejected profiles.
