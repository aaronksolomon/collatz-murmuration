# ABC Layer 2 Work Ledger 02

## Section 1: 2026-07-04 — Checkpoint: next algebraic target after `abc-layer2-results`

### Section 1.1: Context

This checkpoint records the next Layer 2 push after the prior stopping point in `abc-layer2-results.md`, using the current program directions/priorities and the Layer 0/Layer 1 theory index as background.  This is an append-only working ledger entry: compact, context-preserving, and theorem/coding oriented.

The current Layer 2 algebra has already reduced positive-defect same-cylinder parent-anchor closure to a specific Green-response/repointing problem.  The next target should not be a broad carry-transducer theorem and should not yet be Lemma F as a whole.  The immediate algebraic target is the reflected minimizer / reflected witness structure.

### Section 1.2: Main proposed algebraic target

Prove, or first use as a certifying witness, the reflected phase

\[
s_h := p+\kappa-h \pmod n.
\]

The numerics in L2-R16 indicate that on positive-defect parent-anchor panels the new minimizer satisfies

\[
r_\Delta+b = 2p+\kappa \pmod n,
\qquad b=p+h,
\]

equivalently

\[
r_\Delta = p+\kappa-h \pmod n.
\]

Thus the next algebraic target is:

\[
r_\Delta=s_h=p+\kappa-h \pmod n.
\]

A weaker but closure-sufficient first target is the reflected witness theorem:

\[
z_2-\mu_\Delta z_{s_h}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
\]

By the already-proved repointed clearance identity, this witness inequality implies

\[
\Psi_\Delta<0.
\]

This allows closure before proving that `s_h` is uniquely the new minimizer.

### Section 1.3: Existing reduction to use

Layer 2 already has the exact closure decomposition

\[
\Psi_\Delta = \Psi_0-\mathcal C_\Delta,
\qquad
\Psi_\Delta<0
\iff
\mathcal C_\Delta>\Psi_0,
\]

with

\[
\mathcal C_\Delta
=
G_{\mathrm{prof}}
+
\mu_\Delta\sigma_\Delta
+
T_{\mathrm{drift}}.
\]

After repointing at the new minimizer `r_Δ`, the theorem-facing form is

\[
\Psi_\Delta<0
\iff
z_2-\mu_\Delta z_{r_\Delta}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{r_\Delta}.
\]

Layer 2 also identifies the new minimizer as the tropical argmax of the Green-response switch margin:

\[
\sigma_\Delta
=
\max_s(z_{r_0}-z_s-g_s^0).
\]

Therefore the structural problem is to identify which phase realizes this tropical maximum.

### Section 1.4: Reflected minimizer theorem target

Define

\[
S(s):=z_{r_0}-z_s-g_s^0.
\]

Prove first a non-strict reflected argmax theorem:

\[
S(s_h)\ge S(s)
\qquad\text{for all }s,
\qquad s_h=p+\kappa-h.
\]

Then strengthen, if possible, to uniqueness except for classified ties:

\[
S(s_h)>S(s)
\qquad\text{for all }s\ne s_h.
\]

This is the clean algebraic heart of the reflected-minimizer target.

### Section 1.5: Repointed two-arc positivity target

Once `s_h` is fixed, use the two-arc factorization already proved in L2-R12/L2-R13:

\[
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta.
\]

The kernel `K_h(k)` has constant sign on each of the two arcs cut by `{2,s_h}`.  In the good-sign regime

\[
A_\Delta<B_h<1,
\qquad
B_h:=\mu_\Delta R^\Delta_{2\to s_h},
\]

the closure inequality becomes the transported source-mass inequality

\[
(1-B_h)M_I(h)
+
\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)N_{II}(h)
>
(1-A_\Delta)
\left(
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}
\right).
\]

Thus, after the reflected phase is fixed, the next theorem target is not raw flip counting.  It is a transported source-mass lower bound strong enough to dominate the baseline gap plus drift correction.

### Section 1.6: Good-sign / discrepancy target

Use the discrepancy dictionary

\[
R^\Delta_{a\to b}=3^{D_\Delta(a\to b)}.
\]

The good-sign condition reduces, at leading order, to two-sided negative interval discrepancy:

\[
D_\Delta(p\to s_h)<0,
\qquad
D_\Delta(s_h\to p)<0.
\]

Equivalently, for reflected interval length

\[
L_h:=\ell(p\to s_h),
\qquad \alpha:=\log_3 2,
\]

one wants

\[
u-\Delta-\alpha(n-L_h)
<
O_h
<
\alpha L_h.
\]

This is the place to import Layer 1 / Layer 1.5 Sturmian and interval-discrepancy machinery.  The expected theorem shape is: the reflected interval is automatically in the good-sign regime except for finite small-row or boundary cases.

### Section 1.7: Drift / transport cocycle target

The only large correction term is

\[
T_{\mathrm{drift}}.
\]

The current evidence suggests large drift events occur when the parent-anchor segment changes its transport permutation or segment word.  Use the finite cocycle

\[
C(v)=\sum_{i=0}^{L-1} v_i2^i3^{O_i^{\mathrm{after}}(v)}
\]

as the algebraic handle for classifying spikes.

Target: classify when

\[
\Pi(v^\Delta)\ne\Pi(v^0)
\]

or when

\[
C(v^\Delta)-C(v^0)
\]

is large despite fixed `Π`.

This remains secondary to the reflected witness/minimizer target unless drift spikes block the witness inequality.

### Section 1.8: Recommended theorem stack

1. **Reflected witness lemma.**  Prove directly that

   \[
   z_2-\mu_\Delta z_{p+\kappa-h}+T_{\mathrm{drift}}
   >
   \Psi_0+\mu_\Delta g^0_{p+\kappa-h}.
   \]

   This is closure-sufficient and avoids needing full minimizer uniqueness.

2. **Reflected minimizer theorem.**  Prove

   \[
   r_\Delta=p+\kappa-h.
   \]

   Algebraically: prove `s_h` maximizes the tropical switch functional `S(s)`.

3. **Good-sign reflected interval theorem.**  Prove the required two-sided interval discrepancy bounds for the arcs cut by `{2,s_h}`.

4. **Transport-spike classification.**  Control `T_drift` using the finite segment cocycle and permutation-change diagnostics.

### Section 1.9: Coding directions

Add experiments that explicitly test the reflected phase rather than only recording the observed minimizer.

For each positive-defect same-cylinder parent-anchor panel, compute and store:

- `s_h = (p + kappa - h) % n`.
- observed `r_delta`.
- boolean `reflected_ok = (r_delta == s_h)`.
- tropical switch values `S(s)` for all phases.
- gap table `S(s_h) - S(s)` for all `s`.
- argmax tie set for `S`.
- whether `s_h` is an argmax, unique argmax, or tie.
- discrepancy values `D_delta(p -> s_h)` and `D_delta(s_h -> p)`.
- good-sign flags `A_delta < B_h < 1`.
- two-arc masses `M_I(h)`, `N_II(h)` and the transported source-mass LHS/RHS.
- `T_drift`, plus segment-word/permutation diagnostics for the parent-anchor segment.

Useful diagnostic panels:

1. `reflected_phase_failures.csv`: rows where `r_delta != s_h` or `s_h` is not an argmax of `S`.
2. `reflected_tie_cases.csv`: rows where `s_h` is an argmax but not unique.
3. `good_sign_failures.csv`: rows where `A_delta < B_h < 1` fails.
4. `witness_failures.csv`: rows where the reflected witness inequality fails.
5. `drift_spikes.csv`: rows with large `|T_drift|`, annotated by segment word, transport permutation, and cocycle change.

### Section 1.10: Working conclusion

The next algebraic target is:

> Prove that the positive-defect Green-response tropical minimizer is the reflected phase `s_h = p + kappa - h`, or first prove that this reflected phase is a closure-sufficient witness.  Then prove the repointed two-arc transported source-mass inequality at that reflected phase, with `T_drift` controlled by the finite transport cocycle.

## Section 2: 2026-07-04 — Checkpoint: reflected minimizer as interval-cocycle dominance

### Section 2.1: Update

The first algebraic target has sharpened.  The reflected-minimizer theorem should be attacked first as a minimum-location theorem for the positive-defect affine profile, not primarily as a tropical Green theorem.

Define the tropical switch functional

\[
S(s):=z_{r_0}-z_s-g_s^0,
\qquad
z_s=x_s^\Delta-x_s^0,
\qquad
g_s^0=x_s^0-m_A^0.
\]

Then for any phases `s,t`, the baseline terms cancel:

\[
S(t)-S(s)
=
(z_s-z_t)+(g_s^0-g_t^0)
=x_s^\Delta-x_t^\Delta.
\]

Thus

\[
S(s_h)\ge S(s)
\iff
x_{s_h}^\Delta\le x_s^\Delta.
\]

So the reflected tropical argmax theorem is equivalent to the reflected minimum-location theorem for the positive-defect profile.

### Section 2.2: First theorem target

Let

\[
s_h:=p+\kappa-h \pmod n.
\]

Prove

\[
x_{s_h}^\Delta\le x_s^\Delta
\qquad\text{for all phases }s.
\]

Equivalently,

\[
S(s_h)\ge S(s)
\qquad\text{for all phases }s.
\]

Strict uniqueness is secondary.  Ties can be classified later; the non-strict theorem is sufficient for `s_h` to realize the tropical maximum.

### Section 2.3: Pairwise interval-cocycle comparison

For any cyclic interval `a -> b`, write the affine transport

\[
x_b=R_{a\to b}x_a+C_{a\to b},
\qquad
R_{a\to b}=\prod_{j\in a\to b}\alpha_j
=\frac{3^{O(a\to b)}}{2^{\ell(a\to b)}}.
\]

Let

\[
I=a\to b,
\qquad
I^c=b\to a,
\qquad
R=R_I,
\qquad
S=R_{I^c},
\qquad
C=C_I,
\qquad
D=C_{I^c},
\qquad
A=RS=A_\Delta.
\]

Solving the two affine transport equations gives

\[
x_a=\frac{SC+D}{1-A},
\qquad
x_b=\frac{C+RD}{1-A},
\]

hence

\[
x_b-x_a
=
\frac{(1-S)C-(1-R)D}{1-A}.
\]

Since `A_Δ < 1`, the sign is controlled by

\[
(1-S)C-(1-R)D.
\]

### Section 2.4: Reflected interval-cocycle dominance theorem

Set

\[
a=s_h,
\qquad
b=s,
\qquad
I=s_h\to s,
\qquad
I^c=s\to s_h.
\]

The reflected minimum-location theorem is equivalent to proving, for every phase `s`,

\[
\boxed{
(1-R_{I^c})C_I
\ge
(1-R_I)C_{I^c}.
}
\]

Define the pairwise dominance functional

\[
\Lambda(s)
:=
(1-R_{I^c})C_I-(1-R_I)C_{I^c}.
\]

Then

\[
\Lambda(s)\ge0
\iff
x_s^\Delta\ge x_{s_h}^\Delta.
\]

So the first algebraic target becomes:

\[
\boxed{
\Lambda(s)\ge0\quad\forall s.
}
\]

### Section 2.5: Contraction-normalized form

On intervals where both arcs are contracting,

\[
R_I<1,
\qquad
R_{I^c}<1,
\]

define

\[
\Theta(I):=\frac{C_I}{1-R_I}.
\]

Then the dominance inequality becomes

\[
\Theta(I)\ge\Theta(I^c),
\qquad
I=s_h\to s.
\]

This is likely the Sturmian/Christoffel-facing form: the reflected cut should extremize the normalized interval cocycle `Theta`, not merely the raw interval discrepancy.

### Section 2.6: Revised lemma stack

1. **Switch-to-profile collapse.**

   \[
   S(t)-S(s)=x_s^\Delta-x_t^\Delta.
   \]

   This is algebraically complete.

2. **Pairwise interval comparison.**

   \[
   x_b-x_a
   =
   \frac{(1-R_{b\to a})C_{a\to b}-(1-R_{a\to b})C_{b\to a}}{1-A_\Delta}.
   \]

   This follows directly from the affine interval transport equations.

3. **Reflected interval-cocycle dominance.**

   For `s_h=p+kappa-h`, prove for every `s`

   \[
   (1-R_{s\to s_h})C_{s_h\to s}
   \ge
   (1-R_{s_h\to s})C_{s\to s_h}.
   \]

   This is the real first theorem target.

4. **Contraction-normalized dominance.**

   On the two-sided contraction domain, prove

   \[
   \Theta(s_h\to s)\ge\Theta(s\to s_h).
   \]

   Then handle noncontraction/boundary/tie cases separately.

### Section 2.7: Current strategic consequence

The reflected witness inequality remains closure-sufficient, but it should not be the first proof attempted from scratch.  First prove that `s_h` minimizes the positive-defect profile via interval-cocycle dominance.  Then the already-prepared repointed closure machinery can be used at the correct reflected phase.

### Section 2.8: Brief code research spec

For every tested positive-defect panel and every competitor phase `s`, compute

\[
I=s_h\to s,
\qquad
I^c=s\to s_h,
\]

and record

\[
R_I,
R_{I^c},
C_I,
C_{I^c},
\Theta_I,
\Theta_{I^c},
\Lambda(s),
\]

where

\[
\Lambda(s)
:=
(1-R_{I^c})C_I-(1-R_I)C_{I^c}.
\]

Also record

\[
\mathrm{profile\_gap}:=x_s^\Delta-x_{s_h}^\Delta
\]

and verify

\[
\Lambda(s)\ge0
\iff
\mathrm{profile\_gap}\ge0.
\]

Suggested columns:

```text
n,u,h,p,kappa,s_h,s
R_I,R_Ic
D_I,D_Ic
C_I,C_Ic
Theta_I,Theta_Ic
Lambda
profile_gap = x_s_delta - x_s_h_delta
lambda_matches_gap
is_local_minimum_s
is_argmin_tie
```

Main diagnostic question:

```text
Do all failures/near-ties occur when one interval is outside two-sided contraction,
or when Theta_I ≈ Theta_Ic?
```

Expected proof split if diagnostics support it:

1. contraction-domain Sturmian/cocycle dominance proof;
2. finite or noncontraction boundary audit;
3. tie classification.

### Section 2.9: Working conclusion


The updated first algebraic target is:

> Prove reflected interval-cocycle dominance: for `s_h=p+kappa-h`, every competitor phase `s` satisfies `Lambda(s) >= 0`.  This proves that `s_h` minimizes the positive-defect profile, hence realizes the tropical switch maximum, hence supplies the correct reflected phase for the repointed Layer 2 closure proof.


## Section 3: 2026-07-04 — Checkpoint: code smoke result and AB-transition reduction

### Section 3.1: Code smoke result

Codex returned `abc_layer2_summary_20260704_07.md`.  The bounded smoke panel is not theorem evidence over the full search space, but it confirms the internal algebraic identities needed for the current reduction.

Observed on the sampled row/entrance:

- `r_delta == s_h` passed.
- `s_h` was the unique `S`-argmax.
- reflected witness inequality passed.
- switch/profile collapse passed:

  \[
  S(s_h)-S(s)=x_s^\Delta-x_{s_h}^\Delta.
  \]

- interval-cocycle sign check passed:

  \[
  \operatorname{sign}\Lambda(s)
  =
  \operatorname{sign}(x_s^\Delta-x_{s_h}^\Delta)
  \]

  on all bounded competitor phases in the smoke panel.

Conclusion: the interval-cocycle framing is coherent in the bounded sample.  The remaining task is not to re-derive these identities but to reduce the minimizer comparison further.

### Section 3.2: Next algebraic compression: valley to AB-transition reduction

The bit-level profile recurrence is

\[
x_{j+1}=\alpha_jx_j+\beta_j,
\]

with

\[
\alpha_j=
\begin{cases}
1/2,&w_j=0,\\
3/2,&w_j=1,
\end{cases}
\qquad
\beta_j=
\begin{cases}
0,&w_j=0,\\
1/2,&w_j=1.
\end{cases}
\]

Thus

\[
w_j=0\Rightarrow x_{j+1}-x_j=-x_j/2,
\qquad
w_j=1\Rightarrow x_{j+1}-x_j=(x_j+1)/2.
\]

In the positive-profile regime, zero steps decrease and one steps increase, so global minima lie at bit valleys

\[
V(w^\Delta)=\{j:w^\Delta_{j-1}=0,\ w^\Delta_j=1\}.
\]

On the AB skeleton

\[
A=10,
\qquad
B=110,
\]

valley-to-valley maps are exact:

\[
T_A(y)=\frac34y+\frac14,
\qquad
T_B(y)=\frac98y+\frac58.
\]

Their step differences are

\[
T_A(y)-y=\frac{1-y}{4},
\qquad
T_B(y)-y=\frac{y+5}{8}.
\]

Hence `B` blocks always raise the valley value in the positive-profile regime.  If the stronger valley band

\[
y_q>1\quad\forall q
\]

holds, then `A` blocks always decrease and `B` blocks always increase.  Therefore every valley minimum occurs at an `A -> B` block transition:

\[
\operatorname*{argmin}_q y_q
\subseteq
\{q:\operatorname{block}_{q-1}=A,\ \operatorname{block}_q=B\}.
\]

### Section 3.3: New lemma target

**AB-transition reduction lemma.**  Assuming the positive-defect valley profile satisfies

\[
y_q>1\qquad\forall q,
\]

then every global valley minimum lies at an `A -> B` transition.  If the reflected phase `s_h=p+kappa-h` is the valley corresponding to such a transition, the reflected-minimizer theorem reduces from all phases to the finite set of `A -> B` transition valleys.

The theorem path becomes:

\[
x_j^\Delta>0
\Rightarrow
\text{bit-level valley reduction}
\Rightarrow
 y_q^\Delta>1
\Rightarrow
\text{AB-transition reduction}
\Rightarrow
\text{block-cocycle dominance only among }A\to B\text{ candidates}.
\]

### Section 3.4: Small diagnostic request

For each positive-defect sample:

```text
- compute all valley values y_q;
- record min_y, max_y;
- record whether every y_q > 1;
- record block transition type at the reflected valley q_h;
- record whether every global valley argmin lies at an A->B transition;
- if not, record transition type and y-value relative to 1.
```

### Section 3.5: Working conclusion


If diagnostics confirm `y_q > 1` across theorem-scope positive-defect panels, the first minimizer problem compresses from

\[
\Lambda(s)\ge0\quad\forall s
\]

to block-level comparison only among `A -> B` transition valleys.  This is likely the next useful algebraic reduction before attempting the full reflected interval-cocycle dominance proof.


## Section 4: 2026-07-04 — Checkpoint: widened panel report confirms AB-transition reduction

### Section 4.1: New panel report

Codex returned `abc_layer2_summary_20260704_08.md`, extending the prior smoke check to a widened reflected-phase audit and a valley-transition panel.

The reflected-phase audit tested row `(1997,1259)`, parent `84/53`, `h=0..8`, with bounded competitor phases `0..255`.

Results:

- `r_delta == s_h`: `9/9`.
- `s_h` unique `S`-argmax: `9/9`.
- good-sign regime `A_delta < B_h < 1`: `9/9`.
- reflected witness inequality: `9/9`.
- switch/profile identity:

  \[
  S(s_h)-S(s)=x_s^\Delta-x_{s_h}^\Delta
  \]

  passed on `2304/2304` bounded competitor rows.

- interval-cocycle sign identity:

  \[
  \operatorname{sign}\Lambda(s)
  =
  \operatorname{sign}(x_s^\Delta-x_{s_h}^\Delta)
  \]

  passed on `2304/2304` bounded competitor rows.

Conclusion: the interval-cocycle framing remains internally coherent on the widened bounded panel.

### Section 4.2: Valley-transition panel

The valley-transition panel tested rows

\[
(1997,1259),\qquad (3929,2477),\qquad (7205,4545),
\]

with parent `84/53`, `h=0..8`, for `27` total sample rows.

Results:

- `r_delta == s_h`: `27/27`.
- `s_h` is a valley: `27/27`.
- reflected valley transition type is `A -> B`: `27/27`.
- all valley values satisfy `y_q > 1`: `27/27`.
- all global valley argmins occur at `A -> B` transitions: `27/27`.
- no non-`A -> B` global valley argmins were found.

Observed minimum valley values were far above the threshold `1`:

\[
(1997,1259):\quad \min y\approx 285.50923201,
\]

\[
(3929,2477):\quad \min y\approx 282.871913437,
\]

\[
(7205,4545):\quad \min y\approx 1172.12641079.
\]

Thus the condition `y_q > 1` appears non-fragile in the sampled theorem-scope panels.

### Section 4.3: Algebraic consequence

The evidence supports the reduction chain

\[
\text{lower band}
\Rightarrow
 y_q^\Delta>1
\Rightarrow
\text{AB-transition reduction}
\Rightarrow
s_h\in A\to B
\Rightarrow
\text{compare only }A\to B\text{ valley candidates}.
\]

The next algebraic targets are therefore:

1. Prove the valley band

   \[
   y_q^\Delta>1\qquad\forall q.
   \]

2. Use the exact block maps

   \[
   T_A(y)=\frac34y+\frac14,
   \qquad
   T_B(y)=\frac98y+\frac58
   \]

   and differences

   \[
   T_A(y)-y=\frac{1-y}{4},
   \qquad
   T_B(y)-y=\frac{y+5}{8}
   \]

   to prove that, once `y_q > 1`, valley minima occur only at `A -> B` transitions.

3. Prove the reflected transition identity

   \[
   s_h=p+\kappa-h
   \]

   lands at an `A -> B` valley in the positive-defect same-cylinder parent-anchor construction.

4. Reduce the hard minimizer comparison to

   \[
   y_{q_h}\le y_q
   \qquad
   \text{only for }q\in A\to B.
   \]

### Section 4.4: Working conclusion


The widened panel supports the current compression step.  Instead of proving

\[
\Lambda(s)\ge0\quad\forall s,
\]

try to prove first that the theorem-scope profile satisfies `y_q > 1`, hence all valley minima lie at `A -> B` transitions, and then prove reflected dominance only among those `A -> B` candidates.

## Section 5: 2026-07-04 — Checkpoint: Valley Band Lemma and AB-transition corollary

### Section 5.1: Strong result

The Valley Band Lemma appears to have a clean proof from the AB valley recurrence alone.  It does not require a delicate lower-band estimate.

At AB valleys, the exact block maps are

\[
T_A(y)=\frac34y+\frac14,
\qquad
T_B(y)=\frac98y+\frac58.
\]

Shift the valley coordinate by

\[
\eta_q:=y_q-1.
\]

Then the block maps become

\[
A:\quad \eta_{q+1}=\frac34\eta_q,
\]

and

\[
B:\quad \eta_{q+1}=\frac98\eta_q+\frac34.
\]

Thus, in the shifted coordinate, `A` blocks have zero source and `B` blocks have strictly positive source `3/4`.

### Section 5.2: Valley Band Lemma

Let the cyclic AB word contain at least one `B` block and have global contraction

\[
A_\Delta=\frac{3^u}{2^n}<1.
\]

Equivalently, for the AB block multipliers,

\[
P=\prod_q M_q
=\left(\frac34\right)^{N_A}\left(\frac98\right)^{N_B}
=\frac{3^u}{2^n}
=A_\Delta<1.
\]

After one full cycle from any valley `q`, the shifted recurrence gives

\[
\eta_q=P\eta_q+\mathcal E_q,
\]

where `E_q` is the transported sum of all shifted block sources.  All transported multipliers are positive, all `A` sources are zero, and every `B` source is `3/4 > 0`.  If the word contains at least one `B`, then

\[
\mathcal E_q>0.
\]

Since `1-P>0`,

\[
\eta_q=\frac{\mathcal E_q}{1-P}>0.
\]

Therefore

\[
\boxed{y_q>1\qquad\forall q.}
\]

Degenerate exception: if `N_B=0`, then `E_q=0`, so `eta_q=0` and `y_q=1`.  Thus strictness requires at least one `B` block.

### Section 5.3: AB-transition corollary

The block step differences are

\[
T_A(y)-y=\frac{1-y}{4},
\qquad
T_B(y)-y=\frac{y+5}{8}.
\]

By the Valley Band Lemma, `y>1` at every valley.  Hence

\[
T_A(y)<y,
\qquad
T_B(y)>y.
\]

So `A` blocks strictly decrease valley values and `B` blocks strictly increase valley values.

Therefore a global valley minimum can occur only after an `A` block and before a `B` block:

\[
\boxed{
\operatorname*{argmin}_q y_q
\subseteq
\{q:\operatorname{block}_{q-1}=A,\ \operatorname{block}_q=B\}.
}
\]

This proves the AB-transition reduction under the theorem-scope assumptions `A_delta < 1` and `N_B >= 1`.

### Section 5.4: Consequence for reflected minimizer proof

The reflected-minimizer problem has now been compressed from all bit phases to `A -> B` transition valleys:

\[
x_{s_h}^\Delta\le x_s^\Delta\quad\forall s
\]

is reduced through the chain

\[
\text{positive bit profile}
\Rightarrow
01\text{-valley reduction}
\Rightarrow
 y_q>1
\Rightarrow
A\to B\text{-transition reduction}
\Rightarrow
\text{compare only }A\to B\text{ valley candidates}.
\]

The Valley Band Lemma supplies the critical `y_q > 1` step.

### Section 5.5: Next algebraic target

The next target is the reflected transition eligibility lemma:

\[
\boxed{s_h=p+\kappa-h\text{ lands at an }A\to B\text{ valley}.}
\]

Once this is proved, the remaining hard comparison is no longer over all phases or all valleys, but only over `A -> B` transition candidates:

\[
y_{q_h}\le y_q
\qquad
\text{for }q\in A\to B.
\]

This should be attacked as a block-level reflected dominance theorem among `A -> B` cuts.
