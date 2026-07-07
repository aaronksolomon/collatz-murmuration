# ABC Layer 2 — Theory Debt Ledger 02

Date: 2026-07-06

This ledger continues
[`abc-layer2-debt-ledger-01.md`](./abc-layer2-debt-ledger-01.md).  Ledger 01
contains the full discovery history through Entry 29.  This Ledger 02 keeps
the stable debt register, updates the debt statuses, and starts a fresh entry
sequence.

This is not a formal proof document.  It is a theory-facing ledger: stable debt
definitions are collected first, and subsequent theory-agent contributions are
appended as numbered entries tagged by debt.

Canonical formal documents currently available:

- **IAP-L0-FP** — ABC Layer 0 Formal Proof.
- **IAP-L1-FP** — ABC Layer 1 Formal Proof.
- **IAP-L2-FP** — ABC Layer 2 Formal Proof Draft.
- **IAP-L2-D2CB-FP** — ABC Layer 2 Debt 2 Contact-Branch Formal Proof.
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

The exact-contact reverse-cross sub-branch of Debt 2 is also closed in
**IAP-L2-D2CB-FP**:

```text
reflected exact contact
=> terminal selected rank a_i_h=L-1
=> reflected tail index i_h=m-1
=> c_{m-1}=1
=> terminal AB block [L-4,L-1]
=> all terminal exact-contact ranks lie in that block
=> not strict reverse_cross.
```

The remaining discovery work starts after endpoint-root membership and after
exact-contact nonreverse clearance.

---

### Debt 1 — CG-5 Source Dominance and Tie Classification

**Current status:** source dominance closed in **IAP-L2-FP** as
`L2-F24 — CG-5 Backward Product Source Dominance`.  The remaining work is the
tie-classification refinement: prove primitive strictness $G_t>0$ for nonzero
shifts and classify equality by period returns in imprimitive / repeated
skeletons.

Root the run recurrence at the reflected cut $i_h$:

```math
\phi_t=A_t\phi_0+S_t,
\qquad
G_t=S_t-(1-A_t)\phi_0=\phi_t-\phi_0.
```

Closed nonnegativity target:

```math
\boxed{
G_t\ge0
\qquad
1\le t<m.
}
```

Remaining refinement:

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
   interval from the reflected cut;
5. backward-product source dominance, proving $G_t\ge0$ for every proper shift.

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

**Current status:** active, with the exact-contact reverse-cross sub-branch
closed in **IAP-L2-D2CB-FP**.  The remaining Debt 2 work is the transported
source-mass bound, drift-spike / $\Pi$-change classification, and finite
small-row handling needed for the closure value $\Psi_\Delta<0$.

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

Already available from **IAP-L2-D2CB-FP**:

1. fixed-boundary exact contacts are absent;
2. moving-boundary exact contacts reduce to terminal selected-rank cases;
3. terminal selected-rank cases lie in the terminal AB block $[L-4,L-1]$;
4. terminal exact contacts are not strict reverse cross-arc obstructions.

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

**Current status:** active.  This is separate from positive-defect Leg B and
from the exact-contact reverse-cross closure.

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

### Entry 1 — Source Dominance to Leg B Transport Orientation

Date: 2026-07-06
Pertains to: Debt 2

After L2-F24, the next useful proof step is not another endpoint-root or
mechanical-word step.  It is a transport-orientation bridge from source
dominance to the two-arc Leg B kernel.

Root at the reflected cut $i_h$ and set

```math
A_t=\prod_{r=0}^{t-1}\gamma_{i_h+r},
\qquad
P_{\mathrm{cyc}}=\prod_{r=0}^{m-1}\gamma_r.
```

L2-F24 gives

```math
G_t=\phi_{i_h+t}-\phi_{i_h}\ge0
\qquad(1\le t<m).
```

By the multiplier conclusion already recorded in L2-F13,

```math
G_t\ge0
\Longrightarrow
A_t>P_{\mathrm{cyc}}.
```

Hence the complementary product satisfies

```math
B_t=\frac{P_{\mathrm{cyc}}}{A_t}<1.
```

Thus source dominance already gives the required subcycle product separation,
provided the relevant Leg B transport factor is the correct oriented prefix or
complement of this interval.

Candidate next lemma:

```text
L2-F24B — Reflected Transport Orientation Lemma

Identify the reflected interval product R^Delta_{p -> s_h} from L2-F8--L2-F9
with either A_t, B_t, or a fixed local-window normalization times one of them.
Then source dominance gives the leading upper sign R^Delta_{p -> s_h}<1, or the
corresponding normalized inequality.  The remaining lower sign is the matched
opposite rooted-interval product separation, plus the centered-gate correction.
```

Very compact compute / code-agent request:

```text
Verify transport orientation for L2-F24 -> L2-F8/L2-F9.

Goal: identify the run-skeleton product A_t or complementary product B_t with
the leading reflected transport factor R^Delta_{p->s_h} in

    B_h = mu_Delta R^Delta_{2->s_h}
        = R^Delta_{p->s_h} + epsilon_Delta R^Delta_{2->s_h}.

Use current repo notation. Inputs: reflected cut i_h, reflected witness s_h,
active phase p=P+2, run-pair gamma_i=(3/4)(9/8)^(2+c_i), bit-level transport
R^Delta, and the 10110 local centered-gate window.

Return:
1. exact index relation among p, s_h, i_h, and i_h+t;
2. whether R^Delta_{p->s_h} equals A_t, B_t, or a fixed local correction times
   one of them;
3. the explicit correction from the 10110 window if present;
4. the exact resulting inequality needed for A_Delta < B_h < 1.
```

This reduces the next Debt 2 task to orientation bookkeeping plus the finite
centered-gate perturbation.  The endpoint-root/source-dominance branch should
not be reopened for this step.
