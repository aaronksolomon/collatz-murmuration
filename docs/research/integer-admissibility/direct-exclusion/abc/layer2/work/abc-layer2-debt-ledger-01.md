# ABC Layer 2 — Theory Debt Ledger v2

Date: 2026-07-06

This ledger organizes the remaining Layer 2 discovery work after the
endpoint-root formalization.  It is not a formal proof document.  It is a
theory-facing ledger: stable debt definitions are collected first, and
subsequent theory-agent contributions are appended as numbered entries tagged
by debt.

Canonical formal documents currently available:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.
- **IAP-L1-FP** — ABC Layer 1 Formal Proof.
- **IAP-L2-FP** — ABC Layer 2 Formal Proof Draft.
- **IAP-ABM-FP** — AB Minimax Formal Proof, named dependency pending
  expansion.
- **IAP-CB-FP** — ABC Cycle-Bound Formal Proof, named dependency pending
  expansion.

Do not use this ledger as a formal proof source.  Promote settled results from
this ledger into a canonically named formal proof document.

## Ledger Append Rules

Future theory-agent contributions should be appended as:

```text
### Entry N — Short Title

Date: YYYY-MM-DD
Pertains to: Debt 1 / Debt 2 / Debt 3 / multiple

...
```

Each entry should state whether it:

1. closes a debt or subdebt;
2. reduces a debt to a smaller named inequality;
3. finds a missing hypothesis or counterexample;
4. requests compute support with explicit fields.

================================================================================

## Stable Debt Register

### Closure Boundary

The endpoint-root / multiplier-extremal branch is treated as closed for
current theory work:

```text
Layer 1 rooted AB handoff
+ balanced binary run skeleton
+ Lemma N row upper-approximant exclusion
+ Lemma P parent-anchor top-cut congruence
=> reflected cut is the unique affine-barrier cut
=> reflected cut has positive suffix clearance
=> reflected cut is an endpoint root.
```

In **IAP-L2-FP**, this is L2-F15 through L2-F23.

Do not reopen broad L2-R28 endpoint-root existence or membership unless a
specific error is found in Lemma N, Lemma P, or the affine-barrier chain.

The remaining discovery work starts after endpoint-root membership.  The
endpoint-root theorem supplies

```math
A_t>P_{\mathrm{cyc}}
\qquad(1\le t<m),
```

but that multiplier inequality does not by itself prove the full reflected
run-minimum theorem

```math
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0.
```

---
### Debt 1 — CG-5 Source Dominance and Tie Classification

Root the run recurrence at the reflected cut $i_h$:

```math
\phi_t=A_t\phi_0+S_t,
\qquad
G_t=S_t-(1-A_t)\phi_0=\phi_t-\phi_0.
```

Target:

```math
\boxed{
G_t\ge0
\qquad
1\le t<m.
}
```

Expected refinement:

```math
G_t>0
```

for primitive skeletons, with equality only at proper periods in imprimitive /
repeated skeletons.

Already available from **IAP-L2-FP**:

1. the run recurrence;
2. the identity $G_t=\phi_t-\phi_0$;
3. the implication $G_t\ge0\Rightarrow A_t>P_{\mathrm{cyc}}$;
4. endpoint-root membership, hence $A_t>P_{\mathrm{cyc}}$ for every proper
   interval from the reflected cut.

Useful equivalent forms:

```math
\phi_0=B_t\phi_t+T_t,
\qquad
A_tB_t=P_{\mathrm{cyc}},
\qquad
T_t>0,
```

so

```math
G_t\ge0
\iff
T_t\le(1-B_t)\phi_0.
```

Forward-source form:

```math
G_t=S_t-(1-A_t)\phi_0.
```

---

### Debt 2 — Leg B Transport Closure for $\Psi_\Delta<0$

The exact clearance decomposition gives

```math
\Psi_\Delta=\Psi_0-\mathcal C_\Delta.
```

Thus positive-defect channel closure is equivalent to

```math
\boxed{
\mathcal C_\Delta>\Psi_0.
}
```

For a reflected witness $s_h$, the useful sufficient inequality is

```math
\boxed{
z_2-\mu_\Delta z_{s_h}
+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
}
```

where

```math
T_{\mathrm{drift}}
=
(\chi_\Delta-\chi_0)
-(\mu_\Delta-\mu_0)m_A^0.
```

Already available from **IAP-L2-FP**:

1. exact clearance decomposition;
2. tropical minimum response;
3. reflected-witness sufficient inequality;
4. transport cocycle expression for $T_{\mathrm{drift}}$;
5. two-arc Green kernel for $z_2-\mu_\Delta z_{s_h}$.

The lower-bound problem is:

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta
```

must dominate

```math
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}.
```

Drift is finite and segment-local:

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi(v^\Delta)}
-
\left(
\frac{2^P}{\Pi(v^\Delta)}
-
\frac{2^P}{\Pi(v^0)}
+\epsilon_\Delta-\epsilon_0
\right)m_A^0.
```

If $\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$, this simplifies to

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi_*}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

---

### Debt 3 — Determinant-One Baseline Channel Opening

For determinant-one baseline rows, prove

```math
\boxed{
\Psi_0\le0.
}
```

This is the baseline channel-opening inequality, separate from positive-defect
Leg B closure.

Already available from **IAP-L1-FP**:

1. determinant-one parent forcing;
2. active phase $p=P+2$;
3. anchor phase $t=2$;
4. parent-anchor factorization

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
   ```

Already available from **IAP-L2-FP**:

```math
\Psi_0
=
\left(\frac{2^P}{\Pi_*}+\epsilon_0\right)m_A^0
-x_2^0-\frac{C_*}{\Pi_*}.
```

Suggested target:

```math
\left(\frac{2^P}{\Pi_*}+\epsilon_0\right)m_A^0
\le
x_2^0+\frac{C_*}{\Pi_*}.
```

================================================================================

## Theory Entries

### Entry 1 — Backward Product Closure Route

Date: 2026-07-06  
Pertains to: **Debt 1**

Debt 1 appears reducible to a termwise backward-product comparison, using the
constant source in the collapsed run-pair recurrence.

In the Layer 2 window every run pair is

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\}.
```

Thus the collapsed run recurrence has

```math
\gamma_i=
\left(\frac34\right)\left(\frac98\right)^{2+c_i},
\qquad
h_i=\frac32.
```

Put

```math
r=\frac98,
\qquad
\gamma_i=\gamma_0r^{c_i},
\qquad
\gamma_0=\frac{243}{256}=r^{-\lambda_*}.
```

For a cut $i$, define the backward length-$L$ product

```math
\Pi_i(L)=\prod_{s=1}^{L}\gamma_{i-s}.
```

If $N_i(L)$ is the number of `1` bits in the backward interval $[i-L,i)$,
then

```math
\Pi_i(L)=r^{N_i(L)-\lambda_*L}.
```

The cyclic fixed point satisfies

```math
\phi_i=
\frac{3/2}{1-P_{\mathrm{cyc}}}
\sum_{L=0}^{m-1}\Pi_i(L),
\qquad
P_{\mathrm{cyc}}=r^{k-\lambda_*m}<1.
```

For the reflected cut $i_h$, the floor identity gives

```math
\lfloor\lambda_*L-\delta_*\rfloor=\lfloor\alpha L\rfloor.
```

The affine-barrier condition gives

```math
N_{i_h}(L)\le\lfloor\lambda_*L-\delta_*\rfloor,
```

while balancedness gives

```math
N_i(L)\ge\lfloor\alpha L\rfloor
\qquad\text{for every cut }i.
```

Hence

```math
N_{i_h}(L)=\lfloor\alpha L\rfloor,
\qquad
N_i(L)\ge N_{i_h}(L)
\qquad(1\le L<m).
```

Since $r>1$,

```math
\Pi_i(L)\ge\Pi_{i_h}(L)
\qquad(0\le L<m).
```

Therefore

```math
\phi_i\ge\phi_{i_h}
\qquad\text{for every cut }i.
```

Taking $i=i_h+t$ gives

```math
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0.
```

Strictness path:

1. In the primitive case, equality for a nonzero shift would force

   ```math
   N_i(L)=\lfloor\alpha L\rfloor
   \qquad(1\le L<m),
   ```

   so the shifted cut would have the same top mechanical coordinate as
   $i_h$, contradicting the singleton barrier.
2. In the imprimitive case, equality should occur exactly at period returns of
   the repeated skeleton.

Formal promotion status: the nonnegativity theorem has been promoted into
**IAP-L2-FP** as `L2-F24 — CG-5 Backward Product Source Dominance`.  The tie
classification remains a refinement.

---

### Entry 2 — Signed Source-Mass Reduction

Date: 2026-07-06  
Pertains to: **Debt 2**

Debt 2 should split into two separate estimates:

1. a Green-kernel signed source-mass lower bound;
2. a finite parent-anchor drift absorption bound.

The exact obstruction is already reduced to

```math
z_2-\mu_\Delta z_{s_h}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
```

The Green representation is

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta,
```

with

```math
K_h(k)=R^\Delta_{k+1\to2}
-\mu_\Delta R^\Delta_{k+1\to s_h}.
```

Let the cuts $2$ and $s_h$ split the cycle into arcs $I$ and $II$.  With

```math
R_h=R^\Delta_{2\to s_h},
\qquad
B_h=\mu_\Delta R_h,
```

the scalar contrasts are

```math
C_I=1-B_h,
\qquad
C_{II}=\mu_\Delta\left(\frac{A_\Delta}{B_h}-1\right).
```

The reflected endpoint-root input should be used to prove the exact good-sign
window

```math
A_\Delta<B_h<1.
```

Under this window,

```math
C_I>0,
\qquad
C_{II}<0.
```

A first possible sufficient condition is arc sign alignment:

```math
F_k^\Delta\ge0 \quad(k\in I),
\qquad
F_k^\Delta\le0 \quad(k\in II),
```

up to explicitly classified boundary atoms.  Since

```math
F_k^\Delta=(w_k^\Delta-w_k^0)\left(x_k^0+\frac12\right),
```

this would mean the positive-defect word inserts `1`-mass on the positive
kernel arc and removes `1`-mass on the negative kernel arc.

Define

```math
M_I=\sum_{k\in I}R^\Delta_{k+1\to2}F_k^\Delta\ge0,
```

and

```math
M_{II}^-=
\sum_{k\in II}R^\Delta_{k+1\to s_h}(-F_k^\Delta)\ge0.
```

Then the Green term becomes

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{(1-B_h)M_I
+\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)M_{II}^-}
{1-A_\Delta}.
```

Consequently

```math
z_2-\mu_\Delta z_{s_h}
\ge
\Lambda_h(M_I+M_{II}^-),
```

where

```math
\Lambda_h=
\frac{1}{1-A_\Delta}
\min\left\{
1-B_h,
\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)
\right\}.
```

This gives a clean formal target:

```math
\Lambda_h(M_I+M_{II}^-)
>
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}.
```

Suggested lemma package:

1. **Reflected Good-Sign Window:** $A_\Delta<B_h<1$.
2. **Arc Source Alignment:** symbolic forcing has the required signs on the
   two arcs, with boundary atoms listed explicitly.
3. **Source-Mass Dominance:** the signed source mass dominates
   $\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}$.
4. **Drift Absorption:** adverse drift is bounded by a proper fraction of the
   signed source mass plus finite small-row exceptions:

   ```math
   T_{\mathrm{drift}}
   \ge
   -\eta_{\mathrm{drift}}\Lambda_h(M_I+M_{II}^-)
   -E_{\mathrm{small}},
   \qquad
   0\le\eta_{\mathrm{drift}}<1.
   ```

Status: this does not close Debt 2, but narrows it.  The hard remaining step
is symbolic arc-alignment plus drift absorption.

---

### Entry 3 — Exchange / Majorization Route

Date: 2026-07-06  
Pertains to: **Debt 2**

The pointwise arc-alignment target in Entry 2 may be too strong.  The necessary
object is the weighted Green sum

```math
\sum_k K_h(k)F_k^\Delta.
```

Absorb amplitude into the effective kernel

```math
\widetilde K_h(k)=K_h(k)\left(x_k^0+\frac12\right).
```

Then

```math
\sum_k K_h(k)F_k^\Delta
=
\sum_k \widetilde K_h(k)(w_k^\Delta-w_k^0).
```

Debt 2 can therefore be reframed as a rearrangement / majorization problem:

```math
\sum_k \widetilde K_h(k)w_k^\Delta
>
\sum_k \widetilde K_h(k)w_k^0,
```

with finite boundary or periodic equality cases classified separately.

Proposed symbolic mechanism: an ordered exchange decomposition

```math
w^\Delta-w^0
=
\sum_\ell(\mathbf 1_{a_\ell}-\mathbf 1_{b_\ell}),
```

where each pair means that a `1` is transported from $b_\ell$ to $a_\ell$ in
the positive-defect word.  The Green gain is

```math
\sum_\ell
\left(\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)\right).
```

Target kernel-ordering lemma:

```math
\widetilde K_h(a_\ell)\ge\widetilde K_h(b_\ell),
```

with strict inequality for at least one exchange outside period-return or
boundary cases.

This should be proved using the mechanical/Sturmian order of the cyclic
skeleton.  The positive-defect word should differ from the determinant-one
baseline by a threshold shift in rotation coordinates; the symmetric
difference of the two threshold windows gives the ordered exchange pairs.

Drift should be handled by the same exchange decomposition:

```math
T_{\mathrm{drift}}
=
\sum_\ell
\left(\mathcal D(a_\ell)-\mathcal D(b_\ell)\right)
+E_\partial,
```

where $E_\partial$ contains only endpoint / finite boundary atoms.

Then prove blockwise domination:

```math
\sum_\ell
\left(\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)\right)
+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
```

Equivalently, prove drift absorption in exchange form:

```math
T_{\mathrm{drift}}
\ge
-\eta_{\mathrm{drift}}
\sum_\ell
\left(\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)\right)
-E_\partial,
\qquad
0\le\eta_{\mathrm{drift}}<1.
```

Preferred hard-point route:

1. **Exchange Decomposition:** construct ordered pairs $(a_\ell,b_\ell)$ from
   the mechanical threshold shift.
2. **Effective Kernel Monotonicity:** show
   $\widetilde K_h(a_\ell)\ge\widetilde K_h(b_\ell)$.
3. **Drift Exchange Form:** express $T_{\mathrm{drift}}$ over the same pairs
   plus finite boundary atoms.
4. **Green-Drift Domination:** show Green gain dominates adverse drift and
   the baseline threshold.

Status: this is the preferred route for Debt 2.  It weakens the possibly false
pointwise arc-sign target to the exact majorization inequality required by the
witness inequality.

---

### Entry 4 — Exact Parent-Cocycle Exchange Differential

Date: 2026-07-06  
Pertains to: **Debt 2**

The next algebraic target is the drift side of Entry 3.  The Green term is
linear in $w^\Delta-w^0$, but the parent cocycle

```math
C(v)=\sum_{i=0}^{P-1}v_i2^i3^{O_i^{\mathrm{after}}(v)}
```

is not pointwise-linear in the bits because the exponent
$O_i^{\mathrm{after}}(v)$ changes when a `1` crosses other `1`s.  However it
is exactly linear in the ordered one-position representation.

Let the one-positions of a parent segment $v$ be

```math
p_1<p_2<\cdots<p_u.
```

Then

```math
C(v)=\sum_{j=1}^{u}2^{p_j}3^{u-j}.
```

Consider one exchange: remove a `1` at $b=p_j$ and insert a `1` at an empty
site $a$.  The odd count $u$ is unchanged, so $\Pi(v)$ is unchanged.

#### Right-moving exchange

Assume

```math
b=p_j<a,
\qquad
p_q<a<p_{q+1}
```

with $q\ge j$ and the conventions $p_{u+1}=+\infty$.  Then the new ordered
positions shift $p_{j+1},\ldots,p_q$ one rank earlier and place $a$ at rank
$q$.  The exact cocycle increment is

```math
\Delta C_{b\to a}
=
C(v-e_b+e_a)-C(v)
=
-2^b3^{u-j}
+2\sum_{s=j+1}^{q}2^{p_s}3^{u-s}
+2^a3^{u-q}.
```

In particular,

```math
\Delta C_{b\to a}>0.
```

#### Left-moving exchange

Assume

```math
a<b=p_j,
\qquad
p_{q-1}<a<p_q
```

with $q\le j$ and the convention $p_0=-\infty$.  Then the new ordered
positions place $a$ at rank $q$ and shift $p_q,\ldots,p_{j-1}$ one rank later.
The exact cocycle increment is

```math
\Delta C_{b\to a}
=
2^a3^{u-q}
-2\sum_{s=q}^{j-1}2^{p_s}3^{u-s-1}
-2^b3^{u-j}.
```

In particular,

```math
\Delta C_{b\to a}<0.
```

Thus parent drift has a clean ordered-exchange form.  If the parent odd counts
agree, so $\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$, and

```math
w^\Delta-w^0=\sum_\ell(\mathbf 1_{a_\ell}-\mathbf 1_{b_\ell})
```

is realized by a noncrossing sequence of exchanges inside the parent segment,
then

```math
C(v^\Delta)-C(v^0)
=
\sum_\ell \Delta C_{b_\ell\to a_\ell},
```

where each $\Delta C_{b_\ell\to a_\ell}$ is computed relative to the current
intermediate ordered one-position list.

Consequently, in the equal-parent-multiplier case,

```math
T_{\mathrm{drift}}
=
\frac{1}{\Pi_*}
\sum_\ell \Delta C_{b_\ell\to a_\ell}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

This is the desired **Drift Exchange Form** from Entry 3, except for two
remaining bookkeeping issues:

1. choose the canonical noncrossing exchange sequence induced by the
   mechanical threshold shift;
2. express or bound the centered-gate term
   $(\epsilon_\Delta-\epsilon_0)m_A^0$ in the same exchange scale.

This suggests the next Debt 2 subtarget:

```math
\frac{1}{\Pi_*}
\sum_\ell [\Delta C_{b_\ell\to a_\ell}]_-
+(\epsilon_\Delta-\epsilon_0)_+m_A^0
\le
\eta_{\mathrm{drift}}
\sum_\ell
\left(\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)\right)
+E_\partial,
```

for some $0\le\eta_{\mathrm{drift}}<1$.

Interpretation: right-moving exchanges increase the parent cocycle and help
$T_{\mathrm{drift}}$; left-moving exchanges decrease the parent cocycle and
are the only adverse cocycle atoms that must be absorbed by Green gain.

Status: this entry does not close Debt 2, but it turns the drift side into an
exact exchange calculus.  The remaining algebraic task is now to align the
canonical mechanical exchanges with both the effective Green kernel ordering
and the parent-cocycle adverse-direction bound.


---

### Entry 5 — Effective-Kernel Transport Potential

Date: 2026-07-06  
Pertains to: **Debt 2**

Let

```math
Y_k^0=x_k^0+\frac12,
\qquad
\widetilde K_h(k)=K_h(k)Y_k^0.
```

With

```math
R_h=R^\Delta_{2\to s_h},
\qquad
B_h=\mu_\Delta R_h,
\qquad
A_\Delta<B_h<1,
```

the two-arc kernel factors as

```math
k\in I:
\qquad
\widetilde K_h(k)
=(1-B_h)R^\Delta_{k+1\to2}Y_k^0,
```

and

```math
k\in II:
\qquad
\widetilde K_h(k)
=-\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)
R^\Delta_{k+1\to s_h}Y_k^0.
```

Thus all nontrivial ordering is carried by the positive transport potentials

```math
U_2(k)=R^\Delta_{k+1\to2}Y_k^0,
\qquad
U_h(k)=R^\Delta_{k+1\to s_h}Y_k^0.
```

Exchange gain decomposes by arc membership:

```math
\widetilde K_h(a)-\widetilde K_h(b)
=
\begin{cases}
(1-B_h)(U_2(a)-U_2(b)), & a,b\in I,\\[2mm]
-\mu_\Delta(1-A_\Delta/B_h)(U_h(a)-U_h(b)), & a,b\in II,\\[2mm]
(1-B_h)U_2(a)+\mu_\Delta(1-A_\Delta/B_h)U_h(b), & a\in I,b\in II,\\[2mm]
-(1-B_h)U_2(b)-\mu_\Delta(1-A_\Delta/B_h)U_h(a), & a\in II,b\in I.
\end{cases}
```

Therefore cross-arc exchanges are automatically good in direction

```math
a\in I,
\qquad b\in II,
```

and automatically bad in the reverse direction.  Same-arc exchanges require
monotonicity of $U_2$ on $I$ and reverse monotonicity of $U_h$ on $II$.

Next target becomes purely ordered-symbolic:

```math
b_\ell\to a_\ell
\quad\Longrightarrow\quad
\begin{cases}
a_\ell\in I,
\ b_\ell\in II, & \text{cross-arc case},\\
U_2(a_\ell)\ge U_2(b_\ell), & a_\ell,b_\ell\in I,\\
U_h(a_\ell)\le U_h(b_\ell), & a_\ell,b_\ell\in II,
\end{cases}
```

with strictness outside period returns / boundary atoms.

This is sharper than Entry 3: the effective-kernel majorization is equivalent
to monotone transport in the scalar potentials $U_2,U_h$ plus exclusion of
reverse cross-arc exchanges.

Potential algebraic route: compute one-step ratios along an arc,

```math
\frac{U_r(k-1)}{U_r(k)}
=
\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0},
\qquad r\in\{2,s_h\},
```

or, equivalently using the baseline affine recurrence,

```math
Y_k^0=\gamma_k^0Y_{k-1}^0+\text{known constant shift}.
```

So monotonicity of $U_r$ reduces to a local comparison between
$\gamma_k^\Delta$ and the baseline height ratio $Y_k^0/Y_{k-1}^0$.

Status: Debt 2 is reduced further.  The next algebraic object is the monotone
ordering of $U_2$ and $U_h$ along the mechanical exchange order, plus proving
that the canonical exchange decomposition has no reverse cross-arc exchanges.

---

### Entry 6 — Local Ratio Residual for Transport Potentials

Date: 2026-07-06  
Pertains to: **Debt 2**

For either target cut $r\in\{2,s_h\}$, set

```math
U_r(k)=R^\Delta_{k+1\to r}Y_k^0,
\qquad
Y_k^0=x_k^0+\frac12.
```

One-step comparison along the oriented arc is exactly

```math
\frac{U_r(k-1)}{U_r(k)}
=\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0}.
```

Define the local transport residual

```math
\Omega_k
=\gamma_k^\Delta Y_{k-1}^0-Y_k^0.
```

Then

```math
U_r(k-1)\ge U_r(k)
\iff
\Omega_k\ge0,
```

and strictness is equivalent to $\Omega_k>0$.

Using the baseline affine recurrence

```math
Y_k^0=\gamma_k^0Y_{k-1}^0+\beta_k^0,
```

the residual is

```math
\Omega_k=(\gamma_k^\Delta-\gamma_k^0)Y_{k-1}^0-\beta_k^0.
```

Thus same-arc potential monotonicity reduces to a local multiplier-defect
threshold:

```math
\gamma_k^\Delta-\gamma_k^0
\ge
\frac{\beta_k^0}{Y_{k-1}^0}.
```

For collapsed AB run pairs, if

```math
\gamma_k^\Delta=\gamma_k^0 r^{d_k},
\qquad r=\frac98,
\qquad d_k\in\{-1,0,1\},
```

then

```math
\Omega_k=\gamma_k^0(r^{d_k}-1)Y_{k-1}^0-\beta_k^0.
```

Immediate consequence:

```math
d_k\le0\quad\Longrightarrow\quad \Omega_k<0
```

whenever $\beta_k^0>0$.  Hence increasing transport potential can only occur
at positive multiplier-defect sites $d_k=1$.

This converts Entry 5 into a symbolic placement requirement:

```math
\text{same-arc good exchanges must move toward sites following enough }d_k=1
\text{ residual steps.}
```

Equivalently, along each arc the profile $U_r$ is piecewise decreasing, with
upward jumps only across positive multiplier-defect atoms.  Majorization must
therefore pair removed `1`-mass to inserted `1`-mass across net-positive
residual blocks, not arbitrary same-arc order.

Suggested next object: decompose each arc into maximal residual-positive
transport blocks

```math
B=[a,b]
\quad\text{where}\quad
\sum_{k\in B}\log\left(\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0}\right)\ge0.
```

Then prove exchange monotonicity blockwise rather than pointwise:

```math
\sum_{a_\ell\in B}\widetilde K_h(a_\ell)
\ge
\sum_{b_\ell
earrow B}\widetilde K_h(b_\ell),
```

with boundary leakage absorbed into $E_\partial$.

Compute support, if needed: output per row/case the cyclic arrays

```text
k, c_k^0, c_k^Delta, d_k, gamma0, gammaDelta, Y0,
Omega_k, log_ratio_k, U_2(k), U_h(k), arc_label,
exchange_role ∈ {insert, remove, none}
```

and verify blockwise effective-kernel majorization plus drift residual bounds.

Status: pointwise monotonicity is likely too strong.  The better target is
blockwise residual-positive transport majorization.


---

### Entry 7 — Blockwise Residual Excursion Majorization

Date: 2026-07-06  
Pertains to: **Debt 2**

Define the local log-ratio

```math
\rho_k=\n\log\left(\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0}\right)
=
\log\frac{U_r(k-1)}{U_r(k)}.
```

For an oriented same-arc interval $J=[a,b]$, define the cumulative residual
potential

```math
L_J(t)=\sum_{k=a}^{t}\rho_k.
```

Then

```math
\log\frac{U_r(a-1)}{U_r(t)}=L_J(t).
```

Thus block monotonicity is exact:

```math
U_r(a-1)\ge U_r(t)
\iff
L_J(t)\ge0.
```

Define a residual-positive block as a maximal interval $B=[a,b]$ such that

```math
L_B(b)\ge0,
\qquad
L_B(t)>L_B(b)\text{ for no proper terminal subblock forcing a larger split.}
```

Equivalently, use the excursion decomposition of the walk $L$: positive blocks
are maximal excursions whose net log-ratio is nonnegative.  Inside such a
block,

```math
U_r(a-1)\ge U_r(b),
```

but pointwise monotonicity may fail.

For same-arc exchanges, replace pairwise ordering by block crossing:

```math
b_\ell<a_\ell\text{ crosses }B
\quad\Longrightarrow\quad
\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)
\ge0
```

provided the exchange enters the lower-potential side and exits the
higher-potential side of the residual-positive excursion, with the orientation
chosen according to Entry 5:

```math
I:\ U_2\text{ should increase along exchange direction},
\qquad
II:\ U_h\text{ should decrease along exchange direction}.
```

The blockwise target is therefore not

```math
\Omega_k\ge0\quad\text{pointwise},
```

but the cumulative inequality

```math
\sum_{k\in B}\rho_k\ge0
```

on every exchange-crossed block.

Using Entry 6,

```math
\rho_k
=
\log\left(\gamma_k^0r^{d_k}\frac{Y_{k-1}^0}{Y_k^0}\right)
=
\log\left(1+\frac{\Omega_k}{Y_k^0}\right).
```

Thus a block is residual-positive iff

```math
\prod_{k\in B}\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0}
\ge1.
```

Telescoping gives the key simplification:

```math
\prod_{k=a}^{b}\gamma_k^\Delta\frac{Y_{k-1}^0}{Y_k^0}
=
\left(\prod_{k=a}^{b}\gamma_k^\Delta\right)
\frac{Y_{a-1}^0}{Y_b^0}.
```

So residual block positivity is equivalent to

```math
\prod_{k=a}^{b}\gamma_k^\Delta
\ge
\frac{Y_b^0}{Y_{a-1}^0}.
```

For collapsed run-pairs,

```math
\prod_{k=a}^{b}\gamma_k^\Delta
=
\left(\gamma_0\right)^{|B|}r^{N_\Delta(B)}.
```

Hence the block condition becomes

```math
N_\Delta(B)-\lambda_*|B|
\ge
\log_r\frac{Y_b^0}{Y_{a-1}^0}.
```

This is the useful algebraic target: blockwise transport monotonicity reduces
to a suffix-count excess inequality against a baseline height ratio.

Suggested next lemma:

**Residual Block Count-Height Lemma.**  For every canonical exchange-crossed
same-arc block $B=[a,b]$,

```math
N_\Delta(B)-\lambda_*|B|
\ge
\log_r\frac{Y_b^0}{Y_{a-1}^0}.
```

If the right side is bounded above by the corresponding determinant-one
mechanical discrepancy, then this becomes a pure Sturmian discrepancy
statement.

Compute support, if needed: for each exchange-crossed block output

```text
arc, a, b, |B|, N_Delta(B), lambda_star*|B|,
log_r(Y_b^0/Y_{a-1}^0), residual_margin,
insert_count, remove_count, Green_gain, drift_loss
```


Status: blockwise residual majorization is now reduced to a concrete
count-height inequality.  The next algebraic task is to bound the baseline
height ratio $Y_b^0/Y_{a-1}^0$ by mechanical discrepancy data.


---

### Entry 8 — Height-Discrepancy Split for Residual Blocks

Date: 2026-07-06  
Pertains to: **Debt 2**

Target from Entry 7:

```math
N_\Delta(B)-\lambda_*|B|
\ge
\log_r\frac{Y_b^0}{Y_{a-1}^0}.
```

Set

```math
H_k=\log_r Y_k^0.
```

Using

```math
Y_k^0=\gamma_k^0Y_{k-1}^0+\beta_k^0,
\qquad
\gamma_k^0=r^{c_k^0-\lambda_*},
```

write

```math
H_k-H_{k-1}
=
(c_k^0-\lambda_*)+\sigma_k,
```

where

```math
\sigma_k
=
\log_r\left(1+\frac{\beta_k^0}{\gamma_k^0Y_{k-1}^0}\right)>0.
```

Therefore, for $B=[a,b]$,

```math
\log_r\frac{Y_b^0}{Y_{a-1}^0}
=
N_0(B)-\lambda_*|B|+\Sigma(B),
\qquad
\Sigma(B)=\sum_{k=a}^{b}\sigma_k.
```

Entry 7's residual block inequality is equivalent to

```math
N_\Delta(B)-N_0(B)
\ge
\Sigma(B).
```

This is the desired mechanical-discrepancy form.  The left side is an integer
excess of positive-defect `1`-mass over baseline `1`-mass on the block; the
right side is the accumulated affine source surplus of the baseline height.

Full-cycle telescoping gives

```math
0=
N_0(\mathrm{cyc})-\lambda_*m+\Sigma(\mathrm{cyc}),
```

hence

```math
\Sigma(\mathrm{cyc})=
\lambda_*m-N_0(\mathrm{cyc}).
```

If the determinant-one baseline has

```math
N_0(\mathrm{cyc})=\lfloor\lambda_*m\rfloor,
```

then

```math
0<\Sigma(B)<\Sigma(\mathrm{cyc})<1
```

for every proper nonempty block.  In that case any canonical exchange-crossed
block with

```math
N_\Delta(B)-N_0(B)\ge1
```

automatically satisfies the Entry 7 residual block condition.

Thus the blockwise majorization target reduces to two discrete facts:

1. **baseline height surplus budget:** prove
   $\Sigma(\mathrm{cyc})=\lambda_*m-N_0(\mathrm{cyc})<1$;
2. **exchange-crossed count gain:** prove every same-arc residual block used by
   the canonical exchange pairing has
   $N_\Delta(B)-N_0(B)\ge1$.

If either condition fails, the exact remaining obstruction is the finite list
of blocks with

```math
N_\Delta(B)=N_0(B)
\quad\text{or}\quad
\Sigma(B)\ge1.
```

Status: mechanical discrepancy has been isolated.  Residual block positivity
is reduced to integer count gain versus a global subunit source-surplus budget.

---

### Entry 9 — Conditional Counting Closure for Residual Blocks

Date: 2026-07-06  
Pertains to: **Debt 2**

Entry 8 gives the exact residual-block target

```math
N_\Delta(B)-N_0(B)\ge \Sigma(B).
```

Since

```math
0<\Sigma(B)<1
```

for every proper block once

```math
N_0(\mathrm{cyc})=\lfloor\lambda_*m\rfloor,
```

the target is closed by the integer condition

```math
N_\Delta(B)-N_0(B)\ge1.
```

Thus residual-block positivity is now purely combinatorial.

For a canonical exchange decomposition

```math
w^\Delta-w^0=\sum_\ell(\mathbf 1_{a_\ell}-\mathbf 1_{b_\ell}),
```

any block $B$ satisfying

```math
a_\ell\in B,
\qquad
b_\ell\notin B,
```

has

```math
N_\Delta(B)-N_0(B)\ge1
```

provided no unpaired removal lies in $B$.  Hence every residual block is closed
if canonical same-arc transport uses **insert-containing / removal-excluding**
blocks.

Equivalent canonical-pairing target:

```math
\text{Every same-arc exchange } b_\ell\to a_\ell
\text{ crosses a proper residual block }B_\ell
\text{ with }a_\ell\in B_\ell,
\ b_\ell\notin B_\ell,
\text{ and }N_\Delta(B_\ell)-N_0(B_\ell)=1.
```

Then Entry 8 gives

```math
N_\Delta(B_\ell)-N_0(B_\ell)=1>\Sigma(B_\ell),
```

so Entry 7 gives residual positivity, hence same-arc effective-kernel gain.

Current closure status:

1. **Residual-block algebra:** closed, conditional on the canonical block-count
   lemma.
2. **Counting condition:** reduces to a mechanical threshold-pairing lemma.
3. **Remaining obstruction:** zero-gain same-arc blocks with
   $N_\Delta(B)=N_0(B)$, or reverse cross-arc exchanges.

Suggested next named lemma:

**Canonical Threshold Pairing Lemma.**  The positive-defect threshold shift can
be paired so that every same-arc exchange either is cross-arc good
$(a\in I,b\in II)$ or crosses a proper insert-positive block $B$ with

```math
N_\Delta(B)-N_0(B)=1.
```

If this lemma holds, the blockwise residual part of Debt 2 is closed.  The
remaining Debt 2 work is then only drift absorption and the good-sign window
$A_\Delta<B_h<1$.

---

### Entry 10 — Canonical Pairing via Cyclic Ballot Excursions

Date: 2026-07-06  
Pertains to: **Debt 2**

Let

```math
D_k=w_k^\Delta-w_k^0\in\{-1,0,1\}.
```

In the equal-parent-multiplier case,

```math
\sum_kD_k=0.
```

Write

```math
P=\{k:D_k=+1\},
\qquad
M=\{k:D_k=-1\}.
```

Canonical pairing can be constructed by the cyclic ballot rule: choose a cut
where the cumulative sum of $D$ is minimal, unwrap there, and match each $-1$
to the first later $+1$ that returns the stack height.  Equivalently, view
$+1$ atoms as closing insertions for earlier removals.

For each matched pair $b\to a$ with $D_b=-1,D_a=+1$, define the ballot block

```math
B(b,a)=(b,a]
```

in the unwrapped order.  Then

```math
\sum_{k\in B(b,a)}D_k=1,
```

so

```math
N_\Delta(B(b,a))-N_0(B(b,a))=1.
```

Moreover every proper prefix of $B(b,a)$ has nonnegative signed surplus after
the first-return normalization.  Thus the block is insert-positive and has no
unpaired removal in the sense of Entry 9.

Therefore the residual-block counting condition is closed for every same-arc
exchange whose canonical residual block is the ballot block $B(b,a)$:

```math
N_\Delta(B(b,a))-N_0(B(b,a))=1>\Sigma(B(b,a)).
```

This proves the counting part of the Canonical Threshold Pairing Lemma from
Entry 9, assuming the threshold shift admits the zero-sum signed word $D$ and
the mechanical exchange pairing is this noncrossing cyclic-ballot pairing.

Remaining non-counting compatibility condition:

```math
\text{No matched pair is reverse cross-arc: } a\in II,\ b\in I.
```

Equivalently, the cyclic ballot pairing must be chosen from a minimum of the
signed cumulative discrepancy that lies on the reflected arc boundary, so every
cross-arc pair is either good

```math
a\in I,
\qquad
b\in II,
```

or else same-arc and covered by its ballot block.

Provisional conclusion:

1. Same-arc residual count gain: closed by cyclic ballot pairing.
2. Zero-gain same-arc blocks: excluded by first-return matching.
3. Reverse cross-arc exchanges: not yet closed; reduced to a mechanical
   arc-compatibility statement between the threshold-shift order and the
   reflected two-arc split.

Suggested next lemma:

**Reflected Arc Compatibility Lemma.**  The minimum cumulative discrepancy cut
for $D=w^\Delta-w^0$ can be chosen at the reflected Green split so that the
cyclic ballot pairing has no reverse cross-arc pairs.

If this holds, Entry 9's Canonical Threshold Pairing Lemma is complete, and
the residual-block part of Debt 2 is fully closed.

Status: this is consistent with Entry 9 and sharpens its remaining
combinatorial target.  The residual-block counting gain is now explained by a
standard cyclic-ballot pairing mechanism.  The remaining Debt 2 obstruction is
not local residual algebra, but arc compatibility for the chosen ballot cut.

---

### Entry 11 — Entry 6 Small-Row Residual Probe Support

Date: 2026-07-06  
Pertains to: **Debt 2**

Compute support for Entry 6 was run on the small same-parent rows
$(149,93)$, $(485,305)$, and $(1997,1259)$ with parent $84/53$ and
$h=0,\ldots,8$.

Data products:

- [summary](../../../working_data/abc_layer2/entry6_local_ratio_residual_small_20260706_summary.md)
- [aggregate CSV](../../../working_data/abc_layer2/entry6_local_ratio_residual_small_20260706_aggregate.csv)
- [run-row CSV](../../../working_data/abc_layer2/entry6_local_ratio_residual_small_20260706_rows.csv)
- [block CSV](../../../working_data/abc_layer2/entry6_local_ratio_residual_small_20260706_blocks.csv)
- [log](../../../working_data/abc_layer2/entry6_local_ratio_residual_small_20260706.log)

The probe records the local residual

```math
\Omega_k=\gamma_k^\Delta Y_{k-1}^0-Y_k^0
```

and verifies the exact same-cut recurrence identity

```math
\Omega_k
=
(\gamma_k^\Delta-\gamma_k^0)Y_{k-1}^0-\beta_k^0
```

on adjacent defect run-skeleton cuts.  The run produced `2619` run rows and
`72` residual-positive blocks, with `0` exact residual-identity mismatches.

Observed row summary:

```text
(149,93):    19 transitions per h; 0 positive-log sites; 0 blocks.
(485,305):   55 transitions per h; 1 positive-log site; 1 block.
(1997,1259): 217 transitions per h; 211 positive-log sites; 7 blocks.
```

Blockwise effective-kernel majorization:

```text
(149,93):    vacuous, no positive blocks.
(485,305):   current same-cut block majorization fails on the single block.
(1997,1259): all U_2 and U_h positive blocks majorize, 7/7 for every h.
```

Interpretation relative to Entries 6--10:

1. The local residual identity from Entry 6 is numerically exact on the tested
   panel.
2. Pointwise monotonicity is not the right target, as Entries 7--9 already
   suggest.
3. The larger small row $(1997,1259)$ strongly supports the residual-positive
   block picture.
4. The row $(485,305)$ flags that a naive same-cut block construction is not
   the canonical pairing construction from Entry 10.

Convention caveat: in this probe, $\gamma_k^0$ is computed on the same
adjacent defect cuts.  Therefore $d_k$ is an interval count contrast on those
cuts, not necessarily the pure collapsed-pair atom from the algebraic
idealization.  This is why the raw same-cut diagnostic should be read as
support for the residual identity and block target, not as a standalone proof
of the Entry 10 canonical pairing condition.

Status: compute support confirms the residual algebra and supports the move
from pointwise monotonicity to canonical block pairing.  The next useful
compute target is not more same-cut residual rows, but a direct cyclic-ballot
pairing and reflected-arc compatibility diagnostic for Entry 10.

---

### Entry 12 — Reflected Arc Compatibility as a Cut-Minimum Condition

Date: 2026-07-06  
Pertains to: **Debt 2**

Entry 11 confirms the next compute target: direct cyclic-ballot pairing, not
same-cut residual blocks.

Let

```math
D_k=w_k^\Delta-w_k^0,
\qquad
S_c(t)=\sum_{0\le j<t}D_{c+j}.
```

The cyclic-ballot pairing has no reverse cross-arc exchanges iff the unwrap
cut $c$ can be chosen on the reflected Green boundary so that

```math
S_c(t)\ge0\qquad(0\le t\le m),
```

with

```math
S_c(0)=S_c(m)=0.
```

Equivalently, for the reflected split cut $c_h$,

```math
S_{c_h}(t)\ge0\qquad(0\le t\le m).
```

This is the exact cut-minimum condition

```math
c_h\in\operatorname*{argmin}_c\sum_{k<c}D_k.
```

If this holds, every cross-arc pair is good,

```math
a\in I,
\qquad
b\in II,
```

and every same-arc pair is handled by the ballot block from Entry 10.

For threshold words, $D$ is the signed boundary of two mechanical threshold
windows.  Thus the minimum-cut condition should be equivalent to saying that
the reflected endpoint-root cut lies at the lower boundary of the threshold
shift interval.

Suggested direct compute diagnostic:

```text
row, h, m, c_h,
D_word,
min_cuts,
c_h_is_min_cut,
reverse_cross_arc_pair_count,
same_arc_pair_count,
good_cross_arc_pair_count,
ballot_blocks_all_count_gain_one,
max_bad_block_margin
```

Algebraic target:

**Reflected Minimum-Discrepancy Lemma.**  For the positive-defect threshold
shift, the reflected endpoint-root cut $c_h$ is a cyclic minimum of
$D=w^\Delta-w^0$.

If true, Entry 10 completes the canonical threshold pairing lemma, hence the
residual-block part of Debt 2 is closed.

Status: reduced to a single cut-minimum statement for the signed mechanical
threshold difference.

---

### Entry 13 — Ballot Clearance Census and Large-Row Transition

Date: 2026-07-06  
Pertains to: **Debt 2**

Compute support for Entry 10 was broadened to measure reverse-excursion
clearance relative to the reflected split.  The useful statistic is not the
nearest matched endpoint to the split, because large clear rows may still have
harmless same-arc endpoint contacts at the boundary.  The useful statistic is
the nearest **reverse** ballot excursion:

```text
reverse_cross_arc_count,
reverse_min_s_boundary_distance,
reverse_min_any_boundary_distance,
reverse_min_span,
reverse_max_span.
```

Data products:

- [broad clearance summary](../../../working_data/abc_layer2/entry10_ballot_clearance_broad_20260706_summary.md)
- [transition census summary](../../../working_data/abc_layer2/entry10_ballot_transition_census_20260706_summary.md)
- [dense h64 rows](../../../working_data/abc_layer2/entry10_ballot_clearance_dense_h64_20260706_summary_rows.csv)
- [boundary h256 rows](../../../working_data/abc_layer2/entry10_ballot_clearance_boundary_h256_20260706_summary_rows.csv)
- [multi-defect h64 rows](../../../working_data/abc_layer2/entry10_ballot_clearance_multidefect_h64_20260706_summary_rows.csv)

For the $84/53$ defect-85 progression, there are no determinant-baseline rows
strictly between $(653,411)$ and $(737,464)$.  The final observed transition is

```text
last bad row:   (653,411),
first good row: (737,464).
```

Boundary h256 check:

```text
(653,411): reverse h=1..83, total reverse pairs 6972, span 1.
(737,464): no reverse pairs on h=0..256.
```

For every tested row from $(737,464)$ through $(7205,4545)$, reverse-pair count
is zero in the sampled windows.

The process is not confined to continued-fraction / frontier rows.  Nearby
higher-defect rows for the same parent $84/53$ show:

```text
Delta=2:
  bad:   (401,251), reverse h=0..42, span 4,
         min distance to reflected boundary 2.
  clear: (485,304), (569,357), (653,410), (737,463), (821,516).

Delta=3:
  clear: (569,356), (653,409), (737,462), (821,515).

Delta=4:
  clear: (737,461), (821,514).
```

Mechanics conclusion: the obstruction is a low-row boundary-excursion effect.
For $\Delta=1$, every observed reverse excursion is boundary-touching, with
reflected-boundary distance `0` and span `1` or `2`.  In the large-row regime,
boundary contacts may remain, but their orientation is same-arc or good
cross-arc; the reverse orientation disappears.

Theory-facing target: prove a boundary-orientation clearance lemma for the
cyclic-ballot stack excursions.  Once the row is beyond the low boundary
regime, any stack-return excursion meeting the reflected split is same-arc or
good cross-arc, never reverse cross-arc.

---

### Entry 14 — Reverse-Pair Clearance Reduction

Date: 2026-07-06  
Pertains to: **Debt 2**

Compute from Entry 13 supports the following refinement of Entry 12.

The reflected minimum-discrepancy condition is stronger than necessary.  What
is needed for residual-block closure is only

```math
\#\{\text{reverse cross-arc ballot pairs}\}=0.
```

Observed structure:

```text
Delta=1, parent 84/53:
  last bad row   = (653,411)
  first clear row = (737,464)
```

and for tested rows from $(737,464)$ through $(7205,4545)$:

```text
reverse_cross_arc_count = 0.
```

For low bad rows, reverse excursions are boundary effects:

```text
Delta=1 bad regime: boundary distance 0, span 1 or 2.
Delta=2 sample bad row (401,251): boundary distance 2, span 4.
```

Thus the current target should be weakened from a global cut-minimum lemma to
a boundary-orientation lemma.

Suggested replacement lemma:

**Boundary Orientation Clearance Lemma.**  For each positive-defect threshold
shift, every cyclic-ballot excursion meeting the reflected split is either
same-arc or good cross-arc once the row is above the finite low-boundary
regime.  Reverse cross-arc excursions occur only in explicitly enumerable
boundary rows.

Formal target:

```math
\text{large-row regime}
\quad\Longrightarrow\quad
(a_\ell,b_\ell)\ne(II,I)
\text{ for every ballot pair }b_\ell\to a_\ell.
```

Then Entry 10 gives same-arc count gain, Entry 9 closes residual blocks, and
Entry 3's effective-kernel majorization is closed modulo:

1. the good-sign window $A_\Delta<B_h<1$;
2. drift absorption;
3. finite low-row boundary exceptions.

Compute request for next pass:

```text
For each parent/Delta progression:
  first_clear_row,
  last_bad_row,
  reverse_pair_count by row,
  max_reverse_span,
  min_boundary_distance,
  finite_exception_rows,
  whether reverse pairs are all boundary-touching.
```

Status: residual-block compatibility is no longer a general cyclic-minimum
problem.  It is reduced to proving large-row boundary-orientation clearance and
checking finite low-row exceptions.
---

### Entry 15 — First-Principles Boundary Orientation Target

Date: 2026-07-06  
Pertains to: **Debt 2**

Frame the positive-defect comparison as a threshold-window displacement on the
mechanical circle.

Let

```math
\theta_k=\{k\alpha+\rho\},
```

and write the two words as threshold indicators

```math
w_k^0=\mathbf 1_{\theta_k\in W_0},
\qquad
w_k^\Delta=\mathbf 1_{\theta_k\in W_\Delta}.
```

Then

```math
D_k=w_k^\Delta-w_k^0
```

is supported on the two boundary slivers

```math
P=W_\Delta\setminus W_0,
\qquad
M=W_0\setminus W_\Delta.
```

Thus all ballot pairs are pairings between orbit hits in $M$ and orbit hits in
$P$.

Let the reflected split cut $c_h$ determine the two Green arcs $II\to I$.
A reverse cross-arc pair is exactly an excursion whose removal endpoint lies
in $I$ and insertion endpoint lies in $II$:

```math
b\in I\cap M,
\qquad
a\in II\cap P.
```

Therefore reverse-pair clearance follows from the boundary-orientation
separation

```math
\operatorname{ord}_{c_h}(P)\preceq \operatorname{ord}_{c_h}(M),
```

meaning that, in the cyclic order unwrapped at $c_h$, every $P$-hit that could
close a ballot excursion appears after the corresponding $M$-hit unless the
pair is same-arc or good cross-arc.

A sufficient first-principles inequality is a boundary gap estimate:

```math
\operatorname{dist}_{\mathrm{rot}}(\partial P,\partial I)
>
\operatorname{width}(P\cup M)+\operatorname{mesh}_m,
```

where

```math
\operatorname{mesh}_m=\max_j(\theta_{j+1}^{\uparrow}-\theta_j^{\uparrow})
```

is the largest orbit gap.  Since mechanical orbit gaps are $O(1/m)$ and the
defect boundary width is fixed by the finite parent/Delta shift, this predicts
finite low-row reverse excursions and large-row clearance.

Concrete lemma target:

**Boundary Gap Clearance Lemma.**  For each fixed parent and defect $\Delta$,
there is an explicit row threshold $m_0(parent,\Delta)$ such that for all
rows $m\ge m_0$ the reflected boundary lies outside the defect sliver plus one
orbit mesh:

```math
\operatorname{dist}_{\mathrm{rot}}(\partial I_h,\partial(P\cup M))
>
\operatorname{mesh}_m.
```

Consequently no cyclic-ballot pair can cross the reflected split in reverse
orientation.

Proof route:

1. express $P,M$ endpoints as affine functions of the threshold shift;
2. express the reflected split endpoint as the endpoint-root phase coordinate;
3. show their rotation-circle separation has a positive limiting value;
4. bound the finite orbit mesh by the standard balanced-word gap bound;
5. enumerate rows below the resulting $m_0$.

This matches Entry 13: low-row reverse pairs are boundary-touching, while large
rows clear once the orbit mesh is smaller than the reflected boundary gap.

Status: first-principles target for the Boundary Orientation Clearance Lemma.
The next algebraic object is the explicit rotation-circle separation between
$\partial I_h$ and the defect slivers $P,M$.


---

### Entry 16 — Generic Parent / Active Positive-Defect Scope

Date: 2026-07-06  
Pertains to: **Debt 2**

Clarification of scope for Entries 13--15.

Layer 2 should be stated for a generic CF/semiconvergent parent

```math
P/Q_{\mathrm{par}}.
```

The active Layer 1 phases are fixed by this parent:

```math
p=P+2,
\qquad
t=2.
```

The determinant-one baseline branch is

```math
Q_{\mathrm{par}}n-Pu=1.
```

Positive-defect branches lie on the same parent determinant ray:

```math
u_\Delta=u-\Delta,
\qquad
Q_{\mathrm{par}}n-Pu_\Delta=1+P\Delta,
\qquad
\Delta\ge1.
```

Notation split:

```text
lowercase delta = Layer 1 wall-depth / determinant coordinate;
uppercase Delta = positive row defect.
```

Scope split:

```text
Delta=0: determinant-one baseline branch from Layer 1;
Delta>=1: live positive-defect Layer 2 branch.
```

The sampled parents $84/53$ and $1054/665$ are numerical witnesses only.  They
should not appear as hypotheses in the formal lemma except inside finite
compute certification.  Similarly, $\Delta=1$ is the sharpest numerical model,
not a replacement for the generic fixed-parent, admissible-$\Delta$ statement.

Replace the broad Entry 15 wording by the proof-facing target:

**Generic Boundary Orientation Clearance Lemma.**  Fix a CF/semiconvergent
parent $P/Q_{\mathrm{par}}$ and an admissible positive defect $\Delta\ge1$.
For all rows above a finite low-boundary regime, the canonical cyclic-ballot
pairing of

```math
D^\Delta=w^\Delta-w^0
```

has no reverse cross-arc exchange:

```math
(a_\ell,b_\ell)\ne(II,I).
```

Equivalently, every cross-arc exchange is good:

```math
a_\ell\in I,
\qquad
b_\ell\in II.
```

First-principles subtarget remains the active boundary-gap estimate

```math
\operatorname{dist}_{\mathrm{rot}}
\bigl(\partial I_h,\partial(P_\Delta\cup M_\Delta)\bigr)
>
\operatorname{mesh}_m,
```

where

```math
P_\Delta=W_\Delta\setminus W_0,
\qquad
M_\Delta=W_0\setminus W_\Delta.
```

Next algebraic object:

```math
\operatorname{dist}_{\mathrm{rot}}
\bigl(\partial I_h,\partial(P_\Delta\cup M_\Delta)\bigr)
```

in generic parent/defect coordinates.

Status: current direction preserved, but scope is narrowed correctly.  Compute
panels over several parents or $\Delta$ values are diagnostic only; the proof
lemma is generic fixed parent plus admissible $\Delta\ge1$.

---

### Entry 17 — Boundary Gap Coordinate Formula Target

Date: 2026-07-06  
Pertains to: **Debt 2**

Continue Entry 16 by putting the defect slivers and reflected Green split in
one rotation coordinate.

For fixed parent $P/Q_{\mathrm{par}}$ and admissible $\Delta\ge1$, write

```math
\theta_k=\{k\alpha+\rho\},
\qquad
w_k^0=\mathbf 1_{\theta_k\in W_0},
\qquad
w_k^\Delta=\mathbf 1_{\theta_k\in W_\Delta}.
```

The signed defect word is supported on

```math
P_\Delta=W_\Delta\setminus W_0,
\qquad
M_\Delta=W_0\setminus W_\Delta.
```

Let $\zeta_h$ be the rotation coordinate of the reflected split boundary
$\partial I_h$.  Define the active boundary separation

```math
\eta_{h,\Delta}
=
\operatorname{dist}_{\mathrm{rot}}
\bigl(\zeta_h,\partial(P_\Delta\cup M_\Delta)\bigr).
```

The desired large-row clearance is then the mesh implication

```math
\operatorname{mesh}_m<\eta_{h,\Delta}
\quad\Longrightarrow\quad
\text{no reverse cross-arc ballot pair.}
```

Thus the proof target is not a new Green estimate, but the coordinate identity
for $\eta_{h,\Delta}$ and the positivity statement

```math
\eta_{h,\Delta}>0
```

outside the finite low-boundary regime.

Concrete algebraic subtargets:

1. express the four endpoints of $P_\Delta\cup M_\Delta$ as affine functions
   of the parent determinant ray and $\Delta$;
2. express $\zeta_h$ from the endpoint-root / reflected-cut coordinate;
3. reduce $\eta_{h,\Delta}>0$ to a finite set of endpoint noncollision
   inequalities;
4. bound exceptions by

   ```math
   \operatorname{mesh}_m\ge\eta_{h,\Delta}.
   ```

If the endpoint noncollision inequalities are strict, then balanced-word mesh
bounds give an explicit threshold

```math
m>m_0(P/Q_{\mathrm{par}},\Delta)
\quad\Longrightarrow\quad
\text{boundary orientation clearance.}
```

Next named lemma:

**Endpoint Noncollision Lemma.**  For fixed parent $P/Q_{\mathrm{par}}$ and
admissible $\Delta\ge1$, the reflected split coordinate $\zeta_h$ is not an
endpoint of the defect slivers $P_\Delta\cup M_\Delta$ except in explicitly
enumerable low-boundary rows.

Status: Debt 2 is now reduced, on the residual-block branch, to an explicit
rotation-coordinate calculation: defect-sliver endpoints versus reflected split
endpoint.  The next work item is to derive the endpoint formulas, not to run
more residual probes.

---

### Entry 18 — Coordinate Split and First Endpoint Formula

Date: 2026-07-06  
Pertains to: **Debt 2**

Entry 17 contains a hidden coordinate assumption.  There are two circles:

```text
support-gap phase circle:     theta_j={jn/u};  L1 threshold coding;
collapsed run-skeleton circle: beta_i=q(i)/m;  L2 lower-mechanical coding.
```

Thus $D=w^\Delta-w^0$ is not yet well-defined until both words are embedded in
the same coordinate.  The safe next reduction is: do the endpoint algebra first
on the support-gap phase circle, then push it through the first-return / AB
compression map to the run-skeleton circle.

On the support-gap phase circle, L1 gives

```math
s(u)=\frac{n-u}{u},
\qquad
W(u)=[1-s(u),1)=\left[\frac{2u-n}{u},1\right).
```

For the determinant-one baseline and positive defect

```math
u_\Delta=u-\Delta,
```

write

```math
\tau_0=\frac{2u-n}{u},
\qquad
\tau_\Delta=\frac{2(u-\Delta)-n}{u-\Delta}.
```

Then

```math
\tau_\Delta-\tau_0
=
-\frac{n\Delta}{u(u-\Delta)}<0.
```

Hence, before AB compression, the threshold window moves left and the raw
one-sided defect sliver is

```math
W(u_\Delta)\setminus W(u)
=
[\tau_\Delta,\tau_0),

\qquad
W(u)\setminus W(u_\Delta)=\varnothing.
```

This explains why the two-sliver picture in Entry 17 cannot be used directly
on the L1 support circle.  The missing source of the opposite sign is not a
second threshold boundary there; it is introduced by comparing the **collapsed
AB/run skeletons**, whose lengths and one-counts change by

```math
m_\Delta=2n-3u_\Delta=m_0+3\Delta,
\qquad
k_\Delta=8u_\Delta-5n=k_0-8\Delta.
```

Therefore the correct endpoint problem is functorial:

```math
[\tau_\Delta,\tau_0)
\xrightarrow{\;\mathcal C_{AB}\;}
P_\Delta\cup M_\Delta
\subset \mathbb R/\mathbb Z_{\mathrm{run}}.
```

The reflected split coordinate on the run-skeleton circle is already fixed by
Lemma P:

```math
\zeta_h=\beta_{i_h}=\frac{m_\Delta-1}{m_\Delta}
```

for the positive-defect run skeleton, with

```math
q(i_h)\equiv -1\pmod {m_\Delta}.
```

Thus endpoint noncollision should be checked only after applying
$\mathcal C_{AB}$ to the support sliver.  In run-skeleton coordinates the
candidate collision equations have the form

```math
\mathcal C_{AB}(\tau_\Delta)=\frac{m_\Delta-1}{m_\Delta},
\qquad
\mathcal C_{AB}(\tau_0)=\frac{m_\Delta-1}{m_\Delta},
```

plus any internal AB-compression breakpoints generated by the first-return map.

Algebraic consequence: Entry 17's requested four endpoint formulas should be
replaced by the smaller exact target

```math
\partial(P_\Delta\cup M_\Delta)
\subset
\mathcal C_{AB}\{\tau_\Delta,\tau_0\}
\cup
\partial\mathcal C_{AB}([\tau_\Delta,\tau_0)).
```

Next named lemma:

**AB-Compression Boundary Lemma.**  The AB first-return compression maps the
support sliver $[\tau_\Delta,\tau_0)$ to a finite union of run-skeleton slivers
whose endpoints are exactly the images of $\tau_\Delta$, $\tau_0$, and finitely
many first-return breakpoints.  These endpoints are affine-rational functions
of the parent determinant ray and $\Delta$.

Status: attempted endpoint derivation found a coordinate mismatch.  The
support-circle endpoint formula is closed:

```math
\tau_\Delta=\tau_0-\frac{n\Delta}{u(u-\Delta)}.
```

Debt 2 now needs the AB-compression boundary map before the Endpoint
Noncollision Lemma can be stated correctly on the run-skeleton circle.

---

### Entry 19 — AB Compression Boundary as Induced Return Map

Date: 2026-07-06  
Pertains to: **Debt 2**

Work the boundary map from Entry 18 without assuming a direct two-sliver model.
On the support-gap circle for the positive-defect row set

```math
s_\Delta=\frac{n-u_\Delta}{u_\Delta},
\qquad
\tau_\Delta=1-s_\Delta=\frac{2u_\Delta-n}{u_\Delta},
```

and split

```math
W_\Delta=[\tau_\Delta,1)
\quad\text{short/support-gap-1 set},
\qquad
E_\Delta=[0,\tau_\Delta)
\quad\text{long/support-gap-2 set}.
```

Layer 2 uses the AB first-return skeleton on the long-gap set $E_\Delta$.
Thus the compression map is the induced-return coding

```math
\mathcal C_{AB}:E_\Delta\to\mathbb R/\mathbb Z_{\mathrm{run}},
\qquad
\theta\mapsto \beta_i=\frac{q_0+k_\Delta i}{m_\Delta}\pmod1,
```

where $i$ is the cyclic order rank of the corresponding return to
$E_\Delta$, and

```math
m_\Delta=|A|=2n-3u_\Delta,
\qquad
k_\Delta=8u_\Delta-5n.
```

The induced map is piecewise constant/affine on first-return cylinders.  Its
only possible boundary points occur when a support orbit point lands on a
boundary of either the long-gap set or the shifted baseline comparison sliver.
Hence

```math
\partial\mathcal C_{AB}([\tau_\Delta,\tau_0))
\subset
\bigcup_{r=0}^{R_{\max}}
T_\Delta^{-r}\{\tau_\Delta,\tau_0\},
\qquad
T_\Delta(\theta)=\theta+s_\Delta\pmod1.
```

In the Layer 2 AB regime,

```math
R_{\max}=3,
```

because the induced AB blocks have $B$-run lengths $2$ or $3$ after each
single $A$.

Thus every run-skeleton boundary generated by the baseline/defect comparison
has support-coordinate representative

```math
\xi_{r,e}=e-rs_\Delta\pmod1,
\qquad
r\in\{0,1,2,3\},
\qquad
e\in\{\tau_\Delta,\tau_0\}.
```

The compression-boundary collision problem with the reflected split is finite:

```math
\mathcal C_{AB}(\xi_{r,e})=\zeta_h
=\frac{m_\Delta-1}{m_\Delta}.
```

Equivalently, if $j(r,e)$ is the support index with

```math
\theta_{j(r,e)}=\xi_{r,e},
```

when such an index exists, and $i(j)$ is its induced-return rank among long-gap
hits, then collision is

```math
q_0+k_\Delta i(j(r,e))\equiv -1\pmod {m_\Delta}.
```

Because Lemma P says the reflected split is the unique top coordinate, the
noncollision lemma becomes the finite avoidance condition

```math
q_0+k_\Delta i(j(r,e))\not\equiv -1\pmod {m_\Delta}
```

for all active compression-boundary representatives $\xi_{r,e}$, except in
explicit low-boundary rows where the orbit mesh intersects the boundary
sliver.

Using

```math
s_\Delta=\frac{n-u_\Delta}{u_\Delta},
\qquad
\tau_\Delta=1-s_\Delta,
\qquad
\tau_0-\tau_\Delta=\frac{n\Delta}{u(u-\Delta)},
```

the eight candidate support-boundary representatives are explicit rational
functions of $(n,u,\Delta)$:

```math
\xi_{r,\Delta}
=
\tau_\Delta-rs_\Delta
=
(r+1)\tau_\Delta-r
\pmod1,
```

and

```math
\xi_{r,0}
=
\tau_0-rs_\Delta
=
\xi_{r,\Delta}
+
\frac{n\Delta}{u(u-\Delta)}
\pmod1.
```

Therefore the AB-compression boundary map is finite and explicit.  The only
remaining non-formalized object is the rank map

```math
i:E_\Delta\cap\{\theta_j\}\to\mathbb Z/m_\Delta\mathbb Z,
```

from support long-gap orbit hits to AB return-skeleton order.

Next named lemma:

**Compression Boundary Rank Lemma.**  In the Layer 2 AB regime, every boundary
of $\mathcal C_{AB}([\tau_\Delta,\tau_0))$ has a representative

```math
\xi_{r,e}=e-rs_\Delta,
\qquad
r\in\{0,1,2,3\},
\qquad
e\in\{\tau_\Delta,\tau_0\}.
```

Its run-skeleton coordinate is

```math
q_0+k_\Delta i(j(r,e))\pmod {m_\Delta},
```

where $i(j)$ is the induced-return rank of the long-gap hit.  Thus endpoint
noncollision reduces to finitely many rank congruences against

```math
-1\pmod {m_\Delta}.
```

Status: AB-compression boundary is reduced to a finite preimage set under the
support-gap rotation.  Debt 2 no-reverse-pair clearance now needs the rank
congruence avoidance lemma, not a continuum boundary estimate.

Substantive next step:

```math
\boxed{
\text{derive } i(j) \text{ explicitly for long-gap support hits.}
}
```

Likely rank formula target:

```math
i(j)
=
\#\{0\le a<j:\theta_a\in E_\Delta
\text{ and selected as an }A\text{-return}\}
\pmod {m_\Delta}.
```

But this probably needs one more precise distinction:

```math
E_\Delta=[0,\tau_\Delta)
```

is the long-gap set of size $n-u_\Delta$, while the AB run skeleton has

```math
m_\Delta=2n-3u_\Delta
```

entries, so not every long-gap hit is an $A$-return.  The missing selector is

```math
A_\Delta
=
E_\Delta\setminus T_\Delta^{-1}W_\Delta?
```


or equivalently "long gaps not absorbed into a $B$-block."  That is the next
exact point to check.

---

### Entry 20 — AB Selector in Long-Gap Rank Coordinates

Date: 2026-07-06  
Pertains to: **Debt 2**

Resolve the missing selector from Entry 19.

Let

```math
L_\Delta=n-u_\Delta
```

be the number of long support gaps, i.e. orbit hits in
$E_\Delta=[0,\tau_\Delta)$.  The AB run skeleton has

```math
m_\Delta=2n-3u_\Delta,
\qquad
k_\Delta=8u_\Delta-5n,
```

and the identity

```math
L_\Delta=3m_\Delta+k_\Delta.
```

Thus the AB compression is not the inclusion of all long-gap hits.  It is the
partition of the long-gap rank circle into $m_\Delta$ blocks

```math
B^{2+c_i}A,
\qquad
c_i\in\{0,1\},
\qquad
\sum_{i=0}^{m_\Delta-1}c_i=k_\Delta.
```

Let $\ell(j)$ be the long-gap rank of a support index:

```math
\ell(j)=\#\{0\le a<j:\theta_a\in E_\Delta\}
\pmod {L_\Delta}.
```

Choose the AB block-origin rank $b_0$.  Define

```math
b_{i+1}=b_i+3+c_i
\pmod {L_\Delta},
```

and the selected $A$-return rank

```math
a_i=b_{i+1}-1=b_i+2+c_i
\pmod {L_\Delta}.
```

Then the selector missing from Entry 19 is

```math
A_\Delta^{\mathrm{rank}}
=
\{a_i:0\le i<m_\Delta\}.
```

The compression rank map is therefore partial on long-gap hits:

```math
i(j)=i
\quad\Longleftrightarrow\quad
\ell(j)=a_i.
```

Internal long-gap ranks in

```math
b_i,
\ b_i+1,
\ b_i+2\quad(\text{and }b_i+3\text{ if }c_i=1)
```

are $B$-absorbed ranks, not $A$-returns.  They can create compression
breakpoints, but they do not themselves carry the run coordinate $\beta_i$;
they map to the adjacent block boundary determined by the first-return
cylinder.

For the lower-mechanical AB word, the increment sequence $c_i$ is determined
by the run-skeleton circle coordinate

```math
\beta_i=\frac{q_0+k_\Delta i}{m_\Delta}\pmod1.
```

Equivalently, after choosing the same origin convention as Lemma P,

```math
c_i
=
\left\lfloor \frac{(i+1)k_\Delta+\kappa}{m_\Delta}\right\rfloor
-
\left\lfloor \frac{i k_\Delta+\kappa}{m_\Delta}\right\rfloor
```

for the corresponding lower-mechanical intercept $\kappa$.  Hence

```math
b_i=b_0+3i+\sum_{r<i}c_r
= b_0+3i+
\left\lfloor \frac{i k_\Delta+\kappa}{m_\Delta}\right\rfloor
-
\left\lfloor \frac{\kappa}{m_\Delta}\right\rfloor
\pmod {L_\Delta},
```

and

```math
a_i=b_0+3i+2+
\left\lfloor \frac{(i+1)k_\Delta+\kappa}{m_\Delta}\right\rfloor
-
\left\lfloor \frac{\kappa}{m_\Delta}\right\rfloor
\pmod {L_\Delta}.
```

Therefore an active boundary representative $\xi_{r,e}$ from Entry 19 collides
with the reflected split only if its support index $j(r,e)$ satisfies the two
conditions

```math
\ell(j(r,e))=a_i
```

and

```math
q_0+k_\Delta i\equiv -1\pmod {m_\Delta}.
```

Since $\gcd(k_\Delta,m_\Delta)=1$ in the primitive Layer 2 skeleton, the second
condition has the unique solution

```math
i=i_h\equiv -k_\Delta^{-1}(1+q_0)\pmod {m_\Delta}.
```

Thus endpoint noncollision reduces further to the single selected-rank
avoidance condition

```math
\ell(j(r,e))\ne a_{i_h}
```

for all active support-boundary representatives

```math
\xi_{r,e}=e-rs_\Delta,
\qquad
r\in\{0,1,2,3\},
\qquad
 e\in\{\tau_\Delta,\tau_0\}.
```

This is the correct replacement for the vague rank congruence in Entry 19.
The finite boundary check is no longer over all run ranks; it is over the
single reflected selected $A$-rank $a_{i_h}$ and the eight support-boundary
preimages.

Next named lemma:

**Selected-Rank Avoidance Lemma.**  For fixed parent $P/Q_{\mathrm{par}}$ and
admissible $\Delta\ge1$, none of the active support-boundary representatives
$\xi_{r,e}$ has long-gap rank equal to the reflected selected rank $a_{i_h}$,
except in explicitly enumerable low-boundary rows:

```math
\ell(j(r,e))\ne a_{i_h}
\qquad
(r=0,1,2,3;\\ e\in\{\tau_\Delta,\tau_0\}).
```

Status: AB compression boundary is now reduced from an unspecified rank map to
an explicit lower-mechanical block selector on the long-gap rank circle.  Debt
2 boundary-orientation clearance now needs selected-rank avoidance plus the
usual mesh bound for off-orbit boundary contacts.

---

### Entry 21 — Corrected Gap-2 Rank Formula

Date: 2026-07-06  
Pertains to: **Debt 2**

Correction to Entries 19--20: the AB compression is ranked on the gap-2
support window

```math
W_\Delta=[\tau_\Delta,1),
\qquad
\tau_\Delta=\frac{2u_\Delta-n}{u_\Delta},
```

not on $E_\Delta=[0,\tau_\Delta)$.  Indeed L2-F15 gives

```math
|W_\Delta|=n-u_\Delta=:L_\Delta,
```

and the induced AB word on these gap-2 hits has

```math
N_B=2u_\Delta-n,
\qquad
N_A=2n-3u_\Delta=m_\Delta,
\qquad
L_\Delta=N_A+N_B=3m_\Delta+k_\Delta.
```

Thus Entry 20's algebraic identity $L_\Delta=3m_\Delta+k_\Delta$ remains
correct, but $L_\Delta$ is the number of gap-2/window-$W_\Delta$ hits, not the
number of $E_\Delta$ hits.

The exact support-to-gap-2 rank formula is closed.  For

```math
\theta_j=\left\{\frac{jn}{u_\Delta}\right\},
\qquad
0\le j<u_\Delta,
```

let

```math
\ell_W(j)=\#\{0\le a<j:\theta_a\in W_\Delta\}.
```

Since

```math
q_j=\left\lfloor\frac{jn}{u_\Delta}\right\rfloor,
\qquad
q_j=\sum_{a<j}g_a
=j+\#\{a<j:g_a=2\},
```

and $g_a=2\iff\theta_a\in W_\Delta$, one has

```math
\boxed{
\ell_W(j)=q_j-j
=\left\lfloor\frac{jn}{u_\Delta}\right\rfloor-j
=\left\lfloor\frac{j(n-u_\Delta)}{u_\Delta}\right\rfloor.
}
```

For a boundary representative

```math
\xi_{r,e}=e-rs_\Delta\pmod1,
\qquad
r\in\{0,1,2,3\},
\qquad
 e\in\{\tau_\Delta,\tau_0\},
```

there is an exact orbit contact iff

```math
u_\Delta\xi_{r,e}\in\mathbb Z.
```

In that case, with

```math
d_{r,e}\equiv u_\Delta\xi_{r,e}\pmod {u_\Delta},
\qquad
j(r,e)\equiv n^{-1}d_{r,e}
\pmod {u_\Delta},
```

the compression-boundary rank is explicitly

```math
\ell_W(j(r,e))
=\left\lfloor\frac{j(r,e)(n-u_\Delta)}{u_\Delta}\right\rfloor.
```

If $u_\Delta\xi_{r,e}\notin\mathbb Z$, there is no exact boundary orbit hit;
that case belongs to the mesh-clearance estimate, not to selected-rank
collision.

The selected AB $A$-return ranks from Entry 20 should therefore be read as a
subset of the gap-2 rank circle

```math
\mathbb Z/L_\Delta\mathbb Z,
\qquad
L_\Delta=n-u_\Delta.
```

With the same block-origin convention,

```math
b_{i+1}=b_i+3+c_i,
\qquad
a_i=b_{i+1}-1=b_i+2+c_i
\pmod {L_\Delta},
```

and the reflected selected rank is

```math
a_{i_h},
\qquad
i_h\equiv -k_\Delta^{-1}(1+q_0)
\pmod {m_\Delta}.
```

Thus the corrected finite endpoint-collision condition is

```math
\boxed{
\ell_W(j(r,e))=a_{i_h}
}
```

for one of the active exact contacts $(r,e)$.  Endpoint noncollision is the
negation of these finitely many equalities; off-orbit representatives are
handled by mesh separation.

Next named lemma:

**Gap-2 Selected-Rank Avoidance Lemma.**  For fixed parent
$P/Q_{\mathrm{par}}$ and admissible $\Delta\ge1$, no active exact boundary
contact satisfies

```math
\left\lfloor\frac{j(r,e)(n-u_\Delta)}{u_\Delta}\right\rfloor
=a_{i_h},
```

except in explicitly enumerable low-boundary rows.

Status: corrected the rank coordinate and closed the support-to-compression
rank formula.  Debt 2 boundary clearance is now reduced to selected-rank
avoidance on the gap-2 rank circle plus mesh clearance for non-contact
boundaries.

---

### Entry 22 — Exact Boundary Contacts and Terminal Rank Reduction

Date: 2026-07-06  
Pertains to: **Debt 2**

Work the corrected rank-avoidance target from Entry 21.

Put

```math
U=u_\Delta=u-\Delta,
\qquad
L=L_\Delta=n-U,
\qquad
s_\Delta=\frac{L}{U},
\qquad
\tau_\Delta=1-s_\Delta=\frac{U-L}{U}.
```

For the active boundary representatives

```math
\xi_{r,e}=e-rs_\Delta\pmod1,
\qquad
r=0,1,2,3,
\qquad
 e\in\{\tau_\Delta,\tau_0\},
```

the $e=\tau_\Delta$ side is explicit:

```math
U\xi_{r,\Delta}
=U\tau_\Delta-rUs_\Delta
=(U-L)-rL
=(r+1)U-(r+1)n.
```

Thus $\xi_{r,\Delta}$ is always an orbit point, and its support index is

```math
j(r,\Delta)
\equiv n^{-1}U\xi_{r,\Delta}
\equiv -(r+1)
\pmod U.
```

Hence, for $r=0,1,2,3$,

```math
j(r,\Delta)=U-(r+1).
```

The corrected gap-2 rank formula from Entry 21 gives

```math
\ell_W(j(r,\Delta))
=
\left\lfloor\frac{(U-r-1)L}{U}\right\rfloor
=L-\left\lceil\frac{(r+1)L}{U}\right\rceil.
```

Therefore all exact contacts on the moving boundary $\tau_\Delta$ lie in the
terminal rank set

```math
\mathcal T_\Delta
=
\left\{
L-\left\lceil\frac{aL}{U}\right\rceil:
 a=1,2,3,4
\right\}
\subset \mathbb Z/L\mathbb Z.
```

The $e=\tau_0$ side has no exact orbit contact in the admissible primitive
range.  Since

```math
\tau_0=\frac{2u-n}{u},
\qquad
U\tau_0=(u-\Delta)\frac{2u-n}{u},
```

and $\gcd(u,2u-n)=\gcd(u,n)=1$, exact contact requires

```math
u\mid \Delta.
```

For admissible positive defects $0<\Delta<u$, this is impossible.  Hence the
fixed baseline boundary $\tau_0$ contributes only mesh-clearance cases, not
selected-rank collision cases.

Thus Entry 21's selected-rank avoidance reduces to the terminal-rank exclusion

```math
\boxed{
 a_{i_h}\notin\mathcal T_\Delta
}
```

where

```math
\mathcal T_\Delta
=
\left\{
L-\left\lceil\frac{L}{U}\right\rceil,
L-\left\lceil\frac{2L}{U}\right\rceil,
L-\left\lceil\frac{3L}{U}\right\rceil,
L-\left\lceil\frac{4L}{U}\right\rceil
\right\}.
```

In the Layer 2 AB range

```math
\frac12<\frac{L}{U}<1,
```

so the first two terminal ranks are always

```math
L-1,
\qquad
L-2,
```

and the remaining two are among

```math
L-2,L-3,L-4.
```

Hence $\mathcal T_\Delta$ is a subset of the last four gap-2 ranks.  Boundary
collision can occur only if the reflected selected $A$-rank is one of these
terminal gap-2 ranks.

Next named lemma:

**Terminal Selected-Rank Exclusion Lemma.**  In the positive-defect Layer 2 AB
regime, the reflected selected $A$-rank satisfies

```math
a_{i_h}\notin
\left\{
L-\left\lceil\frac{aL}{U}\right\rceil:
 a=1,2,3,4
\right\}.
```

Equivalently, the reflected selected $A$-return is not among the last four
possible gap-2 ranks generated by the moving support-window boundary.

Status: selected-rank avoidance is reduced to a terminal-rank exclusion.  The
fixed boundary $\tau_0$ is off-orbit for admissible primitive positive defects;
the moving boundary $\tau_\Delta$ contributes only the last four support
indices $U-1,U-2,U-3,U-4$, hence only terminal gap-2 ranks.  Debt 2 boundary
clearance now needs terminal selected-rank exclusion plus mesh clearance.

---

### Entry 23 — Lemma P Tail-Index Reduction

Date: 2026-07-06  
Pertains to: **Debt 2**

Use Lemma P only after the Entry 21 rank correction.

Normalize the lower-mechanical AB skeleton by

```math
q(i)\equiv q_0+ki\pmod m,
\qquad
0\le q(i)<m,
```

and

```math
c_i=1
\iff
q(i)\ge m-k.
```

Let

```math
C_i=\sum_{r<i}c_r.
```

Then, with $0\le q_0<m$,

```math
q_0+ki=mC_i+q(i).
```

Lemma P gives

```math
q(i_h)=m-1.
```

Therefore

```math
c_{i_h}=1,
\qquad
C_{i_h+1}=C_{i_h}+1.
```

Thus the reflected selected $A$-rank from Entry 21 is, in gap-2 rank
coordinates,

```math
a_{i_h}
=b_0+3i_h+2+C_{i_h+1}
=b_0+3i_h+3+C_{i_h}
\pmod L,
```

where

```math
L=3m+k=n-u_\Delta.
```

If the gap-2 rank origin is chosen so $b_0=0$, then

```math
a_i=3i+2+C_{i+1},
\qquad
0\le a_i<L,
```

and the terminal distance is

```math
d_i:=L-1-a_i
=3(m-1-i)+k-C_{i+1}.
```

For the reflected index, Lemma P gives $C_{i_h+1}=C_{i_h}+1$, hence

```math
d_{i_h}
=3(m-1-i_h)+k-C_{i_h}-1
\ge 3(m-1-i_h).
```

In the Layer 2 slope window

```math
\frac{11}{7}<\frac n{u_\Delta}<\frac85,
```

one has

```math
\frac47<\frac LU<\frac35,
\qquad U=u_\Delta.
```

Therefore Entry 22's terminal set sharpens to

```math
\mathcal T_\Delta
=
\{L-1,L-2,L-3\},
```

because

```math
\left\lceil\frac LU\right\rceil=1,
\qquad
\left\lceil\frac{2L}{U}\right\rceil=2,
\qquad
\left\lceil\frac{3L}{U}\right\rceil=2,
\qquad
\left\lceil\frac{4L}{U}\right\rceil=3.
```

Thus terminal collision requires

```math
d_{i_h}\in\{0,1,2\}.
```

But $d_{i_h}\ge 3(m-1-i_h)$.  Hence terminal collision can occur only if

```math
i_h=m-1.
```

Conversely, if $i_h=m-1$, then $c_{m-1}=1$ by Lemma P, so

```math
C_{m-1}=k-1,
\qquad
a_{i_h}=L-1,
```

which is exactly terminal.

Therefore the Entry 22 terminal-rank exclusion is equivalent, under the
$b_0=0$ rank-origin convention, to the single tail-index exclusion

```math
\boxed{
 i_h\ne m-1
}
```

or, using Lemma P's congruence,

```math
q(m-1)\ne m-1
\iff
q_0-k\not\equiv -1\pmod m
\iff
q_0\not\equiv k-1\pmod m.
```

This is the clean remaining condition.  Lemma P proves that the reflected cut
has top mechanical coordinate; it does not by itself exclude that top
coordinate from occurring at the final run index.  The missing input is the
origin convention / parent-anchor placement of $q_0$ relative to the gap-2
rank origin.

Next named lemma:

**Reflected Tail-Index Exclusion Lemma.**  With the Layer 2 parent-anchor
origin convention used in Lemma P, the reflected top cut is not the final
run-skeleton index:

```math
i_h\ne m-1
```

or equivalently

```math
q_0\not\equiv k-1\pmod m.
```

Status: terminal selected-rank exclusion is reduced to a single origin-sensitive
tail-index exclusion.  If the parent-anchor convention proves
$q_0\not\equiv k-1\pmod m$, then the exact-contact part of Debt 2 boundary
clearance is closed; only mesh clearance for off-orbit boundary representatives
remains on this branch.

---

### Entry 24 — Parent-Anchor Translation of Tail Exclusion

Date: 2026-07-06  
Pertains to: **Debt 2**

Translate Entry 23 into the actual Lemma P parent-anchor objects.

Lemma P uses

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n,
\qquad
p=parent_P+2,
```

and

```math
i_h=phase\_to\_index[q_h].
```

Entry 23 reduced exact boundary collision to

```math
i_h=m-1.
```

Therefore tail collision is not intrinsically a Green-kernel event.  It is the
pure indexing condition

```math
phase\_to\_index[q_h]=m-1.
```

Let the rooted list of `A -> B` transition phases be

```math
q_0^{AB},q_1^{AB},\ldots,q_{m-1}^{AB},
```

in the same cyclic order used by L2-F12/L2-F22.  Then Entry 23 becomes

```math
i_h=m-1
\iff
q_h=q_{m-1}^{AB}.
```

Equivalently, since $q_{m-1}^{AB}$ is the predecessor of the rooted transition
$q_0^{AB}$ in the cyclic AB-boundary list,

```math
i_h=m-1
\iff
q_h=\operatorname{pred}_{AB}(q_0^{AB}).
```

Thus the desired exclusion is

```math
\boxed{
q_h\ne\operatorname{pred}_{AB}(q_0^{AB})
}
```

or, substituting the parent anchor,

```math
\boxed{
 p+\Chi_{\mathrm{rab}}-h
 \not\equiv \operatorname{pred}_{AB}(q_0^{AB})
 \pmod n.
}
```

This is the phase-language version of

```math
q_0\not\equiv k-1\pmod m.
```

The parent-anchor route should therefore prove the following sharper statement:

the reflected AB boundary selected by $p+\Chi_{\mathrm{rab}}-h$ is not the
last AB boundary before the rooted AB origin.

In local word terms, Lemma P says $q_h$ is an `A -> B` transition with local
pattern

```text
10110
```

and top lower-mechanical coordinate.  Entry 23 shows that a collision occurs
only if this top-coordinate transition is also the terminal transition of the
rooted AB list.  Hence the remaining origin fact is exactly:

```math
\operatorname{root}_{AB}
\notin
( q_h, \operatorname{next}_{AB}(q_h) ]_{AB}
```

where the interval is in AB-boundary cyclic order.  If the rooted AB origin is
placed at the parent active phase $p$, this becomes the finite phase-order
claim

```math
p\notin
( p+\Chi_{\mathrm{rab}}-h,
   \operatorname{next}_{AB}(p+\Chi_{\mathrm{rab}}-h) ]_{AB}.
```

So the tail-index exclusion should be promoted as an L2/L1 interface lemma,
not proved from Lemma P alone.

Next named lemma:

**Parent-Anchor Nonterminality Lemma.**  Under the L1 parent-anchor rooting and
L2 reflected AB-boundary convention,

```math
phase\_to\_index[p+\Chi_{\mathrm{rab}}-h]\ne m-1.
```

Equivalently,

```math
q_0\not\equiv k-1\pmod m.
```

Status: the remaining exact-contact obstruction is now identified as a
parent-anchor origin-placement fact.  Lemma P supplies top mechanical
coordinate; the missing interface lemma must show the parent-rooted AB list
places that top-coordinate reflected boundary away from the terminal AB index.
If this lemma holds, Entry 23 closes terminal selected-rank exclusion, and
Entry 22 closes exact endpoint contacts for Debt 2 boundary orientation.

---

### Entry 25 — Parent-Anchor Predecessor Test

Date: 2026-07-06  
Pertains to: **Debt 2**

Push Entry 24 to its final local form.

Assume the L2 rooted AB list is anchored at the L1 parent active phase:

```math
q_0^{AB}=p.
```

Then the only remaining exact-contact obstruction is

```math
q_h=\operatorname{pred}_{AB}(p),
\qquad
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n.
```

Equivalently,

```math
\Chi_{\mathrm{rab}}-h
\equiv
\operatorname{pred}_{AB}(p)-p
\pmod n.
```

Since $q_h$ is itself an `A -> B` transition by Lemma P, the obstruction says
that this reflected transition is the **immediate predecessor** of the parent
root in AB-boundary order.

Let

```math
\delta_{AB}^{-}(p)
:=p-\operatorname{pred}_{AB}(p)
\pmod n
```

be the phase distance from the predecessor AB-boundary to the parent root.
Then tail collision is exactly

```math
\boxed{
 h\equiv \Chi_{\mathrm{rab}}+\delta_{AB}^{-}(p)
 \pmod n.
}
```

Thus Parent-Anchor Nonterminality is equivalent to the local exclusion

```math
\boxed{
 h\not\equiv \Chi_{\mathrm{rab}}+\delta_{AB}^{-}(p)
 \pmod n.
}
```

Because $h$ is the reflected witness offset, this is now an L1/L2 compatibility
condition between the reflected-witness offset and the predecessor block of the
parent AB root.

In gap-2 rank coordinates, the same obstruction has the form

```math
\operatorname{rank}_W(q_h)=a_{m-1}=L-1.
```

Thus the predecessor test can also be written as

```math
\ell_W(q_h)=L-1.
```

Using Entry 21's rank formula, if $q_h$ is represented by support index
$j_h$, this is

```math
\left\lfloor\frac{j_h(n-u_\Delta)}{u_\Delta}\right\rfloor=L-1.
```

Since $0\le j_h<u_\Delta$ and $L=n-u_\Delta$, this inequality is equivalent to

```math
j_h\ge u_\Delta-\left\lfloor\frac{u_\Delta}{L}\right\rfloor.
```

In the Layer 2 window

```math
\frac47<\frac{L}{u_\Delta}<\frac35,
```

one has

```math
1<\frac{u_\Delta}{L}<\frac74,
\qquad
\left\lfloor\frac{u_\Delta}{L}\right\rfloor=1.
```

Hence tail collision is equivalent to the single support-index identity

```math
\boxed{
 j_h=u_\Delta-1.
}
```

Therefore the remaining parent-anchor obstruction has three equivalent forms:

```math
phase\_to\_index[q_h]=m-1,
```

```math
q_h=\operatorname{pred}_{AB}(p),
```

and

```math
j_h=u_\Delta-1.
```

The last form is strongest: it says the reflected Lemma-P phase is the final
support orbit point before wraparound.  This should be directly incompatible
with the parent-anchor formula unless the low-boundary exceptional row is
present.

Final exact-contact target:

**Parent-Anchor Final-Support Exclusion.**  Under the determinant-parent anchor
$p=P+2$ and positive defect $u_\Delta=u-\Delta$, the Lemma-P reflected phase

```math
q_h\equiv p+\Chi_{\mathrm{rab}}-h\pmod n
```

is not represented by the final support index

```math
j_h=u_\Delta-1
```

outside the explicitly enumerable low-boundary regime.

If this holds, then

```math
j_h\ne u_\Delta-1
\Rightarrow
q_h\ne\operatorname{pred}_{AB}(p)
\Rightarrow
i_h\ne m-1
\Rightarrow
a_{i_h}\notin\mathcal T_\Delta.
```

So the exact-contact branch of Debt 2 closes as:

```text
Parent-Anchor Final-Support Exclusion
=> Parent-Anchor Nonterminality
=> Reflected Tail-Index Exclusion
=> Terminal Selected-Rank Exclusion
=> exact endpoint-contact clearance.
```

Status: the parent-anchor obstruction is reduced to one final support-index
exclusion.  This is the sharpest local form of the exact-contact part.  It is
not yet a proved formal lemma unless the L1/L2 parent-anchor convention already
implies $j_h\ne u_\Delta-1$; otherwise this is the next lemma to promote and
prove directly from the parent phase formula.

---

### Entry 26 — Terminal Contact Orientation Probe Settlement

Date: 2026-07-06  
Pertains to: **Debt 2**

Compute probes on the exact-contact branch show that terminal selected-rank
cases are real and must be classified, not excluded.

Stable invariant:

```math
i_h=m-1
\Longrightarrow
a_{i_h}=L-1.
```

Empirical terminal orientation classes found across available L2-R28 panels:

```text
direct_support, r=0  -> endpoint_tie
direct_support, r=1  -> same_arc
shifted_support      -> convention-shifted terminal presentation, nonreverse
```

No terminal probe produced a reverse cross-arc case:

```math
i_h=m-1
\Longrightarrow
\operatorname{orientation}\ne\operatorname{reverse\_cross}
```

in all tested panels.

Important falsifications:

1. The exclusion target

   ```math
   i_h\ne m-1
   ```

   is false in the current repository convention.

2. The literal support-index target

   ```math
   i_h=m-1\Rightarrow j_h=U-1
   ```

   is convention-sensitive and false as a displayed support-representative
   statement.

3. The strict rank-depth target

   ```math
   i_h=m-1\Rightarrow r_{\mathrm{rank}}=0
   ```

   is too strong: three direct-support rows at $h=3$ appear as $r=1$, all
   same-arc and nonreverse.

Probe outputs recorded under `working_data/abc_layer2/`:

```text
terminal_seam_orientation_probe
terminal_contact_depth_orientation_probe
terminal_unmatched_resolution_probe
terminal_rank_r0_invariant_probe
```

Proof-facing consequence: the formal contact-branch proof should not contain
probe summaries or CSV references.  It should state only the reduced formal
lemma target:

**Terminal Nonreverse Orientation Lemma.**  In the large-row Layer 2 regime, if
an exact-contact reflected collision has terminal selected rank
$a_{i_h}=L-1$ equivalently $i_h=m-1$, then its active orientation presentation
is endpoint-tie, same-arc, good cross-arc, or a finite low-boundary exception;
in particular it is not reverse cross-arc.

The formal proof document should retain:

```text
fixed boundary tau_0: no exact contact;
moving boundary tau_Delta: exact contact candidates r=0,1,2,3;
terminal selected-rank reduction: contact obstruction implies i_h=m-1 and a_i_h=L-1;
remaining formal input: Terminal Nonreverse Orientation Lemma.
```

The formal proof document should avoid:

```text
probe counts;
CSV/log paths;
empirical summaries;
claims of all-row classification;
literal final-support exclusion;
r=0-only rank-depth claims.
```

Status: exact-contact branch is reduced to a clean proof-facing orientation
lemma.  Compute evidence supports nonreverse terminal orientation, but the
formal document should cite only the lemma once proved or list it as the
remaining input.

---

### Entry 27 — Large-Row Terminal Nonreverse Support

Date: 2026-07-06  
Pertains to: **Debt 2**

Follow-up terminal-orientation support was extended beyond existing L2-R28
small panels by adding arithmetic-only large parent-ray terminal samples.
These large samples do not construct full length-$n$ words for $n>10^{20}$;
they test the terminal rank, support-phase, and seam-orientation formulas
arithmetically in the regime where the channel is intended to open.

Observed terminal-row totals:

```text
existing L2-R28 terminal rows: 27
large parent-ray terminal samples: 45
total terminal rows recorded: 72
large terminal rows: 45
failures: 0
reverse_cross rows: 0
unknown orientation rows: 0
```

Observed terminal orientation classes:

```text
endpoint_tie: 24
same_arc: 12
shifted_support_nonreverse: 36
```

Direct-support terminal depths observed:

```text
r=0 and r=1 only;
no r=2 or r=3 terminal reverse cases.
```

Stable proof-facing invariant supported by the arithmetic large-row samples:

```math
i_h=m-1
\Longrightarrow
a_{i_h}=L-1,
```

and terminal orientation is nonreverse across endpoint, same-arc, and
shifted-support presentations:

```math
i_h=m-1
\Longrightarrow
\operatorname{orientation}\ne\operatorname{reverse\_cross}.
```

This supports the intended large-row formal lemma:

**Terminal Nonreverse Orientation Lemma.**  In the large-row Layer 2 regime, an
active reflected exact-contact collision with terminal selected rank
$a_{i_h}=L-1$ equivalently $i_h=m-1$ is endpoint-tie, same-arc, good cross-arc,
or shifted-support nonreverse; in particular it is not reverse cross-arc.

Status: stop searching for stronger location invariants on the contact branch.
The next formal work is to state/prove the Terminal Nonreverse Orientation
Lemma or leave it as the single remaining input in the exact-contact proof.

---

### Entry 28 — Terminal Seam Algebraic Target

Date: 2026-07-06  
Pertains to: **Debt 2**

Current exact-contact invariant:

```math
i_h=m-1
\Longrightarrow
a_{i_h}=L-1.
```

Since selected $A$-return ranks satisfy

```math
a_i=b_{i+1}-1,
```

terminality gives

```math
b_{i_h+1}=0,
\qquad
a_{i_h}=L-1.
```

Thus the reflected terminal selected return is not best understood as a
literal support-index event.  It is a rank-seam event at

```math
(L-1,0)
```

on the gap-2 rank circle.

Discarded overstrong targets:

```text
i_h != m-1;
i_h=m-1 => j_h=U-1;
i_h=m-1 => r=0 only.
```

Surviving target:

```math
i_h=m-1
\Longrightarrow
\operatorname{orientation}\ne\operatorname{reverse\_cross}.
```

Algebraic route:

1. Use Lemma P and the selected-rank formula to prove

```math
i_h=m-1
\Longrightarrow
b_{i_h+1}=0,
\qquad
a_{i_h}=L-1.
```

2. Treat exact moving-boundary support presentations as representatives of this
   terminal seam.  Direct presentations may appear as endpoint seam or same-arc
   predecessor; shifted-support presentations are coordinate conventions.
3. Prove a terminal seam cannot be a strict reverse cross-arc pair.  Reverse
   cross-arc requires endpoints in opposite open arcs in the bad direction; the
   terminal seam is boundary-tied, same-arc, or good-cross.

Next named lemma:

**Terminal Seam Nonreverse Lemma.**  In the large-row Layer 2 regime, if an
active exact-contact reflected collision has terminal selected rank
$a_{i_h}=L-1$, equivalently $i_h=m-1$, then its AB rank-seam presentation is not
a strict reverse cross-arc ballot obstruction.

Status: contact branch should now be pushed algebraically through rank-seam
orientation, not by further location exclusion.

---

### Entry 29 — Terminal Seam Nonreverse Algebra

Date: 2026-07-06  
Pertains to: **Debt 2**

Current terminal invariant:

```math
i_h=m-1
\Longrightarrow
a_{i_h}=L-1.
```

Use the AB block coordinates

```math
b_{i+1}=b_i+3+c_i,
\qquad
a_i=b_{i+1}-1,
\qquad
C_i=\sum_{t<i}c_t.
```

Lifted representatives:

```math
b_i=3i+C_i,
\qquad
a_i=3i+2+C_{i+1}.
```

In the terminal case, Lemma P gives

```math
q(i_h)=m-1.
```

Since $k\ge1$ in the Layer 2 AB regime,

```math
q(i_h)=m-1\ge m-k,
```

so

```math
c_{i_h}=1.
```

If $i_h=m-1$, then

```math
c_{m-1}=1.
```

Also

```math
C_m=k,
\qquad
L=3m+k.
```

Hence

```math
b_m=3m+C_m=3m+k=L\equiv0\pmod L,
```

and

```math
a_{m-1}=b_m-1=L-1.
```

Since $c_{m-1}=1$, the terminal AB block has length

```math
3+c_{m-1}=4.
```

Therefore

```math
b_{m-1}=b_m-4=L-4,
```

and the terminal block is

```math
B_{\mathrm{term}}=[L-4,L-1]
```

in lifted gap-2 rank coordinates.

Exact moving-boundary contact ranks are

```math
\ell_W(j_r)
=
L-\left\lceil\frac{(r+1)L}{U}\right\rceil,
\qquad
r=0,1,2,3.
```

In the Layer 2 AB window

```math
\frac47<\frac LU<\frac35,
```

these are

```math
r=0:\ L-1,
\qquad
r=1:\ L-2,
\qquad
r=2:\ L-2,
\qquad
r=3:\ L-3.
```

Thus every terminal exact-contact rank lies in

```math
\{L-1,L-2,L-3\}
\subset
[L-4,L-1]
=
B_{\mathrm{term}}.
```

So terminal exact contact is a terminal-block/seam event, not a strict
open-arc crossing.

Candidate formal lemma:

**Terminal Seam Nonreverse Lemma.**  In the large-row Layer 2 regime, if an
active exact-contact reflected collision has terminal selected rank

```math
a_{i_h}=L-1,
```

equivalently

```math
i_h=m-1,
```

then the relevant exact-contact rank lies in the terminal AB block

```math
B_{\mathrm{term}}=[L-4,L-1].
```

It is therefore endpoint-tie, same-arc, or good-cross, not a strict reverse
cross-arc ballot obstruction.

Remaining formal hinge:

```text
same terminal AB block or seam endpoint
=> not reverse_cross
```

This should follow directly from the definition of reverse cross-arc as a
strict crossing between opposite open arcs.  If that definition is not already
explicit, it should be added as a local orientation convention before the
lemma.

Status: the contact branch now has a compact algebraic closure route:

```text
i_h=m-1
=> c_{m-1}=1
=> terminal block [L-4,L-1]
=> all terminal exact-contact ranks lie in that block
=> not strict reverse_cross.
```
