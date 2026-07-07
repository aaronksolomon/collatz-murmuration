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

**Current status:** active, with the upper reflected transport sign closed in
**IAP-L2-FP** as `L2-F26 — Reflected Transport Orientation and Finite Anchor
Table`, and with the exact-contact reverse-cross sub-branch closed in
**IAP-L2-D2CB-FP**.  The remaining Debt 2 work is the lower two-arc sign /
kernel positivity window, transported source-mass bound, drift-spike /
$\Pi$-change classification, and finite small-row handling needed for the
closure value $\Psi_\Delta<0$.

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
5. two-arc Green kernel for $z_2-\mu_\Delta z_{s_h}$;
6. source-dominance subcycle product separation, `L2-F25`;
7. reflected transport orientation and finite anchor table, `L2-F26`, proving
   $R^\Delta_{p\to s_h}<1$.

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

### Entry 2 — Probe Resolution of Reflected Transport Orientation

Date: 2026-07-06
Pertains to: Debt 2

General probe result:

```text
Samples: 63
Product identities resolved: 63/63
q_h == rDelta: 63/63
R^Delta_{p->s_h} < 1: 63/63
Complementary run factor < 1: 63/63
Relation classes:
  direct_AtoB_anchor: 7
  next_AtoB_local_correction: 56
```

Main resolved identity:

```math
R^\Delta_{p\to s_h}
=
R^\Delta_{p\to p^+}\,B_t,
```

where $p^+$ is the next $A\to B$ cut after $p$, and $B_t$ is the L2-F24
complementary product from $p^+$ back to the reflected cut $i_h$.

This closes the orientation ambiguity from Entry 1 at probe level.  The Leg B
transport factor is the source-dominance complementary product, multiplied by a
finite local anchor factor from $p$ to the next $A\to B$ cut.

Since L2-F24/L2-F13 give

```math
B_t<1,
```

the remaining upper-sign task is reduced to the local anchor bound

```math
\boxed{
R^\Delta_{p\to p^+}\,B_t<1.
}
```

The probe verifies this in all 63 sampled cases.  The formal target should now
be split into two finite/local cases:

```text
Case 1: direct_AtoB_anchor.
Here p=p^+, so R^Delta_{p->p^+}=1 and R^Delta_{p->s_h}=B_t<1 directly.

Case 2: next_AtoB_local_correction.
Here R^Delta_{p->s_h}=R^Delta_{p->p^+} B_t.  Prove the local 10110 anchor
correction cannot overcome the strict complementary-product margin B_t<1.
```

Suggested next formal lemma:

```text
L2-F24B — Reflected Transport Orientation and Local Anchor Bound

Let p=P+2, let p^+ be the next A->B cut after p, and let s_h be the reflected
witness.  Then

    R^Delta_{p->s_h}=R^Delta_{p->p^+} B_t,

where B_t is the L2-F24 complementary product from p^+ to the reflected cut
interval.  Moreover:

1. in direct_AtoB_anchor cases, R^Delta_{p->p^+}=1;
2. in next_AtoB_local_correction cases, R^Delta_{p->p^+} is the fixed local
   10110 correction;
3. in both cases, R^Delta_{p->p^+} B_t<1.

Therefore R^Delta_{p->s_h}<1.
```

Compact compute / code-agent request:

```text
Formalize L2-F24B from probe data.

Use current notation.  Prove symbolically:

    R^Delta_{p->s_h}=R^Delta_{p->p^+} B_t,

where p=P+2, p^+ is the next A->B cut after p, and B_t is the L2-F24
complementary product from p^+ back to reflected cut i_h.

Split cases:
1. direct_AtoB_anchor: show p=p^+, correction=1, hence R^Delta_{p->s_h}=B_t<1.
2. next_AtoB_local_correction: derive the fixed correction from the local 10110
   window and prove correction * B_t < 1.

Also record q_h == rDelta identity and explain why it aligns the reflected
witness index with the transport endpoint s_h.

Return a compact lemma/proof block suitable for promotion into IAP-L2-FP.
```

Net reduction: Debt 2 upper transport sign is now a finite local-anchor bound
plus an already-closed L2-F24 complementary-product inequality.  The remaining
open direction is the lower two-arc sign needed for the full good-kernel window,
then drift/forcing domination.

### Entry 3 — Push Target: Finite Anchor Margin for L2-F24B

Date: 2026-07-06
Pertains to: Debt 2

The next target should be stated as a finite local margin lemma, not as a broad
transport problem.

From Entry 2, the resolved orientation is

```math
R^\Delta_{p\to s_h}
=
R^\Delta_{p\to p^+}\,B_t,
```

with $B_t<1$ supplied by L2-F24/L2-F13.  Therefore the remaining upper transport
sign is exactly

```math
\boxed{
R^\Delta_{p\to p^+}<B_t^{-1}.
}
```

Since $p^+$ is the next $A\to B$ cut after $p=P+2$, the interval $[p,p^+)$ is
local and lies inside the fixed centered-gate neighborhood.  Thus the proof
should reduce to a finite 10110 table.

Proposed formal split:

```text
L2-F24B.1 — Direct Anchor Case

If p=p^+, then R^Delta_{p->p^+}=1.  Hence

    R^Delta_{p->s_h}=B_t<1.

No margin estimate is needed.
```

```text
L2-F24B.2 — Next Anchor Local Correction

If p<p^+, then p^+ is the next A->B cut inside the 10110 centered-gate window.
Compute the finite correction

    Lambda_loc := R^Delta_{p->p^+}.

Then prove

    Lambda_loc * B_t < 1.

Equivalently,

    B_t < Lambda_loc^{-1}.
```

Useful reduction: do not attempt to bound arbitrary products.  Only enumerate
the local words between $p$ and the next $A\to B$ cut permitted by the centered
10110 window, then compare against the complementary product from L2-F24.

Compact compute / code-agent request:

```text
Compute the finite local anchor table for L2-F24B.

Use current repo notation and the 10110 centered-gate window.

For every allowed next_AtoB_local_correction case, output:
1. local bit/run word from p=P+2 to p^+;
2. p^+-p;
3. Lambda_loc = R^Delta_{p->p^+};
4. exact rational value of Lambda_loc if possible;
5. corresponding B_t value or symbolic class;
6. proof line showing Lambda_loc * B_t < 1.

Also include the direct_AtoB_anchor row with Lambda_loc=1.

Return a compact table and a lemma block:

    finite anchor table => R^Delta_{p->p^+} B_t < 1
    hence R^Delta_{p->s_h}<1.
```

If the table shows a single local correction value, promote it as a constant
$\Lambda_{10110}$.  If it shows several values, keep the lemma as a finite
case check indexed by local centered-gate type.

After this closes, the upper two-arc condition is no longer a Debt 2 obstacle;
the active problem moves to the lower sign / kernel positivity window and then
to drift-spike domination.

### Entry 4 — Finite Anchor-Margin Probe Closed

Date: 2026-07-06
Pertains to: Debt 2

Entry 3's finite anchor-margin computation was run from the existing transport
bridge output.

Output source:

```text
working_data/abc_layer2/transport_orientation_bridge_20260706_rows.csv
working_data/abc_layer2/transport_orientation_bridge_20260706_summary.md
```

Result snapshot:

```text
Samples: 63
Product identity residuals: 63/63
Margin failures for Lambda_loc * B_t < 1: 0
Direct anchor cases: 7
Next-anchor local-correction cases: 56
```

Confirmed identity in all samples:

```math
R^\Delta_{p\to s_h}
=
R^\Delta_{p\to p^+} B_t.
```

Confirmed strict finite-margin inequality in all samples:

```math
R^\Delta_{p\to p^+} B_t<1.
```

Observed local correction values:

```text
1
1/2
3/4
3/8
9/16
27/32
27/64
81/128
243/256
243/512
729/1024
```

Thus the local correction is not a single universal constant.  It should be
formalized as a finite local table indexed by centered-gate type / offset from
$p$ to the next $A\to B$ cut $p^+$.

Largest observed product was still below one:

```text
max Lambda_loc * B_t ≈ 0.847281
attained with correction 243/256.
```

Interpretation:

```text
Entry 3 split is supported.
The direct-anchor branch closes immediately.
The next-anchor branch reduces to a finite indexed local table.
```

Formal promotion target:

```text
L2-F24B — Reflected Transport Orientation and Finite Anchor Table

Let p=P+2, let p^+ be the next A->B cut after p, and let s_h be the reflected
witness.  Then

    R^Delta_{p->s_h}=R^Delta_{p->p^+} B_t,

where B_t is the L2-F24 complementary product from p^+ back to the reflected
cut i_h.  The local correction R^Delta_{p->p^+} belongs to the finite table
indexed by the centered-gate type / offset from p to p^+:

    {1, 1/2, 3/4, 3/8, 9/16, 27/32, 27/64,
     81/128, 243/256, 243/512, 729/1024}.

For each table row,

    R^Delta_{p->p^+} B_t<1.

Therefore

    R^Delta_{p->s_h}<1.
```

Compact compute / code-agent request for formalization:

```text
Promote Entry 4 into a finite formal lemma block.

Use current notation and source files:
working_data/abc_layer2/transport_orientation_bridge_20260706_rows.csv
working_data/abc_layer2/transport_orientation_bridge_20260706_summary.md

Produce L2-F24B suitable for IAP-L2-FP:
1. state p=P+2, p^+=next A->B cut, s_h reflected witness;
2. prove/index-check R^Delta_{p->s_h}=R^Delta_{p->p^+} B_t;
3. define finite local correction table by centered-gate type / offset;
4. include correction values exactly:
   1, 1/2, 3/4, 3/8, 9/16, 27/32, 27/64,
   81/128, 243/256, 243/512, 729/1024;
5. for every table row prove R^Delta_{p->p^+} B_t<1;
6. conclude R^Delta_{p->s_h}<1.

Keep it compact.  Do not replace the table by a single Lambda_10110 constant.
```

Status update: this result has been promoted into **IAP-L2-FP** as
`L2-F26 — Reflected Transport Orientation and Finite Anchor Table`.  The upper
Leg B transport sign is formally closed.  Remaining work is the lower two-arc
sign / kernel positivity window, then transported source-mass and drift-spike
domination.


### Entry 5 — Numbering Update After L2-F26 Promotion

Date: 2026-07-06
Pertains to: Debt 2

The finite anchor-table result from Entry 4 has been formalized in
**IAP-L2-FP** with the following numbering:

```text
L2-F25 — Source Dominance Gives Subcycle Product Separation
L2-F26 — Reflected Transport Orientation and Finite Anchor Table
L2-F27 — Current Layer 2 Output
L2-F28 — Remaining Layer 2 Branches
```

The promoted result is:

```math
R^\Delta_{p\to s_h}
=
R^\Delta_{p\to p^+}B_t,
\qquad
R^\Delta_{p\to p^+}B_t<1,
\qquad
R^\Delta_{p\to s_h}<1.
```

Thus the upper reflected transport sign is no longer an open Debt 2 item.
The next open Debt 2 target is the lower two-arc sign / kernel positivity
window for

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta.
```

Compact next target:

```text
Prove the lower two-arc sign / kernel positivity window after L2-F26.

Inputs already closed:
- endpoint-root/source dominance through L2-F24;
- complementary product separation through L2-F25;
- upper reflected transport sign R^Delta_{p->s_h}<1 through L2-F26;
- exact-contact reverse-cross branch in IAP-L2-D2CB-FP.

Goal:
show the two-arc Green kernel has the required good-sign window so that the
source-mass contribution to z_2 - mu_Delta z_{s_h} is positive and large enough
to enter the transported source-mass / drift-spike domination estimate.

Return:
1. exact lower-sign inequality still missing;
2. whether it is equivalent to A_Delta < B_h, 0<B_h<1, or a stronger kernel
   positivity statement;
3. the smallest finite/local reduction available using L2-F25/L2-F26;
4. a compact lemma block suitable for IAP-L2-FP continuation.
```

### Entry 6 — Approach Setup for Lower Two-Arc Kernel Sign

Date: 2026-07-06  
Pertains to: **Debt 2**

After `L2-F26`, the upper reflected transport sign is closed:

```math
R^\Delta_{p\to s_h}<1.
```

The next open Debt 2 target is the lower two-arc sign / kernel positivity
window for

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta.
```

Do not start with drift domination.  First identify the exact scalar or
support-local sign condition controlling the two-arc Green kernel.

Candidate missing forms:

```text
0 < B_h < 1
A_Delta < B_h < 1
K_h(k) >= 0 on the source-support arc
sum_k K_h(k) F_k^Delta > 0 without full rowwise positivity
```

Recommended proof/probe sequence:

```text
Step 1: derive the explicit two-arc formula for K_h(k).
Step 2: extract the scalar sign conditions for each arc.
Step 3: determine whether full K_h(k)>=0 is needed, or only positivity on
        supp(F^Delta).
Step 4: rewrite the remaining coefficients using L2-F25/L2-F26 products.
Step 5: classify what remains as closed product inequality, finite local table,
        or genuine source-mass domination.
```

Compact compute / code-agent request:

```text
Identify the exact lower-sign condition for the two-arc Green kernel after L2-F26.
Use current IAP-L2-FP notation.
Known closed inputs:
- endpoint-root/source dominance through L2-F24;
- complementary product separation through L2-F25;
- upper reflected transport sign R^Delta_{p->s_h}<1 through L2-F26;
- exact-contact reverse-cross branch in IAP-L2-D2CB-FP.
Analyze:
    z_2 - mu_Delta z_{s_h}
    = (1/(1-A_Delta)) sum_k K_h(k) F_k^Delta.
Return:
1. explicit two-arc formula for K_h(k);
2. scalar sign conditions for K_h(k) on each arc;
3. whether the missing lower condition is A_Delta < B_h, 0 < B_h < 1,
   or another inequality;
4. whether full K_h(k)>=0 is needed or only positivity on supp(F^Delta);
5. classification of each coefficient as:
   - closed by L2-F25;
   - closed by L2-F26;
   - finite local table case;
   - genuinely new global/source-mass inequality;
6. smallest next lemma target suitable for IAP-L2-FP continuation.
```

Fallback if rowwise positivity fails:

```math
K_h=K_h^+-K_h^-,
```

and prove source-support domination:

```math
\sum_k K_h^+(k)F_k^\Delta
>
\sum_k K_h^-(k)F_k^\Delta.
```

This would move the problem from pure kernel positivity to transported
source-mass domination, which is the next Debt 2 stage anyway.

Likely lemma shape:

```text
L2-F27A — Two-Arc Kernel Good-Sign Window

Assume L2-F25 and L2-F26. Then the reflected two-arc Green kernel for
z_2 - mu_Delta z_{s_h} has the required good-sign window on the positive-defect
source support. Equivalently,
    sum_k K_h(k) F_k^Delta > 0,
with the remaining lower sign reduced to the exact scalar/support condition
identified by the probe.
```

### Entry 7 — Lower Scalar Sign Scan and Two-Arc Algebra Snapshot

Date: 2026-07-06
Pertains to: Debt 2

This entry records the algebraic two-arc kernel factorization and the lower-sign
data snapshot after `L2-F26`.

The explicit two-arc formula is already present in `L2-F8` /
`abc-layer2-results.md`:

```math
K_h(k)=R^\Delta_{k+1\to2}-\mu_\Delta R^\Delta_{k+1\to s_h}.
```

On the first arc,

```math
K_h(k)=R^\Delta_{k+1\to2}(1-B_h).
```

On the second arc,

```math
K_h(k)
=
R^\Delta_{k+1\to s_h}
\left(\frac{A_\Delta}{R_h}-\mu_\Delta\right)
=
R^\Delta_{k+1\to s_h}\,\mu_\Delta
\left(\frac{A_\Delta}{B_h}-1\right).
```

Thus the scalar two-arc window is exactly

```math
\boxed{A_\Delta<B_h<1.}
```

After `L2-F26`, the reflected-anchor upper transport sign is closed:

```math
R^\Delta_{p\to s_h}<1.
```

The missing lower scalar condition is

```math
\boxed{A_\Delta<B_h.}
```

Existing diagnostics before this scan already showed that full rowwise kernel
positivity is not the right target.  The two-arc kernel is signed by design.

Prior panel stats:

```text
reflected_two_arc_kernel_h64_20260704_rows.csv:
  good-sign: 280/325
  source closure positive: 309/325
reflected_two_arc_kernel_cross_parent_1054_h64_20260704_rows.csv:
  good-sign: 115/130
  source closure positive: 128/130
```

Frontier probes showed arc signs mostly $(+,-)$, confirming signed two-arc
structure rather than rowwise nonnegativity.

Clean lower-sign scan:

```text
Samples scanned: 455
A_Delta < B_h: 455/455
Lower-sign failures: 0
B_h < 1: 395/455
```

Conclusion: in the existing sampled panels, the lower scalar sign is clean.
There is no observed lower-failure branch requiring source-mass domination or a
finite exception table.

The 60 non-good-sign rows are upper-window failures, not lower-sign failures.
Therefore the next proof work should separate:

1. reflected-anchor upper transport sign: $R^\Delta_{p\to s_h}<1$,
   closed by `L2-F26`;
2. panel-level scalar upper window: $B_h<1$,
   true in 395/455 scanned panels, but not identical to the `L2-F26` statement;
3. lower scalar sign: $A_\Delta<B_h$,
   true in 455/455 scanned panels.

Likely next formal target:

```text
L2-F27A — Lower Scalar Sign
Prove A_Delta < B_h for the reflected two-arc kernel setup.
Computation:
    samples scanned: 455
    A_Delta < B_h: 455/455
    lower failures: 0
Proof route:
    express A_Delta and B_h as explicit transport/product expressions;
    reduce A_Delta < B_h to a reflected placement or complementary-product
    inequality using L2-F25/L2-F26 where possible.
```

Compact compute / code-agent request:

```text
Formalize the lower scalar sign A_Delta < B_h.
Use current IAP-L2-FP notation after L2-F26.
Known two-arc kernel:
    K_h(k)=R^Delta_{k+1->2}-mu_Delta R^Delta_{k+1->s_h}.
Known two-arc scalar window:
    A_Delta < B_h < 1.
Data:
    samples scanned: 455
    A_Delta < B_h: 455/455
    lower failures: 0
    B_h < 1: 395/455
Tasks:
1. write A_Delta and B_h as explicit transport/product expressions;
2. prove or reduce A_Delta < B_h;
3. classify whether the proof is:
   - direct product containment;
   - complementary-product separation from L2-F25;
   - reflected-anchor orientation from L2-F26;
   - finite local table;
   - genuinely new inequality;
4. explain why lower-sign failures do not need a source-mass exception branch
   on current data;
5. separately classify why B_h < 1 fails in 60/455 panel rows despite
   L2-F26 closing R^Delta_{p->s_h}<1.
```


Next debt after this lower sign: resolve the panel-level upper-window distinction
$B_h<1$ versus the already closed reflected-anchor transport sign
$R^\Delta_{p\to s_h}<1$, then move to source-mass / drift-spike domination.


### Entry 8 — Clarification: Upper-Window Failures Are Cyclic-Factor Failures

Date: 2026-07-06
Pertains to: Debt 2

Clarification after the lower-sign and upper-window classification:

```text
Samples: 455
A_Delta < B_h: 455/455
B_h < 1: 395/455
Upper failures: 60
Cyclic B_h factorization residual zero: 455/455
A_word = R_p_to_s R_s_to_p residual zero: 455/455
```

The lower scalar sign remains clean numerically:

```math
A_\Delta<B_h
\qquad(455/455).
```

The 60 failures of the panel-level upper window

```math
B_h<1
```

are not failures of the reflected-anchor contraction from `L2-F26`.  In all 60
upper-window failures,

```math
R^\Delta_{p\to s_h}<1.
```

The distinction is that, in every upper failure, $p$ is not on the forward arc
$2\to s_h$.  Therefore the leading term for $B_h$ is cyclically refactored as

```text
R_p_to_s / A_word
```

rather than simply

```text
R_p_to_s.
```

The cyclic product identity is exact on the scan:

```math
A_{\mathrm{word}}=R_{p\to s}R_{s\to p}.
```

Failure split:

```text
cyclic_leading_term_ge_1: 35
centered_correction_exceeds_cyclic_margin: 25
```

Conclusion: the remaining panel-level upper-window issue is a cyclic-arc /
factorization distinction plus a centered-correction margin.  It is not a
source-mass domination issue and it does not reopen the `L2-F26` reflected-anchor
transport contraction.

Revised next formal target:

```text
L2-F27B — Panel-Level Upper Window via Cyclic Factorization

Assume L2-F25 and L2-F26.  The reflected-anchor contraction gives
R^Delta_{p->s_h}<1.  For the panel-level scalar B_h, separate cases by whether
p lies on the forward arc 2->s_h.

Case 1: p on the forward arc 2->s_h.
    The leading term is R_p_to_s, so L2-F26 supplies the upper window directly,
    up to the already-tabulated local correction.

Case 2: p not on the forward arc 2->s_h.
    The leading term is R_p_to_s / A_word, using
        A_word = R_p_to_s R_s_to_p.
    Prove the cyclic margin and centered correction keep the final needed
    contribution controlled, or classify the 35 + 25 upper-window failures as
    panel-level non-good-sign rows rather than reflected-anchor failures.
```

Compact compute / code-agent request:

```text
Formalize the cyclic-factor distinction for panel-level B_h < 1.

Use current IAP-L2-FP notation after L2-F26 and the 455-row scan.

Known:
    A_Delta < B_h: 455/455
    B_h < 1: 395/455
    upper failures: 60
    R^Delta_{p->s_h}<1 in all 60 upper failures
    cyclic B_h factorization residual zero: 455/455
    A_word = R_p_to_s R_s_to_p residual zero: 455/455

Tasks:
1. define precisely the panel-level B_h factorization when p lies on the
   forward arc 2->s_h;
2. define precisely the cyclic factorization when p is not on that arc;
3. prove or table-check A_word = R_p_to_s R_s_to_p;
4. split the 60 B_h<1 failures into:
      cyclic_leading_term_ge_1: 35
      centered_correction_exceeds_cyclic_margin: 25;
5. state clearly that these are not failures of L2-F26 because
      R^Delta_{p->s_h}<1
   still holds;
6. identify whether the proof needs full B_h<1, or whether the later
   source-mass/drift estimate can tolerate panel-level upper-window failures.

Return a compact lemma/proof block and a status recommendation for Debt 2.
```

Status: no probe screen is still running.  The active distinction is now
between reflected-anchor contraction and panel-level cyclic upper-window
control.

### Entry 8 — Large-Row Strategy for the Upper Good-Sign Window

Date: 2026-07-06  
Pertains to: **Debt 2**

Current branch:

```text
Debt 2
  -> two-arc Green kernel good-sign window
  -> L2-F27A lower scalar sign A_Delta < B_h
  -> L2-F27B upper scalar window B_h < 1
```

The hard exact-contact / reverse-cross branch of Debt 2 is closed elsewhere.
The active branch is now the scalar good-sign window for the reflected two-arc
kernel.

Current data:

```text
all available upper-window samples: 3049
A_Delta < B_h: 3049/3049
B_h < 1: 2917/3049
upper failures: 132
largest observed upper failure: n=1539
all sampled rows with n >= 1577: clean
```

Correction to the large-row boundary:

Layer 0 and Layer 1 do **not** hand this branch a theorem boundary near
$2^{20}$.  The checkpoint statement is stronger and much larger-scale:

```text
For a positive-defect row Delta >= 1, the Layer 0 survivor-strip condition
epsilon <= z/2^71 requires n roughly at the 10^22 scale.
```

The exact queue census currently recorded through $n<10^{23}$ says:

```text
strict Layer 0 survivor-band + Layer 1 handoff queue:
    58 rows, all determinant-one catalog_baseline rows;

broader Layer 1 handoff queue:
    100 rows = 97 determinant-one baselines + 3 positive-defect shifted_strict rows;

the 3 positive-defect shifted_strict rows:
    layer0_survivor_flag = 0,
    hence wide-window edge cases, not strict Layer 0 survivor-band rows.
```

Therefore, for strict positive-defect survivor rows, the proof target should be
framed at the Layer 0/Layer 1 handoff scale rather than at $2^{20}$.  Below
$10^{23}$, the current strict handoff is already determinant-one only; the
positive-defect shifted wide-window edge cases have been closed by full
entrance-offset scans.

Therefore the proof target should not be an all-row classification of the 132
small-row upper-window failures.  The repo-level strategy should be:

1. prove a large-row upper-window theorem at the Layer 0/Layer 1
   positive-defect survivor scale;
2. keep the observed small-row failures as finite-boundary evidence;
3. avoid moving these upper-window failures into source-mass domination unless
   the large-row theorem fails.

Use the cyclic factorization from Entry 7.  Let

```math
B_h=\mu_\Delta R^\Delta_{2\to s_h}.
```

The panel-level leading term depends on the cyclic placement of $p$ relative to
the forward arc $2\to s_h$:

```text
p on forward arc 2->s_h:
    cyclic leading term = R^Delta_{p->s_h}

p not on forward arc 2->s_h:
    cyclic leading term = R^Delta_{p->s_h} / A_word
```

with exact full-cycle product identity

```math
A_{\mathrm{word}}
=
R^\Delta_{p\to s_h}R^\Delta_{s_h\to p}.
```

The centered correction is

```math
\epsilon_\Delta R^\Delta_{2\to s_h},
\qquad
\epsilon_\Delta=\frac{100}{n}.
```

Thus

```math
B_h
=
\operatorname{Lead}_h
+
\frac{100}{n}R^\Delta_{2\to s_h}.
```

The large-row target is the margin domination inequality

```math
1-\operatorname{Lead}_h
>
\frac{100}{n}R^\Delta_{2\to s_h}.
```

Equivalently,

```math
n\bigl(1-\operatorname{Lead}_h\bigr)
>
100R^\Delta_{2\to s_h}.
```

Margin-scaling scan:

```text
samples with n >= 1577: 585
failures with n >= 1577: 0
max centered_correction / cyclic_margin: 0.37437841798531357
min n * cyclic_margin: 163.30134389525136
max n * centered_correction: 96.61958683926916
```

So the empirical large-row sufficient inequality is stronger than the simple
bound

```math
n\bigl(1-\operatorname{Lead}_h\bigr)>100
```

whenever $R^\Delta_{2\to s_h}\le1$.  The observed clean range has margin:

```text
min n * cyclic_margin - max n * centered_correction
    > 66.68
```

The empirical threshold $n\ge1577$ should not be promoted as a theorem boundary.
It is evidence that the large-row theorem should have substantial slack.  The
formal theorem target should use the Layer 0/Layer 1 handoff boundary: strict
positive-defect survivor rows occur only at roughly $10^{22}$ scale, and the
current exact census through $n<10^{23}$ has no positive-defect rows in the
strict Layer 0 survivor-band handoff.

Candidate lemma:

```text
L2-F27B — Large-Row Upper Window

In the large-row positive-defect Layer 2 regime delivered by the Layer 0/Layer 1
handoff, the cyclic leading margin dominates the centered correction:

    1 - Lead_h > (100/n) R^Delta_{2->s_h}.

Consequently B_h < 1.
```

Proof route to try:

1. Express $\operatorname{Lead}_h$ explicitly in the two cyclic cases.
2. Bound $R^\Delta_{2\to s_h}$ in the large-row Layer 2 regime, ideally by
   $R^\Delta_{2\to s_h}\le1$ or by a uniform constant smaller than the available
   margin.
3. Prove a lower bound on $1-\operatorname{Lead}_h$ of order $1/n$ with
   constant strictly larger than the correction constant $100$ after transport
   normalization.
4. Use the Layer 0/Layer 1 lower bound for strict positive-defect survivor rows
   only at the final numerical comparison, not as a search threshold.

Compute artifacts:

- [all available upper-window rows](../../../working_data/abc_layer2/upper_window_distinction_all_available_20260706_rows.csv)
- [all available upper-window summary](../../../working_data/abc_layer2/upper_window_distinction_all_available_20260706_summary.md)
- [margin scaling rows](../../../working_data/abc_layer2/upper_window_margin_scaling_20260706.csv)
- [size-signal summary](../../../working_data/abc_layer2/upper_window_size_signal_20260706_summary.md)

Status: L2-F27A is numerically clean; L2-F27B should be attacked as a large-row
cyclic-margin theorem.  No current evidence suggests a large-row upper-window
failure.
