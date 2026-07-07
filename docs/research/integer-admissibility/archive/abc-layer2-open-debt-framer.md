# ABC Layer 2 — Open Debt Framer

Date: 2026-07-06

Purpose: give a theory agent a compact, directed map of the remaining
discovery-level Layer 2 proof debts after the endpoint-root formalization.

This is not a formal proof document.  It is a work-framing note.  Formal
claims should ultimately be promoted into canonically named proof documents.

Canonical formal documents currently available:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.
- **IAP-L1-FP** — ABC Layer 1 Formal Proof.
- **IAP-L2-FP** — ABC Layer 2 Formal Proof Draft.
- **IAP-ABM-FP** — AB Minimax Formal Proof, named dependency pending
  expansion.
- **IAP-CB-FP** — ABC Cycle-Bound Formal Proof, named dependency pending
  expansion.

---

## Current Closure Boundary

The endpoint-root / multiplier-extremal branch should be treated as closed
for current theory work:

```text
Layer 1 rooted AB handoff
+ balanced binary run skeleton
+ Lemma N row upper-approximant exclusion
+ Lemma P parent-anchor top-cut congruence
=> reflected cut is the unique affine-barrier cut
=> reflected cut has positive suffix clearance
=> reflected cut is an endpoint root.
```

In the formal draft this is **IAP-L2-FP**, L2-F15 through L2-F23.

Do not reopen broad L2-R28 endpoint-root existence or membership unless a
specific error is found in Lemma N, Lemma P, or the affine-barrier chain.

The remaining discovery work starts after endpoint-root membership.  The
endpoint-root theorem supplies the multiplier inequality

```math
A_t>P_{\mathrm{cyc}}
\qquad(1\le t<m),
```

but it does not by itself prove the full reflected run-minimum theorem

```math
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0.
```

---

## Debt 1 — CG-5 Source Dominance and Tie Classification

### Formal Target

Root the run recurrence at the reflected cut $i_h$:

```math
\phi_{t}=A_t\phi_0+S_t,
\qquad
G_t=S_t-(1-A_t)\phi_0=\phi_t-\phi_0.
```

Prove

```math
\boxed{
G_t\ge0
\qquad
1\le t<m.
}
```

Expected strengthening:

```math
G_t>0
```

for primitive skeletons, with equality only at proper periods in imprimitive /
repeated skeletons.

### What Is Already Proved

IAP-L2-FP proves:

1. the run recurrence;
2. the identity $G_t=\phi_t-\phi_0$;
3. the implication $G_t\ge0\Rightarrow A_t>P_{\mathrm{cyc}}$;
4. endpoint-root membership, hence $A_t>P_{\mathrm{cyc}}$ for every proper
   forward interval from the reflected cut.

Thus multiplier extremality is available as a necessary condition already
satisfied by the reflected cut.  The open step is source dominance.

### Useful Equivalent Forms

Complement-tail form:

```math
\phi_0=B_t\phi_t+T_t,
\qquad
A_tB_t=P_{\mathrm{cyc}},
\qquad
T_t>0.
```

Then

```math
G_t\ge0
\iff
T_t\le(1-B_t)\phi_0.
```

Forward-source form:

```math
G_t=S_t-(1-A_t)\phi_0.
```

Increment form:

```math
G_{t+1}-G_t=\phi_{t+1}-\phi_t.
```

The intended proof likely needs a balanced/Christoffel lower bound on the
transported $A$-source along every proper interval whose multiplier is already
endpoint-extremal.

### Suggested Lemma Shape

**CG-5 Lemma.**  For the rooted binary run skeleton
$B^{2+c_i}A$ supplied by IAP-L2-FP, if the root $i_h$ is the top mechanical
affine-barrier cut, then every proper interval satisfies

```math
S_t\ge(1-A_t)\phi_0.
```

Moreover equality occurs iff the interval endpoint is a period return of an
imprimitive skeleton.

### Theory-Agent Instructions

1. Work in the compressed run-pair system first, not the original parity word.
2. Treat endpoint-root membership as an input theorem.
3. Try to express $S_t$ as a weighted count of $A$-sources over a Christoffel
   interval.
4. Compare the source lower bound to the fixed-point allowance
   $(1-A_t)\phi_0$.
5. Separate primitive strictness from imprimitive tie classification.

### 2026-07-06 Progress Note — Backward Product Closure Route

Debt 1 appears reducible to a termwise backward-product comparison, using the
constant source in the collapsed run-pair recurrence.

In the Layer 2 window every run pair is

```math
B^{2+c_i}A,
\qquad c_i\in\{0,1\},
```

so L2-F12 gives

```math
\gamma_i=
\left(\frac34\right)\left(\frac98\right)^{2+c_i},
\qquad
h_i=H_i=\frac32.
```

Put

```math
r=\frac98,
\qquad
\gamma_i=\gamma_0 r^{c_i},
\qquad
\gamma_0=\frac{243}{256}=r^{-\lambda_*}.
```

For a cut $i$, define the backward length-$L$ product

```math
\Pi_i(L)=\prod_{s=1}^{L}\gamma_{i-s}.
```

If $N_i(L)$ is the number of `1` bits in the backward interval
$[i-L,i)$, then

```math
\Pi_i(L)=r^{N_i(L)-\lambda_*L}.
```

The cyclic fixed point of the affine recurrence satisfies

```math
\phi_i=
\frac{3/2}{1-P_{\mathrm{cyc}}}
\sum_{L=0}^{m-1}\Pi_i(L),
\qquad
P_{\mathrm{cyc}}=r^{k-\lambda_*m}<1.
```

For the reflected cut $i_h$, L2-F20 gives the floor identity

```math
\lfloor\lambda_*L-\delta_*\rfloor=\lfloor\alpha L\rfloor.
```

The affine-barrier condition at $i_h$ gives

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

Since $r>1$, this implies the termwise product domination

```math
\Pi_i(L)\ge\Pi_{i_h}(L)
\qquad(0\le L<m),
```

and therefore

```math
\phi_i\ge\phi_{i_h}
\qquad\text{for every cut }i.
```

Taking $i=i_h+t$ gives

```math
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0.
```

Strictness should follow as follows.  In the primitive case, equality for a
nonzero shift would force

```math
N_i(L)=\lfloor\alpha L\rfloor
\qquad(1\le L<m),
```

so the shifted cut would have the same top mechanical coordinate as $i_h$,
contradicting the singleton barrier from L2-F21.  In the imprimitive case,
equality occurs exactly at period returns of the repeated skeleton; non-period
shifts have at least one strict suffix-count inequality and hence
$\phi_i>\phi_{i_h}$.

Suggested formal promotion: add a new lemma after L2-F23, tentatively
`L2-F24 — CG-5 Backward Product Source Dominance`, and then renumber the
current Layer 2 output / remaining-branches sections.

---

## Debt 2 — Leg B Transport Closure for $\Psi_\Delta<0$

### Formal Target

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

### What Is Already Proved

IAP-L2-FP proves:

1. the exact clearance decomposition;
2. the tropical minimum response;
3. the reflected-witness sufficient inequality;
4. the transport cocycle expression for $T_{\mathrm{drift}}$;
5. the two-arc Green kernel for $z_2-\mu_\Delta z_{s_h}$.

What remains is not algebraic rewriting.  It is a lower bound.

### Decomposition to Prove

The reflected-witness left side should be split as

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta.
```

The two cuts $2$ and $s_h$ split the sum into two transported source masses.
The proof should show that these source masses, plus the finite drift term,
dominate the baseline threshold:

```math
\text{transported source mass}
+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
```

### Drift Subproblem

The drift term is finite and segment-local:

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

If $\Pi(v^\Delta)=\Pi(v^0)$, this simplifies to

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi_*}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

The theory task is to classify when $T_{\mathrm{drift}}$ is harmless,
beneficial, or potentially adverse, and then prove the adverse cases are
overpowered by the transported source mass.

### Suggested Lemma Shape

**Leg B Source-Mass Lemma.**  At the reflected phase $s_h$, the repointed
Green source satisfies

```math
z_2-\mu_\Delta z_{s_h}
\ge
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}+\eta,
```

with $\eta>0$ outside explicitly classified finite or periodic boundary cases.

**Drift Classification Lemma.**  The finite cocycle drift either has the good
sign or is bounded below by a row-scale error term that is dominated by the
two-arc source-mass margin.

### Theory-Agent Instructions

1. Do not search for a new minimizer theorem; use the reflected witness
   supplied by endpoint-root closure.
2. Work directly with the exact Green kernel and two-arc split.
3. Treat $T_{\mathrm{drift}}$ as a finite segment-cocycle object, not as an
   uncontrolled error.
4. Try to prove a margin inequality first for primitive / large rows, then
   isolate finite small-row cases.


### 2026-07-06 Progress Note — Signed Source-Mass Reduction

Debt 2 should be split into two separate estimates:

1. a Green-kernel signed source-mass lower bound;
2. a finite parent-anchor drift absorption bound.

The exact obstruction is already reduced in L2-F6 to the witness inequality

```math
z_2-\mu_\Delta z_{s_h}+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g^0_{s_h}.
```

L2-F8 gives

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

L2-F8 gives the scalar contrasts

```math
C_I=1-B_h,
\qquad
C_{II}=\mu_\Delta\left(\frac{A_\Delta}{B_h}-1\right).
```

Therefore the reflected endpoint-root input should be used to prove the
exact good-sign window

```math
A_\Delta<B_h<1.
```

Under this window,

```math
C_I>0,
\qquad C_{II}<0.
```

Thus the Green term is positive if the forcing has the corresponding arc sign
alignment:

```math
F_k^\Delta\ge0 \quad(k\in I),
\qquad
F_k^\Delta\le0 \quad(k\in II),
```

up to the explicitly classified boundary atoms.  Since

```math
F_k^\Delta=(w_k^\Delta-w_k^0)\left(x_k^0+\frac12\right),
```

this is equivalent to a symbolic displacement statement: the positive-defect
word inserts `1`-mass on the positive kernel arc and removes `1`-mass on the
negative kernel arc.

With the convention

```math
M_I=\sum_{k\in I}R^\Delta_{k+1\to2}F_k^\Delta\ge0,
```

and

```math
M_{II}^-=
\sum_{k\in II}R^\Delta_{k+1\to s_h}(-F_k^\Delta)\ge0,
```

the Green term becomes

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

This gives the correct formal target for the first half of Debt 2:

```math
\Lambda_h(M_I+M_{II}^-)
>
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}.
```

The remaining obstruction is no longer a global Green problem.  It is the
finite drift term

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

Suggested replacement lemma package:

**L2-F25a — Reflected Good-Sign Window.**  For the reflected phase $s_h$
supplied by endpoint-root closure,

```math
A_\Delta<B_h<1.
```

**L2-F25b — Arc Source Alignment.**  Positive-defect symbolic transport places
all non-boundary positive forcing on the $C_I>0$ arc and all non-boundary
negative forcing on the $C_{II}<0$ arc.  Boundary atoms are finite and should
be listed explicitly.

**L2-F25c — Source-Mass Dominance.**  With $M_I,M_{II}^-$ as above,

```math
\Lambda_h(M_I+M_{II}^-)
>
\Psi_0+\mu_\Delta g^0_{s_h}-T_{\mathrm{drift}}.
```

**L2-F25d — Drift Absorption.**  The negative part of $T_{\mathrm{drift}}$ is
bounded by a proper fraction of the signed source mass, plus only finite
small-row exceptions:

```math
T_{\mathrm{drift}}
\ge
-\eta_{\mathrm{drift}}\Lambda_h(M_I+M_{II}^-)
-E_{\mathrm{small}},
\qquad 0\le\eta_{\mathrm{drift}}<1.
```

Then L2-F25c and L2-F25d imply the witness inequality and hence
$\Psi_\Delta<0$.


Current status: this does not close Debt 2, but it narrows it substantially.
The hard remaining step is no longer the algebraic decomposition; it is the
symbolic arc-alignment plus drift-absorption estimate.

### 2026-07-06 Refinement — Exchange / Majorization Route

The pointwise arc-alignment target may be too strong.  The necessary object is
not the raw sign pattern of

```math
F_k^\Delta=(w_k^\Delta-w_k^0)\left(x_k^0+\frac12\right),
```

but the weighted Green sum

```math
\sum_k K_h(k)F_k^\Delta.
```

Absorb the amplitude into the effective kernel

```math
\widetilde K_h(k)=K_h(k)\left(x_k^0+\frac12\right).
```

Then the Green source term is

```math
\sum_k \widetilde K_h(k)(w_k^\Delta-w_k^0).
```

Thus Debt 2 can be reframed as a rearrangement / majorization problem:

```math
\sum_k \widetilde K_h(k)w_k^\Delta
>
\sum_k \widetilde K_h(k)w_k^0,
```

with finite boundary or periodic equality cases classified separately.

The proposed symbolic mechanism is an ordered exchange decomposition

```math
w^\Delta-w^0
=
\sum_\ell(\mathbf 1_{a_\ell}-\mathbf 1_{b_\ell}),
```

where each pair means that a `1` is transported from $b_\ell$ to $a_\ell$ in
the positive-defect word.  The Green part is then

```math
\sum_\ell
\left(\widetilde K_h(a_\ell)-\widetilde K_h(b_\ell)\right).
```

The desired kernel-ordering lemma is

```math
\widetilde K_h(a_\ell)\ge \widetilde K_h(b_\ell),
```

with strict inequality for at least one exchange outside period-return or
boundary cases.

This should be proved using the mechanical/Sturmian order of the cyclic
skeleton.  The positive-defect word should differ from the determinant-one
baseline by a threshold shift in the rotation coordinates; the symmetric
difference of the two threshold windows gives the ordered exchange pairs.

The drift term should be handled by the same exchange decomposition.  Rewrite

```math
T_{\mathrm{drift}}
```

as a finite parent-segment exchange functional

```math
T_{\mathrm{drift}}
=
\sum_\ell
\left(\mathcal D(a_\ell)-\mathcal D(b_\ell)\right)
+E_\partial,
```

where $E_\partial$ contains only endpoint / finite boundary atoms.  Then prove
a blockwise domination estimate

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

Suggested replacement emphasis: do not first attempt to prove

```math
F_k^\Delta\ge0\text{ on }I,
\qquad
F_k^\Delta\le0\text{ on }II.
```

Instead prove that positive defect moves `1`-mass uphill in the effective
Green/drift potential.  The core lemma package becomes:

1. **Exchange Decomposition.**  Construct ordered pairs
   $(a_\ell,b_\ell)$ from the mechanical threshold shift.
2. **Effective Kernel Monotonicity.**  Show
   $\widetilde K_h(a_\ell)\ge\widetilde K_h(b_\ell)$.
3. **Drift Exchange Form.**  Express $T_{\mathrm{drift}}$ over the same
   exchange pairs plus finite boundary atoms.
4. **Green-Drift Domination.**  Show Green gain dominates adverse drift and
   the baseline threshold.

Current status: this is the preferred hard-point route.  It weakens the
possibly false pointwise arc-sign target to the exact majorization inequality
actually needed by the witness inequality.

## Debt 3 — Determinant-One Baseline Channel Opening

### Formal Target

For determinant-one baseline rows, prove

```math
\boxed{
\Psi_0\le0.
}
```

This is the baseline channel-opening inequality.  It is separate from the
positive-defect Leg B closure.

### What Is Already Available

IAP-L1-FP supplies:

1. determinant-one parent forcing;
2. active phase $p=P+2$;
3. anchor phase $t=2$;
4. parent-anchor factorization

   ```math
   q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
   ```

IAP-L2-FP supplies the clearance expression

```math
\Psi_0
=
\left(\frac{2^P}{\Pi_*}+\epsilon_0\right)m_A^0
-x_2^0-\frac{C_*}{\Pi_*}.
```

### Suggested Lemma Shape

**Baseline Channel Lemma.**  For every determinant-one baseline row in the
Layer 0 survivor strip and Layer 1 parent-cylinder branch,

```math
\left(\frac{2^P}{\Pi_*}+\epsilon_0\right)m_A^0
\le
x_2^0+\frac{C_*}{\Pi_*}.
```

Equivalently, the real parent-anchor cap image at phase $2$ lies at or below
the centered comparison threshold.

### Theory-Agent Instructions

1. Start from determinant-one identity $Qn-Pu=1$ and the active phase
   $p=P+2$.
2. Substitute the parent-anchor transport formula into $\Psi_0$.
3. Use AB minimax only through the named formal dependency **IAP-ABM-FP**.
4. Look for a direct determinant-one cancellation or a one-sided monotonicity
   statement along semiconvergent chains.
5. Separate true determinant-one baselines from positive-defect shifted rows.

---

