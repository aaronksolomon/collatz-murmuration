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


## Section 6: 2026-07-04 — Checkpoint: reflected AB-boundary eligibility target

### Section 6.1: Next target

After the Valley Band Lemma and AB-transition corollary, the next algebraic target is:

\[
\boxed{s_h=p+\kappa-h\text{ lands at an }A\to B\text{ valley}.}
\]

This is now primarily a local AB-cylinder/combinatorial theorem, not a profile-size or Green-kernel theorem.

### Section 6.2: Local cylinder form

An `A -> B` transition means the previous block is

\[
A=10
\]

and the current block is

\[
B=110.
\]

Thus the local bit word around the transition valley is

\[
A|B=10|110.
\]

Therefore a phase `q` is an `A -> B` transition valley iff

\[
w_{q-2}=1,
\qquad
w_{q-1}=0,
\qquad
w_q=1,
\qquad
w_{q+1}=1,
\qquad
w_{q+2}=0,
\]

or compactly

\[
\boxed{w_{q-2:q+2}=10110.}
\]

So the reflected transition eligibility theorem can be written as

\[
\boxed{w^\Delta_{s_h-2:s_h+2}=10110,
\qquad s_h=p+\kappa-h.}
\]

### Section 6.3: Lemma sequence naming

Avoid names such as `L5A` and `L5B`, since the repo already uses those labels.  Use a specific reflected-boundary sequence instead:

1. **RAB-1: Local AB-transition cylinder.**

   For any AB word, `q` is an `A -> B` transition valley iff

   \[
   w_{q-2:q+2}=10110.
   \]

2. **RAB-2: Reflected local cylinder.**

   For the positive-defect same-cylinder parent-anchor word,

   \[
   w^\Delta_{p+\kappa-h-2:p+\kappa-h+2}=10110.
   \]

3. **RAB-3: Reflected transition eligibility.**

   Consequently,

   \[
   s_h=p+\kappa-h
   \]

   is an `A -> B` transition valley.

### Section 6.4: Kappa caveat

The proof depends on whether `kappa` is already independently defined by the AB-cylinder construction or was inferred empirically from the observed minimizer relation.

Two cases:

1. If `kappa` is an independent row/cylinder offset, prove directly that reflection across the parent-anchor structure sends entrance

   \[
   b=p+h
   \]

   to the local `A|B` boundary

   \[
   s_h=p+\kappa-h.
   \]

2. If `kappa` was inferred from

   \[
   r_\Delta+b=2p+\kappa,
   \]

   then define or re-express `kappa` combinatorially by the relevant reflected `A -> B` boundary first, before using it to prove minimizer location.

This distinction should be clarified before presenting RAB-2 as a theorem.

### Section 6.5: Code direction

Ask Codex for a small table clarifying whether `kappa` has an independent combinatorial meaning.

For each sampled row/parent/h, record:

```text
n,u,parent_n,parent_u,h,p,kappa,s_h
local_bits_at_s_h = w[s_h-2:s_h+3]
prev_block_at_s_h
curr_block_at_s_h
transition_type_at_s_h
all_A_to_B_phases
nearest_A_to_B_phase_to_s_h
kappa_from_s_h = (s_h - p + h) mod n
```

Then aggregate by row:

```text
row, parent, unique_kappa_values, unique_kappa_from_AtoB_values
```

Main question:

```text
Is kappa independently constant before using r_delta,
and does it coincide with a fixed reflected A->B boundary offset?
```

### Section 6.6: Working conclusion

The reflected transition eligibility problem has been reduced to a five-bit local cylinder condition:

\[
w^\Delta_{s_h-2:s_h+2}=10110.
\]

If RAB-2 is proved, then `s_h` is an eligible `A -> B` valley.  Combined with Section 5, the reflected-minimizer problem reduces to the final block-level comparison

\[
y_{q_h}\le y_q
\qquad
\text{for }q\in A\to B.
\]


## Section 7: 2026-07-04 — Checkpoint: reflected boundary diagnostic and symbol cleanup

### Section 7.1: Section 6 diagnostic result

Codex implemented and ran the Section 6 reflected AB-boundary diagnostic on the small `84/53` panel:

\[
(1997,1259),\qquad (3929,2477),\qquad (7205,4545),
\]

with `h=0..8`, total `27` samples.

Result snapshot:

- `local_bits_at_s_h == 10110`: `27/27`.
- `transition_type_at_s_h == A -> B`: `27/27`.
- `kappa` appears among `A -> B` boundary offsets: `27/27`.
- nearest `A -> B` boundary to `s_h` is exactly `s_h`: `27/27`.

Row constants:

```text
(1997,1259): kappa = 1781, nearest A->B kappa 1781, 9/9
(3929,2477): kappa = 3713, nearest A->B kappa 3713, 9/9
(7205,4545): kappa = 174, nearest A->B kappa 174, 9/9
```

### Section 7.2: Clarification from the diagnostic

The diagnostic confirms the local AB-boundary fact on the small panel:

\[
w^\Delta_{s_h-2:s_h+2}=10110
\]

for all samples.  Thus the reflected phase is exactly an `A -> B` transition valley in every tested case.

However, current status is that `kappa` is defined operationally from the observed minimizer:

\[
\kappa \equiv r_\Delta-p+h \pmod n.
\]

Therefore the present operational `kappa` cannot yet be used to prove

\[
r_\Delta=p+\kappa-h
\]

without circularity.

The diagnostic instead gives an empirical bridge:

\[
\text{operational minimizer offset}
=
\text{reflected }A\to B\text{ boundary offset}
\]

on the tested panel.

### Section 7.3: Symbol caveat

The repo already uses both `kappa` and `chi` in unrelated contexts.  Existing examples include:

- Layer 1 support scale `kappa = J/u`;
- carry variables `kappa_i`;
- floor-gap parameters;
- other unrelated uses of `chi`.

These symbols should not be identified with the reflected Layer 2 boundary offset.

Use the explicit contextual symbol

\[
\Chi_{\mathrm{rab}}
\]

or text name `Chi_rab` for the reflected AB-boundary offset.  `Chi_rab` is not meant to inherit meaning from other repo uses of `chi` or `kappa`.

### Section 7.4: Revised non-circular notation

Define `Chi_rab` combinatorially, independent of `r_delta`, by the reflected `A -> B` boundary condition.

For each theorem-scope entrance `h`, define

\[
q_h:=p+\Chi_{\mathrm{rab}}-h \pmod n,
\]

where `Chi_rab` is the row/cylinder reflected AB-boundary offset such that

\[
w^\Delta_{q_h-2:q_h+2}=10110.
\]

Then the reflected minimizer theorem should be stated as

\[
\boxed{r_\Delta=q_h=p+\Chi_{\mathrm{rab}}-h.}
\]

This avoids defining the candidate minimizer location from the minimizer itself.

### Section 7.5: Revised RAB sequence

1. **RAB-1: Local AB-transition cylinder.**

   For any AB word,

   \[
   q\in A\to B
   \iff
   w_{q-2:q+2}=10110.
   \]

2. **RAB-2: Reflected AB-boundary offset.**

   Define `Chi_rab` independently of `r_delta` so that

   \[
   q_h=p+\Chi_{\mathrm{rab}}-h
   \]

   is the reflected `A -> B` boundary.

3. **RAB-3: Reflected local cylinder.**

   Prove

   \[
   w^\Delta_{p+\Chi_{\mathrm{rab}}-h-2:p+\Chi_{\mathrm{rab}}-h+2}=10110.
   \]

4. **RAB-4: Reflected transition eligibility.**

   Consequently,

   \[
   q_h=p+\Chi_{\mathrm{rab}}-h
   \]

   is an `A -> B` transition valley.

5. **RAB-5: Reflected minimizer theorem.**

   Prove

   \[
   r_\Delta=q_h=p+\Chi_{\mathrm{rab}}-h.
   \]

### Section 7.6: Working conclusion

The Section 6 diagnostic supports the reflected `A -> B` boundary hypothesis, but it also shows that the current operational `kappa` is minimizer-defined.  The proof path must therefore introduce a non-circular reflected AB-boundary offset `Chi_rab` and then prove the minimizer identity relative to that independently defined boundary.

After this cleanup, the remaining reflected-minimizer target is:

\[
y_{q_h}\le y_q
\qquad
\text{for all }q\in A\to B,
\]

where

\[
q_h=p+\Chi_{\mathrm{rab}}-h.
\]
## Section 8: 2026-07-04 — Checkpoint: run-level reflected dominance target

### Section 8.1: Current reduced target

After Sections 5--7, the reflected-minimizer problem has been reduced to the `A -> B` transition skeleton.

The remaining target is

\[
y_{q_h}\le y_q
\qquad
\text{for all }q\in A\to B,
\]

where

\[
q_h=p+\Chi_{\mathrm{rab}}-h.
\]

Let `q_i` index the `A -> B` transition valleys, i.e. the starts of `B`-runs, and write the AB block word as alternating run pairs

\[
B^{b_i}A^{a_i}B^{b_{i+1}}A^{a_{i+1}}\cdots.
\]

The map from `q_i` to `q_{i+1}` applies

\[
B^{b_i}A^{a_i}.
\]

### Section 8.2: First run-level recurrence

In the shifted coordinate

\[
u_i:=y_{q_i}-1,
\]

with

\[
\alpha=\frac34,
\qquad
\beta=\frac98,
\]

the block maps are

\[
A:u\mapsto \alpha u,
\qquad
B:u\mapsto \beta u+\frac34.
\]

Thus

\[
B^b:u\mapsto \beta^b u+6(\beta^b-1),
\]

and the `A -> B` transition skeleton satisfies

\[
u_{i+1}=\Gamma_i u_i+E_i,
\]

where

\[
\Gamma_i=\alpha^{a_i}\beta^{b_i},
\qquad
E_i=6\alpha^{a_i}(\beta^{b_i}-1).
\]

### Section 8.3: Cleaner coordinate

Use the equivalent order-preserving coordinate

\[
\phi_i:=u_i+6=y_{q_i}+5.
\]

Then `B` becomes pure multiplication:

\[
B:\phi\mapsto \beta\phi,
\]

and

\[
B^b:\phi\mapsto \beta^b\phi.
\]

Meanwhile

\[
A:\phi\mapsto \alpha\phi+\frac32,
\]

so

\[
A^a:\phi\mapsto \alpha^a\phi+6(1-\alpha^a).
\]

Therefore the run-pair recurrence becomes

\[
\boxed{
\phi_{i+1}=\Gamma_i\phi_i+H_i,
}
\]

where

\[
\boxed{
\Gamma_i=\alpha^{a_i}\beta^{b_i},
\qquad
H_i=6(1-\alpha^{a_i}).
}
\]

This is cleaner than the `u` recurrence because the source term `H_i` depends only on the following `A`-run length `a_i`, while the multiplier `Gamma_i` carries the full run-pair discrepancy.

The full cycle multiplier is

\[
P=\prod_i\Gamma_i
=\left(\frac34\right)^{N_A}
 \left(\frac98\right)^{N_B}
=\frac{3^u}{2^n}
=A_\Delta<1.
\]

### Section 8.4: Run-level pairwise dominance

Let `i_h` be the `A -> B` transition index corresponding to

\[
q_h=p+\Chi_{\mathrm{rab}}-h.
\]

For any other transition index `i`, define

\[
J=i_h\to i,
\qquad
J^c=i\to i_h.
\]

Let the transported run maps be

\[
\phi_i=\Gamma_J\phi_{i_h}+H_J,
\]

and

\[
\phi_{i_h}=\Gamma_{J^c}\phi_i+H_{J^c}.
\]

Solving gives

\[
\phi_i-\phi_{i_h}
=
\frac{
(1-\Gamma_{J^c})H_J-(1-\Gamma_J)H_{J^c}
}{1-P}.
\]

Since `1-P > 0`, the reflected run-level dominance target is

\[
\boxed{
\Lambda_{\mathrm{rab}}^\phi(i)
:=
(1-\Gamma_{J^c})H_J-(1-\Gamma_J)H_{J^c}
\ge0
\qquad\forall i.
}
\]

Equivalently,

\[
\phi_{i_h}\le\phi_i
\qquad\forall i,
\]

which is order-equivalent to

\[
y_{q_h}\le y_{q_i}
\qquad\forall A\to B\text{ transition }q_i.
\]

### Section 8.5: Normalized two-sided contraction form

When both intervals are contracting,

\[
\Gamma_J<1,
\qquad
\Gamma_{J^c}<1,
\]

define

\[
\Theta_{\mathrm{rab}}^\phi(J):=\frac{H_J}{1-\Gamma_J}.
\]

Then the dominance inequality becomes

\[
\boxed{
\Theta_{\mathrm{rab}}^\phi(i_h\to i)
\ge
\Theta_{\mathrm{rab}}^\phi(i\to i_h).
}
\]

This is the sharpest current Sturmian/Christoffel-facing form of the remaining minimizer theorem.

### Section 8.6: Local one-step sign

The local run-step difference is

\[
\phi_{i+1}-\phi_i=(\Gamma_i-1)\phi_i+H_i.
\]

If

\[
\Gamma_i\ge1,
\]

then

\[
\phi_{i+1}-\phi_i>0.
\]

Thus a decrease across the run pair `B^{b_i}A^{a_i}` is possible only when

\[
\Gamma_i<1.
\]

This suggests a possible one-crossing theorem on the run skeleton, which could avoid proving all-pairs dominance directly.

### Section 8.7: Next theorem target

**Reflected Run-Cocycle Dominance Theorem.** In the `A -> B` run skeleton, with

\[
\phi_i=y_{q_i}+5,
\]

prove that the reflected cut `i_h` corresponding to

\[
q_h=p+\Chi_{\mathrm{rab}}-h
\]

satisfies

\[
\boxed{
\phi_{i_h}\le\phi_i
\qquad\forall i.
}
\]

Equivalently, prove

\[
\boxed{
(1-\Gamma_{J^c})H_J
\ge
(1-\Gamma_J)H_{J^c}
\qquad\forall i.
}
\]

If a one-crossing structure is present in the sequence `phi_{i+1} - phi_i`, the final proof may reduce to cyclic monotonicity rather than all-pairs `Lambda_rab_phi` comparison.

### Section 8.8: Code diagnostic

Ask Codex to work at the run level:

```text
For each theorem-scope sample:
- build the A->B transition skeleton;
- index each A->B transition by i and bit phase q_i;
- record run pair (b_i, a_i) for B^{b_i}A^{a_i};
- compute Gamma_i = (3/4)^a_i (9/8)^b_i;
- compute H_i = 6(1 - (3/4)^a_i);
- compute phi_i = y_{q_i} + 5;
- identify i_h from q_h = p + Chi_rab - h;
- record whether i_h is the unique minimum of phi_i;
- compute Lambda_rab_phi(i) for every competitor i;
- compute Theta_rab_phi(J), Theta_rab_phi(Jc) when both intervals contract;
- record sign pattern of phi_{i+1} - phi_i around the run skeleton;
- record all local minima and their transition phases.
```

## Section 9: 2026-07-04 — Checkpoint: direct forward-interval algebraic check

### Section 9.1: Motivation

The run-cocycle diagnostic strongly supports the `A -> B` transition skeleton as the correct channel. Rather than running another broad diagnostic, the next proof-facing move is a direct algebraic check from the reflected cut `i_h` to each competitor transition `i`.

Work with the run-level recurrence from Section 8:

\[
\phi_{i+1}=\Gamma_i\phi_i+H_i,
\]

where

\[
\Gamma_i=\left(\frac34\right)^{a_i}\left(\frac98\right)^{b_i},
\qquad
H_i=6\left(1-\left(\frac34\right)^{a_i}\right).
\]

Here

\[
\phi_i=y_{q_i}+5,
\]

so minimizing `phi_i` is equivalent to minimizing `y_{q_i}` among `A -> B` transition valleys.

### Section 9.2: Forward-interval comparison

Let `i_h` be the reflected `A -> B` cut corresponding to

\[
q_h=p+\Chi_{\mathrm{rab}}-h.
\]

For a competitor

\[
i=i_h+t,
\]

define the forward run interval

\[
J=i_h\to i.
\]

Let

\[
\Gamma_J:=\prod_{r\in J}\Gamma_r
\]

and let `H_J` be the transported source along `J`, so that

\[
\phi_i=\Gamma_J\phi_{i_h}+H_J.
\]

Then

\[
\phi_i-\phi_{i_h}
=
(\Gamma_J-1)\phi_{i_h}+H_J.
\]

Therefore

\[
\boxed{
\phi_i\ge\phi_{i_h}
\iff
H_J\ge(1-\Gamma_J)\phi_{i_h}.
}
\]

### Section 9.3: Automatic expansion cases

If

\[
\Gamma_J\ge1,
\]

then

\[
\phi_i-\phi_{i_h}
=(\Gamma_J-1)\phi_{i_h}+H_J>0,
\]

because `phi_{i_h} > 0` and `H_J > 0` for every nonempty interval.

Thus noncontracting forward intervals are automatic. Only intervals satisfying

\[
\Gamma_J<1
\]

can threaten the reflected minimum.

For contracting intervals define

\[
\Theta_{\mathrm{rab}}^\phi(J):=\frac{H_J}{1-\Gamma_J}.
\]

Then

\[
\boxed{
\phi_i\ge\phi_{i_h}
\iff
\Theta_{\mathrm{rab}}^\phi(J)\ge\phi_{i_h}
\qquad(\Gamma_J<1).
}
\]

So the reflected-minimizer theorem reduces to showing

\[
\boxed{
\Theta_{\mathrm{rab}}^\phi(i_h\to i)\ge\phi_{i_h}
\quad
\text{for every forward contracting interval }i_h\to i.
}
\]

### Section 9.4: Cyclic potential form

The base value can be written as a cyclic transported source potential. Let

\[
P=\prod_i\Gamma_i=A_\Delta<1.
\]

Define

\[
\mathcal H_i
=
H_i+
\Gamma_iH_{i+1}+
\Gamma_i\Gamma_{i+1}H_{i+2}
+\cdots+
\Gamma_i\Gamma_{i+1}\cdots\Gamma_{i-2}H_{i-1}.
\]

Then

\[
\phi_i=\frac{\mathcal H_i}{1-P}.
\]

Thus the reflected minimizer theorem is equivalent to

\[
\boxed{
\mathcal H_{i_h}\le\mathcal H_i
\qquad\forall i.
}
\]

For a forward interval `J=i_h -> i`, the direct interval condition can also be written as

\[
\boxed{
(1-P)H_J
\ge
(1-\Gamma_J)\mathcal H_{i_h}.
}
\]

### Section 9.5: Negative-interval source dominance lemma

The economical theorem target is:

**Negative-Interval Source Dominance Lemma.** For the reflected cut `i_h`, every forward interval `J=i_h -> i` satisfies either

\[
\Gamma_J\ge1,
\]

or

\[
H_J\ge(1-\Gamma_J)\phi_{i_h}.
\]

Consequently,

\[
\phi_i\ge\phi_{i_h}
\qquad\forall i.
\]

Equivalently, define

\[
L_t:=\sum_{r=0}^{t-1}\log\Gamma_{i_h+r},
\]

and

\[
S_t:=\sum_{m=0}^{t-1}
\left(
\prod_{r=0}^{m-1}\Gamma_{i_h+r}
\right)
H_{i_h+m}.
\]

Then

\[
\phi_{i_h+t}-\phi_{i_h}
=(e^{L_t}-1)\phi_{i_h}+S_t.
\]

All intervals with `L_t >= 0` are automatic. For `L_t < 0`, the required inequality is

\[
\boxed{
S_t\ge(1-e^{L_t})\phi_{i_h}.
}
\]

This is the cleanest direct algebraic formulation: source accumulation must dominate contraction deficit on every negative-discrepancy forward interval from the reflected cut.

### Section 9.6: Focused check

A focused check, if needed, is:

```text
For each h, from i_h, compute for every forward t:
L_t = sum log Gamma
S_t = transported H-source
gap_t = S_t - (1 - exp(L_t)) * phi_h
Report:
- minimum gap_t over L_t < 0
- t where minimum occurs
- run interval (b,a) data for that t
- whether all L_t >= 0 cases are automatically positive
```
## Section 10: 2026-07-05 — Checkpoint: contraction-gap algebra

### Section 10.1: Mixed-panel result

The Section 9 forward-interval contraction-gap probe was run on a bounded mixed panel.

Cases:

Same parent 84/53:

- (149,93)
- (485,305)

Different parent 1054/665:

- (1539,970)
- (4701,2965)

Results:

- (149,93): positive min gap 9/9; min gap approx 0.236202688289; 162 negative intervals.
- (485,305): min gap exactly 0/9 positive, but never negative; automatic intervals positive 9/9; 459 negative intervals.
- (1539,970): positive min gap 9/9; min gap approx 0.204133129543; 1422 negative intervals.
- (4701,2965): positive min gap 9/9; min gap approx 0.117265694739; 4320 negative intervals.

The row `(485,305)` is a tie case, not a failure of nonnegativity. Cross-check with the run-cocycle dominance probe showed:

- `phi_h` is a minimum: 9/9
- `phi_h` is a unique minimum: 0/9
- local minimizer indices repeat as `8,19,30,41,52` or shifted `7,18,29,40,51`
- Lambda sign match: 495/495

The repeated spacing suggests a periodic / repeated-skeleton tie structure, not a breakdown of the reflected minimum theorem.

### Section 10.2: Primary gap object

Let

\[
i_0:=i_h,
\qquad
\gamma_t:=\Gamma_{i_h+t},
\qquad
h_t:=H_{i_h+t}.
\]

Define forward products and transported sources:

\[
A_t:=\prod_{r=0}^{t-1}\gamma_r=e^{L_t},
\]

\[
S_t:=\sum_{m=0}^{t-1}
\left(
\prod_{r=0}^{m-1}\gamma_r
\right)h_m.
\]

Then

\[
\phi_{i_h+t}=A_t\phi_{i_h}+S_t.
\]

Define the contraction gap

\[
G_t:=S_t-(1-A_t)\phi_{i_h}.
\]

Then

\[
\boxed{
G_t=\phi_{i_h+t}-\phi_{i_h}.
}
\]

Thus

\[
\boxed{
G_t\ge0\quad\forall t
}
\]

is exactly the reflected run-minimum theorem on the `A -> B` skeleton.

### Section 10.3: Full-cycle closure

Let `m` be the number of `A -> B` transition cuts. After one full run cycle,

\[
A_m=P=A_\Delta<1,
\]

and

\[
\phi_{i_h}=P\phi_{i_h}+S_m.
\]

Therefore

\[
S_m=(1-P)\phi_{i_h},
\]

so

\[
G_m=0.
\]

The theorem shape is therefore:

\[
\boxed{
G_0=0,
\qquad
G_t\ge0\quad(1\le t\le m-1),
\qquad
G_m=0.
}
\]

Interior equalities

\[
G_t=0
\]

are tie cases. In the `(485,305)` row, these correspond to repeated local/global minimizer indices.

### Section 10.4: Weighted partial-sum form

The local recurrence is

\[
\phi_{t+1}=\gamma_t\phi_t+h_t.
\]

Since

\[
G_t=\phi_t-\phi_0,
\qquad
\phi_0:=\phi_{i_h},
\]

we have

\[
G_{t+1}
=
\gamma_tG_t+\delta_t,
\]

where

\[
\boxed{
\delta_t:=h_t-(1-\gamma_t)\phi_0.
}
\]

Equivalently,

\[
G_{t+1}-G_t=A_t\delta_t.
\]

Hence

\[
\boxed{
G_t=
\sum_{m=0}^{t-1}A_m\delta_m.
}
\]

So the reflected minimum theorem becomes a weighted partial-sum nonnegativity theorem:

\[
\boxed{
\sum_{m=0}^{t-1}A_m
\left[
h_m-(1-\gamma_m)\phi_0
\right]
\ge0
\qquad
\forall t.
}
\]

### Section 10.5: Complement duality

For a forward interval

\[
J=0\to t,
\]

write its multiplier/source as

\[
A_t,\qquad S_t.
\]

For the complement

\[
J^c=t\to m,
\]

write its multiplier/source as

\[
B_t,\qquad T_t.
\]

Then

\[
A_tB_t=P.
\]

The complement map sends \(\phi_t\) back to \(\phi_0\):

\[
\phi_0=B_t\phi_t+T_t.
\]

Since

\[
\phi_t=\phi_0+G_t,
\]

we get

\[
B_tG_t=(1-B_t)\phi_0-T_t.
\]

Therefore

\[
\boxed{
G_t=
\frac{(1-B_t)\phi_0-T_t}{B_t}.
}
\]

Thus

\[
\boxed{
G_t\ge0
\iff
T_t\le(1-B_t)\phi_0.
}
\]

This is the complement-source upper-bound form.

### Section 10.6: Multiplier extremal consequence

Since

\[
T_t>0
\]

for every nonempty complement, the inequality

\[
T_t\le(1-B_t)\phi_0
\]

requires

\[
B_t<1.
\]

Using

\[
B_t=\frac{P}{A_t},
\]

this gives the necessary condition

\[
\boxed{
A_t>P
\qquad
1\le t\le m-1.
}
\]

Equivalently,

\[
\boxed{
L_t>\log P
\qquad
1\le t\le m-1.
}
\]

This suggests that the reflected cut `i_h` is an extremal cumulative-log / multiplier cut. The path \(L_t\) should not drop as low as the full-cycle value \(\log P\) before the cycle closes.

### Section 10.7: Refined theorem stack

1. **CG-1: Gap identity.**

   \[
   G_t:=S_t-(1-A_t)\phi_0
   \]

   satisfies

   \[
   \boxed{G_t=\phi_t-\phi_0.}
   \]

2. **CG-2: Weighted partial-sum form.**

   With

   \[
   \delta_t=h_t-(1-\gamma_t)\phi_0,
   \]

   prove

   \[
   \boxed{
   G_t=\sum_{m=0}^{t-1}A_m\delta_m.
   }
   \]

3. **CG-3: Complement duality.**

   \[
   \boxed{
   G_t=
   \frac{(1-B_t)\phi_0-T_t}{B_t}.
   }
   \]

4. **CG-4: Multiplier extremal cut.**

   Prove the reflected cut satisfies

   \[
   \boxed{
   A_t>P
   \qquad
   1\le t\le m-1.
   }
   \]

   Equivalently,

   \[
   L_t>\log P.
   \]

5. **CG-5: Source dominance / tie classification.**

   Prove

   \[
   \boxed{
   G_t\ge0
   \qquad
   1\le t\le m-1.
   }
   \]

   Strictness:

   \[
   G_t>0
   \]

   should hold in primitive/non-tie cases.

   Ties:

   \[
   G_t=0
   \]

   should be classified by nontrivial rotational period of the run skeleton or transported potential.

### Section 10.8: Focused next check

The most focused next check is:

- for each row/h, compute \(A_t\), the product \(\Gamma\) from \(i_h\) to \(i_h+t\);
- compute \(P\), the full cycle product;
- verify \(A_t>P\) for all \(1\le t\le m-1\);
- report \(\min(A_t/P)\) and the \(t\) where attained;
- for tie cases, report \(t\) with \(G_t=0\) and whether \(A_t/P\) repeats periodically;
- compute complement \(B_t=P/A_t\) and verify \(B_t<1\);
- classify whether zero \(G_t\) corresponds to repeated cyclic potential \(\mathcal H_i\).

If this holds broadly, the reflected cut has a clean multiplier-extremal characterization. The final hard part becomes source comparison on top of an already-extremal cumulative-log cut.

### Section 10.9: Working conclusion

The Section 9 contraction-gap object is not merely diagnostic. It is exactly the translated profile gap:

\[
G_t=\phi_{i_h+t}-\phi_{i_h}.
\]

Thus the remaining reflected run-minimum theorem is the nonnegativity of a cyclic excursion:

\[
G_0=0,\qquad
G_t\ge0,\qquad
G_m=0.
\]

The data supports nonnegativity, with exact interior zeroes only in tie / repeated-skeleton cases. The next structural target is to prove that the reflected cut is multiplier-extremal,

\[
A_t>P
\]

for every proper forward interval, then prove source dominance or classify equality cases.

## Section 11: 2026-07-05 — Checkpoint: scaling picture and Sturmian transition

### Section 11.1: Current strategic position

The Section 1--2 program began with the all-phase reflected-minimizer target

\[
x_{s_h}^\Delta\le x_s^\Delta
\qquad\forall s.
\]

Through Sections 3--10 this has been compressed to the run-skeleton contraction-gap theorem

\[
G_t\ge0
\qquad
1\le t\le m-1,
\]

where \(m\) is the number of `A -> B` transition cuts and

\[
G_t=\phi_{i_h+t}-\phi_{i_h}.
\]

Thus the remaining reflected-minimizer theorem is no longer an all-phase Green-response comparison. It is a cyclic excursion nonnegativity theorem on the `A -> B` run skeleton.

### Section 11.2: Scaling picture

The expected large-row mechanism is:

\[
\text{large primitive row}
\Rightarrow
\text{macroscopic Sturmian balance}
\Rightarrow
\text{source dominates contraction deficit}
\Rightarrow
G_t>0.
\]

The relevant size parameter is not raw bit length alone but the number of `A -> B` transition cuts

\[
m.
\]

For large primitive rows, every proper forward interval from the reflected cut should either be noncontracting, hence automatic, or contracting but forced to contain enough transported `A`-source to keep the affine profile above the reflected baseline.

The hard inequality is

\[
G_t
=
S_t-(1-A_t)\phi_0
\ge0,
\]

where

\[
\phi_0:=\phi_{i_h},
\]

\[
A_t=\prod_{r=0}^{t-1}\gamma_r=e^{L_t},
\]

and

\[
S_t=\sum_{q=0}^{t-1}
\left(
\prod_{r=0}^{q-1}\gamma_r
\right)h_q.
\]

### Section 11.3: Multiplier terrain

The run multiplier is

\[
\gamma_i=\Gamma_i
=
\left(\frac34\right)^{a_i}
\left(\frac98\right)^{b_i}.
\]

Therefore

\[
L_t
=
\sum_{i=0}^{t-1}\log \gamma_i
=
\log\frac34\sum_{i=0}^{t-1}a_i
+
\log\frac98\sum_{i=0}^{t-1}b_i.
\]

This is a weighted discrepancy over the run-length sequence

\[
(b_i,a_i).
\]

The multiplier-extremal target is

\[
A_t>P
\qquad
1\le t\le m-1,
\]

equivalently

\[
L_t>\log P
\qquad
1\le t\le m-1.
\]

Since

\[
L_m=\log P<0,
\]

this says the reflected cut is positioned so that the cumulative log-multiplier walk does not reach its final low value until the full cycle closes.

This is the first place where Sturmian / Christoffel forcing should enter.

### Section 11.4: Source terrain

The source term in the clean coordinate

\[
\phi_i=y_{q_i}+5
\]

is

\[
h_i=H_i=6\left(1-\left(\frac34\right)^{a_i}\right).
\]

Thus source depends only on the following `A`-run length. Long or repeated contraction intervals cannot be source-free; Sturmian balance should force enough `A`-run contribution along every negative-discrepancy interval.

The desired source-dominance inequality is

\[
S_t\ge(1-A_t)\phi_0
\]

for every forward interval with

\[
A_t<1.
\]

Equivalently,

\[
G_t\ge0.
\]

### Section 11.5: Complement duality and source upper bound

For the complement interval \(t\to0\), write multiplier/source as

\[
B_t,\qquad T_t.
\]

Then

\[
A_tB_t=P,
\]

and

\[
G_t=
\frac{(1-B_t)\phi_0-T_t}{B_t}.
\]

Therefore

\[
G_t\ge0
\iff
T_t\le(1-B_t)\phi_0.
\]

If the multiplier-extremal condition

\[
A_t>P
\]

holds for every proper interval, then

\[
B_t=P/A_t<1.
\]

So every proper complement is contracting. The remaining source theorem says that no proper complement source exceeds the fixed-point allowance of the reflected baseline.

### Section 11.6: Nonprimitivity and ties

The row `(485,305)` exhibits exact ties rather than negative gaps. Since

\[
\gcd(485,305)=5,
\]

and the observed minimizers repeat in a 5-fold pattern, the natural classification is:

\[
\text{imprimitive repeated skeleton}
\Rightarrow
G_t=0\text{ at periodic offsets}.
\]

This should eventually be handled by a periodicity / primitive-word lemma.

For now, the main proof direction should set nonprimitivity aside and focus on the primitive large-row theorem. In the primitive case, repeated full-word cycles should be forbidden, and the expected result is strict:

\[
G_t>0
\qquad
0<t<m.
\]

### Section 11.7: Current theorem-facing stack

The remaining proof should be organized as:

1. **RAB boundary definition.** Define \(\Chi_{\mathrm{rab}}\) non-circularly as the reflected `A -> B` boundary offset.

2. **Reflected boundary eligibility.** Prove

   \[
   q_h=p+\Chi_{\mathrm{rab}}-h
   \]

   is an `A -> B` transition valley.

3. **Run-cocycle reduction.** Use

   \[
   \phi_{i+1}=\Gamma_i\phi_i+H_i
   \]

   on the `A -> B` transition skeleton.

4. **Multiplier-extremal cut.** Prove

   \[
   A_t>P
   \qquad
   1\le t\le m-1.
   \]

5. **Sturmian source dominance.** Prove

   \[
   G_t=S_t-(1-A_t)\phi_0\ge0.
   \]

6. **Primitive strictness / tie classification.** Prove strict positivity in primitive rows and classify equality by periodic skeletons later.

### Section 11.8: Working conclusion

The theoretical landscape is now clear enough to stop broad empirical probing. The hard transition is to apply Sturmian / Christoffel forcing to the run-length sequence

\[
(b_i,a_i)
\]

and prove that the reflected cut is both multiplier-extremal and source-dominant.

The next serious mathematical target is:

\[
\boxed{
\text{Sturmian forcing on }(b_i,a_i)
\Rightarrow
A_t>P
\text{ and }
G_t\ge0.
}
\]

This is the bridge from the compressed run-cocycle structure back to the Section 1--2 reflected minimizer theorem.

## Section 12: 2026-07-05 — Checkpoint: Sturmian forcing target

### Section 12.1: Strategic transition

The run-cocycle reductions have reached a stable form. Further broad diagnostics are no longer the main need. The proof now needs to transition from finding equivalent expressions to applying Sturmian / Christoffel forcing to the run-length skeleton

\[
(b_i,a_i).
\]

The Section 1--2 reflected minimizer theorem has been compressed to the contraction-gap theorem

\[
G_t\ge0
\qquad
1\le t\le m-1,
\]

where

\[
G_t=\phi_{i_h+t}-\phi_{i_h}.
\]

The remaining hard work is to prove this from the structure of the word, not by further numerical probing.

### Section 12.2: Multiplier walk as weighted Sturmian discrepancy

On the `A -> B` run skeleton, define

\[
\gamma_i
=
\Gamma_i
=
\left(\frac34\right)^{a_i}
\left(\frac98\right)^{b_i}.
\]

For a forward interval from the reflected cut, define

\[
A_t=\prod_{i=0}^{t-1}\gamma_i,
\]

and

\[
L_t:=\log A_t.
\]

Then

\[
L_t
=
\log\frac34\sum_{i=0}^{t-1}a_i
+
\log\frac98\sum_{i=0}^{t-1}b_i.
\]

Let

\[
A(t):=\sum_{i=0}^{t-1}a_i,
\qquad
B(t):=\sum_{i=0}^{t-1}b_i.
\]

Then

\[
L_t
=
\log\frac34\,A(t)
+
\log\frac98\,B(t).
\]

This is a weighted discrepancy walk over the run-length sequence.

### Section 12.3: Critical slope

Define the critical slope

\[
\rho_*:=
\frac{\log(4/3)}{\log(9/8)}.
\]

Then

\[
L_t<0
\]

is equivalent to

\[
B(t)<\rho_* A(t).
\]

The full-cycle multiplier is

\[
P=A_\Delta<1,
\]

and

\[
L_m=\log P<0.
\]

The multiplier-extremal target

\[
A_t>P
\qquad
1\le t\le m-1
\]

is equivalent to

\[
L_t>L_m
\qquad
1\le t\le m-1.
\]

Thus the reflected cut should be understood as a lower-endpoint / extremal conjugate of the weighted Sturmian discrepancy walk.

### Section 12.4: Christoffel walk formulation

Define

\[
W(t):=B(t)-\rho_*A(t).
\]

Then

\[
L_t
=
\log\frac98\,W(t).
\]

Since

\[
\log\frac98>0,
\]

the multiplier-extremal condition

\[
L_t>L_m
\]

is equivalent to

\[
\boxed{
W(t)>W(m)
\qquad
1\le t\le m-1.
}
\]

This is the clean Christoffel-facing formulation:

> Starting at the reflected cut, the weighted discrepancy walk reaches its lowest endpoint only at the full cycle.

So the first hard Sturmian lemma should be:

\[
\boxed{
W(t)>W(m)
\qquad
0<t<m.
}
\]

Equivalently,

\[
\boxed{
A_t>P
\qquad
0<t<m.
}
\]

### Section 12.5: Role of `Chi_rab`

The reflected offset

\[
\Chi_{\mathrm{rab}}
\]

should not ultimately be characterized only as the offset producing the local cylinder

\[
10110.
\]

There are many `A -> B` local cylinders. The stronger target is:

\[
\Chi_{\mathrm{rab}}
=
\text{the reflected }A\to B\text{ cut that is also the extremal Christoffel cut}.
\]

Thus the RAB definition should eventually include both:

1. local eligibility:

   \[
   w^\Delta_{q_h-2:q_h+2}=10110;
   \]

2. extremal multiplier placement:

   \[
   W(t)>W(m)
   \qquad
   0<t<m.
   \]

This makes `Chi_rab` the correct non-circular reflected minimizer candidate.

### Section 12.6: Source dominance after multiplier extremality

The source term in the clean coordinate is

\[
h_i=H_i=6\left(1-\left(\frac34\right)^{a_i}\right).
\]

The source depends only on the following `A`-run length. Since

\[
h_i
\]

is positive, increasing, and concave in \(a_i\), it is a bounded-distortion proxy for `A`-run mass when the run lengths are bounded or belong to a finite Sturmian return-word alphabet.

The contraction-gap theorem is

\[
G_t
=
S_t-(1-A_t)\phi_0
\ge0.
\]

For intervals with

\[
A_t\ge1,
\]

this is automatic.

For intervals with

\[
A_t<1,
\]

one must prove

\[
S_t\ge(1-A_t)\phi_0.
\]

The expected Sturmian mechanism is:

\[
\text{negative multiplier interval}
\Rightarrow
\text{sufficient }A\text{-run source}
\Rightarrow
G_t\ge0.
\]

Thus after multiplier extremality, the remaining source theorem should be a balanced-interval lower bound for transported \(A\)-source.

### Section 12.7: Complement source form

Using complement duality, for the complement interval \(t\to0\), with multiplier/source

\[
B_t,\qquad T_t,
\]

we have

\[
G_t=
\frac{(1-B_t)\phi_0-T_t}{B_t}.
\]

Thus

\[
G_t\ge0
\iff
T_t\le(1-B_t)\phi_0.
\]

If the multiplier-extremal lemma gives

\[
A_t>P,
\]

then

\[
B_t=P/A_t<1.
\]

So every proper complement is contracting. The source theorem can then be phrased as:

\[
\boxed{
T_t\le(1-B_t)\phi_0
\qquad
0<t<m.
}
\]

This says no proper complement source exceeds the fixed-point allowance of the reflected baseline.

### Section 12.8: Nonprimitivity set aside

The row `(485,305)` suggests that imprimitive rows can produce exact interior ties:

\[
G_t=0
\]

at periodic offsets. Since

\[
\gcd(485,305)=5,
\]

this is consistent with a repeated-skeleton or repeated-word explanation.

For now, nonprimitivity can be set aside. The main theorem-facing direction is the primitive large-row case, where repeated full cycles should be forbidden and strict positivity is expected:

\[
G_t>0
\qquad
0<t<m.
\]

The tie / nonprimitive classification remains important but secondary.

### Section 12.9: First hard Sturmian target

The immediate serious target is the multiplier-extremal lemma.

Let

\[
W(t)=B(t)-\rho_*A(t),
\qquad
\rho_*=\frac{\log(4/3)}{\log(9/8)}.
\]

Prove that the reflected cut \(i_h\) satisfies

\[
\boxed{
W(t)>W(m)
\qquad
0<t<m.
}
\]

Equivalently,

\[
\boxed{
A_t>P
\qquad
0<t<m.
}
\]

This should follow if the run skeleton \((b_i,a_i)\) is a Christoffel / Sturmian conjugate and \(i_h\) is the lower extremal conjugate cut.

### Section 12.10: Main missing structural identification

The next hard mathematical work is to identify the exact Sturmian object encoded by the `A -> B` run skeleton:

\[
(b_i,a_i)
=
\text{run-length coding of a Christoffel word}
\]

or

\[
(b_i,a_i)
=
\text{return-word skeleton of a Sturmian rotation}.
\]

Once this is established, the intended proof route is:

1. identify the relevant Christoffel/Sturmian slope;
2. show `Chi_rab` selects the extremal conjugate cut;
3. prove the endpoint property

   \[
   W(t)>W(m)
   \qquad
   0<t<m;
   \]

4. use balanced interval estimates to prove source dominance

   \[
   G_t\ge0.
   \]

### Section 12.11: Working conclusion

The next stage is not more expression-finding. It is to bring Sturmian forcing into the compressed run-cocycle theorem.

The key bridge is:

\[
\text{Sturmian extremal conjugate}
\Rightarrow
\text{multiplier-extremal reflected cut}
\Rightarrow
\text{source dominance}
\Rightarrow
G_t\ge0.
\]

This is the current hard path back to the Section 1--2 reflected minimizer theorem.

## Section 13: 2026-07-05 — Checkpoint: importing rho-local-ladder strategy into Layer 2

### Section 13.1: Why the rho-local-ladder work is relevant

The older rho-local-ladder proof work is relevant because it already studies the same kind of fixed-row AB/mechanical rigidity that is appearing in the current Layer 2 reflected-minimizer problem.

The local ladder project worked with cyclic gap necklaces

\[
g=(g_0,\ldots,g_{u-1}),
\qquad
\sum_i g_i=z,
\]

rooted values

\[
F_i(g),
\]

and the cyclic minimum

\[
R(g)=\min_iF_i(g).
\]

The goal was to prove that a nonbalanced necklace admits an adjacent unit transfer increasing \(R(g)\), with the balanced mechanical / Christoffel necklace as the local endpoint.

The current Layer 2 problem has a different surface, but the same structural shape:

\[
\text{cyclic word}
\Rightarrow
\text{rooted/rotated affine values}
\Rightarrow
\text{mechanical extremal object}
\Rightarrow
\text{primitive strictness plus nonprimitive ties}.
\]

The old work is therefore useful not as a direct lemma import, but as a proof architecture for the current AB run-cocycle problem.

### Section 13.2: Current Layer 2 core

The Section 1--2 reflected-minimizer target was

\[
x_{s_h}^\Delta\le x_s^\Delta
\qquad\forall s.
\]

After the AB valley and run-cocycle reductions, this has become

\[
\phi_{i_h}\le \phi_i
\qquad\forall i
\]

on the `A -> B` transition skeleton.

With

\[
\phi_{i+1}=\Gamma_i\phi_i+H_i,
\]

where

\[
\Gamma_i=
\left(\frac34\right)^{a_i}
\left(\frac98\right)^{b_i},
\qquad
H_i=
6\left(1-\left(\frac34\right)^{a_i}\right),
\]

the current gap object is

\[
G_t:=\phi_{i_h+t}-\phi_{i_h}.
\]

Thus the remaining reflected-minimizer theorem is

\[
G_t\ge0
\qquad
1\le t\le m-1.
\]

This is a cyclic excursion nonnegativity theorem on the `A -> B` run skeleton.

### Section 13.3: Parallel with the rho-local-ladder centered-walk proof

In the rho-local-ladder work, the centered walk was

\[
S_0=0,
\qquad
S_{k+1}=S_k+g_k-\frac{z}{u}.
\]

Choosing roots

\[
q\in\arg\min S,
\qquad
r\in\arg\max S
\]

gave prefix separation

\[
P_q(t)\ge\left\lceil\frac{tz}{u}\right\rceil,
\qquad
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor.
\]

In primitive rows, where \(\gcd(u,z)=1\), the ceiling/floor gap is strict for every proper length:

\[
\left\lceil\frac{tz}{u}\right\rceil
=
\left\lfloor\frac{tz}{u}\right\rfloor+1.
\]

This closed the primitive case by termwise separation.

The current Layer 2 analog should be a centered-walk / Christoffel extremal-cut statement for the run skeleton

\[
(b_i,a_i).
\]

Define

\[
A(t):=\sum_{i=0}^{t-1}a_i,
\qquad
B(t):=\sum_{i=0}^{t-1}b_i.
\]

The multiplier walk is

\[
L_t=
\log\frac34\,A(t)
+
\log\frac98\,B(t).
\]

Let

\[
\rho_*=\frac{\log(4/3)}{\log(9/8)}
\]

and define

\[
W(t):=B(t)-\rho_*A(t).
\]

Then

\[
L_t=\log\frac98\,W(t).
\]

The multiplier-extremal target is

\[
L_t>L_m
\qquad
0<t<m,
\]

equivalently

\[
W(t)>W(m)
\qquad
0<t<m.
\]

This is the direct analog of choosing the correct extremal root in the rho-local-ladder centered-walk proof.

### Section 13.4: Primitive strictness and nonprimitive ties

The rho-local-ladder work showed that primitive rows are much cleaner than nonprimitive rows. Primitive rows have strict ceiling/floor separation. Nonprimitive rows allow resonant zero returns, which create equality obstructions and repeated-mechanical quotient structure.

The current Layer 2 data shows the same phenomenon. The row `(485,305)` has

\[
\gcd(485,305)=5
\]

and produces exact repeated minima rather than negative gaps:

\[
G_t=0
\]

at periodic offsets.

Therefore the Layer 2 strategy should split conceptually:

\[
\text{primitive row}
\Rightarrow
G_t>0
\qquad
0<t<m,
\]

while

\[
\text{imprimitive / repeated skeleton}
\Rightarrow
G_t=0
\text{ at periodic offsets, but still }G_t\ge0.
\]

For now, nonprimitivity can be left aside. The main proof should first target primitive strictness.

### Section 13.5: Zero-return obstruction and current tie obstruction

In the rho-local-ladder work, the nonprimitive obstruction was encoded by the profile

\[
\Delta_t=P_q(t)-P_r(t).
\]

The key weighted identity was

\[
A_q-2A_r
=
\sum_{t=1}^{u-1}
W_t(2^{\Delta_t}-2).
\]

Terms with

\[
\Delta_t=0
\]

were losses, terms with

\[
\Delta_t=1
\]

were neutral, and terms with

\[
\Delta_t\ge2
\]

were surplus.

A crucial lesson was that local charging fails. Zero-return losses cannot always be paid by nearby surplus. The right object is a global zero-return chain / normalized tail maximum principle.

The current Layer 2 analog is:

\[
G_t=\phi_{i_h+t}-\phi_{i_h}.
\]

Interior equalities

\[
G_t=0
\]

are the current version of zero returns. They should be treated as rigidity / periodicity phenomena, not as failures of the main inequality.

Thus the rho-local-ladder lesson is:

\[
\text{do not prove Layer 2 by purely local charging of every interval}.
\]

Instead, prove a global cyclic excursion theorem, with equality forcing repeated/mechanical structure.

### Section 13.6: Normalized tail maximum-principle analogy

The rho-local-ladder work eventually introduced normalized zero-tail heights

\[
x_a=\frac{T_a}{W_a}
\]

at zero returns. Consecutive zero returns obeyed an affine recurrence

\[
\alpha_{a,b}x_b-x_a=(\lambda-1)e_{a,b}.
\]

This was the clean balance law behind the global zero-return chain.

The current Layer 2 recurrence is already affine:

\[
\phi_{i+1}=\Gamma_i\phi_i+H_i.
\]

For a complement interval \(t\to0\), with multiplier/source

\[
B_t,\qquad T_t,
\]

we have

\[
G_t=
\frac{(1-B_t)\phi_0-T_t}{B_t}.
\]

Thus

\[
G_t\ge0
\iff
\frac{T_t}{1-B_t}\le\phi_0.
\]

This suggests the current normalized-tail object should be

\[
X_t:=\frac{T_t}{1-B_t}.
\]

Then the reflected-minimizer theorem becomes

\[
X_t\le\phi_0
\qquad
0<t<m.
\]

This mirrors the rho-local-ladder maximum-principle formulation: bad profiles should produce a normalized-tail maximum, and the affine recurrence should force either a contradiction or rigid periodic equality.

### Section 13.7: Importable proof architecture

The rho-local-ladder work suggests the following Layer 2 proof architecture.

1. **Centered-walk / Christoffel root selection.**

   Identify the `A -> B` run skeleton

   \[
   (b_i,a_i)
   \]

   as a Sturmian / Christoffel object or a return-word skeleton of one.

2. **Extremal reflected cut.**

   Prove that \(\Chi_{\mathrm{rab}}\) selects the extremal conjugate cut for the weighted discrepancy walk

   \[
   W(t)=B(t)-\rho_*A(t).
   \]

3. **Multiplier extremality.**

   Prove

   \[
   W(t)>W(m)
   \qquad
   0<t<m,
   \]

   equivalently

   \[
   A_t>P
   \qquad
   0<t<m.
   \]

4. **Source dominance.**

   Use the same Sturmian forcing to prove

   \[
   G_t=S_t-(1-A_t)\phi_0\ge0.
   \]

5. **Maximum-principle / rigidity fallback.**

   If source dominance fails, pass to normalized complement-tail heights

   \[
   X_t=\frac{T_t}{1-B_t}
   \]

   and show a bad maximum propagates around the cycle unless the skeleton is mechanically repeated.

6. **Primitive strictness.**

   In primitive rows, repeated equality is impossible, so

   \[
   G_t>0
   \qquad
   0<t<m.
   \]

7. **Nonprimitive tie classification.**

   Later, classify equality

   \[
   G_t=0
   \]

   by repeated skeletons or periodic transported potentials.

### Section 13.8: Current hard target

The immediate hard target is not another diagnostic. It is the exact Sturmian identification of the run skeleton.

We need to prove one of the following structural statements:

\[
(b_i,a_i)
=
\text{run-length coding of a Christoffel word},
\]

or

\[
(b_i,a_i)
=
\text{return-word skeleton of a Sturmian rotation}.
\]

Once this is established, the reflected boundary \(\Chi_{\mathrm{rab}}\) should be shown to choose the extremal conjugate root.

Then the first theorem-facing consequence is:

\[
W(t)>W(m)
\qquad
0<t<m.
\]

This is the Layer 2 analog of the rho-local-ladder centered-walk endpoint proof.

### Section 13.9: Why this is the right direction

The rho-local-ladder work shows that the AB/mechanical machinery is not incidental. It already produced the correct meta-structure:

\[
\text{centered walk}
\Rightarrow
\text{mechanical endpoint}
\Rightarrow
\text{primitive strictness}
\Rightarrow
\text{zero-return rigidity in nonprimitive rows}.
\]

The current Layer 2 problem has the same shape after compression:

\[
\text{run skeleton}
\Rightarrow
\text{reflected extremal cut}
\Rightarrow
\text{cyclic affine profile minimum}
\Rightarrow
\text{primitive strictness plus repeated ties}.
\]

Thus the proof should now deliberately reuse the rho-local-ladder strategy, replacing the old gap-necklace objects by the current run-cocycle objects:

\[
g_i
\quad\leadsto\quad
(b_i,a_i),
\]

\[
S_k
\quad\leadsto\quad
W(t)=B(t)-\rho_*A(t),
\]

\[
A_q-2A_r
\quad\leadsto\quad
G_t=\phi_{i_h+t}-\phi_{i_h},
\]

\[
\Delta_t\text{ zero returns}
\quad\leadsto\quad
G_t=0\text{ tie returns},
\]

\[
\text{normalized zero-tail height}
\quad\leadsto\quad
X_t=\frac{T_t}{1-B_t}.
\]

### Section 13.10: Working conclusion

The updated strategy is:

\[
\boxed{
\text{Use rho-local-ladder AB mechanics as the proof template for Layer 2.}
}
\]

The next real mathematical step is:

\[
\boxed{
\text{Identify the Sturmian / Christoffel structure of the }A\to B\text{ run skeleton and prove that }\Chi_{\mathrm{rab}}\text{ selects its extremal conjugate.}
}
\]

After that, the expected path is:

\[
\text{extremal conjugate}
\Rightarrow
A_t>P
\Rightarrow
\text{source dominance or maximum-principle rigidity}
\Rightarrow
G_t\ge0
\Rightarrow
r_\Delta=q_h=p+\Chi_{\mathrm{rab}}-h.
\]

This reconnects the current run-cocycle theorem to the original Section 1--2 reflected minimizer program.

## Section 14: 2026-07-05 — Checkpoint: AB Christoffel proof outline from Layer 1 support gaps

### Section 14.1: Purpose

This checkpoint records the compact proof outline for deriving the AB Christoffel condition from the Layer 1 support-gap machinery.

The goal is to prove the first structural input needed for the current Layer 2 Sturmian forcing program:

\[
\text{Layer 1 support-gap mechanics}
\Rightarrow
\text{AB block word is balanced / Christoffel}.
\]

Once this is proved, the next target becomes the induced `A -> B` run skeleton and the reflected extremal cut.

### Section 14.2: Layer 1 support-gap object

Layer 1 uses the support positions

\[
q_j=\left\lfloor\frac{jn}{u}\right\rfloor
\]

and support gaps

\[
g_j=q_{j+1}-q_j.
\]

In the theorem-scope near-\(\log_2 3\) regime,

\[
1<\frac nu<2,
\]

so

\[
g_j\in\{1,2\}.
\]

In the narrower AB regime relevant here, the support gap word has isolated \(1\)'s. Thus every \(1\) is followed by a \(2\), giving the unique grouping

\[
2\mapsto A,
\qquad
1,2\mapsto B.
\]

This is the core AB encoding.

### Section 14.3: AB block counts

Let

\[
N_A=\#A,
\qquad
N_B=\#B.
\]

Since each \(B\) contains exactly one support gap \(1\),

\[
N_B=\#\{j:g_j=1\}.
\]

Layer 1 count identities give

\[
\#\{g_j=1\}=2u-n,
\]

and

\[
\#\{g_j=2\}=n-u.
\]

Each AB block ends in a \(2\), so

\[
N_A+N_B=\#\{g_j=2\}=n-u.
\]

Therefore

\[
N_B=2u-n,
\]

and

\[
N_A=(n-u)-(2u-n)=2n-3u.
\]

The AB block word has length

\[
N=N_A+N_B=n-u,
\]

and \(B\)-slope

\[
\theta_{AB}
=
\frac{N_B}{N}
=
\frac{2u-n}{n-u}.
\]

### Section 14.4: Christoffel condition

The AB block word is balanced / Christoffel as a cyclic necklace iff every cyclic AB block interval \(I\) satisfies

\[
\#_B(I)
\in
\left\{
\left\lfloor \theta_{AB}|I|\right\rfloor,
\left\lceil \theta_{AB}|I|\right\rceil
\right\}.
\]

Equivalently,

\[
\left|
\#_B(I)-\theta_{AB}|I|
\right|<1.
\]

With

\[
\theta_{AB}=\frac{2u-n}{n-u},
\]

this becomes

\[
\boxed{
\#_B(I)
\in
\left\{
\left\lfloor
\frac{2u-n}{n-u}|I|
\right\rfloor,
\left\lceil
\frac{2u-n}{n-u}|I|
\right\rceil
\right\}.
}
\]

This is the exact AB Christoffel condition to prove.

### Section 14.5: Binary excess support-gap word

Define

\[
e_j:=2-g_j.
\]

Then

\[
e_j=
\begin{cases}
1,&g_j=1,\\
0,&g_j=2.
\end{cases}
\]

Thus \(e_j=1\) marks the first gap in a \(B\)-block, while \(e_j=0\) marks a terminal \(2\)-gap.

Because the Layer 1 support gap word is mechanical/Sturmian, the binary excess word \(e_j\) is also mechanical, with one-count

\[
\sum_j e_j=2u-n.
\]

The AB word is the first-return grouping of this mechanical gap word by

\[
0\mapsto A,
\qquad
1,0\mapsto B.
\]

Equivalently,

\[
2\mapsto A,
\qquad
1,2\mapsto B.
\]

### Section 14.6: Proof of AB balance from support-gap balance

Assume the support-gap word is balanced. For any interval of \(k\) consecutive support gaps,

\[
\sum g_j
\in
\left\{
\left\lfloor k\frac{n}{u}\right\rfloor,
\left\lceil k\frac{n}{u}\right\rceil
\right\}
\]

in the appropriate cyclic/mechanical sense.

In the AB grouping, block intervals correspond to intervals of terminal \(2\)-gaps, with each \(B\) represented by an extra preceding \(1\)-gap. Therefore counting \(B\)'s in an AB interval is the same as counting \(1\)-gaps, equivalently summing \(e_j\), over the corresponding induced interval.

Since \(e_j\) is mechanical with density

\[
\frac{2u-n}{n-u},
\]

every induced AB block interval \(I\) satisfies

\[
\#_B(I)
\in
\left\{
\left\lfloor
\frac{2u-n}{n-u}|I|
\right\rfloor,
\left\lceil
\frac{2u-n}{n-u}|I|
\right\rceil
\right\}.
\]

Thus the AB block word is balanced.

If additionally

\[
\gcd(2u-n,n-u)=1,
\]

then the AB balanced necklace is primitive, hence a Christoffel necklace.

### Section 14.7: Rotation / return-word formulation

The same proof can be phrased dynamically.

Let

\[
r=\frac nu.
\]

The support gap word

\[
g_j=q_{j+1}-q_j
\]

is a coding of the rotation by \(r\) modulo \(1\). In the AB regime, the symbols \(1\) are isolated. Therefore the first-return map to the terminal \(2\)-gap cylinder has two return words:

\[
2,
\qquad
1,2.
\]

These are exactly

\[
A,
\qquad
B.
\]

A first-return map of a Sturmian rotation to an interval is again a rotation coding. Therefore the induced AB word is again Sturmian/mechanical. In finite rational form, this gives a balanced necklace, and in primitive form a Christoffel necklace.

This gives the conceptual bridge:

\[
\text{Layer 1 mechanical support gaps}
\Rightarrow
\text{AB first-return coding}
\Rightarrow
\text{AB Christoffel necklace}.
\]

### Section 14.8: Theorem-facing statement

**AB Christoffel Lemma.**  
Let \(q_j=\lfloor jn/u\rfloor\) and \(g_j=q_{j+1}-q_j\) be the Layer 1 support-gap word. Assume the theorem-scope AB regime in which

\[
g_j\in\{1,2\}
\]

and every \(1\)-gap is followed by a \(2\)-gap. Group the support gaps by

\[
2\mapsto A,
\qquad
1,2\mapsto B.
\]

Then the resulting AB block word has

\[
N_A=2n-3u,
\qquad
N_B=2u-n,
\]

and is balanced over \(\{A,B\}\). Hence every cyclic AB block interval \(I\) satisfies

\[
\#_B(I)
\in
\left\{
\left\lfloor
\frac{2u-n}{n-u}|I|
\right\rfloor,
\left\lceil
\frac{2u-n}{n-u}|I|
\right\rceil
\right\}.
\]

If

\[
\gcd(2u-n,n-u)=1,
\]

then the AB block necklace is primitive Christoffel.

### Section 14.9: Consequence for Layer 2

This proves the first structural step needed in the current Layer 2 proof stack:

\[
\boxed{
\text{AB word is Christoffel}.
}
\]

The next structural target is the induced run skeleton

\[
B^{b_i}A^{a_i}.
\]

Since the AB word is Christoffel, the `A -> B` transition skeleton is an induced return system on the \(A|B\) cylinder. Thus the run-pair sequence

\[
(b_i,a_i)
\]

should inherit Sturmian / Christoffel balance as a return-word skeleton.

This is the bridge to the current multiplier walk

\[
W(t)=B(t)-\rho_*A(t),
\qquad
\rho_*=\frac{\log(4/3)}{\log(9/8)}.
\]

The next theorem target becomes:

\[
\boxed{
\text{AB Christoffel}
\Rightarrow
\text{the }A\to B\text{ run skeleton is induced Sturmian and }\Chi_{\mathrm{rab}}\text{ selects its extremal conjugate}.
}
\]

Then one aims to prove

\[
W(t)>W(m)
\qquad
0<t<m,
\]

equivalently

\[
A_t>P
\qquad
0<t<m.
\]

### Section 14.10: Working conclusion

The Layer 1 support-gap document supplies the missing narrow-gap premise. The support gaps are already in the alphabet

\[
\{1,2\}
\]

with the exact counts needed for AB structure.

Thus the first proof bridge is now:

\[
\text{Layer 1 support-gap balance}
\Rightarrow
\text{AB Christoffel condition}.
\]

The next hard step is no longer to prove the AB word is balanced from scratch, but to push one level deeper:

\[
\boxed{
\text{AB Christoffel word}
\Rightarrow
A\to B\text{ run skeleton is an induced Sturmian object with the reflected cut as extremal conjugate}.
}
\]

## Section 15: 2026-07-05 — Checkpoint: weak-link targeting and adversarial lemma search

### Section 15.1: Current proof posture

The proof stack has now localized the main uncertainty. Earlier reductions have compressed the Section 1--2 reflected-minimizer target

\[
x_{s_h}^\Delta\le x_s^\Delta\qquad\forall s
\]

to the run-skeleton excursion theorem

\[
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0
\qquad
1\le t\le m-1.
\]

The remaining proof route is expected to use Sturmian / Christoffel forcing on the `A -> B` run skeleton

\[
B^{b_i}A^{a_i}.
\]

The first structural bridge,

\[
\text{Layer 1 support-gap mechanics}
\Rightarrow
\text{AB block word is Christoffel},
\]

looks strong and close to formal once endpoint conventions and the isolated-gap hypothesis are written cleanly.

The weakest link is the next bridge:

\[
\boxed{
\text{AB Christoffel word}
\Rightarrow
A\to B\text{ run skeleton has the induced Sturmian structure needed for }W(t)>W(m).
}
\]

This is the first place where the current proof strategy could genuinely fail.

### Section 15.2: Weakest-link lemma

Let the AB block word be Christoffel with counts

\[
N_A=2n-3u,
\qquad
N_B=2u-n.
\]

Write its `A -> B` transition run skeleton as

\[
B^{b_0}A^{a_0}
B^{b_1}A^{a_1}
\cdots
B^{b_{m-1}}A^{a_{m-1}}.
\]

Let \(i_h\) be the reflected `A -> B` cut determined by \(\Chi_{\mathrm{rab}}\). Define

\[
A(t):=\sum_{i=0}^{t-1}a_i,
\qquad
B(t):=\sum_{i=0}^{t-1}b_i,
\]

and

\[
W(t):=B(t)-\rho_*A(t),
\qquad
\rho_*=\frac{\log(4/3)}{\log(9/8)}.
\]

The weak-link target is

\[
\boxed{
W(t)>W(m)
\qquad
0<t<m.
}
\]

Equivalently, in multiplier form,

\[
\boxed{
A_t>P
\qquad
0<t<m.
}
\]

This is the first serious falsifiable lemma.

### Section 15.3: Why this is the weakest link

The statement is stronger than ordinary balance. It requires all of the following:

1. the `A -> B` run skeleton is an induced Sturmian / return-word system;
2. the reflected cut \(\Chi_{\mathrm{rab}}\) selects the correct extremal conjugate;
3. the critical slope

   \[
   \rho_*=\frac{\log(4/3)}{\log(9/8)}
   \]

   lies in the correct separating interval for the induced skeleton;
4. the resulting centered walk has the endpoint property

   \[
   W(t)>W(m)
   \qquad
   0<t<m.
   \]

If this fails, the multiplier-first route needs to be revised and the proof must use the full affine source structure earlier.

### Section 15.4: Possible failure modes

**Failure mode 1: wrong reflected root.**

The AB word may be Christoffel, and the run skeleton may be induced Sturmian, but \(\Chi_{\mathrm{rab}}\) may identify only a local `A -> B` cylinder rather than the extremal weighted conjugate.

**Failure mode 2: wrong separating slope.**

The induced skeleton may be Sturmian with its own natural slope \(\theta\), but the required slope

\[
\rho_*
\]

may not lie in the Christoffel separating interval that gives the endpoint inequality.

**Failure mode 3: multiplier extremality false but source dominance true.**

It may happen that some proper intervals satisfy

\[
A_t\le P,
\]

while the transported source still gives

\[
G_t\ge0.
\]

In that case, the proof should abandon a multiplier-first theorem and move directly to normalized complement source dominance.

### Section 15.5: Adversarial search objective

The next computational task should not be broad confirmation. It should be an adversarial search for counterexamples to the weak-link lemma.

For many primitive Christoffel AB words in the relevant slope range:

1. build the AB Christoffel necklace with counts \(N_A,N_B\);
2. build its `A -> B` transition run skeleton;
3. evaluate all possible `A -> B` roots, not only the observed reflected root;
4. compute

   \[
   W(t)=B(t)-\rho_*A(t)
   \]

   for every root and every proper \(t\);
5. record whether any root satisfies

   \[
   W(t)>W(m)
   \qquad
   0<t<m;
   \]

6. compare the successful root or roots with the local reflected `A -> B` boundary class.

This can reveal whether the endpoint property is intrinsic to the Christoffel run skeleton or depends on extra parent-anchor/reflection structure.

### Section 15.6: Details to extract

For each tested AB Christoffel word, record:

- \(N_A,N_B,N=N_A+N_B\);
- \(\gcd(N_A,N_B)\);
- AB slope \(N_B/N\);
- run-pair sequence \((b_i,a_i)\);
- number of `A -> B` cuts \(m\);
- total run sums

  \[
  A_m=\sum_i a_i=N_A,
  \qquad
  B_m=\sum_i b_i=N_B;
  \]

- global run ratio

  \[
  \rho_{\mathrm{run}}=\frac{B_m}{A_m};
  \]

- critical slope

  \[
  \rho_*=\frac{\log(4/3)}{\log(9/8)};
  \]

- whether

  \[
  \rho_{\mathrm{run}}<\rho_*
  \]

  holds;
- for each root, minimum value of

  \[
  W(t)-W(m)
  \]

  over \(0<t<m\);
- roots satisfying strict endpoint positivity;
- roots producing equality;
- roots failing endpoint positivity;
- relation between successful roots and local `A -> B` cylinders.

### Section 15.7: Expected outcomes

If every relevant primitive AB Christoffel word has a unique or small set of roots satisfying

\[
W(t)>W(m),
\]

then the next theorem is to identify \(\Chi_{\mathrm{rab}}\) with one of these extremal roots.

If no root satisfies the endpoint property for some primitive Christoffel word, then the multiplier-extremal lemma is false as stated, and source dominance must be proved without relying on

\[
A_t>P.
\]

If endpoint roots exist only under additional slope constraints, then the proof needs a slope-bracketing lemma:

\[
\rho_{\mathrm{run}}<\rho_*<\rho_{\mathrm{next}}.
\]

### Section 15.8: Working conclusion

The next best move is to attack the easiest-to-falsify structural bridge:

\[
\boxed{
\text{AB Christoffel}
\Rightarrow
\text{induced }A\to B\text{ run skeleton has a root with }W(t)>W(m).
}
\]

This adversarial search can quickly clarify whether the current Sturmian route is structurally sound, whether \(\Chi_{\mathrm{rab}}\) must be strengthened to an extremal-root definition, or whether the proof must bypass multiplier extremality and use the full affine source theorem directly.

## Section 16: 2026-07-05 — Checkpoint: endpoint roots are global centered-walk objects

### Section 16.1: Weak-link result

The adversarial pass did not break the endpoint-root existence lemma.

For primitive AB Christoffel words near the critical ratio, every tested word had at least one `A -> B` root satisfying

\[
W(t)>W(m)
\qquad
0<t<m.
\]

However, not every `A -> B` root works. Near the critical slope, successful roots become sparse. Thus the correct theorem is not local eligibility but membership in a global endpoint-root set.

### Section 16.2: No finite local-cylinder criterion

Successful roots are enriched for specific local AB windows, but no fixed finite local cylinder characterizes success. Even the dominant success windows also have failures.

Therefore `Chi_rab` should not be defined by a longer fixed local word. The reflected root must be characterized by parent-anchor/reflection geometry and then proved to lie in the global endpoint-root set.

### Section 16.3: Endpoint-root set

Define

\[
E_{\rho_*}
:=
\{i:\ W_i(t)>W_i(m)\text{ for all }0<t<m\},
\]

where

\[
W_i(t)=B_i(t)-\rho_*A_i(t),
\qquad
\rho_*=\frac{\log(4/3)}{\log(9/8)}.
\]

The current evidence supports the pure Christoffel statement

\[
\boxed{
\text{primitive AB Christoffel and }\rho_{\mathrm{run}}<\rho_*
\Rightarrow
E_{\rho_*}\ne\emptyset.
}
\]

The Layer 2-specific theorem is

\[
\boxed{
i_h\in E_{\rho_*}.
}
\]

### Section 16.4: Centered-walk characterization

Let

\[
C_0=0,
\qquad
C_{j+1}=C_j+b_j-\rho_*a_j.
\]

For a root \(i\), endpoint success is equivalent to

\[
C_{i+m}<C_{i+t}
\qquad
0<t<m.
\]

Thus successful roots are record/endpoint cuts of the lifted centered walk, not local-cylinder classes.

### Section 16.5: Revised theorem stack

1. Prove AB Christoffel from Layer 1 support gaps.
2. Prove \(E_{\rho_*}\ne\emptyset\) for primitive AB Christoffel words with \(\rho_{\mathrm{run}}<\rho_*\).
3. Characterize \(E_{\rho_*}\) as a global centered-walk record set.
4. Prove the reflected parent-anchor cut satisfies \(i_h\in E_{\rho_*}\).
5. Use \(i_h\in E_{\rho_*}\) to get multiplier extremality:

   \[
   A_t>P
   \qquad
   0<t<m.
   \]

6. Then prove source dominance:

   \[
   G_t\ge0.
   \]

### Section 16.6: Working conclusion

The weak link did not fail; it clarified. The proof should now avoid searching for a magic local cylinder and instead use the global centered-walk record structure:

\[
\boxed{
\text{AB Christoffel}
\Rightarrow
E_{\rho_*}\ne\emptyset,
\qquad
\text{reflected geometry}
\Rightarrow
i_h\in E_{\rho_*}.
}
\]

## Section 17: 2026-07-05 — Checkpoint: binary run-skeleton reduction

### Section 17.1: Algebraic target

While endpoint-root diagnostics run, the clean algebraic push is to simplify the `A -> B` run skeleton.

From AB Christoffel structure, write the transition skeleton as

\[
B^{b_i}A^{a_i}.
\]

In the theorem slope window, this should collapse to

\[
\boxed{
B^{b_i}A^{a_i}=B^{2+c_i}A,
\qquad c_i\in\{0,1\}.
}
\]

Thus the general run-pair sequence \((b_i,a_i)\) becomes a binary word \(c_i\).

### Section 17.2: Isolated \(A\)-runs

The AB word has counts

\[
N_A=2n-3u,
\qquad
N_B=2u-n,
\qquad
N=N_A+N_B=n-u.
\]

The \(B\)-density is

\[
\theta_B=\frac{N_B}{N}
=
\frac{2u-n}{n-u}.
\]

If

\[
\theta_B>\frac12,
\]

then balance forbids adjacent \(A\)'s. This condition is

\[
\frac{2u-n}{n-u}>\frac12
\iff
5u>3n
\iff
\frac nu<\frac53.
\]

Hence in the relevant window,

\[
\boxed{a_i=1\quad\forall i.}
\]

### Section 17.3: \(B\)-runs have length \(2\) or \(3\)

The average \(B\)-run length is

\[
\bar b=\frac{N_B}{N_A}
=
\frac{2u-n}{2n-3u}.
\]

The inequalities

\[
2<\bar b<3
\]

are equivalent to

\[
\frac nu<\frac85
\]

and

\[
\frac nu>\frac{11}{7}.
\]

Thus in the theorem window

\[
\frac{11}{7}<\frac nu<\frac85,
\]

balancedness gives

\[
\boxed{b_i\in\{2,3\}.}
\]

Define

\[
c_i:=b_i-2\in\{0,1\}.
\]

### Section 17.4: Binary skeleton counts

The number of run pairs is

\[
m=N_A=2n-3u.
\]

Since

\[
N_B=\sum_i b_i
=
\sum_i(2+c_i)
=
2m+\sum_i c_i,
\]

we get

\[
\sum_i c_i
=
N_B-2N_A
=
(2u-n)-2(2n-3u)
=
8u-5n.
\]

Therefore the induced binary run skeleton has length

\[
\boxed{m=2n-3u}
\]

and one-count

\[
\boxed{M=8u-5n.}
\]

So the run skeleton becomes

\[
\boxed{
B^{2+c_i}A,
\qquad
c_i\in\{0,1\},
\qquad
|c|=2n-3u,
\qquad
\#1(c)=8u-5n.
}
\]

### Section 17.5: Multiplier walk in binary form

Since

\[
a_i=1,
\qquad
b_i=2+c_i,
\]

the run multiplier is

\[
\Gamma_i
=
\left(\frac34\right)
\left(\frac98\right)^{2+c_i}.
\]

Let

\[
C(t):=\sum_{i=0}^{t-1}c_i.
\]

Then

\[
L_t
=
t\log\left(\frac34\left(\frac98\right)^2\right)
+
C(t)\log\frac98.
\]

Equivalently, with

\[
\rho_*=\frac{\log(4/3)}{\log(9/8)},
\qquad
\lambda_*:=\rho_*-2,
\]

the previous walk

\[
W(t)=B(t)-\rho_*A(t)
\]

becomes

\[
\boxed{
W(t)=C(t)-\lambda_*t.
}
\]

Thus the multiplier-extremal condition becomes

\[
\boxed{
C(t)-\lambda_*t
>
C(m)-\lambda_*m
\qquad
0<t<m.
}
\]

### Section 17.6: New structural lemma target

The next algebraic lemma is:

\[
\boxed{
\text{AB Christoffel}
\Rightarrow
a_i=1,\quad b_i=2+c_i,\quad c_i\text{ is a balanced / Christoffel binary skeleton}.
}
\]

with

\[
|c|=2n-3u,
\qquad
\#1(c)=8u-5n.
\]

This reduces the endpoint-root problem from a general run-pair system to a one-dimensional Christoffel centered-walk problem for

\[
C(t)-\lambda_*t.
\]

### Section 17.7: Working conclusion

The immediate proof push is no longer the full source inequality. First prove the binary run-skeleton reduction:

\[
B^{b_i}A^{a_i}
\quad\leadsto\quad
B^{2+c_i}A.
\]

Then the multiplier-extremal theorem becomes the standard endpoint-record statement for the binary centered walk

\[
C(t)-\lambda_*t.
\]