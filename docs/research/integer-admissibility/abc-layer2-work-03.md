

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

Because `\lambda_*` is irrational, the finite prefix values
`\mathcal C_0,\ldots,\mathcal C_{m-1}` are pairwise distinct. Let `i_0` be the unique index in `{0,...,m-1}` where this prefix walk attains its minimum. Then

```math
i_0 \in E_{\rho_*},
```

i.e.

```math
\mathcal C_{i_0+m}<\mathcal C_{i_0+t}
\qquad (0<t<m).
```

**Proof sketch.** Lift `\mathcal C` periodically with drift `D_c`, so
`\mathcal C_{j+m}=\mathcal C_j+D_c`. For any `0<t<m`, the index
`i_0+t` reduces modulo `m` to some prefix index `r`. If the interval does not wrap, then `\mathcal C_{i_0+t}=\mathcal C_r>\mathcal C_{i_0}>\mathcal C_{i_0}+D_c=\mathcal C_{i_0+m}`. If it wraps, then `\mathcal C_{i_0+t}=\mathcal C_r+D_c`, and by unique minimality `\mathcal C_r>\mathcal C_{i_0}`, hence again `\mathcal C_r+D_c>\mathcal C_{i_0}+D_c`. Thus all proper prefixes lie strictly above the endpoint.

**Consequence.** The existence half of L2-R28 does not need Christoffel structure. For primitive and imprimitive cases alike, endpoint roots exist whenever the binary skeleton has negative drift; strictness follows from irrationality of `\lambda_*`, not from primitivity. The remaining L2-R28 debt is not existence but **membership**:

```math
i_h = i_0,
```

or at least `i_h` lies in the same lower-record endpoint-root class selected by the parent-anchor reflection / triangular-address geometry.

**Coding-agent request.** Add a small diagnostic that, for every logged row/skeleton, computes:

1. `i_min = argmin_{0<=i<m} C_i` for the binary skeleton `c`;
2. the current reflected root `i_h`;
3. whether `i_h == i_min` modulo the primitive skeleton period;
4. if not equal, report the cyclic distance and the local window around both roots.

This converts the L2-R28 empirical test from “is `i_h` an endpoint root?” to the sharper “is `i_h` the global-minimum centered-walk cut?”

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

**Replacement lemma candidate.** Let `C_i = \mathcal C_i` for `0\le i<m`, and let the full-cycle drift be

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

**Proof.** Use the lifted relation `C_{j+m}=C_j+D`. For `0<t<m`, put `r=(i+t) mod m`.

If the path wraps, then `r<i` and

```math
C_{i+t}=C_r+D,
```

while `C_{i+m}=C_i+D`. The endpoint inequality is therefore

```math
C_i+D<C_r+D,
```

equivalently `C_r>C_i`.

If the path does not wrap, then `i<r<m` and

```math
C_{i+t}=C_r,
```

so the endpoint inequality is

```math
C_i+D<C_r,
```

equivalently `C_r>C_i+D`.

Combining the wrapped and nonwrapped cases gives the stated characterization.

**Consequence.** Entry 01 remains useful as a sufficient-existence proof: the global minimum is always an endpoint root when `D<0`. But the observed reflected root belongs to the larger endpoint-root set: strict lower-record cuts whose future drawdown remains less than one cycle-drift depth. Therefore the remaining membership debt should be reformulated as:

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
7. report the rank of `i_h` among descending ladder epochs, the total number of ladder epochs, and the distance from `i_h` to the global minimum cut.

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
- `i_h` is a descending ladder epoch: `257/257`;
- future drift-window condition: `257/257`;
- exact global-minimum cut match: `0/257`;
- primitive-period match: `0/257`;
- cyclic distance from `i_h` to global-minimum cut ranges from `12..37`.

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

**Next algebraic problem.** Prove that parent-anchor reflection / triangular-address geometry selects a cut satisfying the two ladder-window inequalities. The first inequality says the reflected cut is a strict new lower record of the unwrapped centered walk. The second says the remaining future descent after the reflected cut is bounded by the cycle drift depth `-D`.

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

Here `[r,i)_{\mathrm{cyc}}` denotes the oriented cyclic interval from `r` up to `i`.

**Proof.** If `r<i`, the interval `[r,i)` is nonwrapping. The ladder inequality is

```math
C_r>C_i,
```

which is equivalent to

```math
\sum_{a=r}^{i-1}c_a < \lambda(i-r).
```

If `r>i`, the interval ending at `i` is wrapping. The ladder future-window inequality is

```math
C_r>C_i+D.
```

Writing `D=k-\lambda m`, this becomes

```math
\sum_{a=0}^{i-1}c_a + \sum_{a=r}^{m-1}c_a
< \lambda(i+m-r),
```

which is exactly the same strict subcritical-density condition for the wrapping interval `[r,i)_{\mathrm{cyc}}`.

**Consequence.** The reflected-root problem can now be stated without lifted-walk language:

```math
\boxed{
\text{Every proper cyclic suffix ending at the reflected cut }i_h
\text{ has one-density }<\lambda_*.
}
```

This is the natural bridge to Christoffel/balanced-word structure. Since the global slope `k/m` is below `\lambda_*`, long intervals are expected to be subcritical by balance. The real obstruction is local: short and medium suffixes ending at `i_h` must avoid high one-density. For example, because `\lambda_*<1/2`, any length-1 suffix containing `1` fails, and any length-2 suffix containing `1` fails. Thus the reflected cut must occur after a local zero buffer, with the rest of the inequalities controlled by balancedness/intercept.

**Reframed algebraic debt.** Prove that the parent-anchor reflected cut is an intercept choice for the Christoffel/mechanical skeleton such that every cyclic suffix ending at that cut lies below the line of slope `\lambda_*`.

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
4. Compare `i_h` with all cuts by `min_deficit`; report whether `i_h` is a maximizer, near-maximizer, or merely positive.
5. Compare the attaining suffix lengths against Christoffel denominators / continued-fraction scales for the skeleton slope `k/m` and against any parent-anchor triangular-address parameters already available in the pipeline.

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

So `\mu(i)` is the vertical clearance between the cut height `C_i` and the lowest point in the previous one-cycle window. The endpoint-root condition is positive clearance; the new diagnostic suggests the reflected cut maximizes this clearance.

**Interpretation.** The reflected root is not the deepest point globally. It is the point that sits farthest below its trailing one-cycle window. This is a relative-record / max-clearance property, not an absolute-minimum property.

**Reframed proof target.** Prove that parent-anchor reflection selects the unique or distinguished maximizer of `\mu(i)` for the Christoffel/mechanical skeleton:

```math
\text{parent-anchor reflection}\quad\Longrightarrow\quad
 i_h\in\operatorname*{argmax}_i\mu(i).
```

Since `\mu(i_h)>0` follows immediately from maximin positivity, this would close the L2-R28 endpoint-root membership in a stronger form.

**Possible route.** For a balanced / Christoffel skeleton of slope `\alpha=k/m<\lambda_*`, interval counts satisfy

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

1. the set of lengths attaining `\mu(i_h)`;
2. the common value of `\mu(i_h)` with high precision;
3. the corresponding suffix words and their `(L,N_i(L))` pairs;
4. for every competing cut, the length where its `\mu(i)` fails relative to `i_h`;
5. continued-fraction data for both `k/m` and `\lambda_*`, marking whether the attaining lengths are denominators, semiconvergents, or simple combinations;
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

These pairs are lower rational approximants to `\lambda_*`:

```math
\frac25 < \frac37 < \frac7{16} < \lambda_*.
```

The data therefore suggests that the maximin value is not produced by arbitrary suffix lengths, but by a finite critical local window selected from the lower-approximant / semiconvergent structure of `\lambda_*` and the row skeleton slope.

**Revised theory target.** For each row family, find a critical pair `(L_*,p_*)` such that

```math
\max_i \mu(i)=\lambda_*L_*-p_*.
```

Then prove the reflected cut lies in the maximin class by showing

```math
N_{i_h}(L)\le \lambda_*L-(\lambda_*L_*-p_*)
\qquad(1\le L<m),
```

with equality attained at `L=L_*`, `N_{i_h}(L_*)=p_*`.

Equivalently,

```math
\mu(i_h)=\delta_{L_*,p_*}.
```

**Upper-bound half.** To prove no cut has larger clearance than `\delta_{L_*,p_*}`, it is enough to prove that every cut has some cyclic suffix of length `L_*` containing at least `p_*` ones:

```math
\forall i\quad N_i(L_*)\ge p_*.
```

Then

```math
\mu(i)\le \lambda_*L_*-p_*.
```

For a balanced / Christoffel skeleton this should be a standard interval-count consequence when `p_* = \lfloor \alpha L_*\rfloor` or the appropriate heavy/light count forced by slope `\alpha=k/m`.

**Lower-bound half.** To prove the reflected cut is maximin, prove all suffixes ending at `i_h` satisfy

```math
N_{i_h}(L)\le \lfloor \lambda_*L-\delta_{L_*,p_*}\rfloor
\qquad(1\le L<m),
```

and that equality occurs at the critical window `(L_*,p_*)`. This is a finite-window avoidance statement: parent-anchor reflection lands in a cut whose worst suffix is exactly the current critical lower-approximant window, and no suffix is heavier relative to `\lambda_*`.

**Candidate proof route.** Use balanced-word interval bounds to reduce all `L` to critical denominators / semiconvergents. In a mechanical word of slope `\alpha`, interval counts are controlled by the discrepancy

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

1. identify the active critical pair `(L_*,p_*)` from the row skeleton slope / approximant data;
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

Let `c=(c_0,\ldots,c_{m-1})` be a cyclic binary skeleton, with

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
D=k-\\lambda_*m<0.
```

For a cyclic cut `i` and length `1\le L<m`, write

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

For each `0<t<m`, set `L=m-t`. The point `i+t` is the same lifted predecessor as `i-L`, shifted by one full cycle when necessary. Therefore

```math
C_{i+t}-C_{i+m}
= C_{i-L}^{\mathrm{lift}}-C_i
= \lambda_*L-N_i(L).
```

Thus all endpoint inequalities are strict exactly when all suffix deficits
`\lambda_*L-N_i(L)` are positive. This is exactly `\mu(i)>0`.

### Lemma 2 — Finite critical-window maximin criterion

Suppose there is a pair of integers `(L_*,p_*)`, with `1\le L_*<m`, such that:

1. **Universal critical-window lower count:**

```math
\forall i\qquad N_i(L_*)\ge p_*.
```

2. **Reflected-cut critical-window attainment:**

```math
N_{i_h}(L_*)=p_*.
```

3. **Reflected-cut no-heavier-suffix condition:** for every `1\le L<m`,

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

Thus `\lambda_*L_*-p_*` is a universal upper bound on suffix clearance.

From condition 3, for the reflected cut,

```math
\lambda_*L-N_{i_h}(L)
\ge \lambda_*L-\bigl(p_*+\lambda_*(L-L_*)\bigr)
=\lambda_*L_*-p_*
```

for every `1\le L<m`. Hence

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

Combining this with the universal upper bound proves that `i_h` is a maximin suffix-clearance cut. If the common value is positive, Lemma 1 gives endpoint-root membership.

### Interpretation

The proof of L2-R28 can now be reduced to finding the active critical pair `(L_*,p_*)` and proving the three finite-window conditions above.

The current data suggests the active pairs are lower approximant windows of `\lambda_*` and of the row skeleton slope:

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

1. identify the active lower approximant `(L_*,p_*)`;
2. prove every cyclic length-`L_*` window has at least `p_*` ones;
3. prove the parent-anchor reflected cut has exactly `p_*` ones in its critical suffix of length `L_*`;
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
8. whether `(L_*,p_*)` is a convergent, semiconvergent, or denominator-sum for `lambda_star` and for the skeleton slope `k/m`.

This converts the empirical rank-1 maximin finding into a finite theorem checklist.

---

## 2026-07-06 — Entry 08 — Theory confirmation: active window is the constrained lower approximant below the skeleton slope

**Target:** Explain the finite checklist by balanced / Christoffel interval theory.

### Observed new pattern

The intermediate lower-row sweep shows active critical pairs

```text
3:1, 5:2, 7:3, 16:7, 25:11, 34:15, 43:19, 52:23, 165:73, 278:123, 391:173, ...
```

These are not arbitrary local windows. They are lower rational approximants to `\lambda_*`, organized by the continued-fraction lower/upper neighbor structure. For example,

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

Thus the active windows are lower semiconvergents / intermediate lower approximants to `\lambda_*`.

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

Equivalently, these are window lengths for which a balanced word of slope `\alpha` can force every length-`L` interval to contain at least `p` ones, while the corresponding `\lambda_*` clearance remains positive.

The observed active pair appears to be

```math
(L_*,p_*)
\in
\operatorname*{argmin}_{(L,p)\in\mathcal A(\alpha)}
(\lambda_*L-p).
```

In words: choose the allowed lower approximant whose clearance below `\lambda_*` is smallest.

This explains the row-family transitions. As `\alpha` increases, more lower approximants to `\lambda_*` become admissible. The active critical pair jumps when the row slope crosses the next lower approximant:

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

For a cyclic balanced / Christoffel skeleton of slope `\alpha=k/m`, every cyclic interval of length `L` has one count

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

2. **Affine suffix barrier:** for every `1\le L<m`,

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

This says that after anchoring at the critical light suffix `(L_*,p_*)`, no longer or shorter suffix ending at the reflected cut rises above the line of slope `\lambda_*` through that critical point.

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

The only genuinely Collatz-specific / Layer-2-specific part left in L2-R28 is the second block: proving that the parent-anchor reflection selects the correct mechanical intercept, i.e. the one whose suffix-count graph has supporting line of slope `\lambda_*` through the active lower-approximant point `(L_*,p_*)`.

### Refined proof debt

The L2-R28 proof should now be split into two lemmas.

**Lemma A — Active lower-approximant lemma.** For the row slope `\alpha=k/m`, the active critical pair `(L_*,p_*)` is the lower approximant to `\lambda_*` minimizing `\lambda_*L-p` among pairs with `p=\lfloor\alpha L\rfloor`.

**Lemma B — Reflected intercept lemma.** The parent-anchor reflected cut `i_h` is a mechanical intercept whose suffix-count graph is supported by the affine line

```math
p_*+\lambda_*(L-L_*),
```

with equality at `L=L_*`.

Lemma A is standard continued-fraction / balanced-word arithmetic. Lemma B is the remaining nonstandard bridge from the Layer-2 parent-anchor geometry to the Sturmian/Christoffel intercept.

### Coding-agent request

For each row in the intermediate sweep, export:

1. `alpha = k/m`;
2. the predecessor/successor lower approximants of `\lambda_*` around `alpha`;
3. whether the reported `(L_*,p_*)` is exactly the admissible lower approximant minimizing `\lambda_*L-p` subject to `p/L <= alpha`;
4. `floor(alpha * L_*)` and whether it equals `p_*`;
5. the next lower approximant not yet admissible, and the row-slope gap to it;
6. the continued-fraction generation rule for `(L_*,p_*)`, e.g. convergent, semiconvergent, or `(L_0,p_0)+t(L_+,p_+)` between neighboring lower/upper approximants.

This should verify whether the active-window sequence is fully explained by constrained lower approximation to `\lambda_*`.

---

## 2026-07-06 — Entry 09 — Lemma A formal closure attempt and Lemma B probe plan

**Target:** Close Lemma A as continued-fraction / lower-record arithmetic; isolate Lemma B as the remaining reflected-intercept debt.

### Lemma A — Active lower-record approximant

Let `0<\alpha<\lambda<1`, with `\lambda` irrational. For each `L>=1`, define

```math
F_\alpha(L)=\lambda L-\lfloor \alpha L\rfloor.
```

Let the admissible minimization range be `1\le L<m`. Define

```math
L_*=\operatorname*{argmin}_{1\le L<m}F_\alpha(L),
\qquad
p_* = \lfloor \alpha L_*\rfloor.
```

Assume the minimizer is unique, or else choose the smallest minimizer. Then `(L_*,p_*)` is the active critical pair used in the finite-window maximin criterion.

Equivalently, `(L_*,p_*)` is the last lower-record approximant to `\lambda` whose slope is admissible for `\alpha`:

```math
\frac{p_*}{L_*}\le \alpha < \frac{p_+}{L_+},
```

where `(L_+,p_+)` is the next lower-record approximant to `\lambda` after `(L_*,p_*)`.

### Proof route

Write

```math
F_\alpha(L)=\lambda L-\lfloor \alpha L\rfloor.
```

For each integer `p`, the lengths with `\lfloor \alpha L\rfloor=p` form an interval

```math
\frac{p}{\alpha}\le L<\frac{p+1}{\alpha}.
```

Within such a block, `F_\alpha(L)=\lambda L-p` is strictly increasing in `L`. Hence a global minimizer can only occur at the first integer length in a floor block, i.e. at a length where the integer count `p=\lfloor\alpha L\rfloor` has just become admissible.

Now compare any candidate `(L,p)` with `p=\lfloor\alpha L\rfloor`. Since `p/L\le \alpha<\lambda`, the clearance is positive:

```math
F_\alpha(L)=L\left(\lambda-\frac{p}{L}\right)>0.
```

Minimizing `F_\alpha(L)` is exactly the problem of finding the closest lower rational `p/L` to `\lambda`, weighted by denominator `L`, among rational slopes still allowed by the row slope condition `p/L\le\alpha` and the range `L<m`.

The lower records of `\lambda` are precisely those pairs `(L,p)` with `p/L<\lambda` for which

```math
\lambda L-p
```

is smaller than all previous lower clearances. Therefore, after restricting to slopes `p/L\le\alpha`, the minimizer is the last lower-record pair whose slope is admissible for `\alpha`, unless the finite bound `L<m` truncates the sequence before that pair appears.

In the current Layer-2 rows, the diagnostic confirms no such truncation failure: the active pair agrees with both

```math
\operatorname*{argmin}_{1\le L<m}\left(\lambda_*L-\lfloor\alpha L\rfloor\right)
```

and the last admissible lower-record approximant to `\lambda_*`.

### Precise theorem-facing statement for Lemma A

For a row skeleton of slope `\alpha=k/m`, let `\mathcal R_\lambda` be the ordered lower-record set

```math
\mathcal R_\lambda
=
\left\{(L,p):1\le L<m,\ p=\lfloor \lambda L\rfloor,
\ \lambda L-p < \lambda L'-\lfloor\lambda L'\rfloor
\text{ for all earlier lower candidates }L'<L\right\}.
```

Define

```math
(L_*,p_*)=	ext{the last }(L,p)\in\mathcal R_{\lambda_*}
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

This means the reflected suffix-count graph has a supporting line of slope `\lambda_*` through the active lower-record point `(L_*,p_*)`.

### Lemma B probe plan

**Probe B1 — Mechanical intercept coordinates.** Express the binary skeleton as a mechanical / Christoffel word

```math
c_j=\lfloor (j+1)\alpha+\beta\rfloor-\lfloor j\alpha+\beta\rfloor
```

or the equivalent cyclic conjugate. Compute the intercept `\beta_h` corresponding to the reflected cut `i_h`. Test whether `\beta_h` is characterized by the active lower-record pair, for example by a boundary condition of the form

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

Then Lemma B says `M_{i_h}=0`. Export the cuts with `M_i<=0`, and compare this maximin class with the reflected-root / parent-anchor class. This identifies whether reflection lands in a full interval of mechanical intercepts or a sparse special subset.

**Probe B3 — Critical equality lengths.** For cuts satisfying `M_i=0`, record all equality or near-equality lengths. Determine whether every equality length is generated by the active lower-record family, or whether only `L_*` is active at the reflected cut.

**Probe B4 — Parent-anchor formula.** Export the exact formula currently used to compute `i_h` from parent-anchor / triangular-address data. Compare `i_h` against the mechanical intercept interval from B2. The goal is to prove:

```math
\text{parent-anchor formula}\quad\Longrightarrow\quad i_h\in\{i:M_i=0\}.
```

**Probe B5 — Local word certificate.** For each row, export the suffix word of length `L_*` ending at `i_h`, plus a small surrounding window. Look for a canonical Christoffel factor: light factor of length `L_*` and weight `p_*`. If the reflected cut always ends at the same standard factor boundary, Lemma B may reduce to a standard factorization of Christoffel words.

### Recommended next run

Run B1+B2 on the existing 27-row `h=0` intermediate panel first. If the mechanical-intercept maximin class matches the reflected class, then extend to `h=0..32` for representative rows from each active-pair family:

```text
3:1, 5:2, 7:3, 16:7, 52:23, 165:73, 2199:973
```

The immediate objective is not more endpoint-root confirmation. It is to identify the exact mechanical-intercept condition equivalent to the reflected affine suffix barrier.

---