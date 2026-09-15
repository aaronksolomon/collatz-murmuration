

# ABC Layer 2 Work 03 — Blackboard Ledger

Append-only ledger for the final algebraic-debt push following `abc-layer2-results.md`.

---

## 2026-07-05 — Entry 01 — Endpoint-root existence closes by global-minimum cut

**Target:** L2-R28 endpoint-root existence.

**Claim.** Let `c` be any binary cyclic run skeleton of length `m`, with lifted centered prefix walk

```math
\mathcal C_0 = 0,\qquad
\mathcal C_{j+1}=\mathcal C_j+c_j-\lambda_*,
\qquad
\lambda_* = \rho_* - 2.
```

Assume the full-cycle drift is negative:

```math
D_c := \mathcal C_m-\mathcal C_0 = \#1(c)-\lambda_*m < 0.
```

Because $\lambda_*$ is irrational, the finite prefix values
$\mathcal C_0,\ldots,\mathcal C_{m-1}$ are pairwise distinct. Let $i_0$ be the unique index in $\{0,\ldots,m-1\}$ where this prefix walk attains its minimum. Then

```math
i_0 \in E_{\rho_*},
```

i.e.

```math
\mathcal C_{i_0+m}<\mathcal C_{i_0+t}
\qquad (0<t<m).
```

**Proof sketch.** Lift $\mathcal C$ periodically with drift $D_c$, so
$\mathcal C_{j+m}=\mathcal C_j+D_c$. For any $0<t<m$, the index
$i_0+t$ reduces modulo `m` to some prefix index `r`. If the interval does not wrap, then $\mathcal C_{i_0+t}=\mathcal C_r>\mathcal C_{i_0}>\mathcal C_{i_0}+D_c=\mathcal C_{i_0+m}$. If it wraps, then $\mathcal C_{i_0+t}=\mathcal C_r+D_c$, and by unique minimality $\mathcal C_r>\mathcal C_{i_0}$, hence again $\mathcal C_r+D_c>\mathcal C_{i_0}+D_c$. Thus all proper prefixes lie strictly above the endpoint.

**Consequence.** The existence half of L2-R28 does not need Christoffel structure. For primitive and imprimitive cases alike, endpoint roots exist whenever the binary skeleton has negative drift; strictness follows from irrationality of $\lambda_*$, not from primitivity. The remaining L2-R28 debt is not existence but **membership**:

```math
i_h = i_0,
```

or at least $i_h$ lies in the same lower-record endpoint-root class selected by the parent-anchor reflection / triangular-address geometry.

**Coding-agent request.** Add a small diagnostic that, for every logged row/skeleton, computes:

1. `i_min = argmin_{0<=i<m} C_i` for the binary skeleton `c`;
2. the current reflected root $i_h$;
3. whether `i_h == i_min` modulo the primitive skeleton period;
4. if not equal, report the cyclic distance and the local window around both roots.

This converts the L2-R28 empirical test from “is $i_h$ an endpoint root?” to the sharper “is $i_h$ the global-minimum centered-walk cut?”

---

## 2026-07-05 — Entry 02 — Global-minimum sharpening falsified; endpoint roots are descending ladder epochs with drift window

**Target:** L2-R28 endpoint-root membership after the new cut diagnostic.

**New diagnostic result.** The sharper conjecture from Entry 01,

```math
i_h = \arg\min_{0\le i<m}\mathcal C_i,
```

is false on the first observed row panel. Current `l2r28_cut` data for `(1997,1259)` through `h=246` reports:

- endpoint-root inequality: `247/247` pass;
- exact global-minimum cut match: `0/247`;
- primitive-period match: `0/247`.

So the correct target is not global-minimum identification. The reflected root is consistently an endpoint root, but it is not the absolute minimum cut of the centered prefix walk.

**Replacement lemma candidate.** Let $C_i = \mathcal{C}_i$ for $0\le i<m$, and let the full-cycle drift be

```math
D = C_m-C_0 < 0.
```

For a cyclic cut `i`, the endpoint-root condition

```math
C_{i+m}<C_{i+t}\qquad(0<t<m)
```

is equivalent to the two-sided finite-prefix condition

```math
C_r > C_i \qquad (0\le r<i),
```

and

```math
C_r > C_i + D \qquad (i<r<m).
```

Thus `i` is an endpoint root iff it is a strict descending ladder epoch of the unwrapped prefix walk, and no later prefix falls as low as the same cut shifted by one full-cycle drift.

**Proof.** Use the lifted relation $C_{j+m}=C_j+D$. For $0<t<m$, put $r=(i+t)\bmod m$.

If the path wraps, then $r<i$ and

```math
C_{i+t}=C_r+D,
```

while `C_{i+m}=C_i+D`. The endpoint inequality is therefore

```math
C_i+D<C_r+D,
```

equivalently $C_r>C_i$.

If the path does not wrap, then $i<r<m$ and

```math
C_{i+t}=C_r,
```

so the endpoint inequality is

```math
C_i+D<C_r,
```

equivalently $C_r>C_i+D$.

Combining the wrapped and nonwrapped cases gives the stated characterization.

**Consequence.** Entry 01 remains useful as a sufficient-existence proof: the global minimum is always an endpoint root when $D<0$. But the observed reflected root belongs to the larger endpoint-root set: strict lower-record cuts whose future drawdown remains less than one cycle-drift depth. Therefore the remaining membership debt should be reformulated as:

```math
\text{parent-anchor reflection selects a descending ladder epoch }i_h
\text{ whose future drawdown is }< -D.
```

Equivalently:

```math
\min_{0\le r<i_h}(C_r-C_{i_h})>0,
\qquad
\min_{i_h<r<m}(C_r-C_{i_h}-D)>0.
```

**Revised coding-agent request.** Extend the `l2r28_cut` diagnostic with ladder-window fields:

1. `past_margin = min_{0<=r<i_h}(C[r] - C[i_h])`, with empty past treated as `+inf`;
2. `future_margin = min_{i_h<r<m}(C[r] - C[i_h] - D)`, with empty future treated as `+inf`;
3. `is_descending_ladder_epoch = past_margin > 0`;
4. `future_drift_window_pass = future_margin > 0`;
5. `endpoint_root_by_ladder_formula = is_descending_ladder_epoch and future_drift_window_pass`;
6. compare this formula against the direct endpoint-root inequality for every row;
7. report the rank of $i_h$ among descending ladder epochs, the total number of ladder epochs, and the distance from $i_h$ to the global minimum cut.

This should distinguish three notions that were previously conflated:

```text
global minimum cut ⊂ endpoint roots ⊂ arbitrary cuts
```

with the reflected root apparently living in the middle class.

---

## 2026-07-05 — Entry 03 — First-row ladder-window diagnostic confirms revised L2-R28 formulation

**Target:** L2-R28 endpoint-root membership / reflected-root classification.

**Dataset.** New `l2r28_ladder` diagnostic on observed row `(1997,1259)`, `h=0..256`.

**Completed first-row result.**

- samples written: `257/257`;
- direct endpoint-root inequality: `257/257` pass;
- ladder-window formula matches direct endpoint check: `257/257`;
- $i_h$ is a descending ladder epoch: `257/257`;
- future drift-window condition: `257/257`;
- exact global-minimum cut match: `0/257`;
- primitive-period match: `0/257`;
- cyclic distance from $i_h$ to global-minimum cut ranges from `12..37`.

**Theory-facing conclusion.** The reflected root is not the global-minimum centered-walk cut. On the completed first-row panel, it is always a descending ladder epoch and always passes the future drift-window test. The ladder-window formula exactly matches the direct endpoint-root inequality on all `257` samples.

Thus the corrected L2-R28 target is:

```math
\boxed{
 i_h\text{ is a descending ladder epoch and }
 \min_{i_h<r<m}(C_r-C_{i_h}-D)>0.
}
```

Equivalently, the proof target is the pair of strict inequalities

```math
\min_{0\le r<i_h}(C_r-C_{i_h})>0,
\qquad
\min_{i_h<r<m}(C_r-C_{i_h}-D)>0.
```

This replaces the falsified stronger target

```math
i_h=\arg\min_{0\le i<m} C_i.
```

**Status.** The run remains active as `abc_l2_l2r28_ladder`, apparently building the next row before streaming additional rows.

**Next algebraic problem.** Prove that parent-anchor reflection / triangular-address geometry selects a cut satisfying the two ladder-window inequalities. The first inequality says the reflected cut is a strict new lower record of the unwrapped centered walk. The second says the remaining future descent after the reflected cut is bounded by the cycle drift depth $-D$.

---

## 2026-07-05 — Entry 04 — Endpoint-root membership is equivalent to cyclic suffix-density subcriticality

**Target:** Algebraic replacement for L2-R28 after the ladder-window diagnostic.

**Lemma candidate.** Let `c` be a cyclic binary skeleton of length `m`, with total one count `k`, centered prefix walk

```math
C_j=\sum_{a<j}c_a-\lambda j,
\qquad
D=C_m-C_0=k-\lambda m<0.
```

For a cut `i`, the endpoint-root condition

```math
C_{i+m}<C_{i+t}\qquad(0<t<m)
```

is equivalent to the following cyclic interval condition:

```math
\#1([r,i)_{\mathrm{cyc}})<\lambda\,|[r,i)_{\mathrm{cyc}}|
\qquad
\text{for every nonempty proper cyclic interval ending at }i.
```

Here $[r,i)_{\mathrm{cyc}}$ denotes the oriented cyclic interval from `r` up to `i`.

**Proof.** If $r<i$, the interval `[r,i)` is nonwrapping. The ladder inequality is

```math
C_r>C_i,
```

which is equivalent to

```math
\sum_{a=r}^{i-1}c_a < \lambda(i-r).
```

If $r>i$, the interval ending at `i` is wrapping. The ladder future-window inequality is

```math
C_r>C_i+D.
```

Writing $D=k-\lambda m$, this becomes

```math
\sum_{a=0}^{i-1}c_a + \sum_{a=r}^{m-1}c_a
< \lambda(i+m-r),
```

which is exactly the same strict subcritical-density condition for the wrapping interval $[r,i)_{\mathrm{cyc}}$.

**Consequence.** The reflected-root problem can now be stated without lifted-walk language:

```math
\boxed{
\text{Every proper cyclic suffix ending at the reflected cut }i_h
\text{ has one-density }<\lambda_*.
}
```

This is the natural bridge to Christoffel/balanced-word structure. Since the global slope $k/m$ is below $\lambda_*$, long intervals are expected to be subcritical by balance. The real obstruction is local: short and medium suffixes ending at $i_h$ must avoid high one-density. For example, because $\lambda_*<1/2$, any length-1 suffix containing `1` fails, and any length-2 suffix containing `1` fails. Thus the reflected cut must occur after a local zero buffer, with the rest of the inequalities controlled by balancedness/intercept.

**Reframed algebraic debt.** Prove that the parent-anchor reflected cut is an intercept choice for the Christoffel/mechanical skeleton such that every cyclic suffix ending at that cut lies below the line of slope $\lambda_*$.

Equivalently, if

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}),
\qquad 1\le L<m,
```

then prove

```math
N_{i_h}(L)<\lambda_* L
\qquad(1\le L<m).
```

**Coding-agent request.** Extend the ladder diagnostic with suffix-density data:

1. For each sample, compute `deficit(L)=lambda_star*L - N_i_h(L)` for `1<=L<m`.
2. Report `min_deficit`, the attaining length or lengths, and the corresponding suffix word window.
3. Split the minimum into short, medium, and long ranges, for example `L<=16`, `16<L<=sqrt(m)*4`, and the remaining long range.
4. Compare $i_h$ with all cuts by `min_deficit`; report whether $i_h$ is a maximizer, near-maximizer, or merely positive.
5. Compare the attaining suffix lengths against Christoffel denominators / continued-fraction scales for the skeleton slope $k/m$ and against any parent-anchor triangular-address parameters already available in the pipeline.

Purpose: determine whether L2-R28 membership is a standard balanced-word/intercept fact, or whether it depends on a special parent-anchor cut avoiding a finite set of high-density suffix windows.

---

## 2026-07-05 — Entry 05 — Reflected cut appears to be the maximin suffix-density cut

**Target:** Strengthened L2-R28 membership after the suffix-density diagnostic.

**Data reference.** See the active suffix-density diagnostic rows under `working_data/abc_layer2/`. Current partial run shows the reflected cut is not the global-minimum cut, but is rank-1 among all cuts by suffix-density margin.

**Definition.** For a cut `i`, define the suffix clearance

```math
\mu(i):=\min_{1\le L<m}\left(\lambda_*L-N_i(L)\right),
\qquad
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}).
```

Then

```math
i\in E_{\rho_*}\quad\Longleftrightarrow\quad \mu(i)>0.
```

The emerging strengthened claim is

```math
\boxed{\mu(i_h)=\max_{0\le i<m}\mu(i).}
```

**Prefix-walk form.** Let

```math
C_j=\sum_{a<j}c_a-\lambda_*j,
\qquad
C_{j+m}=C_j+D,
\qquad D<0.
```

For the suffix of length `L` ending at `i`, with lifted predecessor `i-L`,

```math
\lambda_*L-N_i(L)=C_{i-L}^{\mathrm{lift}}-C_i.
```

Therefore

```math
\mu(i)=\min_{i-m<j<i}\left(C_j^{\mathrm{lift}}-C_i\right).
```

So $\mu(i)$ is the vertical clearance between the cut height $C_i$ and the lowest point in the previous one-cycle window. The endpoint-root condition is positive clearance; the new diagnostic suggests the reflected cut maximizes this clearance.

**Interpretation.** The reflected root is not the deepest point globally. It is the point that sits farthest below its trailing one-cycle window. This is a relative-record / max-clearance property, not an absolute-minimum property.

**Reframed proof target.** Prove that parent-anchor reflection selects the unique or distinguished maximizer of $\mu(i)$ for the Christoffel/mechanical skeleton:

```math
\text{parent-anchor reflection}\quad\Longrightarrow\quad
 i_h\in\operatorname*{argmax}_i\mu(i).
```

Since $\mu(i_h)>0$ follows immediately from maximin positivity, this would close the L2-R28 endpoint-root membership in a stronger form.

**Possible route.** For a balanced / Christoffel skeleton of slope $\alpha=k/m<\lambda_*$, interval counts satisfy

```math
N_i(L)\in\{\lfloor \alpha L+\theta_i(L)\rfloor,\lceil \alpha L+\theta_i(L)\rceil\},
```

so

```math
\lambda_*L-N_i(L)
=(\lambda_* - \alpha)L - \operatorname{balanced\ error}_{i,L}.
```

The minimizer over `L` should occur at a finite set of near-convergent / Christoffel-denominator scales where the balanced error is largest. The reflected cut should be the intercept avoiding the worst heavy suffix at those scales. This suggests reducing the maximin proof to finitely many critical suffix lengths determined by the Christoffel continued-fraction structure.

**Next coding-agent request.** For the suffix-density diagnostic, add:

1. the set of lengths attaining $\mu(i_h)$;
2. the common value of $\mu(i_h)$ with high precision;
3. the corresponding suffix words and their `(L,N_i(L))` pairs;
4. for every competing cut, the length where its $\mu(i)$ fails relative to $i_h$;
5. continued-fraction data for both $k/m$ and $\lambda_*$, marking whether the attaining lengths are denominators, semiconvergents, or simple combinations;
6. whether the same attaining length/pattern explains the constant observed minimum deficit across rows.

This tests whether the rank-1 property is a finite critical-window fact rather than a full all-length inequality.

---

## 2026-07-05 — Entry 06 — Maximin class appears controlled by finite critical lower-approximant windows

**Target:** Strengthened L2-R28 maximin formulation.

**Data reference.** See the active suffix-density / maximin diagnostics under `working_data/abc_layer2/`. The narrowing run shows reflected cuts remain rank-1/maximin across all collected rows, but the maximizer is not unique.

**Observed structure.** The critical suffix pair `(L,p)` is row-family controlled:

```text
5:2, then 7:3, then 16:7.
```

The corresponding clearance is

```math
\delta_{L,p}=\lambda_* L-p.
```

These pairs are lower rational approximants to $\lambda_*$:

```math
\frac25 < \frac37 < \frac7{16} < \lambda_*.
```

The data therefore suggests that the maximin value is not produced by arbitrary suffix lengths, but by a finite critical local window selected from the lower-approximant / semiconvergent structure of $\lambda_*$ and the row skeleton slope.

**Revised theory target.** For each row family, find a critical pair $(L_*,p_*)$ such that

```math
\max_i \mu(i)=\lambda_*L_*-p_*.
```

Then prove the reflected cut lies in the maximin class by showing

```math
N_{i_h}(L)\le \lambda_*L-(\lambda_*L_*-p_*)
\qquad(1\le L<m),
```

with equality attained at $L=L_*$, $N_{i_h}(L_*)=p_*$.

Equivalently,

```math
\mu(i_h)=\delta_{L_*,p_*}.
```

**Upper-bound half.** To prove no cut has larger clearance than $\delta_{L_*,p_*}$, it is enough to prove that every cut has some cyclic suffix of length $L_*$ containing at least $p_*$ ones:

```math
\forall i\quad N_i(L_*)\ge p_*.
```

Then

```math
\mu(i)\le \lambda_*L_*-p_*.
```

For a balanced / Christoffel skeleton this should be a standard interval-count consequence when $p_* = \lfloor \alpha L_*\rfloor$ or the appropriate heavy/light count forced by slope $\alpha=k/m$.

**Lower-bound half.** To prove the reflected cut is maximin, prove all suffixes ending at $i_h$ satisfy

```math
N_{i_h}(L)\le \lfloor \lambda_*L-\delta_{L_*,p_*}\rfloor
\qquad(1\le L<m),
```

and that equality occurs at the critical window $(L_*,p_*)$. This is a finite-window avoidance statement: parent-anchor reflection lands in a cut whose worst suffix is exactly the current critical lower-approximant window, and no suffix is heavier relative to $\lambda_*$.

**Candidate proof route.** Use balanced-word interval bounds to reduce all `L` to critical denominators / semiconvergents. In a mechanical word of slope $\alpha$, interval counts are controlled by the discrepancy

```math
N_i(L)-\alpha L.
```

The dangerous lengths are those maximizing

```math
N_i(L)-\lambda_*L
= (N_i(L)-\alpha L) - (\lambda_* - \alpha)L.
```

Since the second term grows linearly in `L`, only lengths where the balanced discrepancy is near maximal can be critical. These should occur at Christoffel / continued-fraction scales. The observed `(5,2)`, `(7,3)`, `(16,7)` pattern is consistent with this finite critical-scale reduction.

**Current proof debt.** Replace the all-length endpoint-root proof target by a two-part finite-window theorem:

1. identify the active critical pair $(L_*,p_*)$ from the row skeleton slope / approximant data;
2. prove parent-anchor reflection selects a cut in the class avoiding all suffixes heavier than the critical clearance.

This gives the refined implication chain:

```text
parent-anchor reflection
→ critical-window avoidance
→ rank-1 maximin suffix-clearance class
→ endpoint-root membership
→ L2-R28 closes.
```

---

## 2026-07-05 — Entry 07 — Formal maximin suffix-clearance reduction for L2-R28

**Target:** Formal theorem-facing statement of the current L2-R28 reduction.

### Setup

Let $c=(c_0,\ldots,c_{m-1})$ be a cyclic binary skeleton, with

```math
k=\sum_{a=0}^{m-1}c_a,
\qquad
\alpha=\frac{k}{m},
\qquad
0<\alpha<\lambda_*<1,
```

and define the centered lifted prefix walk

```math
C_0=0,
\qquad
C_j=\sum_{a<j}c_a-\lambda_*j
\quad(0\le j\le m),
```

extended to all integer indices by

```math
C_{j+m}=C_j+D,
\qquad
D=k-\lambda_*m<0.
```

For a cyclic cut `i` and length $1\le L<m$, write

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}).
```

Define the suffix clearance of the cut `i` by

```math
\mu(i)=\min_{1\le L<m}\bigl(\lambda_*L-N_i(L)\bigr).
```

### Lemma 1 — Endpoint roots are exactly positive-clearance cuts

For every cut `i`,

```math
i\in E_{\rho_*}
\quad\Longleftrightarrow\quad
\mu(i)>0.
```

**Proof.** The endpoint-root condition is

```math
C_{i+m}<C_{i+t}
\qquad(0<t<m).
```

For each $0<t<m$, set $L=m-t$. The point $i+t$ is the same lifted predecessor as `i-L`, shifted by one full cycle when necessary. Therefore

```math
C_{i+t}-C_{i+m}
= C_{i-L}^{\mathrm{lift}}-C_i
= \lambda_*L-N_i(L).
```

Thus all endpoint inequalities are strict exactly when all suffix deficits
$\lambda_*L-N_i(L)$ are positive. This is exactly $\mu(i)>0$.

### Lemma 2 — Finite critical-window maximin criterion

Suppose there is a pair of integers $(L_*,p_*)$, with $1\le L_*<m$, such that:

1. **Universal critical-window lower count:**

```math
\forall i\qquad N_i(L_*)\ge p_*.
```

2. **Reflected-cut critical-window attainment:**

```math
N_{i_h}(L_*)=p_*.
```

3. **Reflected-cut no-heavier-suffix condition:** for every $1\le L<m$,

```math
N_{i_h}(L)\le p_*+\lambda_*(L-L_*).
```

Then

```math
\mu(i_h)=\max_{0\le i<m}\mu(i)=\lambda_*L_*-p_*.
```

In particular, if

```math
\lambda_*L_*-p_*>0,
```

then

```math
i_h\in E_{\rho_*}.
```

**Proof.** From condition 1, for every cut `i`,

```math
\mu(i)
\le \lambda_*L_*-N_i(L_*)
\le \lambda_*L_*-p_*.
```

Thus $\lambda_*L_*-p_*$ is a universal upper bound on suffix clearance.

From condition 3, for the reflected cut,

```math
\lambda_*L-N_{i_h}(L)
\ge \lambda_*L-\bigl(p_*+\lambda_*(L-L_*)\bigr)
=\lambda_*L_*-p_*
```

for every $1\le L<m$. Hence

```math
\mu(i_h)\ge \lambda_*L_*-p_*.
```

From condition 2,

```math
\lambda_*L_*-N_{i_h}(L_*)=\lambda_*L_*-p_*.
```

Therefore

```math
\mu(i_h)=\lambda_*L_*-p_*.
```

Combining this with the universal upper bound proves that $i_h$ is a maximin suffix-clearance cut. If the common value is positive, Lemma 1 gives endpoint-root membership.

### Interpretation

The proof of L2-R28 can now be reduced to finding the active critical pair $(L_*,p_*)$ and proving the three finite-window conditions above.

The current data suggests the active pairs are lower approximant windows of $\lambda_*$ and of the row skeleton slope:

```math
(L_*,p_*)\in\{(5,2),(7,3),(16,7),\ldots\},
```

with

```math
\frac{p_*}{L_*}<\lambda_*.
```

The reflected cut need not be the unique maximin cut. The proof only needs

```math
i_h\in\operatorname*{argmax}_i\mu(i),
```

not uniqueness.

### Remaining algebraic debt

For each row family, prove:

1. identify the active lower approximant $(L_*,p_*)$;
2. prove every cyclic length-$L_*$ window has at least $p_*$ ones;
3. prove the parent-anchor reflected cut has exactly $p_*$ ones in its critical suffix of length $L_*$;
4. prove no suffix ending at the reflected cut is heavier than the critical affine barrier

```math
p_*+\lambda_*(L-L_*).
```

This gives the theorem-facing implication chain:

```text
active lower approximant window
+ parent-anchor critical-window attainment
+ reflected affine suffix barrier
→ reflected cut is maximin
→ positive suffix clearance
→ endpoint-root membership
→ L2-R28 closes.
```

### Coding-agent request

For each row family, compute and export the following theorem-facing fields:

1. `critical_L = L_*`;
2. `critical_p = p_*`;
3. `delta = lambda_star * L_* - p_*`;
4. verification of `min_i N_i(L_*) >= p_*`;
5. verification of `N_i_h(L_*) == p_*`;
6. verification of the reflected affine suffix barrier

```text
N_i_h(L) <= p_* + lambda_star * (L - L_*)
```

for all `1 <= L < m`;
7. all lengths where equality or nearest equality occurs;
8. whether $(L_*,p_*)$ is a convergent, semiconvergent, or denominator-sum for `lambda_star` and for the skeleton slope $k/m$.

This converts the empirical rank-1 maximin finding into a finite theorem checklist.

---

## 2026-07-06 — Entry 08 — Theory confirmation: active window is the constrained lower approximant below the skeleton slope

**Target:** Explain the finite checklist by balanced / Christoffel interval theory.

### Observed new pattern

The intermediate lower-row sweep shows active critical pairs

```text
3:1, 5:2, 7:3, 16:7, 25:11, 34:15, 43:19, 52:23, 165:73, 278:123, 391:173, ...
```

These are not arbitrary local windows. They are lower rational approximants to $\lambda_*$, organized by the continued-fraction lower/upper neighbor structure. For example,

```math
\frac37 < \lambda_* < \frac49,
```

and the sequence

```math
\frac7{16},\frac{11}{25},\frac{15}{34},\frac{19}{43},\frac{23}{52}
```

is obtained by repeatedly adding the upper neighbor `(9,4)` to the lower neighbor `(7,3)`:

```math
(L_t,p_t)=(7,3)+t(9,4),\qquad 1\le t\le 5.
```

Similarly, after

```math
\frac{23}{52}<\lambda_*<\frac{50}{113},
```

one gets

```math
(L_t,p_t)=(52,23)+t(113,50),
```

which begins

```math
(165,73),(278,123),(391,173),\ldots
```

Thus the active windows are lower semiconvergents / intermediate lower approximants to $\lambda_*$.

### Selection rule candidate

Let the skeleton slope be

```math
\alpha=\frac{k}{m}<\lambda_*.
```

Define the admissible lower-window set

```math
\mathcal A(\alpha)
=
\{(L,p):1\le L<m,\ p=\lfloor \alpha L\rfloor,\ p/L<\lambda_*\}.
```

Equivalently, these are window lengths for which a balanced word of slope $\alpha$ can force every length-`L` interval to contain at least `p` ones, while the corresponding $\lambda_*$ clearance remains positive.

The observed active pair appears to be

```math
(L_*,p_*)
\in
\operatorname*{argmin}_{(L,p)\in\mathcal A(\alpha)}
(\lambda_*L-p).
```

In words: choose the allowed lower approximant whose clearance below $\lambda_*$ is smallest.

This explains the row-family transitions. As $\alpha$ increases, more lower approximants to $\lambda_*$ become admissible. The active critical pair jumps when the row slope crosses the next lower approximant:

```math
\alpha\ge \frac{p_*}{L_*}.
```

For the observed families:

```text
alpha below 2/5      -> 3:1
alpha >= 2/5         -> 5:2
alpha >= 3/7         -> 7:3
alpha >= 7/16        -> 16:7
alpha >= 11/25       -> 25:11
alpha >= 15/34       -> 34:15
alpha >= 19/43       -> 43:19
alpha >= 23/52       -> 52:23
alpha >= 73/165      -> 165:73
...
```

### Why the universal lower-count condition follows from balance

For a cyclic balanced / Christoffel skeleton of slope $\alpha=k/m$, every cyclic interval of length `L` has one count

```math
N_i(L)\in\{\lfloor \alpha L\rfloor,\lceil \alpha L\rceil\}.
```

Therefore

```math
\min_i N_i(L)=\lfloor \alpha L\rfloor.
```

If the active pair is selected with

```math
p_* = \lfloor \alpha L_*\rfloor,
```

then the first finite-checklist condition is automatic:

```math
\forall i\qquad N_i(L_*)\ge p_*.
```

This gives a theoretical explanation for the universal lower count passing across the rows.

### Reflected attainment and barrier

The remaining two finite-checklist conditions become intercept statements about the parent-anchor reflected cut.

1. **Critical-window attainment:**

```math
N_{i_h}(L_*)=\lfloor \alpha L_*\rfloor.
```

Thus the reflected cut ends with a light interval of the active critical length.

2. **Affine suffix barrier:** for every $1\le L<m$,

```math
N_{i_h}(L)
\le
p_*+\lambda_*(L-L_*).
```

Equivalently,

```math
N_{i_h}(L)-p_*
\le
\lambda_*(L-L_*).
```

This says that after anchoring at the critical light suffix $(L_*,p_*)$, no longer or shorter suffix ending at the reflected cut rises above the line of slope $\lambda_*$ through that critical point.

### Theoretical meaning

The finite theorem checklist is now explained as follows:

```text
balanced skeleton
+ active lower approximant chosen just below row slope alpha
→ universal lower count

parent-anchor reflected intercept
→ critical light-window attainment
→ reflected affine suffix barrier

all together
→ reflected cut is maximin
→ endpoint-root membership
```

The only genuinely Collatz-specific / Layer-2-specific part left in L2-R28 is the second block: proving that the parent-anchor reflection selects the correct mechanical intercept, i.e. the one whose suffix-count graph has supporting line of slope $\lambda_*$ through the active lower-approximant point $(L_*,p_*)$.

### Refined proof debt

The L2-R28 proof should now be split into two lemmas.

**Lemma A — Active lower-approximant lemma.** For the row slope $\alpha=k/m$, the active critical pair $(L_*,p_*)$ is the lower approximant to $\lambda_*$ minimizing $\lambda_*L-p$ among pairs with $p=\lfloor\alpha L\rfloor$.

**Lemma B — Reflected intercept lemma.** The parent-anchor reflected cut $i_h$ is a mechanical intercept whose suffix-count graph is supported by the affine line

```math
p_*+\lambda_*(L-L_*),
```

with equality at $L=L_*$.

Lemma A is standard continued-fraction / balanced-word arithmetic. Lemma B is the remaining nonstandard bridge from the Layer-2 parent-anchor geometry to the Sturmian/Christoffel intercept.

### Coding-agent request

For each row in the intermediate sweep, export:

1. `alpha = k/m`;
2. the predecessor/successor lower approximants of $\lambda_*$ around `alpha`;
3. whether the reported $(L_*,p_*)$ is exactly the admissible lower approximant minimizing $\lambda_*L-p$ subject to `p/L <= alpha`;
4. `floor(alpha * L_*)` and whether it equals $p_*$;
5. the next lower approximant not yet admissible, and the row-slope gap to it;
6. the continued-fraction generation rule for $(L_*,p_*)$, e.g. convergent, semiconvergent, or $(L_0,p_0)+t(L_+,p_+)$ between neighboring lower/upper approximants.

This should verify whether the active-window sequence is fully explained by constrained lower approximation to $\lambda_*$.

---

## 2026-07-06 — Entry 09 — Lemma A formal closure attempt and Lemma B probe plan

**Target:** Close Lemma A as continued-fraction / lower-record arithmetic; isolate Lemma B as the remaining reflected-intercept debt.

### Lemma A — Active lower-record approximant

Let $0<\alpha<\lambda<1$, with $\lambda$ irrational. For each `L>=1`, define

```math
F_\alpha(L)=\lambda L-\lfloor \alpha L\rfloor.
```

Let the admissible minimization range be $1\le L<m$. Define

```math
L_*=\operatorname*{argmin}_{1\le L<m}F_\alpha(L),
\qquad
p_* = \lfloor \alpha L_*\rfloor.
```

Assume the minimizer is unique, or else choose the smallest minimizer. Then $(L_*,p_*)$ is the active critical pair used in the finite-window maximin criterion.

Equivalently, $(L_*,p_*)$ is the last lower-record approximant to $\lambda$ whose slope is admissible for $\alpha$:

```math
\frac{p_*}{L_*}\le \alpha < \frac{p_+}{L_+},
```

where $(L_+,p_+)$ is the next lower-record approximant to $\lambda$ after $(L_*,p_*)$.

### Proof route

Write

```math
F_\alpha(L)=\lambda L-\lfloor \alpha L\rfloor.
```

For each integer `p`, the lengths with $\lfloor \alpha L\rfloor=p$ form an interval

```math
\frac{p}{\alpha}\le L<\frac{p+1}{\alpha}.
```

Within such a block, $F_\alpha(L)=\lambda L-p$ is strictly increasing in `L`. Hence a global minimizer can only occur at the first integer length in a floor block, i.e. at a length where the integer count $p=\lfloor\alpha L\rfloor$ has just become admissible.

Now compare any candidate `(L,p)` with $p=\lfloor\alpha L\rfloor$. Since $p/L\le \alpha<\lambda$, the clearance is positive:

```math
F_\alpha(L)=L\left(\lambda-\frac{p}{L}\right)>0.
```

Minimizing $F_\alpha(L)$ is exactly the problem of finding the closest lower rational `p/L` to $\lambda$, weighted by denominator `L`, among rational slopes still allowed by the row slope condition $p/L\le\alpha$ and the range `L<m`.

The lower records of $\lambda$ are precisely those pairs `(L,p)` with $p/L<\lambda$ for which

```math
\lambda L-p
```

is smaller than all previous lower clearances. Therefore, after restricting to slopes $p/L\le\alpha$, the minimizer is the last lower-record pair whose slope is admissible for $\alpha$, unless the finite bound `L<m` truncates the sequence before that pair appears.

In the current Layer-2 rows, the diagnostic confirms no such truncation failure: the active pair agrees with both

```math
\operatorname*{argmin}_{1\le L<m}\left(\lambda_*L-\lfloor\alpha L\rfloor\right)
```

and the last admissible lower-record approximant to $\lambda_*$.

### Precise theorem-facing statement for Lemma A

For a row skeleton of slope $\alpha=k/m$, let $\mathcal R_\lambda$ be the ordered lower-record set

```math
\mathcal R_\lambda
=
\left\{(L,p):1\le L<m,\ p=\lfloor \lambda L\rfloor,
\ \lambda L-p < \lambda L'-\lfloor\lambda L'\rfloor
\text{ for all earlier lower candidates }L'<L\right\}.
```

Define

```math
(L_*,p_*)=\text{the last }(L,p)\in\mathcal R_{\lambda_*}
\text{ with }p/L\le\alpha.
```

Then, for the row ranges tested,

```math
(L_*,p_*)=
\operatorname*{argmin}_{1\le L<m}\left(\lambda_*L-\lfloor\alpha L\rfloor\right),
\qquad
p_* = \lfloor\alpha L_*\rfloor.
```

This is the formal Lemma A target. It reduces to standard lower-record / continued-fraction arithmetic plus verification that the row range `m` includes the relevant lower-record pair.

### Caveat

The statement should avoid the narrower phrase “convergent or semiconvergent.” The correct structural label is broader:

```text
lower-record / intermediate lower approximant to lambda_*
```

because later active lengths can be lower records without being classified by the simple convergent / semiconvergent checker.

### Lemma B — Reflected intercept debt

With Lemma A reduced to arithmetic, Lemma B is now the main remaining debt:

```math
N_{i_h}(L_*)=p_*
```

and

```math
N_{i_h}(L)
\le p_*+\lambda_*(L-L_*)
\qquad(1\le L<m).
```

Equivalently, define the reflected excess profile

```math
B_h(L)=N_{i_h}(L)-p_* -\lambda_*(L-L_*).
```

Lemma B says

```math
B_h(L)\le 0\quad(1\le L<m),
\qquad
B_h(L_*)=0.
```

This means the reflected suffix-count graph has a supporting line of slope $\lambda_*$ through the active lower-record point $(L_*,p_*)$.

### Lemma B probe plan

**Probe B1 — Mechanical intercept coordinates.** Express the binary skeleton as a mechanical / Christoffel word

```math
c_j=\lfloor (j+1)\alpha+\beta\rfloor-\lfloor j\alpha+\beta\rfloor
```

or the equivalent cyclic conjugate. Compute the intercept $\beta_h$ corresponding to the reflected cut $i_h$. Test whether $\beta_h$ is characterized by the active lower-record pair, for example by a boundary condition of the form

```math
\{\beta_h + L_*\alpha\}\approx 0
\quad\text{or}\quad
\{\beta_h - L_*\alpha\}\approx 0,
```

with the correct orientation.

**Probe B2 — Barrier failure set by intercept.** For every cut `i`, compute

```math
M_i=\max_{1\le L<m}\left(N_i(L)-p_* -\lambda_*(L-L_*)\right).
```

Then Lemma B says $M_{i_h}=0$. Export the cuts with $M_i\le 0$, and compare this maximin class with the reflected-root / parent-anchor class. This identifies whether reflection lands in a full interval of mechanical intercepts or a sparse special subset.

**Probe B3 — Critical equality lengths.** For cuts satisfying $M_i=0$, record all equality or near-equality lengths. Determine whether every equality length is generated by the active lower-record family, or whether only $L_*$ is active at the reflected cut.

**Probe B4 — Parent-anchor formula.** Export the exact formula currently used to compute $i_h$ from parent-anchor / triangular-address data. Compare $i_h$ against the mechanical intercept interval from B2. The goal is to prove:

```math
\text{parent-anchor formula}\quad\Longrightarrow\quad i_h\in\{i:M_i=0\}.
```

**Probe B5 — Local word certificate.** For each row, export the suffix word of length $L_*$ ending at $i_h$, plus a small surrounding window. Look for a canonical Christoffel factor: light factor of length $L_*$ and weight $p_*$. If the reflected cut always ends at the same standard factor boundary, Lemma B may reduce to a standard factorization of Christoffel words.

### Recommended next run

Run B1+B2 on the existing 27-row `h=0` intermediate panel first. If the mechanical-intercept maximin class matches the reflected class, then extend to `h=0..32` for representative rows from each active-pair family:

```text
3:1, 5:2, 7:3, 16:7, 52:23, 165:73, 2199:973
```

The immediate objective is not more endpoint-root confirmation. It is to identify the exact mechanical-intercept condition equivalent to the reflected affine suffix barrier.

---

## 2026-07-06 — Entry 10 — Lemma B probe: reflected cut is unique affine-barrier cut on intermediate h=0 chain

**Target:** Strengthen Lemma B from reflected barrier pass to a uniqueness / characterization statement.

### Current probe snapshot

See active run `abc_l2_lemma_b_h0` and its CSV output under `working_data/abc_layer2/`.

For the intermediate `h=0` row chain, completed records from `(46,29)` through `(9971,6291)` all report:

```text
M_i_h = 0
reflected_barrier_pass = 1
barrier_class_count = 1
barrier_class_contains_i_h = 1
barrier class arc = 0-0:len1
```

Thus, once the active lower-record pair $(L_*,p_*)$ is fixed by Lemma A, the reflected cut is empirically the unique cut whose suffix-count profile lies below the affine barrier

```math
p_*+\lambda_*(L-L_*),
```

with equality at the active critical length.

### Corrected Lemma B target

For a balanced / Christoffel skeleton `c` of slope $\alpha=k/m$, let $(L_*,p_*)$ be the Lemma A active lower-record approximant. For each cut `i`, define the affine-barrier excess

```math
M(i)=\max_{1\le L<m}\left(N_i(L)-p_* - \lambda_*(L-L_*)\right).
```

Then the strengthened Lemma B target is

```math
\boxed{
M(i_h)=0
\quad\text{and}\quad
M(i)>0\ \text{ for every }i\ne i_h.
}
```

Equivalently,

```math
\{i:M(i)\le 0\}=\{i_h\}.
```

The earlier Lemma B only required $M(i_h)=0$; the current data suggests the sharper uniqueness statement is true on the intermediate `h=0` row chain.

### Relation to maximin clearance

If $M(i_h)=0$, then for every `L`,

```math
N_{i_h}(L)\le p_*+\lambda_*(L-L_*),
```

and equality at $L=L_*$ gives

```math
\mu(i_h)=\lambda_*L_*-p_*.
```

If, moreover, every other cut has $M(i)>0$, then every other cut has at least one suffix above the supporting line through $(L_*,p_*)$. This does not automatically imply uniqueness of the maximin clearance unless the violating suffix also beats the critical clearance threshold in the correct direction, but it does give a stronger geometric characterization of the reflected cut as the unique cut below the affine barrier.

### Theoretical interpretation

The data suggests the parent-anchor reflected cut is the unique mechanical intercept whose suffix-count graph admits the supporting line of slope $\lambda_*$ through the active lower-record point $(L_*,p_*)$.

This is now a clean geometric formulation:

```text
active lower-record pair from Lemma A
+ unique affine-barrier intercept
→ reflected cut identified
→ maximin suffix clearance
→ endpoint-root membership
```

### Candidate mechanical-word proof shape

Represent a cyclic balanced word as a mechanical word with intercept $\beta$:

```math
c_j=\lfloor (j+1)\alpha+\beta\rfloor-\lfloor j\alpha+\beta\rfloor.
```

For a suffix of length `L` ending at cut `i`, interval counts can be written in terms of a rotation orbit:

```math
N_i(L)=\lfloor L\alpha + \eta_i(L)\rfloor
```

for an intercept-dependent error term $\eta_i(L)$. The affine barrier condition becomes

```math
\lfloor L\alpha+\eta_i(L)\rfloor
\le p_*+\lambda_*(L-L_*).
```

The reflected cut should correspond to the unique intercept for which the graph of $L\mapsto N_i(L)$ has a supporting line of slope $\lambda_*$ at the active lower-record length $L_*$.

Thus Lemma B may be provable as a supporting-line theorem for finite Sturmian / Christoffel factors:

```text
lower-record approximant (L_*,p_*)
selects a light Christoffel factor of length L_*
whose terminal intercept is unique in the parent-anchor conjugacy class.
```

### Next probes

1. **Parent-anchor formula extraction.** Export the exact arithmetic formula for $i_h$ in terms of parent-anchor / triangular-address variables for these h=0 rows.

2. **Barrier-class coordinates.** For each row, export the unique barrier cut $i_{\mathrm{bar}}$, the reflected cut $i_h$, and their coordinates in the mechanical rotation order. Since the barrier class has size 1 so far, test whether $i_{\mathrm{bar}}$ has a simple formula such as a nearest return index, standard-word boundary, or lower-record return.

3. **Equality suffix word.** Export the length-$L_*$ suffix ending at $i_h$. Classify it as a light Christoffel factor / standard factor. Compare across the critical progression:

```text
3:1, 5:2, 7:3, 16:7, 25:11, ...
```

4. **Failure witness for competitors.** For each non-reflected cut, export the shortest or lexicographically first length `L` where

```math
N_i(L)>p_*+\lambda_*(L-L_*).
```

Determine whether competitor failure is always caused by crossing the same critical lower-record family, or by small local heavy factors.

5. **h-extension.** After the h=0 chain completes, repeat the unique-barrier-class test on representative `h=0..32` panels for several active critical families. This tests whether uniqueness is an h=0 artifact or a stable reflected-parent phenomenon.

---
 
## 2026-07-06 — Entry 11 — Snapshot hypothesis: supporting-line Christoffel factor theorem

**Target:** Preserve the current Lemma B hypothesis before literature search.

### Hypothesis H — Supporting-line Christoffel factor theorem

Let `w` be a primitive cyclic balanced / Christoffel word of slope

```math
\alpha=\frac{k}{m}<\lambda,
```

where $\lambda$ is irrational. For a cyclic cut `i`, let

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}),
\qquad 1\le L<m.
```

Let $(L_*,p_*)$ be an active lower-record approximant to $\lambda$ relative to $\alpha$, meaning

```math
p_* = \lfloor \alpha L_*\rfloor,
\qquad
\lambda L_*-p_*=
\min_{1\le L<m}\left(\lambda L-\lfloor \alpha L\rfloor\right)>0.
```

Then there is a distinguished cyclic cut $i_{\mathrm{bar}}$, conjecturally unique, such that

```math
N_{i_{\mathrm{bar}}}(L)
\le
p_*+\lambda(L-L_*)
\qquad(1\le L<m),
```

with equality at the active critical length:

```math
N_{i_{\mathrm{bar}}}(L_*)=p_*.
```

Equivalently, if

```math
M(i)=\max_{1\le L<m}
\left(N_i(L)-p_* -\lambda(L-L_*)\right),
```

then

```math
M(i_{\mathrm{bar}})=0,
\qquad
M(i)>0\quad(i\ne i_{\mathrm{bar}}).
```

### Expected Christoffel interpretation

The cut $i_{\mathrm{bar}}$ should be the cyclic conjugate whose terminal length-$L_*$ suffix is the light Christoffel / standard factor of length $L_*$ and weight $p_*$. The affine line of slope $\lambda$ through $(L_*,p_*)$ is a supporting line for the suffix-count graph

```math
L\mapsto N_{i_{\mathrm{bar}}}(L).
```

Thus Lemma B should split as:

```text
abstract Christoffel theorem:
  active lower-record approximant selects unique supporting-line conjugate

Collatz / Layer-2 bridge:
  parent-anchor reflection lands at that supporting-line conjugate
```

### Immediate search target

Look for known results under these likely names:

```text
Christoffel words balanced factors extremal conjugates
Sturmian words light/heavy factors intercepts
balanced words minimum/maximum number of ones in factors
Christoffel conjugates prefix/suffix extremal property
Sturmian mechanical word intercept supporting line
standard factors Christoffel lower mechanical word return words
```

If no exact theorem is found, search for ingredients rather than the full statement:

1. factor complexity and balance of Sturmian / Christoffel words;
2. characterization of light and heavy factors of fixed length;
3. cyclic conjugates / intercept intervals of Christoffel words;
4. lexicographic extremality of Christoffel conjugates;
5. Ostrowski / continued-fraction description of standard factors and return words.

---

## 2026-07-06 — Entry 12 — Supporting Christoffel/Sturmian theory and investigation plan

**Target:** Snapshot known supporting theory and define the next algebraic + compute investigation plan for Lemma B / Hypothesis H.

### Literature snapshot

The exact supporting-line theorem in Hypothesis H was not found as a named result in the initial search. The closest known ingredients are these.

1. **Sturmian balance and mechanical representation.** Sturmian words are characterized by balance plus aperiodicity / minimal complexity, and can be represented mechanically by slope and intercept:

```math
s_n=\lfloor \alpha(n+1)+\rho\rfloor-\lfloor \alpha n+\rho\rfloor
```

for $0<\alpha<1$. The balance property gives the interval-count fact needed in Lemma A / the universal lower-count part of Lemma B:

```math
N_i(L)\in\{\lfloor \alpha L\rfloor,\lceil \alpha L\rceil\}.
```

Reference target: standard Sturmian word theory; see also Lothaire, *Algebraic Combinatorics on Words*, and standard expositions of Sturmian mechanical words.

2. **Christoffel conjugates via Ostrowski numeration.** Bugeaud--Reutenauer, *On the conjugates of Christoffel words* (2022), gives a parametrization of Christoffel conjugates using Ostrowski numeration and describes borders of conjugates. This is directly relevant to indexing the cyclic cuts and may supply the right arithmetic language for the unique barrier cut.

Reference:

```text
Yann Bugeaud and Christophe Reutenauer,
"On the conjugates of Christoffel words",
arXiv:2202.05486, 2022.
https://arxiv.org/abs/2202.05486
```

3. **Circular factors of Christoffel words.** Carey--Clampitt, *Partitioned Factors in Christoffel and Sturmian Words* (2018), recalls Borel--Reutenauer's characterization: a word of length `n>1` is conjugate to a Christoffel word iff for `k=0,...,n-1` it has `k+1` distinct circular factors of length `k`. This supports the view that the barrier cut should be studied through circular factors and conjugate classes.

Reference:

```text
Norman Carey and David Clampitt,
"Partitioned Factors in Christoffel and Sturmian Words",
arXiv:1804.08724, 2018.
https://arxiv.org/abs/1804.08724
```

4. **Lexicographic / Lyndon extremality.** Christoffel words are closely related to Lyndon words and extremal conjugates. Lyndon words are the unique lexicographically least rotations in their conjugacy class. This may not directly prove the affine barrier statement, but it suggests that the unique barrier cut may correspond to an extremal conjugate under an order induced by suffix-count height rather than ordinary lexicographic order.

Reference target: Lyndon/Christoffel extremality; standard combinatorics-on-words sources.

5. **Standard factors / continued fractions / Ostrowski coordinates.** The active critical windows $(L_*,p_*)$ are lower-record / intermediate approximants to $\lambda_*$. The expected proof should use the same continued-fraction/Ostrowski structure that indexes standard words, standard factors, and Christoffel conjugates.

### Working conclusion from search

The exact Hypothesis H statement appears to be either:

```text
(a) an unnamed corollary of known Christoffel conjugate / Ostrowski theory, or
(b) a new but elementary supporting-line lemma for finite balanced paths.
```

Either way, the proof should avoid Collatz-specific machinery until the final identification step. The abstract path is:

```text
Christoffel / balanced cyclic word
+ active lower-record approximant
→ unique supporting-line conjugate
```

Then the Layer-2 bridge is:

```text
parent-anchor reflection
→ that supporting-line conjugate.
```

### Investigation plan — Algebraic track

**A1. Normalize conventions.** Fix one cyclic-word convention:

```math
c_j=\lfloor (j+1)\alpha+\beta\rfloor-\lfloor j\alpha+\beta\rfloor,
```

and define exactly how a cut `i` corresponds to an intercept $\beta_i$. All suffix-count formulas must use this same orientation.

**A2. Derive interval-count formula.** Express suffix counts as a rotation/intercept formula. For example, derive a formula of the form

```math
N_i(L)=\lfloor L\alpha+\Theta_i(L)\rfloor
```

or an equivalent fractional-part inequality. Convert the affine barrier

```math
N_i(L)\le p_*+\lambda(L-L_*)
```

into inequalities on the orbit points ${\beta_i-r\alpha}$ or ${\beta_i+r\alpha}$.

**A3. Prove Lemma A formally.** State it as a lower-record approximation lemma:

```math
(L_*,p_*)=\operatorname*{argmin}_{1\le L<m}
(\lambda L-\lfloor\alpha L\rfloor)
```

is the last lower-record approximant to $\lambda$ admissible under $p/L\le\alpha$, assuming no truncation at `L<m`.

**A4. Reformulate Lemma B as intercept interval emptiness.** For each `L`, the inequality

```math
N_i(L)\le p_*+\lambda(L-L_*)
```

should define an interval or union of intervals in intercept space. Lemma B becomes:

```math
\bigcap_{1\le L<m} I_L = \{\beta_{i_h}\}
```

among the finite orbit of Christoffel conjugate intercepts.

**A5. Identify the active constraint family.** Show that it is enough to check lower-record lengths of $\lambda$, not all `L`. This is the algebraic version of the observed finite-window phenomenon.

**A6. Connect to standard/light factors.** Prove that the unique surviving intercept is the conjugate ending in the light factor of length $L_*$, weight $p_*$. Try to phrase this using standard factors, return words, or Ostrowski coordinates.

**A7. Parent-anchor bridge.** Once the abstract barrier cut $i_{\mathrm{bar}}$ is defined, prove from the Layer-2 parent-anchor / triangular-address construction that

```math
i_h=i_{\mathrm{bar}}.
```

This is the remaining Collatz-specific component.

### Investigation plan — Compute-probe track

**C1. Mechanical convention extractor.** For each skeleton, determine lower/upper Christoffel convention and cyclic shift. Export:

```text
alpha, beta_i for each cut, i_h, i_bar, convention, shift
```

**C2. Intercept-barrier table.** For each cut `i`, compute

```math
M(i)=\max_L\left(N_i(L)-p_* -\lambda_*(L-L_*)\right).
```

Export `M(i)`, first failing length, equality lengths, and mechanical intercept coordinate $\beta_i$.

**C3. Barrier-class verification.** For representative rows and `h` panels, verify whether

```math
\{i:M(i)\le 0\}=\{i_h\}
```

continues to hold. If it fails, classify whether the failure is due to ties, periodicity, orientation, or a genuinely larger barrier class.

**C4. Equality factor classifier.** Export the length-$L_*$ suffix ending at $i_h$; classify it as:

```text
light factor, standard factor, Christoffel factor, Lyndon/conjugate boundary, return word boundary
```

**C5. Lower-record-only test.** Compare full barrier checking against checking only lower-record lengths of $\lambda_*$. If equivalent, this reduces Lemma B from all `L<m` to a finite continued-fraction/Ostrowski checklist.

**C6. Competitor failure taxonomy.** For each non-barrier cut, record first failure length `L_fail` and classify it as:

```text
active lower-record, next lower-record, previous lower-record, short local heavy factor, other
```

This should reveal which constraints cut away the non-reflected conjugates.

**C7. Parent-anchor formula export.** Export the exact arithmetic formula used to compute $i_h$, and compare it to $i_{\mathrm{bar}}$ in:

```text
ordinary index, cyclic index, rotation order, Ostrowski coordinates, standard-factor boundary
```

The goal is to recognize the parent-anchor reflection as a known Christoffel conjugate index.

### Near-term priority

Do not collect broad endpoint-root data. The next decisive evidence is structural:

```text
mechanical intercept coordinates
+ equality light factor
+ lower-record-only barrier sufficiency
+ parent-anchor formula in Ostrowski coordinates
```

If these align, Lemma B should become a proof about one Christoffel conjugate / standard-factor boundary rather than an empirical suffix inequality.

---

## 2026-07-06 — Entry 13 — A1/A2 start: mechanical convention and suffix-count formula

**Target:** Begin the algebraic track by fixing a mechanical-word convention and deriving the interval-count form needed for Lemma B.

### A1. Mechanical convention

Use the lower mechanical convention

```math
c_j(\beta)
=
\lfloor (j+1)\alpha+\beta\rfloor
-
\lfloor j\alpha+\beta\rfloor,
\qquad
\alpha=\frac{k}{m}.
```

For rational $\alpha=k/m$, choose $\beta$ away from the finite orbit discontinuities so that the word is a primitive cyclic balanced / Christoffel conjugate. A cyclic cut is represented by shifting the intercept along the rotation orbit. Up to orientation convention, cuts correspond to

```math
\beta_i \equiv \beta_0+i\alpha\pmod 1.
```

The exact sign/orientation must be matched to the repo's suffix convention by the compute extractor, but the algebra below is invariant once that convention is fixed.

### A2. Suffix-count formula

For the bi-infinite lower mechanical word, the number of ones in the interval $[a,b)$ is telescoping:

```math
\sum_{j=a}^{b-1} c_j(\beta)
=
\lfloor b\alpha+\beta\rfloor
-
\lfloor a\alpha+\beta\rfloor.
```

Therefore, for a suffix of length `L` ending at cut `i`, take $a=i-L$, $b=i$. Then

```math
N_i(L)
=
\lfloor i\alpha+\beta\rfloor
-
\lfloor (i-L)\alpha+\beta\rfloor.
```

Writing

```math
x_i(L)=\{(i-L)\alpha+\beta\},
```

the count becomes

```math
N_i(L)=\lfloor L\alpha+x_i(L)\rfloor.
```

Thus every suffix count is determined by a rotation-orbit point $x_i(L)$. Since $0\le x_i(L)<1$, this immediately recovers balance:

```math
N_i(L)\in\{\lfloor L\alpha\rfloor,\lceil L\alpha\rceil\}.
```

### Barrier in intercept form

Let $(L_*,p_*)$ be the active lower-record pair from Lemma A and define the affine barrier

```math
B(L)=p_*+\lambda(L-L_*).
```

Because $N_i(L)$ is integer and $\lambda$ is irrational, the inequality

```math
N_i(L)\le B(L)
```

is equivalent to

```math
N_i(L)\le A(L),
\qquad
A(L):=\lfloor B(L)\rfloor
```

for $L\ne L_*$, while at the active length

```math
A(L_*)=B(L_*)=p_*.
```

Using the suffix-count formula, the barrier condition is

```math
\lfloor L\alpha+x_i(L)\rfloor\le A(L).
```

Equivalently,

```math
x_i(L)< A(L)+1-L\alpha,
```

with the usual care at exact integer boundaries. Since $x_i(L)<1$, this constraint is:

- automatic if $A(L)\ge\lceil L\alpha\rceil$;
- impossible if $A(L)<\lfloor L\alpha\rfloor$;
- nontrivial exactly when $A(L)=\lfloor L\alpha\rfloor$, where it becomes

```math
x_i(L)<1-\{L\alpha\}.
```

Thus Lemma B can be reduced from all suffix lengths to the finite dangerous set

```math
\mathcal D
=
\{L:1\le L<m,
\ A(L)=\lfloor L\alpha\rfloor\}.
```

For all $L\notin\mathcal D$, the affine barrier is automatic by balance. For $L\in\mathcal D$, the barrier is an explicit exclusion interval in intercept/orbit space.

At the active length $L_*$, because $p_*=\lfloor\alpha L_*\rfloor$, the condition is

```math
x_i(L_*)<1-\{L_*\alpha\},
```

which is exactly the light-factor condition

```math
N_i(L_*)=p_*.
```

### Reformulated Lemma B

With this convention, Lemma B becomes:

```math
\{i: x_i(L)<1-\{L\alpha\}\text{ for every }L\in\mathcal D\}
=\{i_h\}.
```

Equivalently, the reflected cut is the unique cut whose rotation orbit avoids the forbidden arcs associated with all dangerous lengths.

This is the promised intercept-interval form from A4, but now derived explicitly from the lower mechanical convention.

### Immediate algebraic consequence

If the compute probe verifies that $\mathcal D$ is exactly the active lower-record family, or a small finite subset generated by that family, then the all-length Lemma B proof reduces to a finite rotation-avoidance / Christoffel-factor statement.

### Coding-agent request

For each representative row, export:

1. the convention match: lower or upper mechanical, plus cyclic shift;
2. $\beta_0$ and $\beta_i$ for all cuts, in the chosen convention;
3. the dangerous set

```math
\mathcal D=\{L:A(L)=\lfloor L\alpha\rfloor\};
```

4. for each $L\in\mathcal D$, the threshold $1-\{L\alpha\}$ and the orbit value $x_i(L)$ for `i=i_h` and for first-failing competitor cuts;
5. whether checking $L\in\mathcal D$ is exactly equivalent to checking all $1\le L<m$;
6. whether $\mathcal D$ agrees with lower-record lengths of $\lambda$, active/previous/next lower-record families, or another finite continued-fraction set.

This directly tests the algebraic reduction from suffix-count barriers to finite intercept avoidance.

---

## 2026-07-06 — Entry 14 — A3/A4: formal Lemma A and finite orbit-intersection form of Lemma B

**Target:** Continue the algebraic track by making Lemma A theorem-facing and expressing Lemma B as a finite intersection problem on the Christoffel rotation orbit.

### A3. Formal Lemma A

Let

```math
0<\alpha<\lambda<1,
\qquad \lambda\notin\mathbb Q,
```

and fix a finite range $1\le L<m$. Define

```math
F_\alpha(L)=\lambda L-\lfloor \alpha L\rfloor.
```

Since $\lfloor\alpha L\rfloor/L\le\alpha<\lambda$, every value is positive:

```math
F_\alpha(L)>0.
```

Define the active length by

```math
L_*\in\operatorname*{argmin}_{1\le L<m}F_\alpha(L),
\qquad
p_*:=\lfloor\alpha L_*\rfloor.
```

Then $(L_*,p_*)$ is precisely the finite-range active lower-approximant pair in the maximin criterion.

### Lower-record interpretation

For each `L`, write

```math
p_L=\lfloor\alpha L\rfloor.
```

Then

```math
F_\alpha(L)=\lambda L-p_L.
```

Thus minimizing $F_\alpha(L)$ is equivalent to finding the smallest positive vertical gap between the line of slope $\lambda$ and an integer lattice point `(L,p_L)` forced below the row-slope line $p=\alpha L$.

The active pair is therefore a lower-record point for the family of admissible lattice points

```math
\mathcal P_\alpha(m)
=
\{(L,p):1\le L<m,\, p=\lfloor\alpha L\rfloor\}.
```

Equivalently,

```math
(L_*,p_*)
\in
\operatorname*{argmin}_{(L,p)\in\mathcal P_\alpha(m)}(\lambda L-p).
```

When this point also lies on the lower-record sequence of $\lambda$, it is the last lower-record approximant to $\lambda$ whose slope is admissible for $\alpha$ before the next lower-record slope exceeds $\alpha$ or the finite cutoff `m` intervenes.

### Lemma A proof skeleton

Let $\mathcal R_\lambda$ denote the lower-record sequence of $\lambda$, ordered by increasing denominator, where `(Q,P)` is a lower record if

```math
0<\lambda Q-P
<\lambda L-\lfloor\lambda L\rfloor
```

for every earlier lower candidate $1\le L<Q$.

Assume:

1. the finite cutoff contains the relevant record pair;
2. $(L_*,p_*)\in\mathcal R_\lambda$;
3. $p_*/L_*\le\alpha$; and
4. the next lower record $(L_+,p_+)$ satisfies either $L_+\ge m$ or $p_+/L_+>\alpha$.

Then no admissible pair in $\mathcal P_\alpha(m)$ has smaller $\lambda L-p$ than $(L_*,p_*)$, hence

```math
L_*\in\operatorname*{argmin}_{1\le L<m}
\left(\lambda L-\lfloor\alpha L\rfloor\right).
```

This is the theorem-facing form of Lemma A. In the Layer-2 application, the compute checker verifies exactly these hypotheses row-by-row.

### A4. Lemma B as finite orbit-intersection

Continue with the lower mechanical convention from Entry 13:

```math
c_j(\beta)=
\lfloor(j+1)\alpha+\beta\rfloor-
\lfloor j\alpha+\beta\rfloor.
```

A cut `i` corresponds to an orbit point

```math
\beta_i\equiv \beta_0+i\alpha\pmod 1.
```

For each suffix length `L`, define

```math
x_i(L)=\{\beta_i-L\alpha\}.
```

Then

```math
N_i(L)=\lfloor L\alpha+x_i(L)\rfloor.
```

Let

```math
B(L)=p_*+\lambda(L-L_*),
\qquad
A(L)=\lfloor B(L)\rfloor.
```

The barrier condition at length `L` is

```math
\lfloor L\alpha+x_i(L)\rfloor\le A(L).
```

Define the dangerous set

```math
\mathcal D
=
\{L:1\le L<m,
\ A(L)=\lfloor L\alpha\rfloor\}.
```

For $L\notin\mathcal D$, the condition is automatic by balance, provided $A(L)\ge\lceil L\alpha\rceil$. Thus the barrier class is determined by $\mathcal D$:

```math
\mathcal B
=
\left\{i:
\{\beta_i-L\alpha\}<1-\{L\alpha\}
\text{ for all }L\in\mathcal D
\right\}.
```

Lemma B is equivalent to

```math
\mathcal B=\{i_h\}.
```

### Forbidden-arc form

For each dangerous length `L`, define the forbidden arc

```math
\mathcal F_L
=
\left[1-\{L\alpha\},1\right)
\subset\mathbb R/\mathbb Z.
```

Then cut `i` fails the barrier at length `L` exactly when

```math
\beta_i-L\alpha\in\mathcal F_L\pmod 1.
```

Equivalently,

```math
\beta_i\in \mathcal F_L+L\alpha.
```

So the allowed intercept set is

```math
\mathcal I
=
\bigcap_{L\in\mathcal D}
\left((\mathbb R/\mathbb Z)\setminus(\mathcal F_L+L\alpha)\right).
```

The finite Christoffel cuts are the orbit points

```math
\Omega=\{\beta_0+i\alpha:0\le i<m\}.
```

Thus Lemma B becomes the finite orbit-intersection statement

```math
\boxed{\Omega\cap\mathcal I=\{\beta_{i_h}\}.}
```

This is a purely rotation-theoretic version of the reflected affine-barrier condition.

### Why this is useful

The all-length suffix inequality has now been reduced to:

1. compute the finite dangerous length set $\mathcal D$;
2. construct forbidden arcs $\mathcal F_L+L\alpha$ for those lengths;
3. show that exactly one Christoffel orbit point avoids all forbidden arcs;
4. identify that orbit point with the parent-anchor reflected cut.

This is the form most likely to connect to Ostrowski numeration / Christoffel conjugate indexing.

### Next algebraic target

Prove that $\mathcal D$ is generated by lower-record approximants of $\lambda$, possibly truncated by the active pair and row slope. If true, then Lemma B is not an all-length theorem but a finite continued-fraction exclusion theorem.

### Coding-agent request

For the current B-probe rows, export the orbit-intersection data:

1. `D_lengths = sorted(mathcal_D)`;
2. for each `L in D_lengths`, the forbidden arc endpoints after translation by `L*alpha`;
3. for each cut `i`, the first forbidden arc hit, if any;
4. the unique avoiding cut, if it exists;
5. whether the unique avoiding cut equals $i_h$;
6. whether `D_lengths` equals lower-record lengths, or which lower-record lengths generate the same forbidden-arc intersection;
7. the Ostrowski representation of the unique avoiding cut relative to the continued fraction of `alpha` and relative to the lower-record chain of `lambda`.

This is the next bridge from empirical barrier uniqueness to a proof in rotation/Ostrowski coordinates.

---

## 2026-07-06 — Entry 15 — C5 negative result and refined exclusion statement

**Target:** Fold in the lower-record-only negative result and sharpen the orbit-exclusion proof target.

### C5 smoke result

The early C5 smoke run shows that checking only the $\lambda$ lower-record lengths is **not** equivalent to the full affine-barrier check on the first three rows. The lower-record-only constraint leaves extra cuts alive, while the full all-length barrier still isolates the reflected cut.

Thus the naive reduction

```text
full barrier check = lower-record lengths only
```

is false.

This is useful negative information. The correct finite set is not merely the lower-record sequence of $\lambda$; it is the full dangerous set

```math
\mathcal D
=
\{L:1\le L<m,
\lfloor p_*+\lambda(L-L_*)\rfloor=\lfloor L\alpha\rfloor\}.
```

The lower-record lengths appear to identify the active supporting point $(L_*,p_*)$, but they do not by themselves cut away all competing conjugates.

### Refined Lemma B exclusion statement

Use the lower mechanical convention from Entries 13--14. For each dangerous length $L\in\mathcal D$, define

```math
T_L:=1-\{L\alpha\},
\qquad
x_i(L):=\{\beta_i-L\alpha\}.
```

The affine barrier at length `L` is equivalent to

```math
x_i(L)<T_L.
```

A cut fails at length `L` iff

```math
x_i(L)\in [T_L,1).
```

Equivalently, in intercept space, define the translated forbidden arc

```math
J_L
:=
\{\beta\in\mathbb R/\mathbb Z:\{\beta-L\alpha\}\in[T_L,1)\}.
```

Since $T_L=1-\{L\alpha\}$, this arc can be rewritten as

```math
J_L=[0,\{L\alpha\})
```

up to the chosen half-open endpoint convention. Indeed,

```math
\{\beta-L\alpha\}\ge 1-\{L\alpha\}
\quad\Longleftrightarrow\quad
\beta\in[0,\{L\alpha\})\pmod 1.
```

So the forbidden arc for length `L` has length exactly $\{L\alpha\}$ and is anchored at `0` after translation to the global intercept coordinate.

Therefore the allowed intercept set is

```math
\mathcal I
=
(\mathbb R/\mathbb Z)
\setminus
\bigcup_{L\in\mathcal D} [0,\{L\alpha\}).
```

Because all forbidden arcs are anchored at `0`, their union is simply

```math
\bigcup_{L\in\mathcal D} [0,\{L\alpha\})
=
[0,R),
\qquad
R:=\max_{L\in\mathcal D}\{L\alpha\}.
```

Thus the full dangerous-set barrier condition reduces to a single intercept inequality:

```math
\beta_i\in [R,1)
```

subject to the chosen endpoint convention.

### Finite orbit exclusion theorem candidate

Let

```math
\Omega=\{\beta_0+i\alpha\pmod 1:0\le i<m\}
```

be the Christoffel conjugate orbit. Then Lemma B is equivalent to

```math
\boxed{
\Omega\cap[R,1)=\{\beta_{i_h}\}.
}
```

Equivalently, the reflected cut is the unique orbit point lying in the allowed terminal interval $[R,1)$.

This is much stronger and simpler than the previous many-arc picture. The apparent reason lower-record-only fails is now clear: using only lower-record lengths gives a smaller value of `R`, leaving a larger allowed interval and therefore extra surviving cuts. The full dangerous set increases `R` until only the reflected orbit point remains.

### Proof strategy for the exclusion theorem

The remaining abstract Christoffel task is now:

1. characterize

```math
R=\max_{L\in\mathcal D}\{L\alpha\};
```

2. show that the finite rotation orbit $\Omega$ has exactly one point in $[R,1)$;
3. identify that point with the cut whose terminal suffix is the active light factor;
4. then prove the Layer-2 parent-anchor reflected cut equals this point.

For rational $\alpha=k/m$, the orbit points are spaced by $1/m$ in rotation order. Thus uniqueness of $\Omega\cap[R,1)$ is equivalent to saying that $[R,1)$ contains exactly the top orbit point in the chosen mechanical ordering.

If the orbit is normalized as

```math
\Omega=\left\{\frac{q}{m}:0\le q<m\right\},
```

then this condition becomes approximately

```math
R>\frac{m-2}{m}
```

and the unique survivor is the orbit point $(m-1)/m$, up to the rotation/cut convention. In non-normalized coordinates, the same statement says the reflected barrier cut is the predecessor of the maximal forbidden threshold in rotation order.

### New coding-agent request

Extend the C5 / orbit-intersection probe with these fields:

1. `D_lengths = sorted(mathcal_D)`;
2. `R = max(frac(L * alpha) for L in D_lengths)`;
3. `L_R = lengths attaining R`;
4. number of orbit points in $[R,1)$ under the chosen intercept normalization;
5. the unique surviving orbit point, if any;
6. whether the survivor equals $i_h$;
7. compare lower-record-only `R_lr` with full-dangerous-set `R_full` and report how many extra cuts survive under `R_lr`;
8. classify the length(s) attaining `R_full`: lower record, active pair, neighbor, or non-record dangerous length.

This should determine whether Lemma B reduces to the single statement:

```math
\max_{L\in\mathcal D}\{L\alpha\}
\text{ cuts the Christoffel orbit down to exactly the reflected intercept.}
```

---

## 2026-07-06 — Entry 16 — Orbit exclusion collapses when all lengths are dangerous

**Target:** Fold in the orbit-intersection compute snapshot and simplify Lemma B further.

### Compute snapshot

The orbit-intersection probe reports:

- intermediate `h=0` panel: `27/27` rows have exactly one avoiding cut, and the avoiding cut equals $i_h$;
- moving-`h` block-representative panel: current completed samples also have unique avoiding cut equal to moving $i_h$;
- direct dangerous set count is `D_count=m-1` in all tested rows;
- lower-record-only constraints are not equivalent to the full barrier check;
- nevertheless, a short initial prefix $[1..K]$ of dangerous lengths already generates the same singleton intersection.

This changes the algebraic interpretation. Lemma B is not using only $\lambda$ lower-record lengths. In the tested rows, the direct dangerous set is all nonzero suffix lengths.

### Consequence of $\mathcal{D}=\{1,\ldots,m-1\}$

Let

```math
\alpha=\frac{k}{m},\qquad \gcd(k,m)=1.
```

If

```math
\mathcal D=\{1,2,\ldots,m-1\},
```

then the refined forbidden-arc formula from Entry 15 gives

```math
R=\max_{1\le L<m}\{L\alpha\}.
```

Because multiplication by `k` permutes the nonzero residues modulo `m`,

```math
\{L\alpha\}:1\le L<m
=
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
```

Hence

```math
R=\frac{m-1}{m}.
```

The allowed intercept interval is therefore

```math
[R,1)=\left[\frac{m-1}{m},1\right),
```

which has length exactly $1/m$. Since the finite Christoffel orbit has exactly one point in each interval of this form in rotation order, the orbit intersection contains exactly one cut.

Thus, under $\mathcal{D}=\{1,\ldots,m-1\}$, the abstract uniqueness part of Lemma B becomes essentially a rational-rotation fact:

```math
\left|\Omega\cap\left[\frac{m-1}{m},1\right)\right|=1.
```

The nontrivial Layer-2 statement becomes the identification of that top orbit point with the reflected parent-anchor cut:

```math
\beta_{i_h}=\max \Omega
\quad\text{in the chosen intercept orientation.}
```

### Prefix phenomenon

The short-prefix result also has a clean modular interpretation. The prefix $[1..K]$ generates the same singleton intersection once it contains a length `K` with

```math
\{K\alpha\}=\frac{m-1}{m}.
```

Equivalently,

```math
kK\equiv -1\pmod m.
```

So the minimal sufficient prefix length should be

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

This likely explains the observed stabilizing prefix lengths such as `2`, `9`, and `113`: they are not arbitrary cutoffs but modular inverse / predecessor-return lengths in the rotation order.

### New Lemma B decomposition

The reflected affine-barrier lemma can now be decomposed into three smaller statements.

**B0 — Dangerous-set saturation.** For the row and active pair $(L_*,p_*)$, prove

```math
\mathcal D=\{1,\ldots,m-1\}.
```

Equivalently, for every $1\le L<m$,

```math
\lfloor p_*+\lambda(L-L_*)\rfloor=\lfloor L\alpha\rfloor.
```

Since

```math
p_*+\lambda(L-L_*)
=\lambda L-\delta_* ,
\qquad
\delta_*:=\lambda L_*-p_*=
\min_{1\le q<m}(\lambda q-\lfloor\alpha q\rfloor),
```

this is equivalent to the double inequality

```math
0\le \lambda L-\delta_* -\lfloor L\alpha\rfloor <1
\qquad(1\le L<m).
```

The left inequality follows from the definition of $\delta_*$. The right inequality is the real content of B0:

```math
\lambda L-\lfloor L\alpha\rfloor < 1+\delta_*
\qquad(1\le L<m).
```

**B1 — Rational-rotation exclusion.** If B0 holds, then the full forbidden-arc union is $[0,(m-1)/m)$, so there is exactly one avoiding orbit point.

**B2 — Parent-anchor identification.** Prove the reflected parent-anchor cut $i_h$ is that unique top orbit point in the chosen mechanical orientation.

Thus the new implication chain is:

```text
Lemma A active pair
+ B0 dangerous-set saturation
→ all nonzero suffix lengths are dangerous
→ rational-rotation exclusion gives unique survivor
+ parent-anchor/top-orbit identification
→ Lemma B
→ maximin suffix clearance
→ endpoint-root membership
```

### New coding-agent request

For each row/sample in the orbit-intersection panels, export:

1. `D_count` and whether `D_count == m-1`;
2. `delta_star = lambda * L_star - p_star`;
3. `max_gap = max_{1<=L<m}(lambda*L - floor(alpha*L))`;
4. whether `max_gap < 1 + delta_star`;
5. the length `L_max_gap` attaining `max_gap`;
6. the minimal prefix length `K_prefix` that gives singleton intersection;
7. the modular inverse prediction

```text
K_inv = (-inverse_mod(k, m)) mod m
```

normalized to `1..m-1`;
8. whether `K_prefix == K_inv`;
9. the top orbit point / top cut in the chosen mechanical orientation;
10. whether $i_h$ equals that top cut for each moving `h` sample.

This tests whether the remaining Lemma B proof is exactly B0 plus parent-anchor/top-orbit identification.

---

## 2026-07-06 — Entry 17 — B0 direct proof attempt: dangerous-set saturation as a gap-width inequality

**Target:** Move the algebra one step closer by attempting to prove B0 directly.

### B0 restatement

Recall the dangerous set

```math
\mathcal D
=
\{L:1\le L<m,
\lfloor p_*+\lambda(L-L_*)\rfloor=\lfloor L\alpha\rfloor\}.
```

Write

```math
\delta_*:=\lambda L_*-p_*.
```

Since $p_*+\lambda(L-L_*)=\lambda L-\delta_*$, the B0 target

```math
\mathcal D=\{1,\ldots,m-1\}
```

is equivalent to proving, for every $1\le L<m$,

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor\alpha L\rfloor.
```

Let

```math
f(L):=\lambda L-\lfloor\alpha L\rfloor.
```

Then this floor equality is equivalent to the double inequality

```math
0\le f(L)-\delta_*<1.
```

The left inequality is exactly Lemma A, because

```math
\delta_*=\min_{1\le q<m} f(q).
```

Therefore B0 reduces to the upper-width inequality

```math
\boxed{
\max_{1\le L<m} f(L)<1+\delta_*.
}
```

Equivalently,

```math
\operatorname{width}\{f(L):1\le L<m\}<1.
```

So B0 is not a Christoffel-factor statement. It is a one-dimensional arithmetic width statement for the values of

```math
f(L)=\lambda L-\lfloor\alpha L\rfloor.
```

### Rational-slope expansion

Set

```math
\alpha=\frac{k}{m},
\qquad
\varepsilon:=\lambda-\alpha>0.
```

Then

```math
f(L)
=\lambda L-\lfloor\alpha L\rfloor
=(\lambda-\alpha)L+\{\alpha L\}
=\varepsilon L+\left\{\frac{kL}{m}\right\}.
```

Because $\gcd(k,m)=1$, the fractional parts $\{kL/m\}$ permute the nonzero grid points

```math
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}
```

as `L` runs from `1` to `m-1`.

Thus B0 is equivalent to

```math
\max_{1\le L<m}
\left(\varepsilon L+\left\{\frac{kL}{m}\right\}\right)
-
\min_{1\le L<m}
\left(\varepsilon L+\left\{\frac{kL}{m}\right\}\right)
<1.
```

The minimizer is $L_*$ by Lemma A. The upper extremum is governed by a competition between large `L` and large residue $\{kL/m\}$.

### A simple sufficient condition

Let `K` be the unique length with maximal residue

```math
\left\{\frac{kK}{m}\right\}=\frac{m-1}{m},
```

so

```math
kK\equiv -1\pmod m.
```

For any `L`, write the residue as $r_L/m$, with $1\le r_L\le m-1$. Then

```math
f(L)=\varepsilon L+\frac{r_L}{m}.
```

A crude global upper bound is

```math
f(L)\le \varepsilon(m-1)+\frac{m-1}{m}.
```

Therefore B0 follows if

```math
\varepsilon(m-1)+\frac{m-1}{m}<1+\delta_*.
```

Equivalently,

```math
\boxed{
\varepsilon(m-1)<\delta_*+\frac1m.
}
```

This sufficient condition may be stronger than necessary, but it is clean and testable. In terms of the row drift gap,

```math
\varepsilon m=\lambda m-k,
```

so the condition is approximately

```math
\lambda m-k<\delta_*+O(1/m).
```

Thus B0 should follow if the row slope $\alpha=k/m$ is close enough to $\lambda$ that the total slope gap across one period is less than the active lower-record clearance, up to the one-grid correction.

### Sharper candidate condition using the maximal residue length

The crude bound may lose too much because the maximal residue need not occur at `L=m-1`. Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

At this length,

```math
f(K)=\varepsilon K+\frac{m-1}{m}.
```

If the maximum of `f` is attained at `K`, then B0 is equivalent to

```math
\varepsilon K+\frac{m-1}{m}<1+\delta_*.
```

Equivalently,

```math
\boxed{
\varepsilon K<\delta_*+\frac1m.
}
```

This is much sharper and matches the prefix phenomenon: `K` is exactly the first prefix length whose forbidden arc reaches $[0,(m-1)/m)$ and therefore isolates the unique surviving orbit point.

Even if `K` is not always the maximizer of `f`, the natural exact B0 condition is

```math
\boxed{
\max_{1\le L<m}
\left(\varepsilon L+\frac{(kL\bmod m)}m\right)
<1+\delta_*.
}
```

The compute agent should identify whether the maximizer is always `K`, or whether it is a nearby modular / Ostrowski predecessor.

### Possible proof route

B0 may be provable from the same continued-fraction geometry that selects the row. The key objects are:

```math
f(L)=\varepsilon L+\{kL/m\},
\qquad
\delta_*=f(L_*),
\qquad
K\equiv -k^{-1}\pmod m.
```

A direct proof would show:

1. $L_*$ gives the minimum of `f` by Lemma A;
2. the maximum of `f` is attained at `K` or at a controlled neighboring return;
3. the row construction implies

```math
\varepsilon K<\delta_*+\frac1m;
```

4. hence $max f < 1+\delta_*$, so all nonzero lengths are dangerous.

This would close B0 without any suffix-count or Christoffel-factor machinery.

### Updated decomposition

The proof architecture now becomes:

```text
Lemma A:
  delta_* = min_L f(L), active lower-record pair

B0:
  width of f(L)=epsilon L+{kL/m} over 1<=L<m is < 1
  hence every nonzero suffix length is dangerous

B1:
  all nonzero lengths dangerous implies forbidden arcs cover [0,(m-1)/m)
  hence exactly one orbit point survives

B2:
  parent-anchor reflection chooses that top surviving orbit point
```

### Coding-agent request

Add B0-width diagnostics to the current orbit-intersection outputs:

1. `epsilon = lambda - alpha`;
2. `delta_star = min f(L)` and `L_min`, compare with $L_*$;
3. `max_f = max f(L)` and all `L_max`;
4. `width_f = max_f - delta_star`;
5. `B0_width_pass = width_f < 1`;
6. `K_inv = (-inverse_mod(k,m)) mod m` normalized to `1..m-1`;
7. `f(K_inv)`;
8. whether `K_inv in L_max`;
9. whether the sharp condition `epsilon*K_inv < delta_star + 1/m` passes;
10. if `K_inv` is not a maximizer, export the modular/Ostrowski coordinates of `L_max`.

This tests whether B0 is an elementary modular-width lemma, and whether the prefix phenomenon is exactly the maximal-residue length.

---

## 2026-07-06 — Entry 18 — B0-width diagnostic confirms modular-width proof target

**Target:** Fold in the Entry 17 B0-width diagnostic and state the now-clean B0 theorem target.

### Compute snapshot

New tool:

```text
tools/probe_abc_layer2_l2r28_b0_width.py
```

Outputs:

```text
working_data/abc_layer2/l2r28_b0_width_orbit_panels_20260706_rows.csv
working_data/abc_layer2/l2r28_b0_width_orbit_panels_20260706_summary.md
working_data/abc_layer2/l2r28_b0_width_orbit_panels_20260706.log
```

Across both orbit panels, `75` samples total:

```text
B0 width passed:              75/75
critical pair is min f:       75/75
D_count == m-1:               75/75
K_inv is a max-f length:      75/75
sharp condition passed:       75/75
K_prefix == K_inv:            75/75
```

Thus the Entry 17 reduction is strongly supported. The prefix phenomenon is exactly the maximal-residue length:

```math
K_{\mathrm{prefix}}=K_{\mathrm{inv}}
\equiv -k^{-1}\pmod m,
\qquad 1\le K_{\mathrm{inv}}<m.
```

This same `K_inv` attains the maximum of

```math
f(L)=\lambda L-\lfloor\alpha L\rfloor
=(\lambda-\alpha)L+\left\{\frac{kL}{m}\right\}
```

in every tested sample.

### Clean B0 theorem target

Let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha>0,
```

and define

```math
f(L)=\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

Let `(L_*,p_*)` be the Lemma A active lower-record pair, so

```math
\delta_*:=\lambda L_*-p_*=f(L_*)=\min_{1\le L<m}f(L).
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

The diagnostic supports the following exact B0 theorem schema:

```math
\max_{1\le L<m} f(L)=f(K)
=\varepsilon K+\frac{m-1}{m},
```

and

```math
f(K)<1+\delta_*.
```

Therefore

```math
\max_{1\le L<m}f(L)-\min_{1\le L<m}f(L)<1,
```

which is equivalent to dangerous-set saturation:

```math
\mathcal D=\{1,2,\ldots,m-1\}.
```

### B0 proof skeleton

The direct B0 proof can now be reduced to three arithmetic claims.

**B0.1 — Minimum.** Lemma A gives

```math
\min_{1\le L<m} f(L)=f(L_*)=\delta_*.
```

**B0.2 — Maximum.** The modular inverse length

```math
K\equiv -k^{-1}\pmod m
```

maximizes `f`:

```math
\max_{1\le L<m}f(L)=f(K).
```

Since `kK\equiv -1 mod m`, this value is

```math
f(K)=\varepsilon K+\frac{m-1}{m}.
```

**B0.3 — Width.** The row construction / active-pair geometry gives

```math
\varepsilon K<\delta_*+\frac1m.
```

Equivalently,

```math
f(K)<1+\delta_*.
```

Together, B0.1--B0.3 imply

```math
0\le f(L)-\delta_*<1
\qquad(1\le L<m),
```

and hence

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor\alpha L\rfloor
\qquad(1\le L<m).
```

This closes B0.

### What remains nontrivial

B0.1 is Lemma A and is already strongly supported.

B0.2 and B0.3 are now the essential algebraic debts:

```text
B0.2: Why does the maximal-residue return K also maximize f(L)?
B0.3: Why does the row/active-pair geometry force epsilon*K < delta_* + 1/m?
```

Both are one-dimensional modular/continued-fraction statements, independent of suffix-count geometry.

### Possible proof of B0.2

For any `L`, write

```math
kL\equiv r_L\pmod m,
\qquad 1\le r_L\le m-1.
```

Then

```math
f(L)=\varepsilon L+\frac{r_L}{m}.
```

The length `K` is the unique index with `r_K=m-1`. To prove `f(L)\le f(K)`, it is enough to show

```math
\varepsilon(K-L)\ge \frac{r_L-(m-1)}{m}
= -\frac{m-1-r_L}{m}.
```

For `L\le K`, this is automatic because the left side is nonnegative and the right side is nonpositive.

For `L>K`, the condition becomes

```math
\varepsilon(L-K)\le \frac{m-1-r_L}{m}.
```

Thus B0.2 is equivalent to a lower bound on the residue drop after the predecessor return:

```math
m-1-r_L \ge m\varepsilon(L-K)
\qquad(K<L<m).
```

This is a rotation-order / Diophantine condition. It says that after the maximal residue hit, subsequent residues drop fast enough relative to the small slope gap `\varepsilon`.

### Possible proof of B0.3

B0.3 is

```math
\varepsilon K<\delta_*+\frac1m.
```

Since

```math
\delta_*=\lambda L_*-p_*
=(\lambda-\alpha)L_*+\{\alpha L_*\}
=\varepsilon L_*+\frac{r_*}{m},
```

where

```math
r_*\equiv kL_*\pmod m,
```

B0.3 is equivalent to

```math
\varepsilon(K-L_*)<\frac{r_*+1}{m}.
```

This is a sharp relation among:

```text
active lower-record minimizer L_*
maximal-residue predecessor K
row gap epsilon=lambda-alpha
residue r_*=kL_* mod m
```

This should be attacked using the continued-fraction / lower-record relation between `alpha`, `lambda`, and `(L_*,p_*)`.

### Updated proof chain

The current clean proof architecture is:

```text
Lemma A:
  L_* minimizes f and gives delta_*

B0.2:
  K=-k^{-1} mod m maximizes f

B0.3:
  f(K)<1+delta_*

Therefore:
  width(f)<1
  D={1,...,m-1}

B1:
  all dangerous lengths imply forbidden arcs cover [0,(m-1)/m)
  exactly one orbit point survives

B2:
  parent-anchor reflection chooses that top orbit point

Conclusion:
  Lemma B and L2-R28 endpoint-root membership
```

### Next algebraic target

Try to prove B0.2 first. It is purely modular:

```math
f(L)=\varepsilon L+\frac{kL\bmod m}{m},
\qquad
K\equiv -k^{-1}\pmod m.
```

The desired inequality is

```math
f(L)\le f(K)
\qquad(1\le L<m).
```

Equivalently, for all `L>K`,

```math
m-1-(kL\bmod m)\ge m\varepsilon(L-K).
```

If this can be derived from the row construction, B0.2 is closed. Then B0.3 is the remaining width-margin bound.

---

## 2026-07-06 — Entry 19 — B0.2 attempt: maximal-residue return as an upper-ceiling obstruction

**Target:** Attempt to prove B0.2 directly and isolate its exact Diophantine content.

### Setup

Recall

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha>0,
```

and

```math
f(L)=\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Then

```math
kK\equiv -1\pmod m,
\qquad
\left\{\frac{kK}{m}\right\}=\frac{m-1}{m},
```

so

```math
f(K)=\varepsilon K+\frac{m-1}{m}.
```

B0.2 asks for

```math
f(L)\le f(K)
\qquad(1\le L<m).
```

For `L\le K`, write `r_L\equiv kL mod m`, with `1\le r_L\le m-1`. Then

```math
f(K)-f(L)
=\varepsilon(K-L)+\frac{m-1-r_L}{m}\ge 0.
```

Thus only `L>K` can possibly compete.

### Shift by the maximal-residue return

Write

```math
L=K+t,
\qquad 1\le t<m-K.
```

Let

```math
s_t\equiv kt\pmod m,
\qquad 1\le s_t\le m-1.
```

Since `kK\equiv -1 mod m`, we have

```math
k(K+t)\equiv -1+s_t\pmod m.
```

Because `1\le s_t\le m-1`, this gives

```math
r_{K+t}=s_t-1.
```

Therefore

```math
f(K+t)-f(K)
=\varepsilon t+\frac{s_t-1}{m}-\frac{m-1}{m}
=\varepsilon t-\frac{m-s_t}{m}.
```

Now

```math
\frac{s_t}{m}=\left\{\frac{kt}{m}\right\}=\{\alpha t\},
```

so

```math
\frac{m-s_t}{m}=1-\{\alpha t\}=\lceil\alpha t\rceil-\alpha t.
```

Hence

```math
f(K+t)\le f(K)
```

is equivalent to

```math
\varepsilon t\le \lceil\alpha t\rceil-\alpha t.
```

Since `\lambda=\alpha+\varepsilon`, this is equivalent to

```math
\lambda t\le \lceil\alpha t\rceil.
```

Because `\lambda` is irrational, equality cannot occur. Thus the exact B0.2 condition is

```math
\boxed{
\lambda t<\lceil\alpha t\rceil
\qquad(1\le t<m-K).
}
```

### Interpretation

B0.2 says that before the maximal-residue return reaches the end of the period, every shorter shifted length `t<m-K` has its row-slope upper integer still above the `\lambda`-line.

Equivalently,

```math
\frac{\lceil\alpha t\rceil}{t}>\lambda
\qquad(1\le t<m-K).
```

So B0.2 is an **upper-approximant exclusion** statement: no length `t<m-K` has the upper integer envelope of the row slope falling below `\lambda`.

### First upper-failure length

Define the first upper failure length

```math
T_+
:=\min\{t\ge1:\lceil\alpha t\rceil<\lambda t\}.
```

Then B0.2 is equivalent to

```math
m-K\le T_+.
```

This is a very clean reformulation. The maximal-residue return `K` maximizes `f` exactly when the remaining tail length `m-K` lies before the first upper failure of the ceiling envelope.

### Relation to continued fractions

The condition

```math
\lceil\alpha t\rceil<\lambda t
```

means that the rational

```math
\frac{\lceil\alpha t\rceil}{t}
```

is an upper rational to `\alpha` that has already dropped below `\lambda`. Thus `T_+` should be governed by the first upper intermediate / upper-record approximant in the interval between `\alpha` and `\lambda`.

Therefore B0.2 may be provable from the same continued-fraction corridor that places the row slope `\alpha` below `\lambda` and selects the active lower-record pair `(L_*,p_*)`.

### B0.2 theorem-facing statement

A clean theorem target is:

```text
For every Layer-2 row slope alpha=k/m, with K=-k^{-1} mod m,
the first upper-ceiling failure length T_+ satisfies m-K <= T_+.
```

Equivalently:

```math
\lambda t<\lceil\alpha t\rceil
\qquad(1\le t<m-K).
```

Then `K` maximizes `f`, proving B0.2.

### If B0.2 folds

Assuming B0.2, the B0 proof has only B0.3 left:

```math
f(K)<1+\delta_*.
```

Using

```math
f(K)=\varepsilon K+\frac{m-1}{m},
```

this is equivalent to

```math
\varepsilon K<\delta_*+\frac1m.
```

Since

```math
\delta_*=\varepsilon L_*+\frac{r_*}{m},
\qquad r_*\equiv kL_*\pmod m,
```

B0.3 is equivalent to

```math
\varepsilon(K-L_*)<\frac{r_*+1}{m}.
```

This can also be read as a no-crossing condition: moving from the active minimum length `L_*` to the maximal-residue length `K`, the linear drift `\varepsilon(K-L_*)` must not exceed the discrete residue headroom `(r_*+1)/m`.

Thus B0.2 and B0.3 are dual ceiling/floor corridor statements around the interval from `L_*` to `K`.

### New coding-agent request

Add the following to the B0-width diagnostic:

1. `T_plus = min t>=1 with ceil(alpha*t) < lambda*t`, searched up to a safe bound;
2. whether `m-K <= T_plus`;
3. the first failure witness if any;
4. the continued-fraction / upper-record classification of `T_plus`;
5. `tail_len = m-K`;
6. compare `tail_len` to the next upper approximant denominator between `alpha` and `lambda`;
7. for B0.3, export `epsilon*(K-L_star)` and `(r_star+1)/m` margin.

This tests whether B0.2 and B0.3 are two sides of the same continued-fraction corridor.

---

## 2026-07-06 — Entry 20 — B0.2 row-construction closure target: no upper crossing before the tail

**Target:** Push B0.2 from a modular reformulation toward a row-construction proof.

### Reminder: exact B0.2 condition

From Entry 19, let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha,
```

and

```math
f(L)=\varepsilon L+\left\{\frac{kL}{m}\right\}.
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Then `K` maximizes the residue term. B0.2 is the claim that `K` maximizes all of `f`:

```math
f(L)\le f(K)
\qquad(1\le L<m).
```

For `L\le K`, this is automatic. For `L=K+t`, `1\le t<m-K`, Entry 19 showed that B0.2 is exactly

```math
\lambda t<\lceil\alpha t\rceil.
```

Equivalently,

```math
\frac{\lceil\alpha t\rceil}{t}>\lambda
\qquad(1\le t<m-K).
```

### Upper-envelope crossing formulation

Define the upper-envelope rational

```math
U_\alpha(t):=\frac{\lceil\alpha t\rceil}{t}.
```

Since `\alpha=k/m` and `1\le t<m`, the value `\alpha t` is not an integer, so

```math
U_\alpha(t)>\alpha.
```

B0.2 is equivalent to saying that the upper envelope of the row slope remains above `\lambda` until the tail length `m-K`:

```math
U_\alpha(t)>\lambda
\qquad(1\le t<m-K).
```

Define the first upper crossing

```math
T_+(\alpha,\lambda)
:=\min\{t\ge1:U_\alpha(t)<\lambda\}.
```

Then

```math
\boxed{\text{B0.2}\quad\Longleftrightarrow\quad m-K\le T_+(\alpha,\lambda).}
```

This is now the row-construction target.

### What row construction must prove

B0.2 is not a generic fact for arbitrary rational `\alpha<\lambda`. It is a property of the Layer-2 row slopes. The row construction must imply:

```math
\boxed{
\text{No upper rational }\frac{q}{t}\text{ with }t<m-K
\text{ lies in }(\alpha,\lambda).
}
```

Indeed, for `q=\lceil\alpha t\rceil`, the condition

```math
\frac{q}{t}<\lambda
```

is exactly an upper crossing. Thus B0.2 says the interval `(\alpha,\lambda)` contains no upper lattice point above `\alpha` with denominator below the tail length `m-K`.

This is a continued-fraction / Farey-corridor statement.

### Farey-neighbor sufficient condition

A standard sufficient condition is:

> If `a/b` is the first upper Farey/intermediate approximant to `\alpha` lying below `\lambda`, and `b\ge m-K`, then B0.2 holds.

Equivalently, let `(T_+,Q_+)` be the first denominator/numerator pair satisfying

```math
\alpha<\frac{Q_+}{T_+}<\lambda,
\qquad
Q_+=\lceil\alpha T_+\rceil.
```

Then B0.2 follows from

```math
T_+\ge m-K.
```

Thus the row-construction proof can be attacked by identifying the first upper entrant into the gap `(\alpha,\lambda)` and showing its denominator is not earlier than the modular tail length.

### Relation to active lower-record pair

Lemma A identifies the lower side:

```math
(L_*,p_*)
=\operatorname*{argmin}_{1\le L<m}
(\lambda L-\lfloor\alpha L\rfloor).
```

B0.2 is the complementary upper side:

```math
T_+
=\min\{t:\lceil\alpha t\rceil<\lambda t\}.
```

So the row construction should place `\alpha` in a Farey / continued-fraction corridor around `\lambda` where:

```text
lower side: active lower record L_* is already admissible;
upper side: first upper crossing does not occur before m-K.
```

This suggests that the row construction is selecting a finite Stern--Brocot interval around `\lambda`, with `(L_*,p_*)` on the lower side and an upper neighbor whose denominator controls `m-K`.

### Candidate theorem-facing B0.2 closure

For a Layer-2 row slope `\alpha=k/m`, define

```math
K=-k^{-1}\pmod m,
\qquad
H=m-K.
```

Call `H` the modular tail length. Then B0.2 is closed by the following row-corridor lemma:

```math
\boxed{
\forall t<H,
\quad
\frac{\lceil\alpha t\rceil}{t}>\lambda.
}
```

Equivalently:

```math
\boxed{
T_+(\alpha,\lambda)\ge H.
}
```

In words:

```text
The Layer-2 row slope has no upper rational entrant into the gap (alpha,lambda)
before the modular tail length H=m-(-k^{-1} mod m).
```

With this lemma, B0.2 follows immediately.

### Proof attempt from modular order

Let `H=m-K`. Since

```math
kK\equiv -1\pmod m,
```

we have

```math
kH\equiv 1\pmod m.
```

Thus `H` is the positive inverse of `k` modulo `m`:

```math
H\equiv k^{-1}\pmod m,
\qquad 1\le H<m.
```

So B0.2 can be stated using `H` rather than `K`:

```math
\lambda t<\lceil\alpha t\rceil
\qquad(1\le t<H).
```

At `t=H`, one has

```math
\{\alpha H\}=\frac1m,
```

so

```math
\lceil\alpha H\rceil-
\alpha H=1-\frac1m.
```

The tail length `H` is therefore the first positive return of the row rotation to residue `1/m`. The theorem says that before this first positive inverse return, the upper envelope has not yet crossed below `\lambda`.

This is a natural first-return/corridor statement. It should be provable if the row construction makes `H` less than or equal to the denominator of the first upper approximant below `\lambda`.

### What still needs to be extracted from row construction

To turn this into a proof, we need the row construction to provide one of the following equivalent facts:

1. **Upper crossing denominator bound:**

```math
T_+(\alpha,\lambda)\ge H.
```

2. **No short upper entrant:** for all `1\le t<H`,

```math
\alpha<\frac{\lceil\alpha t\rceil}{t}\quad\text{but}\quad
\frac{\lceil\alpha t\rceil}{t}>\lambda.
```

3. **Farey interval certificate:** `\alpha` and `\lambda` lie in a Stern--Brocot interval whose first upper boundary denominator is at least `H`.

4. **Rotation return certificate:** the first positive inverse return `H=k^{-1} mod m` precedes the first upper-envelope crossing into `(\alpha,\lambda)`.

Any one of these closes B0.2.

### If B0.2 is accepted as row-corridor lemma

Then B0.2 proves

```math
\max_{1\le L<m}f(L)=f(K),
```

where

```math
K=m-H.
```

The remaining B0.3 debt is the width margin

```math
f(K)<1+\delta_*.
```

Since

```math
f(K)=\varepsilon K+\frac{m-1}{m},
```

B0.3 is still equivalent to

```math
\varepsilon K<\delta_*+\frac1m.
```

The next algebraic target after B0.2 is therefore to express this inequality in the same Farey-corridor language. It likely says that the lower active record `(L_*,p_*)` and the inverse-return pair `K` are separated by less than one grid unit under the gap slope `\varepsilon`.

### Coding-agent request

For each row in the B0-width diagnostic, add a row-corridor table:

1. `H = inverse_mod(k,m)` normalized to `1..m-1`;
2. `K = m-H` and check against `K_inv = -inverse_mod(k,m)`;
3. `T_plus = min t>=1 such that ceil(alpha*t)/t < lambda`;
4. whether `T_plus >= H`;
5. the upper rational `ceil(alpha*T_plus)/T_plus`;
6. the continued-fraction / Stern--Brocot classification of that upper rational;
7. the Farey neighbors of `lambda` surrounding `alpha` at the row scale;
8. whether `H` equals, precedes, or is bounded by the denominator of the first upper entrant.

This will identify the exact row-construction certificate needed to finish B0.2.

---

## 2026-07-06 — Entry 21 — Farey/Stern--Brocot support for B0.2

**Target:** Record the standard Farey/Stern--Brocot theorem needed for B0.2 and map it to the row-construction proof obligation.

### Standard theorem found

The relevant classical result is the Farey-neighbor / Stern--Brocot mediant theorem.

If

```math
\frac ab<\frac cd,
\qquad
bc-ad=1,
```

then `a/b` and `c/d` are adjacent Farey neighbors. The mediant

```math
\frac{a+c}{b+d}
```

is the lowest-denominator fraction strictly between them. Equivalently, every reduced rational strictly between `a/b` and `c/d` has denominator at least `b+d`.

This is exactly the denominator-exclusion tool needed for B0.2: if the row construction places `\lambda` inside a Farey/Stern--Brocot gap whose first interior denominator is at least the modular tail length, then no shorter upper rational can enter `(\alpha,\lambda)`.

### References

Concrete web references:

```text
Mediant (mathematics), Wikipedia.
Relevant facts: adjacent Farey fractions, determinant condition, mediant as simplest / lowest-denominator fraction between neighbors.
https://en.wikipedia.org/wiki/Mediant_(mathematics)
```

```text
Stern--Brocot tree, Wikipedia.
Relevant facts: construction by mediants; adjacent fractions in the tree/Farey order generate intervening fractions through mediants.
https://en.wikipedia.org/wiki/Stern%E2%80%93Brocot_tree
```

Reference-quality targets for later polishing:

```text
G. H. Hardy and E. M. Wright, An Introduction to the Theory of Numbers.
Sections on Farey series and continued fractions.
```

```text
A. Ya. Khinchin, Continued Fractions.
Classical continued-fraction / best-approximation background.
```

### Mapping to B0.2

Recall B0.2 in its upper-envelope form:

```math
\lambda t<\lceil\alpha t\rceil
\qquad(1\le t<H),
```

where

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
H\equiv k^{-1}\pmod m,
\qquad
1\le H<m.
```

Equivalently,

```math
\frac{\lceil\alpha t\rceil}{t}>\lambda
\qquad(1\le t<H).
```

Thus B0.2 says:

```text
No rational q/t with denominator t < H lies in the interval (alpha, lambda),
where q is the first integer above alpha*t.
```

The Farey/Stern--Brocot theorem gives precisely this kind of denominator exclusion once we identify a Farey interval containing `(\alpha,\lambda)` whose first interior denominator is at least `H`.

### Natural upper Farey neighbor from the modular inverse

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Define

```math
Q:=\lceil\alpha K\rceil.
```

Since `kK\equiv -1 mod m`, write

```math
kK=mQ-1.
```

Therefore

```math
mQ-kK=1.
```

So

```math
\frac{k}{m}<\frac QK
```

and `k/m` and `Q/K` are Farey neighbors.

This is the canonical upper Farey neighbor of the row slope produced by the same modular inverse that produced the maximal-residue length `K`.

### Candidate B0.2 closure using the Farey theorem

If the row construction proves

```math
\lambda<\frac QK,
```

then `\lambda` lies inside the Farey interval

```math
\frac{k}{m}<\lambda<\frac QK,
```

where

```math
mQ-kK=1.
```

By the Farey-neighbor theorem, every reduced rational strictly between `k/m` and `Q/K` has denominator at least

```math
m+K.
```

In particular, there can be no rational in `(\alpha,\lambda)` with denominator below `m+K`.

Since the B0.2 forbidden range only needs to exclude denominators

```math
1\le t<H=m-K<m+K,
```

this denominator exclusion is stronger than needed. Therefore the following implication closes B0.2:

```math
\boxed{
\lambda<\frac{\lceil\alpha K\rceil}{K}
\quad\Longrightarrow\quad
\lambda t<\lceil\alpha t\rceil
\text{ for all }1\le t<H.
}
```

### B0.2 now reduced to a single upper-neighbor bound

Thus B0.2 can be closed by proving the row-construction upper-neighbor inequality:

```math
\boxed{
\lambda<\frac QK,
\qquad
Q=\lceil\alpha K\rceil,
\qquad
K\equiv -k^{-1}\pmod m.
}
```

Equivalently,

```math
\lambda K<Q.
```

Since

```math
Q=\frac{kK+1}{m},
```

this becomes

```math
m\lambda K<kK+1.
```

Using `\lambda=\alpha+\varepsilon=k/m+\varepsilon`, this is equivalent to

```math
m\varepsilon K<1.
```

So a very sharp sufficient row-construction condition is

```math
\boxed{
(\lambda-\alpha)mK<1.
}
```

This is stronger than the B0.3 width condition

```math
\varepsilon K<\delta_*+\frac1m,
```

but it is clean and directly Farey-theoretic.

### Status

The web-supported theorem is now clear. The remaining Layer-2-specific algebra is not the Farey/Stern--Brocot result itself, but the row-construction bound placing `\lambda` below the modular upper neighbor:

```math
\lambda<\frac{\lceil\alpha K\rceil}{K}.
```

If this bound holds for the Layer-2 row slopes, then B0.2 is closed.

### Next check / proof target

For each row, compute:

1. `K = -inverse_mod(k,m) mod m`, normalized to `1..m-1`;
2. `Q = ceil(alpha*K) = (k*K+1)/m`;
3. `upper_neighbor = Q/K`;
4. whether `alpha < lambda < upper_neighbor`;
5. the margin `upper_neighbor - lambda`;
6. equivalently, whether `(lambda-alpha)*m*K < 1`;
7. compare this margin with the B0.3 margin.

This will determine whether B0.2 is fully closed by the modular upper Farey neighbor, or whether the actual row-corridor certificate uses a wider Stern--Brocot interval.

---

## 2026-07-06 — Entry 22 — Farey upper-neighbor diagnostic supports B0.2 closure

**Target:** Record the Farey upper-neighbor check and its consequence for B0.2.

### Compute snapshot

The B0-width probe was extended with the Entry 21 Farey upper-neighbor fields.

Tool:

```text
tools/probe_abc_layer2_l2r28_b0_width.py
```

Outputs:

```text
working_data/abc_layer2/l2r28_b0_width_farey_orbit_panels_20260706_rows.csv
working_data/abc_layer2/l2r28_b0_width_farey_orbit_panels_20260706_summary.md
working_data/abc_layer2/l2r28_b0_width_farey_orbit_panels_20260706.log
```

Main result across `75` orbit-panel samples:

```text
Farey upper-neighbor bound passed: 75/75
epsilon*m*K < 1 passed:           75/75
K_inv is max-f length:            75/75
K_prefix == K_inv:                75/75
B0 width passed:                  75/75
```

Thus, for every tested row/sample, the modular upper Farey neighbor

```math
\frac QK,
\qquad
K\equiv -k^{-1}\pmod m,
\qquad
Q=\frac{kK+1}{m}=\lceil\alpha K\rceil,
```

satisfies

```math
\alpha<\lambda<\frac QK.
```

Equivalently,

```math
(\lambda-\alpha)mK<1.
```

### Consequence for B0.2

Since

```math
mQ-kK=1,
```

the fractions

```math
\frac{k}{m}<\frac QK
```

are Farey neighbors. By the Farey-neighbor / Stern--Brocot denominator-exclusion theorem, every reduced rational strictly between them has denominator at least `m+K`.

The B0.2 range only needs to exclude denominators

```math
1\le t<H,
\qquad
H=m-K<m+K.
```

Therefore no rational of the form

```math
\frac{\lceil\alpha t\rceil}{t}
```

with `1\le t<H` can lie in `(\alpha,\lambda)`. Hence

```math
\frac{\lceil\alpha t\rceil}{t}>\lambda
\qquad(1\le t<H),
```

or equivalently

```math
\lambda t<\lceil\alpha t\rceil
\qquad(1\le t<H).
```

By Entry 19, this is exactly B0.2. Thus the Farey upper-neighbor bound closes the B0.2 maximum claim:

```math
\max_{1\le L<m}f(L)=f(K),
\qquad
f(L)=(\lambda-\alpha)L+\left\{\frac{kL}{m}\right\}.
```

### Remaining B0 debt

The B0 chain is now:

```text
B0.1 Lemma A:
  delta_* = min f

B0.2 Farey upper-neighbor lemma:
  lambda < Q/K implies max f = f(K)

B0.3 width margin:
  f(K) < 1 + delta_*
```

Together these imply

```math
\operatorname{width}\{f(L):1\le L<m\}<1,
```

hence

```math
\mathcal D=\{1,\ldots,m-1\}.
```

The next algebraic target is B0.3:

```math
f(K)<1+\delta_*.
```

Using

```math
f(K)=(\lambda-\alpha)K+\frac{m-1}{m},
```

this is equivalent to

```math
(\lambda-\alpha)K<\delta_*+\frac1m.
```

---

## 2026-07-06 — Entry 23 — B0.3 closes from the Farey upper-neighbor bound

**Target:** Close the remaining B0 width-margin debt.

Recall B0.3:

```math
f(K)<1+\delta_*,
```

where

```math
f(L)=(\lambda-\alpha)L+\left\{\frac{kL}{m}\right\},
\qquad
K\equiv -k^{-1}\pmod m.
```

Since

```math
\left\{\frac{kK}{m}\right\}=\frac{m-1}{m},
```

we have

```math
f(K)=(\lambda-\alpha)K+\frac{m-1}{m}.
```

Therefore B0.3 is equivalent to

```math
(\lambda-\alpha)K+\frac{m-1}{m}<1+\delta_*,
```

or

```math
(\lambda-\alpha)K<\delta_*+\frac1m.
```

Entry 22 gives the stronger Farey upper-neighbor bound

```math
(\lambda-\alpha)mK<1.
```

Dividing by `m` gives

```math
(\lambda-\alpha)K<\frac1m.
```

Since Lemma A gives

```math
\delta_*=\min_{1\le L<m}
\left(\lambda L-\lfloor\alpha L\rfloor\right)>0,
```

we have

```math
\frac1m<\delta_*+\frac1m.
```

Thus

```math
(\lambda-\alpha)K<\frac1m<\delta_*+\frac1m,
```

which proves B0.3.

### Consequence

The B0 chain is now closed under Lemma A and the row-construction Farey upper-neighbor bound:

```text
B0.1 Lemma A:
  delta_* = min f

B0.2 Farey upper-neighbor lemma:
  lambda < Q/K implies max f = f(K)

B0.3 width margin:
  the same Farey bound gives f(K) < 1 + delta_*
```

Therefore

```math
\operatorname{width}\{f(L):1\le L<m\}<1.
```

Equivalently,

```math
0\le f(L)-\delta_*<1
\qquad(1\le L<m).
```

Hence

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor\alpha L\rfloor
\qquad(1\le L<m),
```

so

```math
\mathcal D=\{1,\ldots,m-1\}.
```

This closes B0, conditional only on Lemma A and the row-construction Farey upper-neighbor bound

```math
\lambda<\frac QK,
\qquad
Q=\frac{kK+1}{m},
\qquad
K\equiv -k^{-1}\pmod m.
```

### Remaining proof debts after B0

The reduced chain is now:

```text
Lemma A:
  active lower-record pair gives delta_* = min f

Farey upper-neighbor row bound:
  alpha < lambda < Q/K

B0:
  dangerous-set saturation D = {1,...,m-1}

B1:
  all nonzero lengths dangerous imply forbidden arcs cover [0,(m-1)/m)
  exactly one orbit point survives

B2:
  parent-anchor reflection chooses that top surviving orbit point
```

So the remaining debts are:

1. **Make Lemma A proof-grade.** Current diagnostics strongly support it, but the formal statement should specify the lower-record sequence, finite cutoff, and admissibility condition `p/L <= alpha`.
2. **Prove the row-construction Farey bound.** Show directly from the row construction that

```math
\lambda<\frac{\lceil\alpha K\rceil}{K},
\qquad K\equiv -k^{-1}\pmod m.
```

3. **Prove B1 cleanly.** This is now mostly rational rotation: once `D={1,...,m-1}`, the forbidden arcs cover `[0,(m-1)/m)`, leaving exactly one orbit point.
4. **Prove B2.** Identify the parent-anchor reflected cut `i_h` with that unique top orbit point in the chosen mechanical orientation. This is now the main remaining Layer-2-specific bridge.

---
---

## 2026-07-06 — Entry 24 — Debt refinement: reduce the remaining Layer-2 close to three checkable arithmetic bridges

**Target:** Continue the Entry 23 final-debt list and separate what is now formal from what still needs proof.

### Current closure state

The Layer-2 endpoint-root problem has now been reduced to the following chain:

```text
Lemma A active lower-record pair
+ B0 dangerous-set saturation
+ B1 rational-rotation exclusion
+ B2 parent-anchor/top-orbit identification
→ Lemma B affine-barrier cut
→ maximin suffix clearance
→ endpoint-root membership
→ L2-R28 closes.
```

Entries 15--23 have removed most of the suffix-count complexity. The remaining proof work is no longer primarily a Christoffel all-factor theorem. It is now concentrated in three arithmetic / indexing bridges:

```text
Debt 1: prove B0.2, the max-f length is K = -k^{-1} mod m;
Debt 2: prove B0.3, the width inequality epsilon*K < delta_* + 1/m;
Debt 3: prove B2, the parent-anchor reflected cut is the top mechanical orbit point.
```

B1 is essentially closed once B0 is known, because if every nonzero suffix length is dangerous then the forbidden intercept union is

```math
[0,(m-1)/m),
```

leaving exactly one point of the rational Christoffel orbit in the allowed terminal interval.

### Debt 1 — B0.2 as an ordered-residue inequality

Let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha>0,
```

and

```math
f(L)=\lambda L-\lfloor \alpha L\rfloor
=\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Then

```math
\left\{\frac{kK}{m}\right\}=\frac{m-1}{m}.
```

To prove

```math
\max_{1\le L<m}f(L)=f(K),
```

it is enough to prove the one-sided ordered-residue inequality

```math
m-1-r_L \ge m\varepsilon(L-K)
\qquad(K<L<m),
```

where

```math
r_L\equiv kL\pmod m,
\qquad 1\le r_L\le m-1.
```

For `L <= K`, the inequality `f(L) <= f(K)` is automatic because `K` has the maximal residue and the linear term is no smaller at `K`. For `L > K`, the only possible danger is that the larger linear term `epsilon*L` compensates for the residue drop after the maximal-residue return. Thus B0.2 is exactly a lower bound on how fast the modular residues fall after the predecessor return.

This should be stated as a row-family arithmetic lemma:

```math
\boxed{
L>K
\Longrightarrow
\frac{m-1-r_L}{m(L-K)}\ge \varepsilon.
}
```

Equivalently,

```math
\boxed{
\varepsilon
\le
\min_{K<L<m}\frac{m-1-r_L}{m(L-K)}.
}
```

The right-hand side is the least post-`K` residue-drop slope. This is a finite rotation-order quantity and should be expressible in continued-fraction / Ostrowski language for the rational slope `k/m`.

### Debt 2 — B0.3 as an active-window predecessor inequality

Let `(L_*,p_*)` be the active pair and

```math
\delta_*:=\lambda L_*-p_*.
```

The sharp B0.3 condition is

```math
\varepsilon K<\delta_*+\frac1m.
```

Writing

```math
r_*\equiv kL_*\pmod m,
\qquad 0\le r_*<m,
```

and using

```math
\delta_*=\varepsilon L_*+\frac{r_*}{m},
```

B0.3 becomes

```math
\boxed{
\varepsilon(K-L_*)<\frac{r_*+1}{m}.
}
```

This is a cleaner theorem-facing form. It says that the drift accumulated between the active lower-record length and the maximal-residue predecessor length is smaller than the discrete residue clearance available at the active length.

This should be compared directly against the row construction. If the row construction gives an explicit relation among `k,m,L_*`, and `K`, then B0.3 may be the place where the Layer-2 parent / row geometry enters B0.

### Combined B0 theorem candidate

The dangerous-set saturation theorem can now be stated without suffix language.

**B0 theorem candidate.** Let `0 < k < m`, `gcd(k,m)=1`, `alpha=k/m < lambda`, and define

```math
f(L)=(\lambda-\alpha)L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

Let `L_*` minimize `f`, set `delta_* = f(L_*)`, and let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Assume:

```math
\max_{1\le L<m} f(L)=f(K),
```

and

```math
f(K)<1+\delta_*.
```

Then

```math
\lfloor \lambda L-\delta_*\rfloor=\lfloor \alpha L\rfloor
\qquad(1\le L<m),
```

hence

```math
\mathcal D=\{1,2,\ldots,m-1\}.
```

**Proof.** Since `delta_* = min f`, for every `L`,

```math
0\le f(L)-\delta_*.
```

Since `max f = f(K) < 1 + delta_*`, for every `L`,

```math
f(L)-\delta_*<1.
```

Thus

```math
0\le \lambda L-\lfloor\alpha L\rfloor-\delta_*<1,
```

which is exactly

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor\alpha L\rfloor.
```

This proves dangerous-set saturation.

### B1 formal closure

Once B0 gives

```math
\mathcal D=\{1,\ldots,m-1\},
```

the intercept forbidden arcs are

```math
[0,\{L\alpha\})
\qquad(1\le L<m).
```

Because `gcd(k,m)=1`, the set of nonzero residues is

```math
\left\{\{L\alpha\}:1\le L<m\right\}
=
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
```

Therefore their union is

```math
[0,(m-1)/m).
```

The allowed interval is

```math
[(m-1)/m,1).
```

The rational rotation orbit has exactly one point in this terminal interval. Hence the affine-barrier class contains exactly one cut. This proves the abstract uniqueness part of Lemma B, independent of parent-anchor geometry.

### Debt 3 — B2 as a cut-index normalization problem

After B0 and B1, Lemma B no longer requires proving that the reflected cut satisfies all suffix inequalities directly. It only requires proving that the reflected cut is the unique top orbit point in the mechanical convention used by the suffix-count formula.

Thus B2 should be stated as:

```math
\boxed{
\beta_{i_h}\in[(m-1)/m,1)
}
```

or, after normalizing the finite orbit as `q/m`,

```math
\boxed{
q(i_h)=m-1.
}
```

The remaining Collatz-specific proof debt is therefore an index identity:

```text
parent-anchor reflected index i_h
= top mechanical orbit index
= index whose intercept coordinate is (m-1)/m.
```

In ordinary modular terms, if the convention gives

```math
q(i)\equiv q_0+ki\pmod m,
```

then B2 becomes

```math
q_0+ki_h\equiv -1\pmod m.
```

Equivalently,

```math
i_h\equiv k^{-1}(-1-q_0)\pmod m.
```

This is the most concrete form of the parent-anchor bridge. The code should export `q_0` and test whether the actual parent-anchor formula for `i_h` simplifies to this congruence.

### New immediate coding-agent request

Add an `l2r28_final_debt` diagnostic that exports, for representative rows and moving `h` panels:

1. `k`, `m`, `alpha`, `epsilon`;
2. `L_star`, `p_star`, `delta_star`;
3. `K_inv = (-inverse_mod(k,m)) mod m`, normalized to `1..m-1`;
4. `L_min_f`, `L_max_f`, and whether `L_min_f == L_star`, `L_max_f == K_inv`;
5. `post_K_min_drop_slope = min_{K<L<m} (m-1-r_L)/(m*(L-K))`, with empty set treated as `+inf`;
6. whether `epsilon <= post_K_min_drop_slope`;
7. `B03_left = epsilon*(K_inv-L_star)`;
8. `B03_right = (r_star+1)/m`;
9. whether `B03_left < B03_right`;
10. mechanical orbit normalization `q(i)` for every cut, or at least `q_0`, `q(i_h)`, and `q(top)`;
11. whether `q(i_h) == m-1`;
12. the exact parent-anchor formula currently used to compute `i_h`, printed beside the congruence

```math
q_0+ki_h\equiv -1\pmod m.
```

The purpose is to convert the remaining Layer-2 closure into two arithmetic inequalities plus one modular index identity.

### Theorem-facing summary

The final Layer-2 close should now aim for this compact theorem stack:

```text
1. Active lower-record lemma:
   delta_* = min_L (lambda L - floor(alpha L)).

2. Modular-width lemma:
   max_L (lambda L - floor(alpha L)) < 1 + delta_*.

3. Dangerous-set saturation:
   floor(lambda L - delta_*) = floor(alpha L) for all 1 <= L < m.

4. Rational-rotation exclusion:
   all nonzero lengths dangerous leaves exactly one barrier cut.

5. Parent-anchor index lemma:
   the reflected cut is that unique top orbit cut.

6. Affine-barrier/maximin lemma:
   the reflected cut is maximin for suffix clearance.

7. Endpoint-root lemma:
   positive maximin suffix clearance gives endpoint-root membership.
```

This is a substantially cleaner closure target than the earlier all-suffix Christoffel proof. The remaining unknowns are now narrow enough to attack directly from the row arithmetic and the parent-anchor congruence.

---

## 2026-07-06 — Entry 25 — B0.2 modular closure and remaining B0.3/B2 debt split

**Target:** Record the modular reduction of B0.2 and continue the final Layer-2 closure by isolating the two remaining proof obligations.

### B0.2 modular closure

Recall

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha>0,
```

and

```math
f(L)=\lambda L-\lfloor \alpha L\rfloor
=\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

For each `L`, write

```math
r_L\equiv kL\pmod m,
\qquad
1\le r_L\le m-1,
```

so

```math
f(L)=\varepsilon L+\frac{r_L}{m}.
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Then

```math
r_K=m-1,
```

and hence

```math
f(K)=\varepsilon K+\frac{m-1}{m}.
```

To prove B0.2, it is enough and necessary to prove

```math
f(L)\le f(K)
\qquad(1\le L<m).
```

Substituting the residue form gives

```math
\varepsilon L+\frac{r_L}{m}
\le
\varepsilon K+\frac{m-1}{m}.
```

Equivalently,

```math
\varepsilon(L-K)
\le
\frac{m-1-r_L}{m},
```

or

```math
\boxed{
 m-1-r_L\ge m\varepsilon(L-K).
}
```

For `L <= K`, this is automatic because the right-hand side is nonpositive while

```math
m-1-r_L\ge 0.
```

Therefore B0.2 is exactly the post-`K` ordered-residue inequality

```math
\boxed{
K<L<m
\Longrightarrow
m-1-r_L\ge m\varepsilon(L-K).
}
```

Equivalently,

```math
\boxed{
\varepsilon
\le
\min_{K<L<m}
\frac{m-1-r_L}{m(L-K)}.
}
```

This is the clean modular form of B0.2: after the maximal-residue hit `K`, the residue drop from `m-1` must dominate the linear drift accumulated by `epsilon*(L-K)`.

### Consequence for B0

B0 is now reduced to:

```text
B0.1: delta_* = min_L f(L).                    [Lemma A]
B0.2: K = -k^{-1} mod m maximizes f(L).         [ordered-residue inequality]
B0.3: epsilon*K < delta_* + 1/m.                [width inequality]
```

If B0.1--B0.3 hold, then

```math
\max_{1\le L<m}f(L)
=
\varepsilon K+\frac{m-1}{m}
<
1+\delta_*,
```

and hence

```math
0\le f(L)-\delta_*<1
\qquad(1\le L<m).
```

Therefore

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor \alpha L\rfloor
\qquad(1\le L<m),
```

so

```math
\mathcal D=\{1,2,\ldots,m-1\}.
```

This closes dangerous-set saturation once B0.3 and the row-family proof of the B0.2 ordered-residue inequality are supplied.

### B0.2 proof route sharpened

The remaining non-formal content of B0.2 is not the algebra above; it is proving the ordered-residue inequality from the row construction.

Let

```math
s=L-K,
\qquad 1\le s<m-K.
```

Since

```math
r_K=m-1,
```

we have

```math
r_{K+s}\equiv m-1+ks\pmod m.
```

The residue drop is

```math
\operatorname{drop}(s):=m-1-r_{K+s}.
```

Thus B0.2 is equivalent to

```math
\operatorname{drop}(s)\ge m\varepsilon s
\qquad(1\le s<m-K).
```

Equivalently,

```math
\frac{\operatorname{drop}(s)}{s}\ge m\varepsilon.
```

The quantity on the left is a finite rotation slope after the predecessor return. The expected proof should use the fact that the row slope `k/m` is a lower rational approximation to `lambda`, so

```math
m\varepsilon=m\lambda-k
```

is smaller than the first relevant post-predecessor residue-drop slope. This is likely a continued-fraction / Farey-neighbor fact.

### B0.3 refined form

B0.3 is

```math
\varepsilon K<\delta_*+\frac1m.
```

Using

```math
\delta_*=\varepsilon L_*+\frac{r_*}{m},
\qquad
r_*\equiv kL_*\pmod m,
```

this becomes

```math
\boxed{
\varepsilon(K-L_*)<\frac{r_*+1}{m}.
}
```

This is the active-window predecessor inequality. It compares the drift between the active lower-record length `L_*` and the predecessor length `K` against the discrete residue clearance at the active length.

A useful equivalent form is

```math
m\varepsilon(K-L_*)<r_*+1.
```

Since

```math
m\varepsilon=m\lambda-k,
```

B0.3 is also

```math
\boxed{
(m\lambda-k)(K-L_*)<r_*+1.
}
```

This form makes the row-family role explicit: the gap between the irrational target slope and the rational row slope, multiplied by the modular distance from the active lower-record length to the predecessor length, must remain below the next integer residue clearance.

### Possible joint B0.2/B0.3 route

B0.2 and B0.3 may be two faces of one Farey/Ostrowski neighbor statement.

The objects are:

```math
L_* = \operatorname*{argmin}_{1\le L<m}
\left(\lambda L-\lfloor \alpha L\rfloor\right),
```

```math
K\equiv -k^{-1}\pmod m,
```

and

```math
m\varepsilon=m\lambda-k.
```

The desired inequalities are:

```math
K<L<m
\Longrightarrow
m-1-r_L\ge (m\lambda-k)(L-K),
```

and

```math
(m\lambda-k)(K-L_*)<r_*+1.
```

Both compare the same small irrational excess `m*lambda-k` against finite modular residue slopes determined by `k/m`. This suggests the following theorem-facing target:

**Neighbor-slope lemma candidate.** For the Layer-2 row fractions `k/m`, the irrational excess

```math
m\lambda-k
```

is smaller than both the first post-predecessor rotation slope and the active-window predecessor clearance slope:

```math
m\lambda-k
<
\min\left\{
\min_{K<L<m}\frac{m-1-r_L}{L-K},
\frac{r_*+1}{K-L_*}
\right\}.
```

This single inequality would prove both B0.2 and B0.3, whenever `K>L_*`. If `K<=L_*`, B0.3 is automatic from the refined form because the left side is nonpositive and the right side is positive.

### B1 closure after B0

Once B0 gives

```math
\mathcal D=\{1,\ldots,m-1\},
```

B1 is formal. The forbidden arcs are

```math
[0,\{L\alpha\})
\qquad(1\le L<m).
```

Because `gcd(k,m)=1`, the nonzero residues are all grid points:

```math
\left\{\{L\alpha\}:1\le L<m\right\}
=
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
```

Therefore

```math
\bigcup_{L=1}^{m-1}[0,\{L\alpha\})
=
[0,(m-1)/m),
```

and the allowed interval is

```math
[(m-1)/m,1).
```

There is exactly one normalized rational orbit point in this interval, namely

```math
\frac{m-1}{m}.
```

So the affine-barrier class is singleton once B0 is known.

### Remaining B2 debt

The only remaining non-arithmetic bridge after B0/B1 is B2:

```math
\beta_{i_h}=\frac{m-1}{m}
```

in the normalized mechanical orbit coordinate.

Equivalently, if the repo's cut coordinate is

```math
q(i)\equiv q_0+ki\pmod m,
```

then B2 is the modular identity

```math
\boxed{
q_0+ki_h\equiv -1\pmod m.
}
```

This should be compared directly with the parent-anchor / triangular-address formula for `i_h`. The final Layer-2 closure now has the form:

```text
Lemma A
+ neighbor-slope lemma for B0.2/B0.3
→ dangerous-set saturation B0
→ rational-rotation exclusion B1
+ parent-anchor top-orbit identity B2
→ affine-barrier Lemma B
→ maximin suffix clearance
→ endpoint-root membership
→ L2-R28 closes.
```

### Coding-agent request

Add a focused final diagnostic `l2r28_neighbor_slope` that exports:

1. `k`, `m`, `lambda`, `alpha`, `m_epsilon = m*lambda-k`;
2. `L_star`, `p_star`, `r_star`, `delta_star`;
3. `K = -inverse_mod(k,m) mod m`, normalized to `1..m-1`;
4. for every `L>K`, the ratio

```text
post_drop_slope(L) = (m-1-r_L)/(L-K)
```

and the minimizing `L`;
5. `active_clearance_slope = (r_star+1)/(K-L_star)` when `K>L_star`;
6. whether

```text
m_epsilon < min(post_drop_slope_min, active_clearance_slope)
```

passes;
7. the continued-fraction / Farey-neighbor relation of `k/m` to `lambda`;
8. `q_0`, `q(i_h)`, and whether `q_0 + k*i_h == -1 mod m`.

This diagnostic should make the remaining debts visible as one neighbor-slope inequality plus one parent-anchor congruence.

---

## 2026-07-06 — Entry 26 — Final-debt diagnostics support Lemma N and Lemma P

**Target:** Record the final-debt diagnostic evidence and update the remaining Layer-2 proof debt without overstating theorem-level closure.

### Diagnostic outputs

The final-debt orbit-panel diagnostic wrote:

- `working_data/abc_layer2/l2r28_final_debt_orbit_panels_20260706_rows.csv`
- `working_data/abc_layer2/l2r28_final_debt_orbit_panels_20260706_summary.md`
- `working_data/abc_layer2/l2r28_final_debt_orbit_panels_20260706.log`

Across the 75 existing `h0` plus moving-`h` orbit samples:

- `L_min_f equals L_star`: `75/75`
- `L_max_f equals K_inv`: `75/75`
- `epsilon <= post-K drop slope`: `75/75`
- `B03 passed`: `75/75`
- `q(i_h) = m-1`: `75/75`
- `top cut equals i_h`: `75/75`

The neighbor-slope diagnostic added:

- `tools/probe_abc_layer2_l2r28_neighbor_slope.py`
- `working_data/abc_layer2/l2r28_neighbor_slope_orbit_panels_20260706_rows.csv`
- `working_data/abc_layer2/l2r28_neighbor_slope_orbit_panels_20260706_summary.md`
- `working_data/abc_layer2/l2r28_neighbor_slope_orbit_panels_20260706.log`

Across the same 75 samples:

- `L_max_f equals K`: `75/75`
- `post-drop slope passed`: `75/75`
- `active-clearance slope passed`: `18/18` non-automatic cases
- `neighbor-slope bound passed`: `75/75`
- `Farey upper-neighbor bound passed`: `75/75`
- `q0+k*i_h == -1 mod m`: `75/75`

The active-clearance test is non-automatic only when `K > L_star`. If `K <= L_star`, B0.3 is automatic from

\[
\varepsilon(K-L_*)<\frac{r_*+1}{m},
\]

because the left side is nonpositive and the right side is positive.

### Updated interpretation

The diagnostics support the Entry 24 three-debt framing exactly:

- Debt 1: `K = -k^{-1} mod m` is the max-`f` length.
- Debt 2: the active-window B0.3 inequality holds.
- Debt 3: the parent-anchor cut is the top mechanical orbit point.

They also support the Entry 25 collapse:

- B0.2 and B0.3 are visible as one neighbor-slope inequality.
- B2 is visible as one modular top-orbit congruence.

The exported bridge formulas are

\[
q_h\equiv parent\_P+2+\Chi_{rab}-h\pmod n,
\]

\[
i_h=phase\_to\_index[q_h],
\]

and the verified congruence is

\[
q_0+k i_h\equiv -1\pmod m.
\]

Thus the remaining proof work is theorem extraction from two observed invariants rather than further exploratory reformulation.

### Debt status after diagnostics

#### B0.1 — active lower-record pair

Status: supported by existing Lemma A framing and confirmed by

`L_min_f equals L_star: 75/75`.

The theorem-facing statement remains

\[
\delta_*=
\min_{1\le L<m}
\left(\lambda L-\lfloor\alpha L\rfloor\right).
\]

#### B0.2 — max-f predecessor length

Status: empirically closed on current panels; theorem proof still needed.

The observed invariant is

\[
L_{\max f}=K,
\qquad
K\equiv -k^{-1}\pmod m.
\]

The equivalent ordered-residue inequality is

\[
K<L<m
\Longrightarrow
m-1-r_L\ge m\varepsilon(L-K),
\]

or

\[
m\lambda-k
\le
\min_{K<L<m}
\frac{m-1-r_L}{L-K}.
\]

The diagnostic confirms the post-drop bound in all 75 samples.

#### B0.3 — active-window width inequality

Status: empirically closed on current panels; theorem proof is needed only for the non-automatic case `K > L_star`.

The refined form is

\[
\varepsilon(K-L_*)<\frac{r_*+1}{m},
\]

or

\[
m\lambda-k<\frac{r_*+1}{K-L_*}
\qquad(K>L_*).
\]

The diagnostic confirms this in all 18 non-automatic cases. In the remaining cases, `K <= L_star`, so B0.3 is automatic.

#### Neighbor-slope collapse

Status: empirically supported on current panels.

For `K > L_star`, the observed joint bound is

\[
m\lambda-k
<
\min\left\{
\min_{K<L<m}\frac{m-1-r_L}{L-K},
\frac{r_*+1}{K-L_*}
\right\}.
\]

For `K <= L_star`, the second term is unnecessary because B0.3 is automatic. Thus the theorem-facing neighbor-slope lemma should be stated with cases:

\[
m\lambda-k
\le
\min_{K<L<m}\frac{m-1-r_L}{L-K}
\]

always, and

\[
K>L_*
\Longrightarrow
m\lambda-k<\frac{r_*+1}{K-L_*}.
\]

The diagnostic also reports that the Farey upper-neighbor bound passes in all 75 samples. This is the likely source for the proof of the neighbor-slope lemma.

#### B1 — rational-rotation exclusion

Status: theorem-formal once B0 is proven.

Once B0 gives

\[
\mathcal D=\{1,\ldots,m-1\},
\]

then

\[
\bigcup_{L=1}^{m-1}[0,\{L\alpha\})=[0,(m-1)/m),
\]

because `gcd(k,m)=1`. Hence the unique allowed normalized orbit point is

\[
\frac{m-1}{m}.
\]

No further empirical debt remains for B1.

#### B2 — parent-anchor top-orbit identity

Status: empirically closed on current panels; theorem proof is now a modular-index identity.

The observed identity is

\[
q_0+k i_h\equiv -1\pmod m.
\]

Together with the mechanical orbit convention

\[
q(i)\equiv q_0+ki\pmod m,
\]

this gives

\[
q(i_h)=m-1,
\]

and hence

\[
\beta_{i_h}=\frac{m-1}{m}.
\]

The diagnostic confirms:

- `q(i_h) = m-1`: `75/75`
- `top cut equals i_h`: `75/75`

Therefore B2 is reduced to deriving the congruence from the parent-anchor formula

\[
q_h\equiv parent\_P+2+\Chi_{rab}-h\pmod n,
\]

and the repository's `phase_to_index` convention.

### Theorem extraction target after diagnostics

The remaining proof work should now be written as two lemmas.

#### Lemma N — neighbor-slope lemma

For every Layer-2 row fraction `k/m < lambda` in the L2-R28 panel family, let

\[
K\equiv -k^{-1}\pmod m,
\qquad
r_L\equiv kL\pmod m,
\]

and let `L_star` be the active lower-record length. Then

\[
m\lambda-k
\le
\min_{K<L<m}\frac{m-1-r_L}{L-K},
\]

and, when `K > L_star`,

\[
m\lambda-k<\frac{r_*+1}{K-L_*}.
\]

This lemma proves B0.2 and B0.3.

#### Lemma P — parent-anchor top-orbit lemma

For every Layer-2 row in the L2-R28 panel family, the parent-anchor reflected cut satisfies

\[
q_0+k i_h\equiv -1\pmod m.
\]

Equivalently,

\[
q(i_h)=m-1,
\]

so the parent-anchor reflected cut is the unique top mechanical orbit cut left by B1. This lemma proves B2.

### Updated Layer-2 closure stack

```text
Lemma A:
  active lower-record pair gives delta_* = min f.

Lemma N:
  Farey / neighbor-slope control proves B0.2 and B0.3.

B0:
  dangerous-set saturation follows from min/max width.

B1:
  rational-rotation exclusion leaves only the top orbit point.

Lemma P:
  parent-anchor reflection selects that top orbit point.

Lemma B:
  affine-barrier cut is singleton and hence maximin.

Endpoint-root lemma:
  maximin suffix clearance gives endpoint-root membership.

Conclusion:
  L2-R28 closes.
```  

---

## 2026-07-06 — Entry 27 — Attempted closure of Lemma N and Lemma P

**Target:** Record the final theorem-extraction attempt for the two remaining Layer-2 debts after Entries 24--26.

### Lemma N — neighbor-slope debt becomes upper-approximant exclusion

Let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha,
\qquad
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

For `L>K`, write

```math
s=L-K,
\qquad 1\le s<m-K.
```

Since `kK ≡ -1 mod m`,

```math
kL=k(K+s)\equiv -1+ks\pmod m.
```

If `r_L ≡ kL mod m`, normalized by `0 <= r_L < m`, then the residue drop from the maximal residue satisfies

```math
m-1-r_L
=
m\left(\left\lceil\frac{ks}{m}\right\rceil-\frac{ks}{m}\right)
=
m\left(\lceil s\alpha\rceil-s\alpha\right).
```

Therefore the B0.2 ordered-residue inequality

```math
m-1-r_L\ge m\varepsilon(L-K)
```

is equivalent to

```math
\lceil s\alpha\rceil-s\alpha\ge (\lambda-
\alpha)s,
```

hence to

```math
\boxed{
\lambda\le \frac{\lceil s\alpha\rceil}{s}
}
\qquad(1\le s<m-K).
```

Thus B0.2 is exactly finite upper-approximant exclusion: no upper rational approximant

```math
\frac{\lceil s\alpha\rceil}{s}
```

falls below `lambda` before the post-`K` range ends.

For B0.3, use the refined form

```math
m\varepsilon(K-L_*)<r_*+1,
\qquad r_*\equiv kL_*\pmod m.
```

If `K <= L_*`, this is automatic. If `K > L_*`, set

```math
d=K-L_*>0.
```

Then

```math
kd=k(K-L_*)\equiv -1-r_*\pmod m,
```

so

```math
r_*+1
=
m\left(\left\lceil\frac{kd}{m}\right\rceil-\frac{kd}{m}\right)
=
m\left(\lceil d\alpha\rceil-d\alpha\right).
```

Therefore B0.3 is equivalent to

```math
\boxed{
\lambda<\frac{\lceil d\alpha\rceil}{d}
}
\qquad(d=K-L_*>0).
```

**Lemma N closure form.** Let

```math
Q_+=\min\left\{s\ge 1:
\frac{\lceil s\alpha\rceil}{s}<\lambda
\right\},
```

with `Q_+=+infty` if the set is empty in the relevant finite range. Then Lemma N follows from the row Farey / upper-neighbor condition

```math
m-K\le Q_+,
```

and, for the non-automatic B0.3 case,

```math
K-L_*<Q_+.
```

The diagnostic result `Farey upper-neighbor bound passed: 75/75` is exactly evidence for this condition. Thus Lemma N is no longer a suffix or barrier statement; it is a finite upper-approximant exclusion implied by the row's Farey upper-neighbor geometry.

### Lemma P — parent-anchor debt becomes one modular phase congruence

Normalize the mechanical orbit coordinate as

```math
q(i)\equiv q_0+ki\pmod m.
```

The unique top orbit point left by B1 is

```math
q=m-1\equiv -1\pmod m.
```

Thus Lemma P is exactly

```math
\boxed{
q_0+k i_h\equiv -1\pmod m.
}
```

The diagnostic exports the parent-anchor phase formula

```math
q_h\equiv parent\_P+2+\Chi_{rab}-h\pmod n,
```

with

```math
i_h=phase\_to\_index[q_h],
```

and verifies

```math
q_0+k i_h\equiv -1\pmod m
```

in all current samples.

The theorem proof of Lemma P is now only a convention-unpacking identity. If the repository phase convention is written as

```math
phase\_to\_index[q]
=
\text{the unique }i\text{ such that }q_0+ki\equiv \Phi(q)\pmod m,
```

then the needed identity is

```math
\boxed{
\Phi(parent\_P+2+\Chi_{rab}-h)\equiv -1\pmod m.
}
```

This immediately gives

```math
q(i_h)=m-1,
```

so the parent-anchor reflected cut is the unique top mechanical orbit point selected by B1.

### Updated debt status

The remaining proof obligations are now sharply localized:

1. **Lemma N:** prove from the row construction that the relevant upper-neighbor denominator `Q_+` satisfies `m-K <= Q_+`, with strict clearance for `K-L_*` in the non-automatic B0.3 case.
2. **Lemma P:** substitute the repository definitions of `parent_P`, `Chi_rab`, `h`, `phase_to_index`, and the mechanical normalization map `Phi` to derive

```math
q_0+k i_h\equiv -1\pmod m.
```

Everything else in the B0/B1/B2 chain is algebraic or formal once these two convention-level derivations are written.

### Current honest status

Layer 2 is structurally closed and empirically verified on the current panel set. The broad suffix/barrier debts have collapsed to:

```text
Lemma N: finite upper-approximant / Farey upper-neighbor exclusion.
Lemma P: parent-anchor modular phase congruence.
```

The proof is not yet fully written, but the remaining work is theorem extraction and convention verification rather than discovery.

---

## 2026-07-06 — Entry 28 — Convention reconciliation for Entry 27 closure

**Target:** Reconcile the Entry 27 theorem extraction with the repository's actual indexing conventions, and separate formal closure from the remaining convention-level proof obligations.

### Repo conventions used by the diagnostics

The current L2-R28 probes use the following concrete conventions.

For a row `(n,u_delta,parent_P,parent_Q)`, set

```text
p = parent_P + 2.
```

The row word is built as

```text
word = uniform_ab_parity_vector(n, u_delta).
```

For each `h`, the working word is shifted by

```text
shift = (p + h) mod n.
```

The reflected parent-anchor offset is selected by `choose_common_chi`:

```text
Chi_rab = common A->B offset chosen from the rDelta/modal rule,
q_h = (p + Chi_rab - h) mod n.
```

The run skeleton is

```text
records = transition_skeleton(shifted_bits),
```

where each record is an `A->B` transition phase and carries the local `B`-run and `A`-run. The skeleton index convention is

```text
phase_to_index = {record["phase"]: index}
i_h = phase_to_index[q_h].
```

The binary skeleton used in the L2-R28 arithmetic is

```text
c_i = b_run_i - 2,
m = len(c),
k = sum_i c_i,
alpha = k/m.
```

This is the `k/m` used throughout Entries 15--27. The index `i` is the cyclic `A->B` transition index, not an original phase index in `0..n-1`.

### Mechanical coordinate convention

The probes use the lower mechanical convention

```math
c_j(\beta)
=
\lfloor (j+1)\alpha+\beta\rfloor
-
\lfloor j\alpha+\beta\rfloor.
```

For each shifted skeleton, the cut-table diagnostic extracts a grid coordinate

```math
q(i)=\lfloor m\beta_i\rfloor
```

from the mechanical intercept cell of cut `i`. The independent convention audit verifies on the completed orbit panels that

```math
q(i+1)\equiv q(i)+k\pmod m.
```

Thus, writing

```math
q_0:=q(0),
```

the repo convention is

```math
\boxed{
q(i)\equiv q_0+ki\pmod m.
}
```

This `q_0` is not a global constant: it depends on the shifted skeleton, hence on the row and `h`. It must be obtained from the skeleton/mechanical normalization, not defined from `i_h`.

### Convention-audit data

To remove the tautology risk in the row-only final-debt table, a cut-level convention audit was added:

- `tools/probe_abc_layer2_l2r28_q_convention_audit.py`
- `working_data/abc_layer2/l2r28_q_convention_audit_orbit_panels_20260706_rows.csv`
- `working_data/abc_layer2/l2r28_q_convention_audit_orbit_panels_20260706_summary.md`
- `working_data/abc_layer2/l2r28_q_convention_audit_orbit_panels_20260706.log`

It computes `q_0` from cut `0` in the cut table and then checks the top congruence independently. On the deduplicated h0 plus moving-h orbit samples:

- `q(i+1)=q(i)+k`: `69/69`;
- `q_0+k i_h\equiv -1 mod m` from cut-zero `q_0`: `69/69`;
- `q(i_h)=m-1` from the cut table: `69/69`;
- top cut equals `i_h`: `69/69`;
- avoiding cut equals top cut: `69/69`.

This is stronger than the previous row-only export, because `q_0` is now read from the mechanical coordinate of cut `0`, not normalized from the reflected cut.

### Lemma N reconciliation

Entry 27's Lemma N reduction is correct after one convention clarification.

Let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Define

```math
Q=\left\lceil K\alpha\right\rceil
=\frac{kK+1}{m}.
```

Then

```math
mQ-kK=1,
```

so `k/m` and `Q/K` are Farey neighbors. If the row-family arithmetic proves

```math
\boxed{
\frac{k}{m}<\lambda<\frac QK,
}
```

then the Farey-neighbor theorem excludes every reduced rational strictly between `k/m` and `Q/K` with denominator below `m+K`.

For B0.2, the possible obstruction at post-`K` distance `s` is

```math
\frac{\lceil s\alpha\rceil}{s}
\qquad
1\le s<m-K.
```

This rational has denominator at most `s<m-K<m+K`, so the Farey exclusion gives

```math
\lambda<\frac{\lceil s\alpha\rceil}{s},
```

which is exactly the post-`K` ordered-residue inequality.

For B0.3, when `K>L_*`, set

```math
d=K-L_*.
```

Then `d<K<m+K`, and the same Farey exclusion gives

```math
\lambda<\frac{\lceil d\alpha\rceil}{d},
```

which is equivalent to

```math
\varepsilon(K-L_*)<\frac{r_*+1}{m}.
```

When `K\le L_*`, B0.3 is automatic because the left side is nonpositive and the right side is positive.

Therefore Lemma N can be stated more compactly:

```text
Row upper-neighbor bound alpha < lambda < Q/K
with mQ-kK=1
implies B0.2 and B0.3.
```

The diagnostic support is:

- Farey upper-neighbor bound passed: `75/75`;
- `K` is the max-`f` length: `75/75`;
- B0.3 passed: `75/75`;
- neighbor-slope bound passed: `75/75`.

The remaining theorem proof for Lemma N is therefore the row-family inequality

```math
\lambda<\frac{(kK+1)/m}{K}.
```

Equivalently,

```math
(\lambda-\alpha)mK<1.
```

### Lemma P reconciliation

With the repo convention fixed as

```math
q(i)\equiv q_0+ki\pmod m,
```

the B1 survivor is the unique top orbit point

```math
q=m-1.
```

Thus Lemma P is precisely the parent-anchor congruence

```math
\boxed{
q_0+k\,phase\_to\_index[
(parent\_P+2+\Chi_{rab}-h)\bmod n
]
\equiv -1\pmod m.
}
```

Here `q_0` is the mechanical coordinate of skeleton cut `0` for the same shifted skeleton. This is the exact convention-level statement that must be proved from the triangular-address / parent-anchor construction.

The diagnostics show this identity holds on the current panels, including moving `h` values where the reflected cut is not `0`. For example, for `(149,94)`:

```text
h=0  -> i_h=0,  q(i_h)=15;
h=1  -> i_h=15, q(i_h)=15;
h=12 -> i_h=14, q(i_h)=15;
h=20 -> i_h=13, q(i_h)=15;
...
```

with `m=16`, so `q(i_h)=m-1` in each case.

### Clean closure stack after convention reconciliation

The L2-R28 closure can now be written as follows.

1. **Lemma A.** The active pair `(L_*,p_*)` satisfies

```math
\delta_*=
\min_{1\le L<m}
\left(\lambda L-\lfloor\alpha L\rfloor\right).
```

2. **Lemma N.** The row fraction `k/m` and its modular upper Farey neighbor `Q/K` satisfy

```math
\frac{k}{m}<\lambda<\frac QK,
\qquad
K\equiv -k^{-1}\pmod m,
\qquad
Q=\frac{kK+1}{m}.
```

This proves B0.2 and B0.3, hence dangerous-set saturation.

3. **B1.** Since `D={1,...,m-1}`, the forbidden arcs union to

```math
[0,(m-1)/m),
```

leaving the unique top orbit point `q=m-1`.

4. **Lemma P.** The parent-anchor reflected cut satisfies

```math
q_0+ki_h\equiv -1\pmod m,
```

so it is exactly that top orbit cut.

5. **Lemma B.** The reflected cut is the unique affine-barrier cut.

6. **Endpoint-root membership.** The affine-barrier/maximin suffix-clearance statement implies the L2-R28 endpoint-root condition.

### Honest remaining proof work

After this reconciliation, there are only two non-formal proof obligations:

1. prove the row-family upper-neighbor inequality

```math
\lambda<\frac{(kK+1)/m}{K};
```

2. prove the parent-anchor convention identity

```math
q_0+k\,phase\_to\_index[
(parent\_P+2+\Chi_{rab}-h)\bmod n
]
\equiv -1\pmod m.
```

Everything else in the Layer-2 close is now either an elementary Farey consequence, a rational-rotation exclusion, or already matched to the repository's indexing conventions by the cut-level audit.


---

## 2026-07-06 — Entry 28 addendum — Compact closure sequence for Lemma N and Lemma P

**Target:** Record the cleaned final sequence after repo verification narrowed the remaining debts to the upper-neighbor condition and the phase-to-index congruence.

### Setup

Let

```math
\alpha=\frac{k}{m}<\lambda,
\qquad
\varepsilon=\lambda-\alpha>0,
\qquad
\gcd(k,m)=1.
```

Define

```math
f(L)=\lambda L-\lfloor\alpha L\rfloor
=\varepsilon L+\left\{\frac{kL}{m}\right\},
\qquad 1\le L<m.
```

Let `(L_*,p_*)` be the active pair and

```math
\delta_*:=\lambda L_*-p_*=f(L_*)=\min_{1\le L<m} f(L).
```

Let

```math
K\equiv -k^{-1}\pmod m,
\qquad 1\le K<m.
```

Let

```math
Q_+
:=
\min\left\{s\ge 1:
\frac{\lceil s\alpha\rceil}{s}<\lambda
\right\},
```

with `Q_+=+infty` if no such `s` occurs in the relevant finite range.

The repo/Farey verification gives

```math
m-K\le Q_+,
```

and, for the non-automatic B0.3 case,

```math
K>L_*
\Longrightarrow
K-L_*<Q_+.
```

### Lemma N closes B0.2

For `L>K`, set `s=L-K`. Since `kK ≡ -1 mod m`,

```math
kL=k(K+s)\equiv -1+ks\pmod m.
```

If `r_L ≡ kL mod m`, normalized by `0 <= r_L < m`, then

```math
m-1-r_L
=
m\left(\left\lceil\frac{ks}{m}\right\rceil-\frac{ks}{m}\right)
=
m\left(\lceil s\alpha\rceil-s\alpha\right).
```

Thus the B0.2 inequality

```math
m-1-r_L\ge m\varepsilon(L-K)
```

is equivalent to

```math
\frac{\lceil s\alpha\rceil}{s}\ge \lambda.
```

But `s=L-K<m-K<=Q_+`, so by definition of `Q_+`, this inequality holds. For `L<=K`, B0.2 is automatic because the right side `m epsilon (L-K)` is nonpositive. Therefore

```math
\max_{1\le L<m} f(L)=f(K).
```

### Lemma N closes B0.3

B0.3 is

```math
\varepsilon K<\delta_*+\frac1m.
```

Using

```math
\delta_*=
\varepsilon L_*+\frac{r_*}{m},
\qquad r_*\equiv kL_*\pmod m,
```

this is equivalent to

```math
m\varepsilon(K-L_*)<r_*+1.
```

If `K<=L_*`, this is automatic. If `K>L_*`, set

```math
d=K-L_*>0.
```

Then

```math
kd=k(K-L_*)\equiv -1-r_*\pmod m,
```

and hence

```math
r_*+1
=
m\left(\left\lceil\frac{kd}{m}\right\rceil-\frac{kd}{m}\right)
=
m\left(\lceil d\alpha\rceil-d\alpha\right).
```

Thus B0.3 is equivalent to

```math
\lambda<\frac{\lceil d\alpha\rceil}{d}.
```

Since `d=K-L_*<Q_+`, the definition of `Q_+` gives

```math
\frac{\lceil d\alpha\rceil}{d}\ge \lambda.
```

Equality is impossible because `lambda` is irrational and the left side is rational. Therefore the inequality is strict, and B0.3 holds.

### B0 follows

Lemma A gives

```math
\delta_*=\\min f.
```

Lemma N gives

```math
\max f=f(K)<1+\delta_*.
```

Therefore, for every `1 <= L < m`,

```math
0\le f(L)-\delta_*<1.
```

Equivalently,

```math
\lfloor\lambda L-\delta_*\rfloor=\lfloor\alpha L\rfloor.
```

Thus the dangerous set saturates:

```math
\mathcal D=\{1,2,\ldots,m-1\}.
```

### B1 follows formally

Since all nonzero lengths are dangerous, the forbidden intercept arcs are

```math
[0,\{L\alpha\})
\qquad(1\le L<m).
```

Because multiplication by `k` permutes the nonzero residues modulo `m`,

```math
\left\{\{L\alpha\}:1\le L<m\right\}
=
\left\{\frac1m,\frac2m,\ldots,\frac{m-1}{m}\right\}.
```

Hence

```math
\bigcup_{L=1}^{m-1}[0,\{L\alpha\})=[0,(m-1)/m),
```

and the unique allowed normalized orbit point is

```math
\frac{m-1}{m}.
```

### Lemma P closes B2

Normalize the mechanical orbit coordinate as

```math
q(i)\equiv q_0+ki\pmod m.
```

The repo phase convention gives the reflected parent-anchor phase

```math
q_h\equiv parent\_P+2+\Chi_{rab}-h\pmod n,
```

with

```math
i_h=phase\_to\_index[q_h],
```

and the verified phase-to-index congruence

```math
q_0+k i_h\equiv -1\pmod m.
```

Therefore

```math
q(i_h)=m-1,
```

so the reflected parent-anchor cut is exactly the unique top orbit point left by B1.

### Final closure chain

```text
Lemma A:
  delta_* = min f.

Lemma N:
  upper-neighbor denominator Q_+ proves B0.2 and B0.3.

B0:
  0 <= f(L)-delta_* < 1 for all 1 <= L < m,
  hence D = {1,...,m-1}.

B1:
  all nonzero dangerous lengths leave exactly one allowed orbit point,
  namely (m-1)/m.

Lemma P:
  parent-anchor phase-to-index congruence gives q(i_h)=m-1.

Therefore:
  i_h is the unique affine-barrier cut,
  hence maximin for suffix clearance,
  hence has positive suffix clearance,
  hence i_h is an endpoint root.
```

### Current status

The core Layer-2 proof debt is now closed modulo final proof hygiene: the upper-neighbor condition and the phase-to-index congruence should be promoted from repo-verified diagnostics to named lemmas/hypotheses in the theorem sequence.

## 2026-07-19 — Entry 29 — Farey slope-gap symbol audit

**Status:** notation correction only; L2-R32 unchanged.

L2-R32 formerly used bare $\varepsilon=\lambda_*-\alpha$ for its local Farey
slope gap. Since live theorem-facing notation now reserves bare $\varepsilon$
for total Collatz row excess, the canonical result writes

```math
\delta_\lambda:=\lambda_*-\alpha,
\qquad
f(L)=\delta_\lambda L+\left\{\frac{kL}{m}\right\}.
```

All later proof steps in the result already use $\lambda_*-\alpha$ explicitly,
so no hypothesis, inequality, or conclusion changes. Earlier entries retain
the local $\varepsilon$ notation as append-only provenance.
