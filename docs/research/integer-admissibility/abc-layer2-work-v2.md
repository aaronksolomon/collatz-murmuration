# ABC Layer 2 Work v2

Date: 2026-07-02  
Status: clean mechanics-first Layer 2 handoff  
Primary inputs:
[`abc-program-directions.md`](./abc-program-directions.md),
[`abc-layer0-results.md`](./abc-layer0-results.md),
[`abc-layer1-main-results.md`](./abc-layer1-main-results.md),
[`abc-layer1-work.md`](./abc-layer1-work.md),
[`theory-result-index.md`](../theory-result-index.md),
[`abc_layer1_session_20260701_03.md`](../../../working_data/abc_layer1_notes/abc_layer1_session_20260701_03.md)

This file supersedes the sequencing and coding guidance of
`abc-layer2-work.md`.  The purpose of this v2 handoff is to give coding agents
and theory agents one clean starting point:

```text
Layer 2 is mechanics-first.
Do not begin with a theorem-scale boundary closure push.
First expose the local endpoint, slack, selector, and support-adjacency
mechanisms on the existing targeted parent-ray panels.
```

Layer 1 / 1.5 already compressed the main geometric branch to a
parent-anchor endpoint interface.  Layer 2 now studies the remaining
profile/cocycle and carry/selector mechanics:

- endpoint competition,
- parent-anchor slack dynamics,
- determinant-defect penalty,
- selector-gap motion,
- support adjacency,
- finite-state residue / transducer structure.

The theorem-scale boundary-row closure target remains important, but it is a
background destination, not the immediate first move.

---

## 1. Program Position

ABC means **Archimedean--Beatty--Carry**.

- Layer 0 removes cold/off-critical rows by the AB envelope and Barina-scale
  survivor funnel.
- Layer 1 / 1.5 classifies the relevant AB/Sturmian support geometry, the
  radius-3 wall neighborhood, determinant-one parent rays, positive-defect
  arrivals, and the active/cap endpoint compression.
- Layer 2 begins where local Sturmian geometry is no longer decisive: the
  wide-window same-cylinder branch and the negative-selector active cells
  require transport/carry/profile analysis.

The near-critical theorem-facing regime is

```math
\varepsilon(n,u)=n-u\log_2 3,
\qquad
z=n-u,
\qquad
0<\varepsilon(n,u)\le \frac{z}{2^{71}},
```

with positive denominator

```math
D=2^n-3^u>0.
```

Below about $n\approx 10^{22}$, the Layer 0 survivor band contains only the top
boundary family $\Delta=0$, but Layer 2 should not begin by trying to close
that family directly.

---

## 2. Established Layer 1 / 1.5 Algebra

### 2.1 AB support and gap word

For a row $(n,u)$, set

```math
r=\frac{n}{u},
\qquad
s=r-1,
\qquad
\frac12<s<\frac35,
\qquad
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
d_j=jn-q_j u.
```

The AB support gap is the Sturmian rotation word

```math
g_j=q_{j+1}-q_j
=1+\mathbf{1}_{\{\{jr\}\ge 1-s\}},
\qquad
\{jr\}=\frac{d_j}{u}.
```

Every centered finite local word $w$ has a connected cylinder interval
$I_w(s)=[A_w(s),B_w(s))$, and $w$ occurs at $j$ iff $\{jr\}\in I_w(s)$.

### 2.2 Main cylinder and wall neighborhood

The main active radius-3 word is

```text
2212121
```

with cylinder

```math
I_{2212121}(s)=[s,3-4s).
```

Define

```math
\delta=d_j-(n-u),
\qquad
M=8u-5n.
```

Then

```math
2212121\iff 0\le\delta<M.
```

Writing $J=j-1$ and $P=q_j-1$ gives

```math
\delta=Jn-Pu.
```

The full radius-3 wall neighborhood is

```math
\begin{aligned}
2122121 &\iff 3u-2n\le \delta<0,\\
2212121 &\iff 0\le \delta<8u-5n,\\
2212122 &\iff 8u-5n\le \delta<5u-3n.
\end{aligned}
```

### 2.3 Determinant-one parent rays

For a continued-fraction parent $P/Q$ satisfying

```math
Qn-Pu=1,
```

the support index $j=Q+1$ has

```math
\delta=1,
\qquad
q_{Q+1}=P+1.
```

If $M>1$, the local word at $j$ is forced to be $2212121$.  The active phase is

```math
p=P+2,
\qquad
p-1=q_{Q+1}.
```

Support adjacency and the active-main wall class are therefore algebraic on the
determinant-one branch.

For a seed $(A,B)$ with $QA-PB=1$, the semiconvergent chain

```math
(n_k,u_k)=(A+kP,B+kQ)
```

preserves $Qn_k-Pu_k=1$, with cylinder margin

```math
M_k=(8B-5A)+k(8Q-5P).
```

### 2.4 Positive-defect arrivals

Replacing $u$ by $u-\Delta$ gives

```math
\delta_{\Delta}=1+P\Delta,
\qquad
M_{\Delta}=M_0-8\Delta.
```

Same-cylinder survival in the no-wrap branch is

```math
(P+8)\Delta<M_0-1.
```

Along the chain,

```math
k_{\mathrm{cyl}}(\Delta)
=
\left\lceil
\frac{(P+8)\Delta+1-(8B-5A)}{8Q-5P}
\right\rceil,
```

```math
k_{\mathrm{CFsmall}}(\Delta)
=
\left\lceil
P\Delta+\frac{Q+\Delta-B}{Q}
\right\rceil.
```

The wide-window region is

```math
k_{\mathrm{cyl}}(\Delta)\le k<k_{\mathrm{CFsmall}}(\Delta).
```

Layer 1.5 classifies the symbolic arrival geometry of this region.  Layer 2
must decide the carry/selector obstruction.

### 2.5 CF-small branch

For a main-cylinder occurrence with determinant pair $(P,J)$ and
$\delta=Jn-Pu$, define $\kappa=J/u$.  The CF-small condition

```math
\delta J<u
```

implies convergent/semiconvergent quality

```math
\left|\frac{n}{u}-\frac{P}{J}\right|=\frac{\delta}{uJ}<\frac{1}{J^2}.
```

The wide-window complement, where $\delta J\ge u$ but $\delta<M$, is the main
Layer 2 branch.

---

## 3. Active-Cell Mechanics

For a row and entrance $b$, each phase $p$ has transport data

```math
\ell_p=(b-p)\bmod n,
\qquad
o_p=\text{AB odd-count on }p\to b,
\qquad
\Pi_p=3^{o_p},
```

and an integer transport constant $c_p$ such that

```math
q_p(Q)=\frac{2^{\ell_p}Q-c_p}{\Pi_p}.
```

The AB profile values are

```math
x_t=\frac{\rho_t}{D},
\qquad
m_A=\min_t x_t.
```

With centered gate parameter

```math
\epsilon=\frac{\text{centered\_gate}}{n},
\qquad
h_t=(x_t-m_A)-\epsilon m_A,
```

the cap endpoint is

```math
\beta_p=
\left\lfloor
\frac{\Pi_p m_A+c_p}{2^{\ell_p}}
\right\rfloor.
```

The lower endpoint $\alpha_p$ is the maximum of floor/order/center lower
constraints.  The upper endpoint is the minimum of cap/order/center upper
constraints.  The comparison phase $t$ ranges over all cyclic phases
$0,\ldots,n-1$; phase $2$ is not constructor-special.

The selector residue is

```math
r_Q\equiv 2^{-\ell_p}c_p \pmod{\Pi_p},
```

and the harmful interval is

```math
H_p=[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb{Z}).
```

With

```math
W_p=\beta_p-\alpha_p+1,
\qquad
\tau_p=[\beta_p-r_Q]_{\Pi_p},
```

we have

```math
H_p=\varnothing
\iff
\tau_p\ge W_p.
```

For a center comparison between active phase $p$ and phase $t$, define

```math
A_{p,t}=2^{\ell_t}\Pi_p-2^{\ell_p}\Pi_t,
\qquad
B_{p,t}=-c_t\Pi_p+c_p\Pi_t.
```

If the center lower endpoint for $t$ and the cap upper endpoint dominate, then
active emission reduces to

```math
\Phi^{\mathbb{Z}}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t\ge 0.
```

---

## 4. Handoff Object

The Layer 1.5 to Layer 2 handoff object is:

```text
Parent-anchor endpoint interface
  row: determinant-one or positive-defect determinant ray
  parent: P/Q
  active phase: p = P+2
  anchor comparison: t = 2 = p-P
  entrance coordinate: h = b-p
  wall depth: delta = Jn-Pu = d_j-(n-u)
  dominant slack: PhiZ_{P+2,2}(h, delta)
```

For determinant-one rows, $Qn-Pu=1$ gives $\delta=1$ and support adjacency.
For positive-defect rows, $\delta=1+P\Delta$ can remain in the same symbolic
cylinder, but the selector/carry behavior changes.

The observed dominant branch is:

```text
window_type = center-to-cap
winning lower endpoint = center
winning upper endpoint = cap
winning comparison t = 2
active phase p = P+2
p-1 is an AB support coordinate
local wall class = active-main 2212121
```

This is evidence, not yet theorem.

---

## 5. Parent-Anchor Factorization

On the determinant-one branch, write

```math
p=P+2,
\qquad
b=p+h.
```

Then transport from $t=2$ to $b$ factors as

```text
2 -> p -> b.
```

Thus

```math
\ell_p=h,
\qquad
\ell_2=P+h.
```

Let the fixed parent-anchor segment $2\to p$ have data $(P,O_*,C_*)$ and
$\Pi_*=3^{O_*}$.  Then

```math
q_2(Q)=\frac{2^P q_p(Q)-C_*}{\Pi_*}.
```

At the real $p$-cap endpoint,

```math
q_2(Q_p^{\mathrm{cap}})
=
\frac{2^P m_A-C_*}{\Pi_*}.
```

The coefficient factors as

```math
A_{P+2,2}=2^h\Pi_{P+2}(2^P-\Pi_*).
```

So the sign of the $t=2$ comparison is independent of $h$ apart from a positive
prefactor.

The working normal-form target remains

```math
\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
```

with $C_1,C_2>0$ and bounded or finite-state $\rho$, but Layer 2 should study
differences and state variables before insisting on this exact form.

---

## 6. Evidence Ledger

These observations are from targeted probes, not broad scans.

### 6.1 Arrival atlas and local words

Targeted arrival checks on parent rays including $84/53$ and $1054/665$, with
$\Delta\in\{1,2,4,8,16\}$, found:

- before same-cylinder onset: local word $2212122$;
- at and after same-cylinder onset: local word $2212121$;
- branch sequence matches
  `outside-cylinder -> wide-window -> cf-small`.

On the current targeted panel, only those two local words appear.

### 6.2 Determinant-one negative entrance blocks

Exact active-cell probes found contiguous negative-selector $h$-blocks:

| Parent | Row | Negative $h$ block |
|---|---:|---:|
| $84/53$ | $(149,94)$ | $0..6$ |
| $84/53$ | $(485,306)$ | $0..10$ |
| $1054/665$ | $(1539,971)$ | $0..11$ |
| $1054/665$ | $(4701,2966)$ | $0..11$ |

### 6.3 Positive-defect same-cylinder rows

Positive-defect rows tested in comparable windows showed no negative-selector
entries in the tested ranges:

```text
(1997,1259), (3929,2477), (7205,4545),
(14177,8943), (22619,14270), (28373,17898), (45807,28899)
```

This supports a defect-penalty picture but does not prove it.

### 6.4 Dominant endpoint interface

The P6 endpoint probe found, on tested negative-selector active cells:

- `center-to-cap` window type on all tested cells,
- lower winner `center`,
- upper winner `cap`,
- winning lower comparison $t=2$,
- $\Phi^{\mathbb{Z}}_{p,t}\ge 0$,
- support adjacency $p-1=q_j$,
- active-main wall class $2212121$.

Positive-defect comparison rows had zero negative-selector cells on the tested
panel, so the strongest current endpoint-interface evidence is determinant-one
baseline evidence.

---

## 7. Mechanics-First Layer 2 Program

### 7.1 Main priority

The main Layer 2 program is:

```text
endpoint competition localization
-> parent-anchor slack dynamics
-> determinant-defect penalty mechanism
-> selector-gap motion
-> support-adjacency classification
-> finite-state residue / transducer extraction
-> only then theorem-scale closure targets.
```

Do not begin by trying to prove:

```text
boundary family below n ~ 10^22
-> endpoint dominance
-> support adjacency
-> selector obstruction
```

in one step.  That route depends on too many unexposed bridges.

### 7.2 Background theorem target

The boundary-row closure below roughly $n\approx 10^{22}$ remains a background
goal because within the Layer 0 survivor band, rows below that scale satisfy
$\Delta=0$.  But this should be revisited only after the local Layer 2
mechanisms are stabilized.

### 7.3 Mechanics targets

#### L2-M1. Endpoint Competition Localization

Before proving a dominance theorem, classify the endpoint competition itself.

Target shape:

```math
\operatorname{LowerWinner}(p)\in\{2\}\cup E_{\mathrm{anchor}},
```

where $E_{\mathrm{anchor}}$ is a small explicit family of support-adjacent or
parent-adjacent comparison phases.

Questions:

1. Is $t=2$ isolated on determinant-one rows?
2. Do positive-defect rows preserve the same winner?
3. If not, what finite winner family replaces it?
4. Are near-winners local or global?

#### L2-M2. Parent-Anchor Slack Dynamics

Study

```math
\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)
```

through finite differences before insisting on a closed form:

```math
\Delta_h\Phi=\Phi(h+1,\delta)-\Phi(h,\delta),
\qquad
\Delta_\delta\Phi=\Phi(h,\delta+P)-\Phi(h,\delta).
```

Target:

```text
stable drift + finite-state correction
```

rather than immediate proof of the exact affine ansatz.

#### L2-M3. Determinant-Defect Penalty

For positive-defect same-cylinder rows with

```math
\delta=1+P\Delta>1,
```

distinguish at least these mechanisms:

1. direct slack loss,
2. endpoint-winner change,
3. selector-residue / selector-gap change,
4. support-adjacency failure or translation.

#### L2-M4. Selector-Gap Motion

Study selector avoidance dynamically across entrance offset $h$:

```math
G_h=\tau_h-W_h.
```

Target questions:

1. Does $G_h$ have drift?
2. Does it break into monotone blocks?
3. Is there finite-state renewal structure?
4. Is determinant-one contiguous negativity explained by slack, selector
   motion, or both?

#### L2-M5. Support-Adjacency Classification

The observed negative-selector cells satisfy

```math
p-1=q_j.
```

Layer 2 should first classify whether the true statement is

```math
p-1=q_j+\eta,
\qquad
\eta\in E_{\mathrm{supp}},
```

for a small explicit set $E_{\mathrm{supp}}$, ideally $\{0\}$.

#### L2-M6. Finite-State Residue / Transducer Extraction

For AB-like suffix words $s$, study

```math
s\mapsto r_2(s)\pmod{3^{o_p}}
```

through a finite transducer on the same active-cell panels.  This is the
residue-level version of the Layer 2 selector obstruction.

---

## 8. Probe Sequence And Coding Specs

All new durable outputs should live under `working_data/abc_layer2/`.

The sequencing is:

```text
P1 endpoint spectrum
-> P2 slack difference table
-> P3 defect mechanism audit
-> P4 selector-motion table
-> P5 support-adjacency classifier
-> P6 two-determinant / two-strip diagnostic
-> P7 suffix / residue transducer extraction
-> optional P8 boundary atlas, only after P1-P7 stabilize.
```

### P1. Endpoint Spectrum Extractor

Extend the existing P6-style endpoint-interface probe into a general targeted
row-panel extractor instead of starting from a blank tool.

One row per relevant comparison phase should include:

```text
n,u,parent_P,parent_J,row_type,Delta,delta,p,h,t,
window_type,winning_lower_type,winning_upper_type,
lower_gap_to_winner,upper_gap_to_winner,
alpha_p,beta_p,A_pt,B_pt,PhiZ_pt,
support_relation,wall_class,local_word
```

Purpose:

```text
Classify endpoint competition before attempting a theorem that t=2 always wins.
```

### P2. Slack Difference Table

For the parent-anchor branch $p=P+2$, $t=2$, emit:

```text
n,u,parent_P,parent_J,Delta,delta,h,
PhiZ,Delta_h_PhiZ,Delta_delta_PhiZ,
alpha,beta,W,r_Q,tau,G=tau-W,
residue_state,cocycle_state,endpoint_winners
```

Purpose:

```text
Detect drift + finite-state correction in PhiZ and in selector-gap motion.
```

### P3. Defect Mechanism Audit

Compare positive-defect same-cylinder rows to determinant-one baselines on the
same parent rays.

Emit:

```text
row,baseline_row,parent_P,parent_J,Delta,delta,h,
endpoint_changed,lower_winner,upper_winner,
PhiZ_baseline,PhiZ_defect,PhiZ_drop,
selector_gap_baseline,selector_gap_defect,
support_relation_baseline,support_relation_defect
```

Purpose:

```text
Separate defect penalty into slack loss, winner change, selector motion,
or support-adjacency change.
```

### P4. Selector-Motion Table

For each parent/ray and entrance block, emit:

```text
n,u,parent_P,parent_J,Delta,delta,h,
alpha,beta,W,Pi,r_Q,tau,G=tau-W,
Delta_h_tau,Delta_h_W,Delta_h_G,
selector_hit,residue_state
```

Purpose:

```text
Determine whether selector avoidance behaves by drift, monotone blocks,
finite-state renewal, or irregular residue motion.
```

### P5. Support-Adjacency Classifier

For active, near-active, negative-selector, or selector-near-miss cells, emit:

```text
n,u,parent_P,parent_J,Delta,delta,p,h,
nearest_support_q,nearest_support_j,p_minus_1_minus_qj,
wall_delta,wall_class,local_word,
endpoint_winners,selector_hit_or_gap
```

Purpose:

```text
Test whether active/carry emission forces exact support adjacency or a finite
translate family.
```

### P6. Two-Determinant / Two-Strip Diagnostic

Augment active-cell extraction with secondary determinant-contact search on the
same targeted panels.  See [Section 13.5](#135-p6-two-determinant--two-strip-diagnostic)
for the full probe specification and output fields.  Run after P5 on the same
targeted determinant-one and positive-defect panels.

### P7. Suffix / Residue Transducer Extraction

Start the

```math
r_2(s)\bmod 3^{o_p}
```

extraction on the same targeted panels, keyed by local word, determinant
defect, entrance $h$, and winner family.

Purpose:

```text
Build the finite-state residue summary only after endpoint/slack/support
variables are already visible.
```

### P8. Boundary Atlas

Only after P1-P7 stabilize, construct a boundary-family atlas indexed by
continued-fraction / Ostrowski regime.

This is preparation for the background theorem target, not the first move.

---

## 9. Initial Row Panel

Use the existing determinant-one and positive-defect panels first.

Determinant-one baselines:

| Parent | Rows |
|---|---|
| $84/53$ | $(149,94)$, $(485,306)$ |
| $1054/665$ | $(1539,971)$, $(4701,2966)$, $(19457,12276)$ |

Positive-defect same-cylinder rows:

```text
(1997,1259)
(3929,2477)
(7205,4545)
(14177,8943)
(22619,14270)
(28373,17898)
(45807,28899)
```

Keep the known $1054/665$ seed case with $(A,B)=(485,306)$ and $\Delta=4$ as a
named regression target with checkpoint rows $k=84,85,86$ and deeper optional
rows $k=4216,4217$.

---

## 10. Runtime And Reporting Contract

Runtime posture:

- prioritize `1-10` second smoke runs and `1-2` minute targeted probes;
- do not begin with broad scans;
- longer jobs are acceptable only when clearly justified.

For longer or detached runs:

- use `screen -dmS NAME /bin/zsh SCRIPT`;
- redirect stdout and stderr to dedicated log files;
- write durable CSV outputs under `working_data/abc_layer2/`;
- record the session name, command, log paths, output paths, and status-check
  command in one maintained summary note for the topic.

Coding posture:

1. Extend the existing P5/P6 tooling rather than duplicating extractor logic.
2. Keep new tools targeted and exact-panel oriented.
3. Make failure cases first-class outputs.
4. Do not encode “phase 2 wins” as a constructor axiom.
5. Do not compress “no negatives observed on tested positive-defect rows” into
   a theorem.

---

## 11. Source Map And Exact Pointers

Human reference docs:

- Program synthesis:
  [`abc-program-directions.md`](./abc-program-directions.md)
- Layer 0 summary:
  [`abc-layer0-results.md`](./abc-layer0-results.md)
- Layer 1 / 1.5 result summary:
  [`abc-layer1-main-results.md`](./abc-layer1-main-results.md)
- Layer 1 / 1.5 working ledger:
  [`abc-layer1-work.md`](./abc-layer1-work.md)
- Theory index:
  [`theory-result-index.md`](../theory-result-index.md)
- Layer 1.5 session summary:
  [`abc_layer1_session_20260701_03.md`](../../../working_data/abc_layer1_notes/abc_layer1_session_20260701_03.md)

Arrival-atlas artifacts:

- [`abc_layer15_p3_arrival_atlas_20260702_rows.csv`](../../../working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_20260702_rows.csv)
- [`abc_layer15_p3_arrival_atlas_20260702_summary.csv`](../../../working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_20260702_summary.csv)
- [`abc_layer15_p3_arrival_atlas_ext_20260702_rows.csv`](../../../working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_ext_20260702_rows.csv)
- [`abc_layer15_p3_arrival_atlas_ext_20260702_summary.csv`](../../../working_data/abc_layer15_p3/abc_layer15_p3_arrival_atlas_ext_20260702_summary.csv)

Normalized-interface / entrance-block artifacts:

- [`abc_layer15_p5_normalized_interface_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702_rows.csv)
- [`abc_layer15_p5_normalized_interface_20260702_ledger.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702_ledger.csv)
- [`abc_layer15_p5_normalized_interface_20260702_h_summary.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_normalized_interface_20260702_h_summary.csv)
- [`abc_layer15_p5_coarse_checkpoints_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_coarse_checkpoints_20260702_rows.csv)
- [`abc_layer15_p5_coarse_checkpoints_20260702_checkpoints.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_coarse_checkpoints_20260702_checkpoints.csv)
- [`abc_layer15_p5_exact_high_84_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_exact_high_84_20260702_rows.csv)
- [`abc_layer15_p5_exact_high_1054_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_exact_high_1054_20260702_rows.csv)
- [`abc_layer15_p5_posdef_h63_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_posdef_h63_20260702_rows.csv)
- [`abc_layer15_p5_posdef_sparse_14177_20260702_rows.csv`](../../../working_data/abc_layer15_p5/abc_layer15_p5_posdef_sparse_14177_20260702_rows.csv)

Endpoint-interface artifacts:

- [`abc_layer15_p6_t_interface_20260702_cells.csv`](../../../working_data/abc_layer15_p6/abc_layer15_p6_t_interface_20260702_cells.csv)
- [`abc_layer15_p6_t_interface_20260702_summary.md`](../../../working_data/abc_layer15_p6/abc_layer15_p6_t_interface_20260702_summary.md)
- [`abc_layer15_p6_t_interface_19457_20260702_cells.csv`](../../../working_data/abc_layer15_p6/abc_layer15_p6_t_interface_19457_20260702_cells.csv)
- [`abc_layer15_p6_t_interface_19457_20260702_summary.md`](../../../working_data/abc_layer15_p6/abc_layer15_p6_t_interface_19457_20260702_summary.md)

Related tool entry points:

- [`probe_abc_layer15_p3_arrival_atlas.py`](USER_HOME/Desktop/Projects/collatz/tools/probe_abc_layer15_p3_arrival_atlas.py)
- [`probe_abc_layer15_p5_normalized_interface.py`](USER_HOME/Desktop/Projects/collatz/tools/probe_abc_layer15_p5_normalized_interface.py)
- [`probe_abc_layer15_p5_coarse_checkpoints.py`](USER_HOME/Desktop/Projects/collatz/tools/probe_abc_layer15_p5_coarse_checkpoints.py)
- [`probe_abc_layer15_p6_t_interface.py`](USER_HOME/Desktop/Projects/collatz/tools/probe_abc_layer15_p6_t_interface.py)

---

## 13. v2 Repair Addendum: Two-Determinant Split And Promotion Rules

Date: 2026-07-02  
Status: append-only repair to restore material compressed out of the clean v2 handoff

This addendum preserves the clean mechanics-first structure of v2, but repairs
one important compression loss: the two-determinant / two-strip branch should be
explicitly present as a bounded exploratory split, not hidden inside support
adjacency or residue-transducer work.

The corrected v2 priority stack is:

```text
Primary: systematic Layer 2 mechanics and state discovery
Secondary: bounded two-determinant / two-strip diagnostic sprint
Background: L2-T0-style boundary-row cycle exclusion
```

The two-determinant branch should not replace the mechanics-first program.  It
should run as a diagnostic lens on the same targeted panels.  Its purpose is to
test whether harmful or near-harmful selector behavior forces a second Layer 1.5
contact, allowing part of the carry problem to collapse back to a cleaner
Diophantine incompatibility.

### 13.1 Theoretical Split

The current Layer 2 mainline remains:

```text
endpoint competition localization
-> parent-anchor slack dynamics
-> determinant-defect penalty mechanism
-> selector-gap motion
-> support-adjacency classification
-> finite-state residue / transducer extraction
-> boundary atlas only after the local mechanisms stabilize.
```

The repaired split inserts a bounded diagnostic branch after support-adjacency
classification and before full residue-transducer commitment:

```text
support-adjacency classification
-> two-determinant / two-strip diagnostic
-> suffix / residue transducer extraction if needed.
```

The reason for this ordering is strategic.  A full selector-transducer proof may
be the muddiest possible Layer 2 route.  Before going there, test whether
selector hits or near-hits force an additional endpoint/support/wall contact.
If they do, the obstruction may be expressible through determinant geometry
rather than through the entire carry transducer.

### 13.2 Two-Determinant Contact Form

The primary determinant contact has the form

```math
J_1n-P_1u=\delta_1.
```

If a second contact exists,

```math
J_2n-P_2u=\delta_2,
```

then eliminating $n,u$ gives

```math
(J_1P_2-J_2P_1)n=P_2\delta_1-P_1\delta_2,
```

and

```math
(J_1P_2-J_2P_1)u=J_2\delta_1-J_1\delta_2.
```

Set

```math
\Lambda=J_1P_2-J_2P_1.
```

If $\Lambda\ne0$ and the defects are small, the right-hand sides may be too
small to support large near-critical rows.  Thus either the contacts lie on the
same rational ray, or the row may be excluded by a Diophantine contradiction.

The critical bridge is not assumed:

```math
H_p\ne\varnothing
\Longrightarrow
\text{second independent small determinant contact}.
```

The immediate task is to test whether this bridge appears in the targeted data.

### 13.3 Two-Strip Generalization

The second relation may be an interval contact rather than an exact small
integer defect:

```math
J_i n-P_i u\in[a_i,b_i],
\qquad i=1,2.
```

Then the route becomes a two-strip exclusion:

```text
selector hit or near-hit
  -> second endpoint/support/wall contact
  -> two nonparallel thin determinant strips
  -> contradiction or same-ray classification.
```

This version is more flexible and probably more realistic.  Endpoint near-ties,
wall-neighborhood translates, or selector-near-miss cells may naturally give
thin strips rather than exact determinant equations.

### 13.4 Repaired Probe Sequence

The effective probe sequence should be read as:

```text
P1 endpoint spectrum
-> P2 slack difference table
-> P3 defect mechanism audit
-> P4 selector-motion table
-> P5 support-adjacency classifier
-> P6 two-determinant / two-strip diagnostic
-> P7 suffix / residue transducer extraction
-> optional P8 boundary atlas, only after P1-P7 stabilize.
```

This supersedes the earlier v2 numbering where suffix / residue transducer was
P6 and boundary atlas was P7.

From this addendum onward, all later references to `P6`, `P7`, and `P8` use
the repaired numbering above.

### 13.5 P6. Two-Determinant / Two-Strip Diagnostic

Augment active-cell extraction with secondary determinant-contact search.  For
each primary contact $(J_1,P_1,\delta_1)$, search candidate secondary phases,
support coordinates, wall-neighborhood translates, and endpoint near-ties.

Emit:

```text
n,u,parent_P,parent_J,Delta,h,p,
J1,P1,delta1,
J2,P2,delta2,
Lambda=J1*P2-J2*P1,
independent_contact,
contact_source,
endpoint_gap_source,
strip_a1,strip_b1,strip_a2,strip_b2,
two_strip_width_estimate,contradiction_margin
```

Candidate secondary-contact sources:

1. lower endpoint near-ties;
2. upper endpoint near-ties;
3. nearest AB support coordinates around $p-1$;
4. radius-3 wall-neighborhood translates;
5. phases with unusually small $|Jn-Pu|$;
6. positive-defect near-miss rows where selector gap is smallest.

Purpose:

```text
Test whether selector hits or near-hits force a second independent determinant
contact or thin strip.  Promote this route only if the second-contact forcing is
stable and the contradiction margin grows with row scale.
```

### 13.6 Promotion / Demotion Rules

#### Promote Direct Boundary Closure Only If

Promote a direct L2-T0-style boundary closure push only after these conditions
are substantially met:

1. endpoint competition localizes to a small anchor family;
2. support adjacency localizes to $p-1=q_j+\eta$ for small explicit $\eta$;
3. slack or selector-gap dynamics show finite-state drift, monotonicity, or a
   certifiable renewal structure;
4. boundary rows can be indexed by a manageable continued-fraction / Ostrowski
   atlas.

#### Promote The Two-Determinant Route Only If

Promote the two-determinant / two-strip route only if P6 shows that:

1. harmful or near-harmful cells repeatedly produce secondary contacts;
2. the secondary contacts are independent, or else classify cleanly into
   same-ray cases;
3. the determinant or strip contradiction margin grows with row scale;
4. the forcing bridge appears algebraic rather than accidental.

#### Demote The Two-Determinant Route If

Demote the two-determinant route to a diagnostic only if:

1. determinant-one negative blocks show no secondary contacts;
2. positive-defect near-misses show no secondary contacts;
3. secondary contacts exist but are always same-ray without contradiction;
4. the only available bridge uses the full selector transducer anyway.

### 13.7 Agent Instructions Added By This Repair

1. Do not skip the two-determinant diagnostic before building a full selector
   transducer.
2. Treat the two-determinant branch as a bounded sprint, not as a replacement
   for Layer 2 mechanics.
3. Use the same targeted determinant-one and positive-defect panels already
   listed in v2.
4. Preserve all second-contact failures as first-class outputs.
5. If no second-contact forcing appears quickly, demote the branch and continue
   with endpoint, slack, selector-motion, support-adjacency, and residue-state
   mechanics.

---

## 14. Interpretation After First Layer 2 Panel: Negative Findings, Positive Narrowing

Date: 2026-07-03  
Status: append-only interpretation and next-work direction after first Layer 2 panel

Numbering convention for this section and later append-only updates:

```text
P6 = two-determinant / two-strip diagnostic
P7 = suffix / residue transducer extraction
P8 = boundary atlas
```

### 14.1 Current Read

The first Layer 2 panel should be read as **negative findings with positive
narrowing**.

The determinant-one baseline remains structurally coherent.  On the tested
baseline rows, the same parent-anchor channel repeats:

```math
Qn-Pu=1,
\qquad
p=P+2,
\qquad
t=2,
\qquad
p-1=q_j,
\qquad
\delta=1.
```

The observed endpoint regime is still:

```text
lower winner: center
upper winner: cap
active phase: p = P+2
winning comparison: t = 2
support adjacency: p-1 = q_j
wall class: active-main 2212121
```

This supports the determinant-one parent-anchor interface as a real object of
study.

The positive-defect rows, however, mostly emit nothing under the current
parent-anchor active-cell gate.  This should not be interpreted as a proved
selector-gap obstruction.  It more likely means that positive defect is already
changing, removing, or displacing the active channel before the final selector
analysis is reached.

Thus the current working interpretation is:

```text
determinant-one rows enter a stable parent-anchor active channel;
positive-defect rows do not simply enter the same channel with a modified
selector gap.
```

The two-determinant branch remains useful as a diagnostic, but the current panel
does not promote it.  The secondary contacts observed so far are not yet tied to
a proved forcing bridge from harmful or near-harmful selector behavior.

### 14.2 Candidate Theorem A: Determinant-One Active-Channel Stability

A reasonable next theorem candidate is a structural determinant-one statement:

```math
Qn-Pu=1
\Longrightarrow
\text{stable parent-anchor active channel}
```

with the concrete target:

```math
p=P+2,
\qquad
t=2,
\qquad
p-1=q_{Q+1},
\qquad
\delta=1,
\qquad
\text{local word }2212121.
```

The purely AB part is already close to algebraic.  Since

```math
Qn-Pu=1,
\qquad
j=Q+1,
\qquad
P=q_j-1,
```

we get

```math
\delta=Jn-Pu=1
```

for the support coordinate, and if $M=8u-5n>1$, the wall condition gives

```math
0\le\delta<M,
```

hence the active-main word $2212121$.

The remaining Layer 2 part is not the support statement.  It is the endpoint
statement:

```math
\operatorname{LowerWinner}=t=2,
\qquad
\operatorname{UpperWinner}=\text{cap},
```

and the channel-emission statement:

```math
\Phi^{\mathbb Z}_{P+2,2}(h,1)\ge0
```

on the observed entrance block.

A practical theorem route is therefore to split Candidate A into two lemmas:

```text
A1. determinant-one support/wall lemma: purely AB/Sturmian/CF;
A2. determinant-one endpoint-channel lemma: Layer 2 slack/profile/carry.
```

This keeps the proven Layer 1.5 algebra separated from the still-difficult
Layer 2 endpoint inequality.

### 14.3 Candidate Theorem B: Positive-Defect Active-Channel Exclusion Or Displacement

The positive-defect target should be reformulated.  Do not first try to prove

```math
\delta>1\Longrightarrow \tau_p\ge W_p.
```

The panel suggests that this may be the wrong first statement, because many
positive-defect rows do not appear to reach the same parent-anchor active channel
at all.

The better Candidate B is:

```math
\delta=1+P\Delta>1
\Longrightarrow
\text{the determinant-one parent-anchor active channel is empty, displaced, or
replaced by a different finite-anchor channel.}
```

This gives three possible theorem outcomes:

```text
B1. exclusion: no nearby parent-anchor active channel exists;
B2. displacement: the active channel exists but moves in h;
B3. replacement: the active channel exists only after changing p=P+2+eta or
    t=2+theta for a small finite anchor family.
```

This is a more honest formulation of the current data.  It also avoids calling
an empty output a selector theorem.

The algebraic source of the effect should be sought in the defect shift

```math
\delta_\Delta=1+P\Delta,
\qquad
M_\Delta=M_0-8\Delta,
```

combined with the endpoint slack dependence

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta).
```

The useful question is not only whether $\Phi$ drops, but whether the candidate
cell fails earlier through one of the gate inequalities:

```text
alpha > beta,
lower winner changes,
upper winner changes,
support adjacency fails,
active h-range shifts,
anchor p or comparison t shifts.
```

### 14.4 Algebraic Direction

The immediate algebraic exploration should treat the determinant-one branch as
the baseline channel and positive defect as a perturbation of channel access.

Use the ansatz only as a guide:

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
\qquad
C_1,C_2>0.
```

The first goal is weaker and more useful:

```text
identify whether positive defect reduces slack, changes endpoint winners,
changes selector motion, breaks support adjacency, or moves the anchor.
```

A clean decomposition would be:

```text
support/wall algebra controls where the parent-anchor channel could exist;
endpoint inequalities decide whether the channel opens;
selector residues decide whether an opened channel is harmful.
```

The current panel suggests positive defect may often fail at the second stage,
not the third.

### 14.5 Programming Work Callout

The next programming work should be a targeted **active-channel failure audit**,
not a broad scan and not a full selector transducer.

Intent:

```text
For positive-defect rows, record why the parent-anchor candidate fails instead
of only recording that no active cell was emitted.
```

The code should compare determinant-one baseline rows against the existing
positive-defect panel and classify failure modes such as:

```text
alpha > beta,
lower endpoint winner changed,
upper endpoint winner changed,
PhiZ below threshold,
support adjacency lost or translated,
active h-range missed,
nearby anchor p=P+2+eta or t=2+theta appears.
```

A small local anchor spectrum is enough initially.  The intent is to answer:

```text
Did positive defect kill the parent-anchor channel, move it, or replace it?
```

Recommended initial scope:

```text
positive-defect rows: (1997,1259), (3929,2477), (7205,4545)
anchor neighborhood: small eta/theta around p=P+2, t=2
h-range: dense enough to distinguish no-channel from shifted-channel
```

Keep the output diagnostic and explanatory.  The desired result is a failure
classification table, not a theorem proof and not a broad search.

## 15. Checkpoint: Early Channel Obstruction And Blackboard Pass

Date: 2026-07-03  
Status: compact checkpoint after Layer 2 failure-audit panel

### 15.1 Current Theoretical Read

The latest Layer 2 panel strengthens the interpretation from “negative results”
to **positive narrowing**.  The obstruction is appearing earlier than the
2-adic selector stage.

The determinant-one branch repeatedly opens the parent-anchor channel:

```math
Qn-Pu=1,
\qquad
p=P+2,
\qquad
t=2,
\qquad
p-1=q_j,
\qquad
\delta=1,
\qquad
\text{local word }2212121.
```

Positive-defect same-cylinder rows do not simply enter this same channel with a
modified selector gap.  The current evidence indicates that the parent-anchor
candidate often fails before selector filtering, by active-interval closure:

```math
\alpha_p>\beta_p.
```

Thus the current obstruction ladder is:

```text
Layer 1/1.5: support/wall/determinant-depth localization
Layer 2 gate: active interval opens or closes via alpha <= beta
Selector stage: only relevant after the active interval opens
```

The emerging picture is:

```text
Layer 1/1.5 supplies the only plausible channel;
Layer 2 supplies a rigid endpoint gate;
positive determinant defect shifts the Layer 1/1.5 depth until it collides with
that gate before selector/carry transducer work is needed.
```

### 15.2 Gate-Gap Object

For a parent-anchor candidate define the active-channel gate gap

```math
\Gamma_{p,t}(h)=\alpha_p(h)-\beta_p(h).
```

Then

```math
\Gamma_{p,t}(h)\le0
```

means the active interval is nonempty, while

```math
\Gamma_{p,t}(h)>0
```

means the candidate dies before selector filtering.

For the canonical parent-anchor channel,

```math
p=P+2,
\qquad
t=2,
```

write

```math
\Gamma_\Delta(h)=\Gamma_{P+2,2}^{(\Delta)}(h).
```

The intended algebraic decomposition is

```math
\Gamma_\Delta(h)
=
\Gamma_0(h)+\mathcal D(P,Q,\Delta,h)+\mathcal R(P,Q,\Delta,h),
```

where the determinant-defect contribution should dominate the residual term on
the positive-defect same-cylinder panel:

```math
\mathcal D(P,Q,\Delta,h)>|\mathcal R(P,Q,\Delta,h)|.
```

Equivalent slack language may use

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
\qquad
C_1,C_2>0,
```

but the gate-gap formulation is now the sharper first target.

### 15.3 Candidate Lemmas For Blackboard Pass

The next step should be theoretical, not more scanning.  Attempt a blackboard
pass from definitions toward the following lemmas.

#### Lemma A1. Parent-Anchor Support/Wall Lemma

If

```math
Qn-Pu=1,
```

then for

```math
j=Q+1,
\qquad
p=P+2,
```

one has

```math
q_j=P+1,
\qquad
p-1=q_j,
\qquad
\delta=1.
```

If additionally

```math
M=8u-5n>1,
```

then the local wall class is

```text
2212121.
```

This lemma is primarily Layer 1/1.5 algebra.

#### Lemma A2. Determinant-One Channel Opening Lemma

For determinant-one parent-anchor rows, the canonical endpoint gate opens on the
observed entrance block:

```math
\Gamma_0(h)\le0.
```

Equivalently, in slack language,

```math
\Phi^{\mathbb Z}_{P+2,2}(h,1)\ge0.
```

This is the first genuinely Layer 2 inequality.  The blackboard task is to
express every moving term in $\Gamma_0(h)$ or $\Phi^{\mathbb Z}_{P+2,2}(h,1)$
using the parent-anchor factorization

```text
2 -> p -> b
```

and determine whether the contiguous entrance block follows from a monotone or
finite-state affine form.

#### Lemma B1. Positive-Defect Gate-Shift Lemma

For same-cylinder positive-defect rows obtained by $u\mapsto u-\Delta$,

```math
\delta_\Delta=1+P\Delta,
\qquad
M_\Delta=M_0-8\Delta.
```

The intended obstruction is not first a selector statement, but a channel-gate
statement:

```math
\Gamma_\Delta(h)>0
```

on the controlled parent-anchor entrance region.  Equivalently,

```math
\alpha_p(h)>\beta_p(h).
```

The blackboard task is to derive the sign-driving terms in

```math
\Gamma_\Delta(h)-\Gamma_0(h)
```

and show whether the determinant-depth shift $P\Delta$ forces the gate closed.

#### Lemma B2. No Nearby Anchor Replacement Lemma

For small local anchor perturbations

```math
p=P+2+\eta,
\qquad
t=2+\theta,
```

positive-defect rows should either keep

```math
\Gamma_{p,t}^{(\Delta)}(h)>0
```

or fail support/endpoint compatibility.  This blocks the possibility that
positive defect merely moves the active channel to a nearby anchor.

This lemma should remain secondary until B1 is algebraically understood.

### 15.4 Immediate Work Direction

Before further code exploration, attempt to prove or break the lemma chain by
hand from the definitions:

```text
A1 support/wall algebra
-> A2 determinant-one gate opening
-> B1 positive-defect gate shift
-> B2 no nearby anchor replacement
```

The key algebraic object for the next pass is

```math
\Gamma_\Delta(h)-\Gamma_0(h),
```

or equivalently the defect-dependent part of

```math
\Phi^{\mathbb Z}_{P+2,2}(h,\delta).
```

Programming should pause unless needed to expose exact symbolic terms already
identified by the blackboard pass.  If code is used, its purpose should be to
export the ingredients of $\Gamma_\Delta(h)$ and its difference from
$\Gamma_0(h)$, not to run broader scans.


---

## 16. Checkpoint: Gamma/Phi/Psi Gate Algebra

Date: 2026-07-03  
Status: compact algebra checkpoint before next blackboard pass

### 16.1 Gamma-Phi Equivalence

For a center lower comparison between active phase $p$ and comparison phase $t$,
assume $A_{p,t}>0$ and cap is the upper endpoint.  Let

```math
\Gamma^{\mathrm{ctr}}_{p,t}=\alpha^{\mathrm{ctr}}_{p,t}-\beta_p.
```

Using

```math
\Phi^{\mathbb Z}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t,
```

one has the exact integer relation

```math
\Gamma^{\mathrm{ctr}}_{p,t}
=
\left\lceil -\frac{\Phi^{\mathbb Z}_{p,t}}{A_{p,t}}\right\rceil.
```

Hence, for the center-to-cap candidate,

```math
\Gamma^{\mathrm{ctr}}_{p,t}\le0
\iff
\Phi^{\mathbb Z}_{p,t}\ge0,
```

and

```math
\Gamma^{\mathrm{ctr}}_{p,t}>0
\iff
\Phi^{\mathbb Z}_{p,t}<0.
```

Thus $\Gamma$ is the gate-sign statement and $\Phi^{\mathbb Z}$ is the
unrounded integer slack numerator.  They are not independent diagnostics.

### 16.2 Parent-Anchor Clearance Formula

For the canonical parent-anchor candidate

```math
p=P+2,
\qquad
t=2,
```

the transport factors through

```text
2 -> p -> b.
```

Let the fixed segment $2\to p$ have data $(P,\Pi_*,C_*)$, so

```math
q_2(Q)=\frac{2^Pq_p(Q)-C_*}{\Pi_*}.
```

At the real $p$-cap endpoint, $q_p=m_A$, hence

```math
q_2(Q_p^{\mathrm{cap}})=\frac{2^P m_A-C_*}{\Pi_*}.
```

Define the normalized real clearance

```math
\Psi(h)=q_2(Q_p^{\mathrm{cap}})-x_2+\epsilon m_A.
```

Then

```math
\Psi(h)
=
\left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
-x_2
-\frac{C_*}{\Pi_*}.
```

The real and integer slacks are

```math
\Phi^{\mathbb R}_{P+2,2}=\Pi_p\Pi_2\Psi(h),
```

```math
\Phi^{\mathbb Z}_{P+2,2}
=
\Pi_p\Pi_2\Psi(h)-A_{P+2,2}\theta_p,
\qquad
0\le\theta_p<1,
```

where $\theta_p$ is the fractional cap-floor loss.

Therefore the obstruction ladder is

```math
\Psi(h)<0
\Longrightarrow
\Phi^{\mathbb Z}_{P+2,2}<0
\Longrightarrow
\Gamma^{\mathrm{ctr}}_{P+2,2}>0
\Longrightarrow
\alpha^{\mathrm{ctr}}_p>\beta_p.
```

### 16.3 Next Blackboard Target

The sharp next algebraic target is

```math
\Psi_\Delta(h)-\Psi_0(h).
```

Assuming the parent segment $(P,\Pi_*,C_*)$ is unchanged along the same-cylinder
comparison, the formal difference is

```math
\Psi_\Delta-\Psi_0
=
\frac{2^P}{\Pi_*}(m_A^{(\Delta)}-m_A^{(0)})
+
\epsilon_\Delta m_A^{(\Delta)}
-
\epsilon_0m_A^{(0)}
-
(x_2^{(\Delta)}-x_2^{(0)}).
```

Thus positive defect closes the real parent-anchor channel if the phase-2
profile rise dominates the transported minimum rise plus the centered-gate
correction.

The next blackboard pass should try to connect this profile contrast directly to

```math
\delta_\Delta=1+P\Delta,
\qquad
M_\Delta=M_0-8\Delta,
```

and determine whether $P\Delta$ forces $\Psi_\Delta<0$ on the controlled
positive-defect parent-anchor panel.
---

## 17. Checkpoint: Profile-Height Obstruction Edge

Date: 2026-07-03  
Status: compact checkpoint before minimum-phase diagnostic

The current algebra reduces the early channel obstruction to the normalized
parent-anchor clearance

```math
\Psi
=
\left(\frac{2^P}{\Pi_*}+\epsilon\right)m_A
-x_2
-\frac{C_*}{\Pi_*}
=
(\lambda_*+\epsilon)m_A-y_2-\frac{C_*}{\Pi_*},
\qquad
 y_2=x_2-m_A.
```

For same-cylinder positive-defect comparison, assuming the parent segment
$(P,\Pi_*,C_*)$ is unchanged,

```math
\Psi_\Delta-\Psi_0
=
\lambda_*(m_A^\Delta-m_A^0)
+ 
(\epsilon_\Delta m_A^\Delta-\epsilon_0m_A^0)
-
(y_2^\Delta-y_2^0).
```

Layer 1/1.5 supplies the wall-depth/margin shift

```math
\delta_\Delta=1+P\Delta,
\qquad
M_\Delta=M_0-8\Delta,
\qquad
(M_\Delta-\delta_\Delta)-(M_0-1)=-(P+8)\Delta.
```

The remaining hard bridge is therefore precise:

```text
wall-depth / right-margin shift
  -> profile-height contrast y_2=x_2-m_A
  -> Psi_Delta < 0
  -> PhiZ_Delta < 0
  -> Gamma_Delta > 0
  -> alpha > beta before selector filtering.
```

The opacity is no longer in $\Gamma$ or $\Phi^{\mathbb Z}$ directly.  It is in
how the global profile minimum $m_A$ and the phase-2 height above minimum
$y_2=x_2-m_A$ respond to the positive-defect wall shift.

The next tiny diagnostic is to identify the phase(s) attaining $m_A$ on the
parent-anchor candidates.  If $m_A$ is attained at or near the active cap phase
$p$, then $y_2$ may localize to the fixed segment $2\to p$ and the proof may
remain mostly local.  If not, the next theorem must be a global minimum-location
or finite-family profile lemma.

---

## 18. Checkpoint: Global Minimum Frontier And Green-Kernel Route

Date: 2026-07-03  
Status: compact theoretical snapshot after minimum-phase diagnostic

The minimum-phase diagnostic confirms that the profile minimum $m_A$ is almost
never attained at the parent-anchor phase $p=P+2$ and essentially never within a
small radius of $p$ on the sampled determinant-one and positive-defect panels.
Thus the profile height

```math
y_2=x_2-m_A
```

is not local to the fixed segment $2\to p$.  The early obstruction is therefore
a genuinely global Layer 2 profile effect, not a purely local parent-anchor
transport effect.

The current reduction is:

```text
Layer 1/1.5 localizes the plausible doorway:
  p=P+2, t=2, p-1=q_j, delta=1 or delta=1+P Delta.

Layer 2 decides whether the doorway opens by the global profile clearance:
  Psi=(lambda_*+epsilon)m_A-y_2-C_*/Pi_*.

Positive-defect closure is equivalent to showing:
  y_2^Delta is too large relative to the transported minimum surplus,
  so Psi_Delta<0 and alpha>beta before selector filtering.
```

The minimal obstruction statement is:

```math
\Psi_\Delta(h)<0
\iff
x_2^\Delta-m_A^\Delta
>
(\lambda_*+\epsilon_\Delta)m_A^\Delta-\frac{C_*}{\Pi_*}.
```

Layer 1/1.5 supplies the clean wall shift

```math
\delta_\Delta=1+P\Delta,
\qquad
M_\Delta=M_0-8\Delta,
\qquad
(M_\Delta-\delta_\Delta)-(M_0-1)=-(P+8)\Delta,
```

but this does not by itself control $x_2-m_A$.  The unresolved core is now:

```text
controlled wall-depth/right-margin shift
  -> global profile-height response x_2-min_t x_t.
```

### 18.1 Avenues Still Open

The local $2\to p$ explanation is no longer plausible as the main proof route.
The remaining serious avenues are:

1. classify the global minimizer phase $r\in\arg\min_t x_t$ by an
   AB/Sturmian/Ostrowski finite family;
2. prove a lower bound for $x_2-m_A$ without locating the minimizer exactly;
3. use the cyclic Green-kernel / response-operator formulation to express the
   positive-defect profile change as a structured global perturbation;
4. revisit two-determinant ideas at the minimizer phase rather than near $p$.

The preferred next route is Avenue 3, because it matches the existing recurrence
and Green-kernel framework already used in the project.

### 18.2 Green-Kernel Target

Write the profile through the cyclic recurrence for $\rho$ and normalize by

```math
x_t=\rho_t/D,
\qquad
D=2^n-3^u.
```

For a positive-defect comparison, study the response

```math
\Delta x_t=x_t^\Delta-x_t^0
```

or, before normalization,

```math
\Delta\rho_t=\rho_t^\Delta-\rho_t^0.
```

The target is a Green-kernel representation of the form

```math
\Delta\rho = G * F_\Delta,
```

or in normalized form,

```math
\Delta x = \mathcal G * \mathcal F_\Delta + \text{normalization terms},
```

where $F_\Delta$ is the forcing induced by the positive-defect wall shift and
by the change $D_\Delta-D_0$.

The key quantity to control is not the whole profile, but the tropical/profile
height response

```math
\Delta y_2
=
(x_2^\Delta-m_A^\Delta)-(x_2^0-m_A^0)
=
\Delta x_2-\min_t x_t^\Delta + \min_t x_t^0.
```

Equivalently,

```math
y_2=x_2-\min_t x_t=\max_t(x_2-x_t).
```

Thus the Green-kernel route should first express pairwise differences

```math
x_2-x_t
```

and their positive-defect response.  This avoids needing the exact minimizer at
first and turns the problem into proving that some global response component
forces a large enough phase-2 height above the minimum.

### 18.3 Immediate Blackboard Target

Before more broad code, attempt an algebraic Green-kernel pass:

```text
1. Express x_2-x_t using the cyclic rho recurrence / Green kernel.
2. Derive the positive-defect response of x_2-x_t under u -> u-Delta.
3. Identify the forcing terms coming directly from
   delta_Delta=1+P Delta and M_Delta=M_0-8 Delta.
4. Determine whether the response has a sign, drift, or dominant component
   compatible with Psi_Delta<0.
```

The first theorem target should be conditional and pairwise:

```math
\exists t\quad
x_2^\Delta-x_t^\Delta
>
(\lambda_*+\epsilon_\Delta)m_A^\Delta-\frac{C_*}{\Pi_*}
```

or a more usable sufficient bound replacing $m_A^\Delta$ by a controlled
quantity.  Exact minimizer classification can be deferred unless the pairwise
Green-kernel response fails to give usable bounds.
---

## 19. Checkpoint: Green-Witness Reformulation

Date: 2026-07-03  
Status: proved algebraic reduction; next target is Green-response sign/size

The normalized profile

```math
x_j=\rho_j/D,
\qquad
D=2^n-3^u,
```

satisfies the cyclic affine recurrence

```math
x_{j+1}=a_jx_j+b_j,
\qquad
 a_j=\frac{1+2w_j}{2}\in\{1/2,3/2\},
\qquad
 b_j=\frac{w_j}{2}.
```

Thus the real Layer 2 profile is a cyclic affine response object attached to the
AB word $w$.

### 19.1 Pairwise Green Form

For any interval $i\to j$,

```math
x_j=R_{i,j}x_i+S_{i,j},
\qquad
R_{i,j}=\prod_{k=i}^{j-1}a_k=\frac{3^{o_{i,j}}}{2^{\ell_{i,j}}}.
```

Going once around the cycle from phase $2$ gives

```math
x_2=R_{\mathrm{cyc}}x_2+S_{\mathrm{cyc}},
\qquad
R_{\mathrm{cyc}}=\frac{3^u}{2^n}<1,
```

hence

```math
x_2=\frac{S_{\mathrm{cyc}}}{1-R_{\mathrm{cyc}}}.
```

Therefore every pairwise height has the exact transport/Green form

```math
x_2-x_t
=
(1-R_{2,t})\frac{S_{\mathrm{cyc}}}{1-R_{\mathrm{cyc}}}-S_{2,t}.
```

Since

```math
y_2=x_2-m_A=x_2-\min_t x_t=\max_t(x_2-x_t),
```

the global minimum problem can be studied through pairwise Green responses.

### 19.2 Positive-Defect Response Equation

Compare a determinant-one baseline profile $x^0$ with a positive-defect profile
$x^\Delta$.  Set

```math
z_j=x_j^\Delta-x_j^0.
```

The two profiles satisfy

```math
x_{j+1}^0=a_j^0x_j^0+b_j^0,
\qquad
x_{j+1}^\Delta=a_j^\Delta x_j^\Delta+b_j^\Delta.
```

Subtracting gives the exact inhomogeneous cyclic recurrence

```math
z_{j+1}=a_j^\Delta z_j+F_j^\Delta,
```

where

```math
F_j^\Delta=(a_j^\Delta-a_j^0)x_j^0+(b_j^\Delta-b_j^0).
```

Since $a_j=(1+2w_j)/2$ and $b_j=w_j/2$,

```math
F_j^\Delta=(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right).
```

Thus

```math
z=G_\Delta F^\Delta,
```

where $G_\Delta$ is the cyclic Green operator for the positive-defect coefficient
sequence.  The forcing is supported exactly on AB word-flip positions.

For any phase $t$,

```math
(x_2^\Delta-x_t^\Delta)-(x_2^0-x_t^0)=z_2-z_t
=
\sum_k\left(G_\Delta(2,k)-G_\Delta(t,k)\right)F_k^\Delta.
```

### 19.3 Old-Minimizer Witness Inequality

Let

```math
r_0\in\arg\min_t x_t^0,
\qquad
m_A^0=x_{r_0}^0,
\qquad
y_2^0=x_2^0-m_A^0.
```

The positive-defect minimizer $r_\Delta$ need not be known.  Since

```math
m_A^\Delta=\min_t x_t^\Delta\le x_{r_0}^\Delta,
```

one has the exact witness lower bound

```math
y_2^\Delta=x_2^\Delta-m_A^\Delta
\ge
x_2^\Delta-x_{r_0}^\Delta
=
y_2^0+(z_2-z_{r_0}).
```

This avoids chasing the new minimizer.  The old minimizer is used only as a
fixed witness phase.

### 19.4 Green-Witness Closure Criterion

Recall the parent-anchor clearance

```math
\Psi_\Delta
=
(\lambda_*+\epsilon_\Delta)m_A^\Delta-y_2^\Delta-\frac{C_*}{\Pi_*}.
```

The channel closes before selector filtering if

```math
\Psi_\Delta<0.
```

Using the witness bounds

```math
y_2^\Delta\ge y_2^0+(z_2-z_{r_0}),
\qquad
m_A^\Delta\le m_A^0+z_{r_0},
```

a sufficient condition for closure is

```math
y_2^0+(z_2-z_{r_0})
>
(\lambda_*+\epsilon_\Delta)(m_A^0+z_{r_0})-\frac{C_*}{\Pi_*}.
```

Equivalently,

```math
z_2-(1+\lambda_*+\epsilon_\Delta)z_{r_0}
>
\Psi_0+(\epsilon_\Delta-\epsilon_0)m_A^0.
```

Substituting $z=G_\Delta F^\Delta$, the criterion becomes the Green-kernel
inequality

```math
\sum_k
\left[
G_\Delta(2,k)
-(1+\lambda_*+\epsilon_\Delta)G_\Delta(r_0,k)
\right]F_k^\Delta
>
\Psi_0+(\epsilon_\Delta-\epsilon_0)m_A^0.
```

If this holds, then

```math
\Psi_\Delta<0
\Longrightarrow
\Phi^{\mathbb Z}_\Delta<0
\Longrightarrow
\Gamma_\Delta^{\mathrm{ctr}}>0
\Longrightarrow
\alpha^{\mathrm{ctr}}>\beta.
```

### 19.5 Interpretation And Next Target

The global minimizer problem has been reduced to a fixed-phase response problem.
Instead of locating the new minimizer $r_\Delta$, it is enough to show that the
positive-defect word-flip forcing separates phase $2$ from the old minimizer
$r_0$ by a sufficient amount.

The new proof edge is therefore:

```text
Does the word-flip forcing induced by positive defect produce a sign-coherent
Green response in the weighted contrast
  z_2 - (1+lambda_*+epsilon_Delta) z_{r_0} ?
```

The next diagnostic or algebraic pass should compute or derive:

```text
r_0,
flip support S_Delta={k : w_Delta[k] != w_0[k]},
forcing F_Delta[k],
weighted Green contrast
  K[k]=G_Delta(2,k)-(1+lambda_*+epsilon_Delta)G_Delta(r_0,k),
products K[k]F_Delta[k],
sum_k K[k]F_Delta[k],
closure margin Psi_0+(epsilon_Delta-epsilon_0)m_A^0.
```

A sign-coherent or dominant-positive product pattern would give a structured
Layer 2 explanation of positive-defect early closure without requiring exact
classification of the new global minimizer.


---

## 20. Checkpoint: Two-Arc Green Kernel Frontier

Date: 2026-07-03  
Status: algebraic Green-kernel reduction; remaining target is word-flip alignment

The Green-witness reformulation can be pushed one step further.  For the
positive-defect response

```math
z_{j+1}=a_j^\Delta z_j+F_j^\Delta,
\qquad
F_j^\Delta=(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right),
```

the cyclic inverse is explicit.  Let

```math
A_\Delta=\prod_j a_j^\Delta=\frac{3^{u-\Delta}}{2^n}<1,
```

and for cyclic forward intervals define

```math
R^\Delta_{i\to j}=\prod_{s=i}^{j-1}a_s^\Delta.
```

Then

```math
z_j
=
\frac{1}{1-A_\Delta}
\sum_k R^\Delta_{k+1\to j}F_k^\Delta.
```

The Green-witness closure contrast is

```math
z_2-\mu_\Delta z_{r_0},
\qquad
\mu_\Delta=1+\lambda_*+\epsilon_\Delta
=\frac{2^P}{\Pi_*}+\epsilon_\Delta.
```

Hence

```math
z_2-\mu_\Delta z_{r_0}
=
\frac{1}{1-A_\Delta}
\sum_k K_\Delta(k)F_k^\Delta,
```

where

```math
K_\Delta(k)
=
R^\Delta_{k+1\to 2}
-
\mu_\Delta R^\Delta_{k+1\to r_0}.
```

Thus the closure criterion becomes

```math
\sum_k K_\Delta(k)F_k^\Delta
>
(1-A_\Delta)\left(\Psi_0+(\epsilon_\Delta-\epsilon_0)m_A^0\right).
```

### 20.1 Two-Arc Sign Structure

The kernel contrast has a simple two-arc form.  On one cyclic arc cut by phases
$2$ and $r_0$,

```math
K_\Delta(k)
=
R^\Delta_{k+1\to 2}
\left(1-\mu_\Delta R^\Delta_{2\to r_0}\right).
```

On the complementary arc,

```math
K_\Delta(k)
=
R^\Delta_{k+1\to r_0}
\left(R^\Delta_{r_0\to 2}-\mu_\Delta\right).
```

Therefore $K_\Delta(k)$ has constant sign on each of the two arcs determined by
$2$ and the old minimizer $r_0$.  The sign structure is governed by the single
transport product

```math
R^\Delta_{2\to r_0},
\qquad
R^\Delta_{2\to r_0}R^\Delta_{r_0\to 2}=A_\Delta.
```

The hard global profile problem has therefore descended to a structured question
about the word-flip support

```math
S_\Delta=\{k:w_k^\Delta\ne w_k^0\}
```

relative to the two-arc cut $\{2,r_0\}$.

### 20.2 Word-Flip Alignment Target

The forcing sign is exactly the word-flip sign:

```math
F_k^\Delta=(w_k^\Delta-w_k^0)\left(x_k^0+\frac12\right).
```

Thus

```text
0 -> 1 flips give positive forcing,
1 -> 0 flips give negative forcing.
```

Positive contribution to closure occurs when

```math
K_\Delta(k)F_k^\Delta>0.
```

So the remaining structural target is:

```text
Do the positive-defect word flips land on the two Green arcs with the sign
alignment needed to make sum_k K_Delta(k)F_Delta(k) dominate the closure margin?
```

Equivalently, Layer 2 closure in this hard branch has been reduced to:

```text
two-arc Green contrast
+
Sturmian word-flip alignment.
```

### 20.3 Current Frontier

The problem is no longer the raw complexity of the full rho/D profile.  The
current frontier is the distribution of mechanical-word flips caused by positive
defect, relative to the Green-kernel two-arc cut determined by phase $2$ and the
old minimizer $r_0$.

The next diagnostic should compute:

```text
r0,
mu_Delta,
A_Delta,
R_2_to_r0,
R_r0_to_2,
arc signs,
flip counts by sign on each arc,
sum_KF_arc1,
sum_KF_arc2,
sum_KF_total,
closure_rhs=(1-A_Delta)(Psi_0+(epsilon_Delta-epsilon_0)m_A^0).
```

A sign-coherent or dominant-positive product pattern would give a structured
Layer 2 explanation of positive-defect early closure without requiring exact
classification of the new global minimizer.

## 21. Correction: Green-Witness Criterion Is Sufficient, Not Exact

Date: 2026-07-03  
Status: correction after parent-anchor offset audit and failed old-witness closure test

The parent-anchor offset audit confirms that the segment offset is correct:

```math
C_* = C_{\mathrm{segment}}
=\frac{c_2-2^Pc_p}{\Pi_p}.
```

It is integral, constant in $h$, matches the direct $2\to p$ segment constant,
and reproduces $\Psi_{\mathrm{direct}}$ on the sampled panel.  Therefore the
failure of the Section 20 Green/two-arc closure inequality is not explained by a
raw-offset versus segment-offset error.

The correction is conceptual: the old-minimizer Green-witness criterion is a
valid sufficient condition, not an equivalence.

### 21.1 Safer Clearance Form

Use the direct clearance form

```math
\Psi_\Delta
=
\mu_\Delta m_A^\Delta
-x_2^\Delta
-\frac{C_*}{\Pi_*},
\qquad
\mu_\Delta=\frac{2^P}{\Pi_*}+\epsilon_\Delta.
```

This avoids any sign caveat from rewriting through

```math
y_2=x_2-m_A.
```

Let

```math
r_0\in\arg\min_t x_t^0,
\qquad
m_A^0=x_{r_0}^0,
\qquad
z_t=x_t^\Delta-x_t^0.
```

Then

```math
x_{r_0}^\Delta=m_A^0+z_{r_0}.
```

The old-minimizer witness bound is

```math
m_A^\Delta\le x_{r_0}^\Delta=m_A^0+z_{r_0}.
```

This gives the sufficient condition from Sections 19--20:

```math
z_2-\mu_\Delta z_{r_0}
>
\Psi_0+(\epsilon_\Delta-\epsilon_0)m_A^0
\Longrightarrow
\Psi_\Delta<0.
```

However, failure of this inequality does not imply that $\Psi_\Delta\ge0$.

### 21.2 Missing Exact Term: New-Minimum Drop

Define the nonnegative new-minimum drop below the old witness phase:

```math
\sigma_\Delta
=x_{r_0}^\Delta-m_A^\Delta
\ge0.
```

Then

```math
m_A^\Delta
=m_A^0+z_{r_0}-\sigma_\Delta.
```

Substituting into the direct clearance gives the exact decomposition

```math
\Psi_\Delta
=
\Psi_0
+(\epsilon_\Delta-\epsilon_0)m_A^0
-
\left(z_2-\mu_\Delta z_{r_0}\right)
-
\mu_\Delta\sigma_\Delta.
```

Therefore channel closure

```math
\Psi_\Delta<0
```

is equivalent to

```math
z_2-\mu_\Delta z_{r_0}
+\mu_\Delta\sigma_\Delta
>
\Psi_0+(\epsilon_\Delta-\epsilon_0)m_A^0.
```

The Section 20 criterion is the special sufficient case obtained by dropping the
nonnegative term $\mu_\Delta\sigma_\Delta$.

### 21.3 Updated Interpretation

The Green/two-arc response remains meaningful, but it may not by itself explain
observed positive-defect closure.  Closure may decompose into two contributions:

```text
old-witness Green response:
  z_2 - mu_Delta z_{r0}

new-minimum drop:
  mu_Delta sigma_Delta = mu_Delta (x_{r0}^Delta - m_A^Delta)
```

Thus the refined Layer 2 obstruction is:

```text
parent-anchor closure
  = old-minimizer Green response
    + new-minimum drop below the old witness.
```

This explains why the old-witness inequality can fail even when direct
$\alpha>\beta$ closure is present: the missing margin can be carried by the new
minimum moving below the old minimizer witness.

### 21.4 Next Code-Agent Check

The next focused diagnostic should compute, for each sampled baseline/defect
comparison and entrance $h$:

```text
r0,
rDelta,
z2,
z_r0,
sigma_Delta = x_r0_Delta - m_A_Delta,
green_witness = z2 - mu_Delta*z_r0,
new_min_drop_term = mu_Delta*sigma_Delta,
lhs_corrected = green_witness + new_min_drop_term,
rhs = Psi_0 + (epsilon_Delta-epsilon_0)*m_A_0,
Psi_Delta_direct,
alpha_minus_beta.
```

The diagnostic should answer:

```text
1. Does lhs_corrected > rhs exactly match Psi_Delta < 0?
2. How much of the closure margin is carried by green_witness?
3. How much is carried by new_min_drop_term?
4. Does rDelta lie in a stable finite family relative to r0, phase 2, or the
   word-flip support?
```

If the corrected equality/inequality matches direct $\Psi_\Delta$ and
$\alpha>\beta$, then Section 20 should be read as a useful sufficient probe, not
as the final characterization.  The next theorem target becomes controlling the
sum of the two terms, not the old-witness Green contrast alone.
# 

---

## 22. Correction: Three-Term Transport-Corrected Obstruction

Date: 2026-07-03  
Status: corrected obstruction decomposition after small-row Green/minimum/transport diagnostic

Section 21 repaired the old-minimizer witness by adding the new-minimum drop
term.  The small-row diagnostic on $(1997,1259)$ shows that this is still not the
complete comparison.  The parent-anchor transport itself can drift between the
baseline and positive-defect rows.  The offset audit showed that the segment
constant is computed correctly within each row; it did not imply that the
transport pair is invariant across the baseline/defect comparison.

Thus the correct clearance comparison must include three active effects:

```text
1. old-witness Green/profile response,
2. new-minimum drop below the old witness,
3. parent-anchor transport drift.
```

### 22.1 Direct Clearance Variables

Use the direct clearance form

```math
\Psi
=
\mu m_A-x_2-\chi,
```

where

```math
\mu=\frac{2^P}{\Pi_*}+\epsilon,
\qquad
\chi=\frac{C_*}{\Pi_*}.
```

For the baseline row and positive-defect row, write

```math
\mu_0,\chi_0,m_A^0,x_2^0,\Psi_0,
\qquad
\mu_\Delta,\chi_\Delta,m_A^\Delta,x_2^\Delta,\Psi_\Delta.
```

Let

```math
r_0\in\arg\min_t x_t^0,
\qquad
z_t=x_t^\Delta-x_t^0,
```

and define the new-minimum drop below the old witness phase

```math
\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta\ge0.
```

Then

```math
m_A^\Delta=m_A^0+z_{r_0}-\sigma_\Delta,
\qquad
x_2^\Delta=x_2^0+z_2.
```

### 22.2 Exact Three-Term Decomposition

Substituting into the direct clearance gives

```math
\Psi_\Delta
=
\mu_\Delta(m_A^0+z_{r_0}-\sigma_\Delta)
-(x_2^0+z_2)
-\chi_\Delta.
```

Using

```math
\Psi_0=\mu_0m_A^0-x_2^0-\chi_0,
```

one obtains the exact identity

```math
\Psi_\Delta
=
\Psi_0
+(\mu_\Delta-\mu_0)m_A^0
-
\left(z_2-\mu_\Delta z_{r_0}\right)
-
\mu_\Delta\sigma_\Delta
-
(\chi_\Delta-\chi_0).
```

Equivalently,

```math
\Psi_\Delta
=
\Psi_0-\mathcal C_\Delta,
```

where the transport-corrected closure contribution is

```math
\mathcal C_\Delta
=
\left(z_2-\mu_\Delta z_{r_0}\right)
+
\mu_\Delta\sigma_\Delta
+
(\chi_\Delta-\chi_0)
-
(\mu_\Delta-\mu_0)m_A^0.
```

Thus

```math
\Psi_\Delta<0
\iff
\mathcal C_\Delta>\Psi_0.
```

This is the corrected form of the Section 20--21 closure criterion.

### 22.3 Relation To Earlier Criteria

Section 20 kept only the old-witness Green term

```math
z_2-\mu_\Delta z_{r_0}.
```

Section 21 added the new-minimum drop

```math
\mu_\Delta\sigma_\Delta.
```

The small-row diagnostic shows that a third term is also active:

```math
(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0.
```

This transport-drift term can be decisive.  On the $(1997,1259)$, $h=0..8$
panel, the two-term Section 21 criterion missed one direct negative-clearance
case, while the transport-corrected criterion matched all sampled cases.  The
failure case was not a near miss; the omitted transport contribution supplied
the missing margin.

Therefore the older criteria should be read as useful sufficient probes, not as
full characterizations.

### 22.4 Interpretation

The current Layer 2 obstruction is a coupled response, not a single-effect
profile story.  Positive defect changes the AB word and thereby affects:

```text
profile displacement:
  z = G_Delta F_Delta

new global minimum location/depth:
  sigma_Delta = x_{r0}^Delta - m_A^Delta

parent-anchor transport:
  mu_Delta - mu_0,
  chi_Delta - chi_0.
```

Thus the refined obstruction picture is

```text
parent-anchor closure
  = old-witness Green/profile response
    + new-minimum drop
    + parent-anchor transport drift.
```

This is still a narrowing of Layer 2.  The raw profile/carry problem has been
split into explicit components, each attached to the same underlying
baseline-to-defect word perturbation.

### 22.5 Structural Signal From The Small Row

For the $(1997,1259)$ small-row diagnostic with $h=0..8$:

```text
Section 21 identity residual: nonzero on all samples,
transport-corrected identity residual: zero on all samples,
Section 21 criterion match with Psi_Delta < 0: 8/9,
transport-corrected criterion match: 9/9,
alpha_minus_beta > 0 match with direct negative clearance: 9/9,
green_witness > 0: 0/9,
new_min_drop_term > 0: 9/9,
nonzero transport drift: 9/9.
```

The observed minimizer motion was also structured:

```text
r_Delta - r_0 mod n was constant on the sample,
r_Delta - p mod n ran through a short consecutive band as h varied.
```

This suggests that the new-minimum term is not arbitrary noise.  It may belong
to a stable finite-family or translated-minimizer mechanism.  The transport
drift term also appears systematic, not accidental.

### 22.6 Next Work Target

The next code and algebra target is not to broaden the scan, but to decompose
$\mathcal C_\Delta$ on the existing panels:

```text
for each baseline/defect comparison and h:
  green_witness = z2 - mu_Delta*z_r0,
  new_min_drop = mu_Delta*sigma_Delta,
  transport_drift = (chi_Delta-chi_0) - (mu_Delta-mu_0)*m_A0,
  C_total = green_witness + new_min_drop + transport_drift,
  check Psi_Delta = Psi_0 - C_total,
  check C_total > Psi_0 iff Psi_Delta < 0.
```

Then classify behavior by component:

```text
1. Which term dominates closure?
2. Is green_witness usually negative, neutral, or positive?
3. Is new_min_drop consistently positive?
4. Is transport_drift consistently present and sign-coherent?
5. Does r_Delta fall in a stable finite family relative to r0, p, or the
   word-flip support?
6. Can mu/chi drift be expressed directly from the same word-flip support or
   from the fixed parent segment transport?
```

The updated theorem-facing target is therefore a three-term bound:

```math
\left(z_2-\mu_\Delta z_{r_0}\right)
+
\mu_\Delta\sigma_\Delta
+
(\chi_\Delta-\chi_0)
-
(\mu_\Delta-\mu_0)m_A^0
>
\Psi_0.
```

If this can be controlled on the Layer 1/1.5-delivered narrow band, then the
parent-anchor gate closure mechanism becomes a precise Layer 2 statement rather
than a broad profile mystery.

---

## 23. Checkpoint: Word-Perturbation Obstruction Functional

Date: 2026-07-03  
Status: algebraic lift of the three-term obstruction to a word-perturbation functional

The three-term parent-anchor obstruction can be viewed as one perturbation

```math
w^0\to w^\Delta
```

seen through three algebraic lenses:

```text
1. global linear Green response,
2. tropical/minimum Green response,
3. local parent-anchor transport cocycle.
```

This is the cleanest current formulation of the Layer 2 mechanism in the
parent-anchor hard branch.

### 23.1 Local Transport Cocycle

For a segment word

```math
v=(v_0,\ldots,v_{L-1}),
\qquad
v_i\in\{0,1\},
```

use the one-step transport convention

```math
T_{v_i}(q)=\frac{2q-v_i}{3^{v_i}}.
```

Composition over the segment gives

```math
q_{\mathrm{out}}
=
\frac{2^Lq_{\mathrm{in}}-C(v)}{\Pi(v)},
\qquad
\Pi(v)=3^{O(v)},
\qquad
O(v)=\sum_i v_i.
```

The constant is the finite cocycle

```math
C(v)=\sum_{i=0}^{L-1}v_i\,2^{L-1-i}\,3^{O_i(v)},
\qquad
O_i(v)=\sum_{s<i}v_s.
```

For the parent-anchor segment $2\to p$, $L=P$ and

```math
\Pi_* = \Pi(v),
\qquad
C_* = C(v).
```

Thus

```math
\mu(v)=\frac{2^P}{\Pi(v)}+\epsilon,
\qquad
\chi(v)=\frac{C(v)}{\Pi(v)}.
```

For baseline and defect segment words

```math
v^0=w^0|_{2\to p},
\qquad
v^\Delta=w^\Delta|_{2\to p},
```

the transport-drift term is

```math
T_{\mathrm{drift}}
=
(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0.
```

Equivalently,

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)}{\Pi(v^\Delta)}
-
\frac{C(v^0)}{\Pi(v^0)}
-
\left(
\frac{2^P}{\Pi(v^\Delta)}
-
\frac{2^P}{\Pi(v^0)}
+\epsilon_\Delta-\epsilon_0
\right)m_A^0.
```

If $\Pi(v^\Delta)=\Pi(v^0)=\Pi_*$, then

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)-C(v^0)}{\Pi_*}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

### 23.2 Global Linear Green Response

For the full cyclic word, the normalized profile satisfies

```math
x_{j+1}=a_jx_j+b_j,
\qquad
 a_j=\frac{1+2w_j}{2},
\qquad
 b_j=\frac{w_j}{2}.
```

For the baseline-to-defect comparison, set

```math
z_j=x_j^\Delta-x_j^0.
```

Then

```math
z_{j+1}=a_j^\Delta z_j+F_j^\Delta,
\qquad
F_j^\Delta=(w_j^\Delta-w_j^0)\left(x_j^0+\frac12\right),
```

so

```math
z=G_\Delta F^\Delta.
```

The old-witness Green/profile contribution is

```math
G_{\mathrm{prof}}
=
z_2-\mu_\Delta z_{r_0}.
```

Equivalently,

```math
G_{\mathrm{prof}}
=
\sum_k
\left(G_\Delta(2,k)-\mu_\Delta G_\Delta(r_0,k)\right)
(w_k^\Delta-w_k^0)\left(x_k^0+\frac12\right).
```

### 23.3 Tropical Minimum Response

Let

```math
r_0\in\arg\min_t x_t^0,
\qquad
m_A^0=x_{r_0}^0,
\qquad
g_s^0=x_s^0-m_A^0\ge0.
```

The new-minimum drop below the old witness is

```math
\sigma_\Delta=x_{r_0}^\Delta-m_A^\Delta.
```

Since $m_A^\Delta=\min_s x_s^\Delta$, this has the exact tropical form

```math
\sigma_\Delta
=
\max_s\left(x_{r_0}^\Delta-x_s^\Delta\right)
=
\max_s\left(z_{r_0}-z_s-g_s^0\right).
```

Substituting $z=G_\Delta F^\Delta$ gives

```math
\sigma_\Delta
=
\max_s
\left(
\sum_k\left(G_\Delta(r_0,k)-G_\Delta(s,k)\right)F_k^\Delta
-g_s^0
\right).
```

Thus the new-minimum term is a tropical maximum of Green contrasts, not an
independent object outside the word perturbation.

### 23.4 Unified Obstruction Functional

The transport-corrected closure contribution is

```math
\mathcal C_\Delta
=
G_{\mathrm{prof}}
+
\mu_\Delta\sigma_\Delta
+
T_{\mathrm{drift}}.
```

Equivalently,

```math
\mathcal C_\Delta
=
\left(z_2-\mu_\Delta z_{r_0}\right)
+
\mu_\Delta\max_s\left(z_{r_0}-z_s-g_s^0\right)
+
(\chi_\Delta-\chi_0)
-
(\mu_\Delta-\mu_0)m_A^0.
```

With the direct clearance convention

```math
\Psi=\mu m_A-x_2-\chi,
```

one has the exact identity

```math
\Psi_\Delta=\Psi_0-\mathcal C_\Delta.
```

Therefore

```math
\Psi_\Delta<0
\iff
\mathcal C_\Delta>\Psi_0.
```

This is the current algebraic platform for the parent-anchor hard branch.  The
raw Layer 2 obstruction is now organized as:

```text
parent-anchor obstruction
  = linear Green response
    + tropical Green response
    + local transport cocycle.
```

All three pieces are induced by the same word perturbation $w^0\to w^\Delta$.

### 23.5 Minimal Code Probe

The next code probe should remain narrow and verify only three items on the
existing parent-anchor panels:

```text
1. Segment cocycle:
   compute C(v) from the finite-sum formula and compare to existing C_*.

2. Tropical minimum formula:
   compute sigma_direct = x_{r0}^Delta - m_A^Delta and compare to
   sigma_tropical = max_s(z_r0 - z_s - g_s0).

3. Full obstruction identity:
   compute C_total = G_prof + mu_Delta*sigma_tropical + T_drift and verify
   Psi_Delta = Psi_0 - C_total.
```

If these identities hold across the existing panels, the next theorem-facing work
can study bounds and sign behavior of the three word-perturbation components
rather than returning to the raw profile/carry space.
# 

---

## 24. Correction And Plan: Green Cost, Tropical Driver, Transport Spikes

Date: 2026-07-03  
Status: append-only correction to Section 23 cocycle convention and next obstruction-study plan

The latest parent-anchor obstruction probe confirms the Section 23 functional
identity, but clarifies the roles of the three summands.  On the small
$(1997,1259)$ panel, the Green/profile term is consistently negative, the
new-minimum drop is consistently positive, and transport drift is always present
with occasional decisive spikes.

Thus the current interpretation is not

```text
Green/profile response drives closure.
```

It is instead

```text
Green/profile response is often a negative cost;
new-minimum drop is the primary positive driver;
transport drift is a local cocycle correction that can be decisive on exceptional h.
```

The obstruction remains

```math
\mathcal C_\Delta
=
G_{\mathrm{prof}}
+ 
\mu_\Delta\sigma_\Delta
+ 
T_{\mathrm{drift}},
```

but the likely theorem strategy is to control the sum, not to force
$G_{\mathrm{prof}}>0$.

### 24.1 Cocycle Convention Correction

Section 23 recorded the local transport cocycle in a reversed-weight convention.
The repository transport order uses the equivalent forward convention

```math
C(v)=\sum_i v_i\,2^i\,3^{O_i^{\mathrm{after}}(v)},
```

where

```math
O_i^{\mathrm{after}}(v)=\sum_{s>i}v_s
```

is the number of odd steps after position $i$ in the segment transport order.
This is the convention that should be used for code comparison against the
existing $C_*$.  The conceptual point of Section 23 remains unchanged:
$C(v)$ is a finite local transport cocycle attached to the parent-anchor segment
word.

Thus the transport drift remains

```math
T_{\mathrm{drift}}
=
(\chi_\Delta-\chi_0)-(\mu_\Delta-\mu_0)m_A^0,
\qquad
\chi=\frac{C(v)}{\Pi(v)},
\qquad
\mu=\frac{2^P}{\Pi(v)}+\epsilon.
```

### 24.2 Current Component Roles

The observed component roles are:

```text
G_prof = z2 - mu_Delta*z_r0:
  usually negative; acts as profile resistance/cost.

mu_Delta*sigma_Delta:
  positive on the tested panel; likely the main closure driver.

T_drift:
  nonzero on the tested panel; usually a correction, but spikes can decide
  marginal or otherwise failing cases.
```

So the practical closure target should be read as

```math
\mu_\Delta\sigma_\Delta + T_{\mathrm{drift}}
>
\Psi_0 - G_{\mathrm{prof}},
```

or equivalently

```math
\mathcal C_\Delta>\Psi_0.
```

### 24.3 Next Structural Priority

The next structural object to understand is the tropical/minimum term

```math
\sigma_\Delta
=
\max_s\left(z_{r_0}-z_s-g_s^0\right).
```

The data suggests that the maximizing/new-minimum phase is not arbitrary:

```text
r_Delta - r_0 mod n appears stable on the small panel;
the sigma-argmax phase moves through a short consecutive band as h varies.
```

This points toward a finite-family or translated-minimizer mechanism.  If this
family can be identified, then $\sigma_\Delta$ becomes a controlled pairwise
Green contrast rather than a global mystery.

### 24.4 Transport-Drift Study Plan

The transport-drift term should be studied as a local cocycle jump on the
parent-anchor segment:

```math
T_{\mathrm{drift}}
=
\frac{C(v^\Delta)}{\Pi(v^\Delta)}
-
\frac{C(v^0)}{\Pi(v^0)}
-
\left(
\frac{2^P}{\Pi(v^\Delta)}
-
\frac{2^P}{\Pi(v^0)}
+
\epsilon_\Delta-
\epsilon_0
\right)m_A^0.
```

The immediate diagnostic question is:

```text
Do transport-drift spikes occur exactly when the parent-anchor segment word
has a flip, prefix/suffix imbalance jump, or Pi(v) change?
```

If $\Pi(v^\Delta)=\Pi(v^0)$, then spike behavior is controlled by

```math
C(v^\Delta)-C(v^0)
```

and should be explainable by the local finite cocycle weights.  If $\Pi$ also
changes, the multiplicative transport component must be tracked separately.

### 24.5 Compact Next Probe

Use the existing panels.  Do not broaden the search.  For each row and entrance
$h$, emit only:

```text
G_prof,
mu_sigma,
T_drift,
C_total,
Psi_0,
Psi_Delta,
transport_spike_flag,
segment_word_changed,
Pi_changed,
C_changed,
r_delta_minus_r0,
sigma_argmax_minus_r0,
sigma_argmax_minus_p.
```

The purpose is to classify:

```text
1. how negative the Green cost is relative to Psi_0;
2. whether mu*sigma routinely dominates the Green cost;
3. whether transport spikes are tied to explicit local segment-word events;
4. whether the tropical maximizer belongs to a small translated family.
```

The working hierarchy is now:

```text
primary driver: tropical/minimum response,
secondary cost: Green/profile response,
exceptional correction: transport-drift cocycle spikes.
```

This should guide the next theorem-facing blackboard pass.
---

## 25. Checkpoint: Repointed Green Kernel And Stabilization Signal

Date: 2026-07-04  
Status: compact synthesis after h64 parent-anchor obstruction panel

The latest h64 parent-anchor obstruction panel gives a stronger algebraic
signal than a direct bound on the old Green term.  The old Green/profile term
can remain negative and large in magnitude, but the tropical maximum appears to
be attained at the actual positive-defect minimizer on the sampled panel:

```text
sigma_argmax == r_Delta on all sampled cells.
```

Thus the old-minimizer witness was a useful bridge, but the better algebraic
object is the pairwise response between phase $2$ and the new minimizer
$r_\Delta$.

### 25.1 Repointing Identity

Recall

```math
\mathcal C_\Delta
=
\left(z_2-\mu_\Delta z_{r_0}\right)
+ 
\mu_\Delta\sigma_\Delta
+ 
T_{\mathrm{drift}},
```

where

```math
\sigma_\Delta
=
\max_s\left(z_{r_0}-z_s-g_s^0\right),
\qquad
 g_s^0=x_s^0-m_A^0.
```

If the maximum is attained at $s=r_\Delta$, then

```math
\sigma_\Delta=z_{r_0}-z_{r_\Delta}-g_{r_\Delta}^0.
```

Substituting gives cancellation of the old-minimizer response:

```math
\left(z_2-\mu_\Delta z_{r_0}\right)
+ 
\mu_\Delta\sigma_\Delta
=
z_2-\mu_\Delta z_{r_\Delta}
-
\mu_\Delta g_{r_\Delta}^0.
```

Therefore the obstruction can be repointed as

```math
\mathcal C_\Delta
=
z_2-\mu_\Delta z_{r_\Delta}
-
\mu_\Delta g_{r_\Delta}^0
+
T_{\mathrm{drift}}.
```

Equivalently,

```math
\Psi_\Delta<0
\iff
z_2-\mu_\Delta z_{r_\Delta}
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{r_\Delta}^0.
```

This is the current sharpest form of the parent-anchor closure inequality on the
observed panel.

### 25.2 Interpretation

The obstruction is no longer best viewed as

```text
old Green cost + tropical driver + transport drift.
```

Once the tropical maximizer is identified with $r_\Delta$, it becomes

```text
new-minimizer Green contrast
- baseline gap penalty
+ transport drift.
```

The relevant Green kernel should therefore be repointed from the cut
$\{2,r_0\}$ to the cut $\{2,r_\Delta\}$:

```math
K_\Delta^{(r_\Delta)}(k)
=
G_\Delta(2,k)-\mu_\Delta G_\Delta(r_\Delta,k).
```

Then

```math
z_2-\mu_\Delta z_{r_\Delta}
=
\sum_k K_\Delta^{(r_\Delta)}(k)F_k^\Delta.
```

This should be the next Green-kernel object, rather than the old-witness kernel
based on $r_0$.

### 25.3 Stabilization Signal Near $n\sim 10^3$

The h64 panel suggests a transition from exception-rich behavior at smaller
rows to stable closure behavior by roughly the $n\sim10^3$ scale on this parent
branch.  In the sampled rows, direct negative clearance becomes nearly uniform
and then uniform across the tested entrance range:

```text
small rows: exceptions remain;
larger rows near and beyond n ~ 2000: direct negative clearance stabilizes.
```

Transport drift remains present, but its large spike behavior becomes sparser
on the larger rows.  This suggests that the parent-anchor obstruction may be
stabilizing through three simultaneous effects:

```text
1. r_Delta enters a stable minimizer / tropical-argmax family;
2. the repointed Green contrast has stable sign or cost behavior;
3. transport-drift spikes become sparse and classifiable by local cocycle events.
```

### 25.4 Immediate Algebraic Candidates

The next blackboard work should focus on these objects.

#### Candidate A. New-Minimizer Family

Define

```math
s_\Delta(h)=\arg\max_s\left(z_{r_0}-z_s-g_s^0\right).
```

The panel suggests

```math
s_\Delta(h)=r_\Delta(h).
```

Study whether $r_\Delta$ lies in a finite translated family relative to $r_0$,
$p$, AB support coordinates, or a second determinant/wall contact.  If so,
$g_{r_\Delta}^0$ and $z_2-\mu_\Delta z_{r_\Delta}$ become controlled pairwise
objects rather than global minimizer data.

#### Candidate B. Repointed Two-Arc Green Kernel

For $s=r_\Delta$, study

```math
K_\Delta^{(s)}(k)=G_\Delta(2,k)-\mu_\Delta G_\Delta(s,k).
```

As in the old-witness case, this kernel should have a two-arc product structure
cut by $2$ and $s$.  The question is whether this repointed kernel aligns more
cleanly with the positive-defect word-flip support than the old $\{2,r_0\}$
kernel.

#### Candidate C. Baseline Gap Penalty

The term

```math
\mu_\Delta g_{r_\Delta}^0
```

is a penalty.  If $r_\Delta$ belongs to a baseline near-minimum family, then
$g_{r_\Delta}^0$ may be small or explicitly controlled.  This would explain the
mechanism as near-minimum switching: positive defect lowers a pre-existing
near-minimizer below $r_0$.

#### Candidate D. Centered Transport Drift

Rewrite transport drift using the centered segment cocycle

```math
\Theta(v;m_A^0)=C(v)-2^P m_A^0.
```

Then

```math
T_{\mathrm{drift}}
=
\frac{\Theta(v^\Delta;m_A^0)}{\Pi(v^\Delta)}
-
\frac{\Theta(v^0;m_A^0)}{\Pi(v^0)}
-(\epsilon_\Delta-\epsilon_0)m_A^0.
```

This separates ordinary cocycle drift from denominator changes.  Transport
spikes should be checked against $\Pi$-changes, segment-word flips, and large
centered-cocycle jumps.

### 25.5 Next Work Direction

Do not look for a universal positive lower bound on the old Green term.  The
more promising path is:

```text
1. classify r_Delta / sigma-argmax phase;
2. repoint the Green kernel to {2, r_Delta};
3. measure and bound the baseline gap g_{r_Delta}^0;
4. classify transport drift through the centered segment cocycle and Pi-change
   events.
```

The current theorem-facing inequality is

```math
z_2-\mu_\Delta z_{r_\Delta}
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{r_\Delta}^0.
```

This form should guide the next algebraic pass.
# 

---

## 26. Checkpoint: Reflected Near-Minimum Witness Hypothesis

Date: 2026-07-04  
Status: compact blackboard hypothesis before studying the repointed kernel

The equality between the tropical argmax and the positive-defect minimizer is
mostly formal once the objects are defined.  Since

```math
\sigma_\Delta
=
\max_s\left(z_{r_0}-z_s-g_s^0\right),
\qquad
 g_s^0=x_s^0-m_A^0,
```

the maximizing phase is exactly a minimizer of $x^\Delta$, up to ties.  The
real theorem-facing issue is not to prove

```math
s_\Delta=r_\Delta,
```

but to classify or replace $r_\Delta$ by an explicit useful witness phase.

### 26.1 Switch Margin

For any phase $s$, define the switch margin

```math
S(s)=z_{r_0}-z_s-g_s^0.
```

Then

```math
\sigma_\Delta=\max_s S(s),
```

and $s$ beats the old minimizer $r_0$ exactly when

```math
S(s)>0.
```

Equivalently,

```math
z_{r_0}-z_s>g_s^0.
```

Thus positive defect can be interpreted as a near-minimum switching mechanism:
a baseline near-minimizer $s$ becomes the new minimizer when the Green response
lowers $s$ relative to $r_0$ by more than its baseline gap.

### 26.2 Witness Version: Avoid Exact Minimizer Classification First

Exact classification of $r_\Delta$ may be harder than needed.  Since
$\sigma_\Delta\ge S(s_*)$ for any chosen witness phase $s_*$, the obstruction
has the lower bound

```math
\mathcal C_\Delta
\ge
z_2-\mu_\Delta z_{s_*}
-
\mu_\Delta g_{s_*}^0
+
T_{\mathrm{drift}}.
```

Therefore the sufficient closure criterion is

```math
z_2-\mu_\Delta z_{s_*}
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_*}^0.
```

This proves $\Psi_\Delta<0$ without proving $s_*=r_\Delta$.

### 26.3 Reflected Near-Minimum Hypothesis

The observed motion of $r_\Delta$ with entrance offset $h$ suggests a reflected
rather than entrance-forward relation.  With

```math
p=P+2,
\qquad
b=p+h,
```

the working hypothesis is that there is a branch/defect constant $\kappa$ such
that the useful witness phase is

```math
s_h=p+\kappa-h.
```

Equivalently,

```math
s_h+b=2p+\kappa.
```

This is a reflection relation around the parent-anchor phase $p$.  It is
compatible with the observed contravariant motion: as $h$ increases, the
candidate minimizer moves in the opposite cyclic direction.

### 26.4 Reflected Witness Lemma Candidate

A first theorem-facing candidate is:

```text
Reflected Near-Minimum Witness Lemma.
On the same-cylinder positive-defect parent-anchor band, there exists a
branch/defect constant kappa such that s_h=p+kappa-h satisfies the sufficient
closure inequality throughout the controlled entrance range.
```

In formulas, the target is

```math
z_2-\mu_\Delta z_{s_h}
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_h}^0,
\qquad
s_h=p+\kappa-h.
```

A stronger version would prove $s_h=r_\Delta$.  The weaker witness version is
already enough to close the parent-anchor gate before selector filtering.

### 26.5 Next Object: Moving Two-Arc Kernel

For the reflected witness $s_h=p+\kappa-h$, define

```math
K_h(k)
=
R_{k+1\to2}^\Delta
-
\mu_\Delta R_{k+1\to s_h}^\Delta.
```

Then

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta.
```

The next blackboard target is to study this moving two-arc kernel against the
positive-defect word-flip support.  The hoped-for structure is:

```text
reflected witness s_h gives a stable two-arc cut;
positive-defect word flips align with that cut;
the resulting Green contrast beats the baseline gap penalty, with transport
spikes handled by T_drift.
```

This is now the preferred route over trying to prove a global positive lower
bound for the old Green term.
# 

---

## 27. Checkpoint: Reflected Minimizer Survival And Two-Arc Kernel Route

Date: 2026-07-04  
Status: compact checkpoint after reflected-minimizer audit and first moving-kernel algebra

The reflected near-minimum witness hypothesis strongly survived the existing h64
parent-anchor panel.  On all sampled rows and all sampled entrances,

```math
r_\Delta = p+\kappa-h \pmod n,
\qquad
p=P+2,
\qquad
b=p+h,
```

with a row-dependent constant $\kappa$.  Equivalently,

```math
r_\Delta+b=2p+\kappa \pmod n.
```

This is a cleaner structural signal than closure itself: it holds even on lower
rows where $\Psi_\Delta<0$ still has exceptions.

### 27.1 Reflected-Minimizer Audit Result

On the existing h64 panel, using

```text
working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv
```

the reflected audit produced

```text
samples: 325
rows: (149,93), (485,305), (1997,1259), (3929,2477), (7205,4545)
h-range: 0..64
```

For every sampled row and every $h$:

```text
kappa_from_rDelta constant by row: 5/5
kappa_from_sigma_argmax same constant by row: 5/5
sigma_argmax == rDelta: 325/325
switch_margin_at_rDelta == sigma_Delta: 325/325
no exception h values
```

The constants were:

```text
(149,93):     kappa = 136
(485,305):    kappa = 377
(1997,1259):  kappa = 1781
(3929,2477):  kappa = 3713
(7205,4545):  kappa = 174
```

Alternative simple relations were less explanatory:

```text
rDelta-r0 mod n is also constant by row;
rDelta-b mod n varies across all h;
rDelta-p mod n varies across all h.
```

Thus the reflected relation is now a serious Layer 2 object, not merely a
visual pattern.

### 27.2 Exact Repointed Obstruction

With

```math
s_h=r_\Delta=p+\kappa-h,
```

the repointed obstruction is exact on the tested panel:

```math
\mathcal C_\Delta
=
z_2-\mu_\Delta z_{s_h}
-
\mu_\Delta g_{s_h}^0
+
T_{\mathrm{drift}}.
```

Therefore

```math
\Psi_\Delta<0
\iff
z_2-\mu_\Delta z_{s_h}
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_h}^0.
```

This is currently the preferred theorem-facing inequality for the parent-anchor
positive-defect branch.

### 27.3 Moving Two-Arc Kernel

Set

```math
s_h=p+\kappa-h.
```

Define the moving Green kernel

```math
K_h(k)=R^\Delta_{k+1\to2}-\mu_\Delta R^\Delta_{k+1\to s_h}.
```

Then

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}\sum_k K_h(k)F_k^\Delta,
\qquad
A_\Delta=\frac{3^{u-\Delta}}{2^n}<1.
```

The cut phases $2$ and $s_h$ split the cycle into two arcs.  Let

```math
R_h=R^\Delta_{2\to s_h}.
```

Then the two sign constants are

```math
C_I(h)=1-\mu_\Delta R_h,
\qquad
C_{II}(h)=R^\Delta_{s_h\to2}-\mu_\Delta
=\frac{A_\Delta}{R_h}-\mu_\Delta.
```

Equivalently, with

```math
B_h=\mu_\Delta R_h,
```

the good sign regime is

```math
A_\Delta<B_h<1.
```

In that regime,

```text
one arc has positive kernel sign;
the complementary arc has negative kernel sign.
```

### 27.4 Arc-Sum Reduction

Let $S_\Delta$ be the word-flip support and split it by the two arcs cut by
$2$ and $s_h$.  Then

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\left(
C_I(h)M_I(h)+C_{II}(h)M_{II}(h)
\right),
```

where $M_I,M_{II}$ are the corresponding weighted flip masses on the two arcs.
The forcing sign is only the flip direction:

```text
0 -> 1 gives positive forcing;
1 -> 0 gives negative forcing.
```

Thus, in the good sign regime, positive contribution comes from alignment of
flip direction with the reflected two-arc kernel sign.

The closure inequality becomes

```math
\frac{1}{1-A_\Delta}
\left(
C_I(h)M_I(h)+C_{II}(h)M_{II}(h)
\right)
+
T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_h}^0.
```

### 27.5 Conditional Theorem Route

The current conditional Layer 2 theorem route is:

```text
1. Reflected minimizer / witness:
   s_h = p + kappa - h.

2. Good reflected cut:
   A_Delta < B_h = mu_Delta R_{2->s_h} < 1.

3. Word-flip alignment:
   positive-defect flips align with the two arc signs of K_h.

4. Gap domination:
   aligned Green mass plus transport drift beats Psi_0 + mu_Delta*g_s_h^0.
```

This replaces the older goal of proving a global positive lower bound for the
old Green term.  The promising object is now the reflected two-arc kernel and
its flip-alignment sums.

### 27.6 Next Diagnostic / Blackboard Target

The next minimal diagnostic should keep the existing panel and emit:

```text
B_h = mu_Delta * R_{2->s_h},
A_Delta,
good_sign_regime = A_Delta < B_h < 1,
C_I, C_II,
flip counts by arc and flip sign,
weighted masses M_I, M_II,
aligned_mass = C_I*M_I + C_II*M_II,
closure_rhs = (1-A_Delta)*(Psi_0 + mu_Delta*g_s_h^0 - T_drift),
closure_margin = aligned_mass - closure_rhs.
```

The corresponding blackboard target is to explain why the reflected cut is the
right cut: the entrance moves forward by $h$, while the new minimizer moves
backward by $h$, producing a stable two-arc alignment problem.
# 

---

## 28. Checkpoint: Exact Reflected Two-Arc Green Masses

Date: 2026-07-04  
Status: compact correction after two-arc diagnostic and blackboard derivation

The reflected-minimizer relation remains the clean structural signal:

```math
s_h=r_\Delta=p+\kappa-h,
\qquad
b=p+h,
\qquad
s_h+b=2p+\kappa \pmod n.
```

The latest two-arc diagnostic gives the following read:

```text
good sign regime A_Delta < B_h < 1: 280/325;
good sign regime on all larger rows: 65/65 per larger row;
source-net closure margin: 309/325, matching direct Psi_Delta < 0;
simple M_I/M_II local mass variants: no exact match.
```

Thus the reflected two-arc sign structure appears real, but the arc masses are
not simple local flip counts or local suffix weights.  They must be treated as
exact transported Green source masses.

### 28.1 Exact Repointed Green Contrast

For the positive-defect response

```math
z_{j+1}=a_j^\Delta z_j+F_j^\Delta,
\qquad
A_\Delta=\prod_j a_j^\Delta<1,
```

the cyclic inverse gives

```math
z_d
=
\frac{1}{1-A_\Delta}
\sum_k R^\Delta_{k+1\to d}F_k^\Delta.
```

For the reflected phase $s_h$, the exact repointed contrast is

```math
z_2-\mu_\Delta z_{s_h}
=
\frac{1}{1-A_\Delta}
\sum_k K_h(k)F_k^\Delta,
```

where

```math
K_h(k)
=
R^\Delta_{k+1\to2}
-
\mu_\Delta R^\Delta_{k+1\to s_h}.
```

The relevant arc membership is for the landing phase $k+1$, because the source
$F_k$ enters at $z_{k+1}$.

### 28.2 Two-Arc Factorization

Let the cycle be cut by $s_h$ and $2$.  Write

```math
R_h=R^\Delta_{2\to s_h},
\qquad
R^\Delta_{s_h\to2}=\frac{A_\Delta}{R_h}.
```

If $k+1$ lies on the arc $s_h\to2$, then

```math
R^\Delta_{k+1\to s_h}
=
R^\Delta_{k+1\to2}R^\Delta_{2\to s_h},
```

so

```math
K_h(k)
=
R^\Delta_{k+1\to2}
\left(1-\mu_\Delta R_h\right).
```

If $k+1$ lies on the arc $2\to s_h$, then

```math
R^\Delta_{k+1\to2}
=
R^\Delta_{k+1\to s_h}R^\Delta_{s_h\to2},
```

so

```math
K_h(k)
=
R^\Delta_{k+1\to s_h}
\left(R^\Delta_{s_h\to2}-\mu_\Delta\right).
```

Thus the kernel has constant sign on each of the two arcs.

### 28.3 Good-Sign Regime

Define

```math
B_h=\mu_\Delta R_h=\mu_\Delta R^\Delta_{2\to s_h}.
```

The two scalar sign constants are

```math
C_I(h)=1-B_h,
```

and

```math
C_{II}(h)
=
\frac{A_\Delta}{R_h}-\mu_\Delta
=
\mu_\Delta\left(\frac{A_\Delta}{B_h}-1\right).
```

Therefore

```math
A_\Delta<B_h<1
```

is exactly the opposite-sign two-arc regime:

```math
C_I(h)>0,
\qquad
C_{II}(h)<0.
```

This condition now appears to be a central Layer 2 sublemma.

### 28.4 Exact Transported Source Masses

The exact arc masses are

```math
M_I(h)
=
\sum_{k+1\in(s_h\to2)}
R^\Delta_{k+1\to2}F_k^\Delta,
```

and

```math
M_{II}(h)
=
\sum_{k+1\in(2\to s_h)}
R^\Delta_{k+1\to s_h}F_k^\Delta.
```

Then the exact identity is

```math
(1-A_\Delta)(z_2-\mu_\Delta z_{s_h})
=
C_I(h)M_I(h)+C_{II}(h)M_{II}(h).
```

In the good-sign regime, set

```math
N_{II}(h)=-M_{II}(h).
```

If $M_I(h)\ge0$ and $N_{II}(h)\ge0$, then

```math
(1-A_\Delta)(z_2-\mu_\Delta z_{s_h})
=
(1-B_h)M_I(h)
+ 
\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)N_{II}(h).
```

This is the corrected flip-alignment form.  The alignment object is not raw flip
count.  It is transported Green source mass.

### 28.5 Closure Inequality In Exact Arc Form

The repointed closure condition is

```math
z_2-\mu_\Delta z_{s_h}
+T_{\mathrm{drift}}
>
\Psi_0+\mu_\Delta g_{s_h}^0.
```

Multiplying by $1-A_\Delta>0$ and using the exact arc decomposition gives

```math
C_I(h)M_I(h)+C_{II}(h)M_{II}(h)
>
(1-A_\Delta)
\left(\Psi_0+\mu_\Delta g_{s_h}^0-T_{\mathrm{drift}}\right).
```

In the good-sign/aligned-mass regime this becomes

```math
(1-B_h)M_I(h)
+ 
\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)N_{II}(h)
>
(1-A_\Delta)
\left(\Psi_0+\mu_\Delta g_{s_h}^0-T_{\mathrm{drift}}\right).
```

This is the current theorem-facing reflected two-arc inequality.

### 28.6 Updated Conditional Layer 2 Lemma Chain

The current conditional route is:

```text
1. Reflected minimizer / witness:
   s_h = r_Delta = p + kappa - h.

2. Good reflected cut:
   A_Delta < B_h = mu_Delta R_{2->s_h} < 1.

3. Transported source-mass alignment:
   M_I >= 0 and N_II = -M_II >= 0, or a direct lower bound on the aligned sum.

4. Gap domination:
   aligned transported mass beats the baseline gap, clearance cost, and transport
   correction term.
```

The failed simple-mass sweep is useful: it rules out an overly local proof of
flip alignment and points instead to a full cyclic Green-transport mass lemma.

### 28.7 Next Blackboard Object

The next algebraic object is

```math
B_h=\mu_\Delta R^\Delta_{2\to s_h}
=\mu_\Delta\frac{3^{o_{2,s_h}}}{2^{\ell_{2,s_h}}}.
```

Since $s_h=p+\kappa-h$, the interval $2\to s_h$ changes by one boundary symbol
as $h$ changes by one.  Thus $B_h$ obeys a two-symbol multiplicative walk:

```math
B_{h+1}=B_h\eta_h,
\qquad
\eta_h\in\left\{2,\frac23\right\}
```

up to orientation convention.  Equivalently,

```math
\log B_{h+1}-\log B_h
\in
\left\{\log2,\log\frac23\right\}.
```

Therefore the good-sign condition

```math
A_\Delta<B_h<1
```

is an AB/Sturmian count inequality for the reflected interval $2\to s_h$.
This is the next blackboard path.
# 

---

## 29. Checkpoint: Good-Sign Regime As Reflected Interval Balance

Date: 2026-07-04  
Status: compact blackboard simplification after exact two-arc mass checkpoint

The good-sign regime from Section 28 is controlled by the scalar

```math
B_h=\mu_\Delta R^\Delta_{2\to s_h},
\qquad
s_h=p+\kappa-h.
```

The two-arc kernel has opposite signs exactly when

```math
A_\Delta<B_h<1.
```

This condition has a direct interval-product interpretation.  Write the fixed
parent-anchor segment $2\to p$ as having odd count $O_*$, length $P$, and
transport product

```math
R^\Delta_{2\to p}=\frac{3^{O_*}}{2^P}.
```

Since

```math
\mu_\Delta=\frac{2^P}{3^{O_*}}+\epsilon_\Delta,
```

and

```math
R^\Delta_{2\to s_h}
=
R^\Delta_{2\to p}R^\Delta_{p\to s_h},
```

we get the exact identity

```math
B_h
=
R^\Delta_{p\to s_h}
+\epsilon_\Delta R^\Delta_{2\to s_h}.
```

Thus, up to the centered-gate correction, $B_h$ is the reflected interval product
from the active parent-anchor phase $p$ to the reflected minimizer $s_h$.

### 29.1 Two-Sided Contraction Interpretation

Ignoring the small positive correction $\epsilon_\Delta R^\Delta_{2\to s_h}$,

```math
B_h\approx R^\Delta_{p\to s_h}.
```

The good-sign condition

```math
A_\Delta<B_h<1
```

then says approximately

```math
A_\Delta<R^\Delta_{p\to s_h}<1.
```

Since

```math
A_\Delta=R^\Delta_{p\to s_h}R^\Delta_{s_h\to p},
```

the lower bound is equivalent to

```math
R^\Delta_{s_h\to p}<1.
```

Therefore the good-sign regime means that the reflected cut $\{p,s_h\}$ splits
the cycle into two contracting arcs:

```math
R^\Delta_{p\to s_h}<1,
\qquad
R^\Delta_{s_h\to p}<1,
```

with a small margin adjustment from $\epsilon_\Delta$.

### 29.2 Exact Sufficient Conditions With Centered Correction

Because

```math
B_h=R^\Delta_{p\to s_h}+\epsilon_\Delta R^\Delta_{2\to s_h},
```

a sufficient condition for

```math
A_\Delta<B_h<1
```

is

```math
R^\Delta_{s_h\to p}<1
```

and

```math
R^\Delta_{p\to s_h}
<
1-\epsilon_\Delta R^\Delta_{2\to s_h}.
```

Thus the hard side of the good-sign lemma is mainly a margin-corrected
contraction bound on the reflected interval $p\to s_h$.

### 29.3 Count-Window Form

Let

```math
L_h=\ell(p\to s_h)=\kappa-h
```

in the no-wrap reflected window, and let

```math
O_h=O^\Delta(p\to s_h).
```

Then

```math
R^\Delta_{p\to s_h}=\frac{3^{O_h}}{2^{L_h}}.
```

The two-sided contraction condition becomes

```math
\frac{3^{O_h}}{2^{L_h}}<1,
\qquad
\frac{3^{u-\Delta-O_h}}{2^{n-L_h}}<1.
```

Equivalently, with

```math
\alpha=\log_3 2,
```

the odd count must lie in the open window

```math
u-\Delta-(n-L_h)\alpha
<
O_h
<
L_h\alpha.
```

Since $L_h=\kappa-h$, this is

```math
u-\Delta-(n-\kappa+h)\alpha
<
O_h
<
(\kappa-h)\alpha.
```

This is the sharp count-window version of the good-sign regime, before adding
the small centered-gate correction.

### 29.4 Reflected Window Interpretation

The reflected law

```math
b=p+h,
\qquad
s_h=p+\kappa-h,
```

implies

```math
\ell(p\to b)+\ell(p\to s_h)=\kappa.
```

Thus the entrance chooses a prefix length $h$ inside a fixed row-dependent
window, while the reflected minimizer lies at the complementary prefix length
$\kappa-h$.  The good-sign condition is therefore an AB/Sturmian balance
statement on this reflected window.

This gives a meaningful Layer 1-to-Layer 2 bridge:

```text
Layer 1 controls mechanical-word counts on moving intervals;
Layer 2 needs the reflected interval product B_h to stay between A_Delta and 1.
```

### 29.5 Next Blackboard Object

After the good-sign scalar $B_h$, the next object is the transported source mass
alignment:

```math
M_I(h)
=
\sum_{k+1\in(s_h\to2)}R^\Delta_{k+1\to2}F_k^\Delta,
```

```math
N_{II}(h)
=
-\sum_{k+1\in(2\to s_h)}R^\Delta_{k+1\to s_h}F_k^\Delta.
```

The current exact closure target is

```math
(1-B_h)M_I(h)
+ 
\mu_\Delta\left(1-\frac{A_\Delta}{B_h}\right)N_{II}(h)
>
(1-A_\Delta)
\left(\Psi_0+\mu_\Delta g_{s_h}^0-T_{\mathrm{drift}}\right).
```

So the next blackboard path is to understand whether the reflected cut forces
positive transported source mass on both sides, not merely raw flip-count
alignment.
# 

---

## 30. Checkpoint: Transport Products As Exponential Discrepancy Weights

Date: 2026-07-04  
Status: compact checkpoint before pause; connects reflected two-arc kernel to exponential discrepancy weighting

The transport products in the reflected two-arc kernel should be treated as
exponentials of interval discrepancy.  For any cyclic interval $I=a\to b$, let

```math
L(I)=\ell(a\to b),
\qquad
O_\Delta(I)=\#\{j\in I:w_j^\Delta=1\}.
```

Then

```math
R^\Delta_{a\to b}
=
\frac{3^{O_\Delta(I)}}{2^{L(I)}}.
```

With

```math
\alpha=\log_3 2,
```

define the interval discrepancy

```math
D_\Delta(I)=O_\Delta(I)-\alpha L(I).
```

Then

```math
R^\Delta_{a\to b}=3^{D_\Delta(a\to b)}.
```

Thus transport contraction is exactly negative interval discrepancy:

```math
R^\Delta_{a\to b}<1
\iff
D_\Delta(a\to b)<0.
```

### 30.1 Good-Sign Regime As Two-Sided Negative Discrepancy

For the reflected phase

```math
s_h=p+\kappa-h,
```

the good-sign scalar is

```math
B_h=\mu_\Delta R^\Delta_{2\to s_h}.
```

Using the Section 29 identity

```math
B_h=R^\Delta_{p\to s_h}+\epsilon_\Delta R^\Delta_{2\to s_h},
```

the leading-order good-sign regime

```math
A_\Delta<B_h<1
```

is the condition that both arcs cut by $p$ and $s_h$ are contracting:

```math
D_\Delta(p\to s_h)<0,
\qquad
D_\Delta(s_h\to p)<0.
```

Equivalently, the reflected cut splits the positive-defect word into two arcs
that are both subcritical relative to $\alpha=\log_3 2$.

### 30.2 Reflected Count Window

Let

```math
L_h=\ell(p\to s_h)=\kappa-h,
\qquad
O_h=O_\Delta(p\to s_h).
```

Then

```math
D_h=O_h-\alpha L_h.
```

The complementary arc discrepancy is

```math
D_{\mathrm{comp},h}
=
(u-\Delta-O_h)-\alpha(n-L_h).
```

Thus the leading-order good-sign regime is equivalent to

```math
D_h<0,
\qquad
D_{\mathrm{comp},h}<0,
```

or

```math
u-\Delta-\alpha(n-L_h)
<
O_h
<
\alpha L_h.
```

Since $L_h=\kappa-h$, this becomes

```math
u-\Delta-\alpha(n-\kappa+h)
<
O_h
<
\alpha(\kappa-h).
```

This is the count-window form of the reflected good-sign lemma.

### 30.3 Mechanical-Discrepancy Form

Let

```math
\rho_\Delta=\frac{u-\Delta}{n},
\qquad
\eta_\Delta=\alpha-\rho_\Delta>0.
```

Write the interval count as

```math
O_h=L_h\rho_\Delta+E_h,
```

where $E_h$ is the mechanical-word discrepancy of the reflected interval.  Then

```math
D_h=E_h-\eta_\Delta L_h,
```

and

```math
D_{\mathrm{comp},h}
=-E_h-\eta_\Delta(n-L_h).
```

Therefore, ignoring the small centered-gate correction, the good-sign regime is

```math
-\eta_\Delta(n-L_h)
<
E_h
<
\eta_\Delta L_h.
```

This gives the scale interpretation:

```text
bounded Sturmian discrepancy competes against near-critical negative drift;
larger rows stabilize when the drift margins on both reflected arcs dominate
the bounded discrepancy error.
```

### 30.4 Centered-Gate Correction

The exact upper bound $B_h<1$ is

```math
R^\Delta_{p\to s_h}+\epsilon_\Delta R^\Delta_{2\to s_h}<1.
```

Since

```math
R^\Delta_{p\to s_h}=3^{D_h},
```

a sufficient corrected upper condition is

```math
D_h
<
\log_3\left(1-\epsilon_\Delta R^\Delta_{2\to s_h}\right),
```

with the right side slightly negative.  For small $\epsilon_\Delta R^\Delta_{2\to s_h}$,

```math
\log_3\left(1-\epsilon_\Delta R^\Delta_{2\to s_h}\right)
\approx
-\frac{\epsilon_\Delta R^\Delta_{2\to s_h}}{\log 3}.
```

The lower bound $A_\Delta<B_h$ is eased by the positive centered-gate correction
and is guaranteed by the complementary contraction $D_{\mathrm{comp},h}<0$.

### 30.5 Transported Source Masses As Exponential-Weighted Flip Sums

The same discrepancy dictionary applies to the exact transported source masses.
For $k+1\in(s_h\to2)$,

```math
R^\Delta_{k+1\to2}=3^{D_\Delta(k+1\to2)}.
```

For $k+1\in(2\to s_h)$,

```math
R^\Delta_{k+1\to s_h}=3^{D_\Delta(k+1\to s_h)}.
```

Therefore

```math
M_I(h)
=
\sum_{k+1\in(s_h\to2)}
3^{D_\Delta(k+1\to2)}F_k^\Delta,
```

and

```math
N_{II}(h)
=
-\sum_{k+1\in(2\to s_h)}
3^{D_\Delta(k+1\to s_h)}F_k^\Delta.
```

The refined flip-alignment question is therefore not only whether favorable flips
fall on the favorable arc.  It is whether favorable flips dominate after
exponential discrepancy weighting toward the destination phase.

### 30.6 Current Pausing Point

The current Layer 2 hard-branch structure is now:

```text
Layer 1 handoff:
  same-cylinder positive-defect parent-anchor branch.

Reflected minimizer:
  s_h = r_Delta = p + kappa - h.

Good reflected cut:
  A_Delta < B_h < 1,
  now interpreted as two-sided negative interval discrepancy.

Exact Green mass:
  transported source sums are exponential discrepancy-weighted flip sums.

Closure target:
  aligned transported mass plus transport drift beats baseline gap and clearance
  cost.
```

This is a significant narrowing of Layer 2: the opaque global profile/carry
problem has been reduced to reflected Sturmian interval balance plus
exponential-weighted word-flip response.
# 

---

## 31. Checkpoint: Cross-Parent Reflected Survival And Boundary Cancellation Case

Date: 2026-07-04  
Status: compact handoff after final Round 06 data push

The final Round 06 data push is significant enough to promote the reflected
minimizer mechanism from a single-parent artifact to a serious Layer 2 hard-branch
structure.  The strongest signal is now cross-parent survival of the reflected
law

```math
r_\Delta=p+\kappa-h \pmod n,
\qquad
b=p+h,
\qquad
r_\Delta+b=2p+\kappa \pmod n.
```

This survival appears on the earlier $84/53$-branch panel and now also on the
$1054/665$-branch panel.  Thus the reflected minimizer should be treated as a
candidate theorem object for the positive-defect parent-anchor handoff class,
not merely as a visual or numerical accident.

### 31.1 Cross-Parent Reflected-Minimizer Signal

On the additional $1054/665$ positive-defect panel, the reflected law held with
no exceptions:

```text
(1539,970):   kappa = 1252, no exceptions
(4701,2965):  kappa = 1126, no exceptions
```

and the tropical checks also matched exactly:

```text
sigma_argmax == rDelta: 130/130
switch_margin_at_rDelta == sigma_Delta: 130/130
```

This reinforces the hierarchy:

```text
reflected minimizer relation: very strong structural signal;
good reflected cut: strong but not universal in small rows;
closure: later-stage inequality with sparse small-row failures.
```

### 31.2 Good-Sign Cut Is Structural But Not Closure

The good-sign condition

```math
A_\Delta<B_h<1,
\qquad
B_h=\mu_\Delta R^\Delta_{2\to r_\Delta},
```

held on most of the cross-parent panel:

```text
A_Delta < B_h < 1: 115/130
(1539,970): 50/65
(4701,2965): 65/65
```

This supports the reflected interval-balance interpretation from Sections 29--30,
but it also clarifies that good sign is not by itself closure.  Closure still
requires the transported source mass, transport drift, and baseline-gap terms to
satisfy the repointed inequality.

### 31.3 Raw Flip-Count Alignment Is Not The Theorem

The cross-parent flip-sign counts were nearly balanced:

```text
(1539,970):  aligned/misaligned ranges [358,360]/[359,361]
(4701,2965): aligned/misaligned ranges [1092,1093]/[1092,1093]
```

This effectively rules out a theorem based on raw favorable-flip majority.  The
correct object remains the exponential transported source mass:

```math
M_I(h)
=
\sum_{k+1\in(r_\Delta\to2)}
3^{D_\Delta(k+1\to2)}F_k^\Delta,
```

```math
N_{II}(h)
=
-\sum_{k+1\in(2\to r_\Delta)}
3^{D_\Delta(k+1\to r_\Delta)}F_k^\Delta.
```

Thus the alignment theorem, if available, must be weighted by Green transport / interval discrepancy.  It cannot be a raw counting statement.

### 31.4 Named Boundary Case: `(4701,2965), h=32`

The case

```text
row = (4701,2965), parent = 1054/665, h = 32
```

should be preserved as a named boundary cancellation case.  It has the reflected
minimizer and good-sign cut, but closure fails by a small positive clearance:

```text
Psi_Delta ≈ +4.45593684056
source net margin ≈ -3.96125223082
alpha = 595
beta = 531
endpoint gap = 64
Pi_changed = 1
```

Neighboring values show a sharp cancellation pattern:

```text
h = 31:
  Psi_Delta ≈ -640.699
  G ≈ -165199.924
  mu_sigma ≈ +185.193
  T ≈ +89.735
  source net margin ≈ +569.571

h = 32:
  Psi_Delta ≈ +4.456
  G ≈ +1004175.598
  mu_sigma ≈ +547.864
  T ≈ -1682747.294
  source net margin ≈ -3.961

h = 33:
  Psi_Delta ≈ -315.510
  G ≈ -1446344.910
  mu_sigma ≈ +185.193
  T ≈ -224.668
  source net margin ≈ +280.483
```

This case is not a failure of the reflected-minimizer mechanism.  It is a failure
of any over-simple implication

```text
reflected minimizer + good-sign cut => closure.
```

The more accurate interpretation is:

```text
reflected minimizer survives;
good-sign cut survives;
closure can still fail in small rows by Green/transport cancellation,
especially when Pi changes.
```

The `Pi_changed = 1` flag makes this case important for the transport-spike
classification theorem.

### 31.5 Endpoint Near Miss But Not A Word-Realized Near Cycle

The same case also produced an illuminating integer near miss:

```text
best endpoint integer Q = 531
q_p ≈ 647.984351139
distance below integer 648 ≈ 0.015648861164
q_2 ≈ 1400.19650771
```

However, this does not appear to be a true near-cycle for the prescribed word:

```text
Q = 531 follows the prescribed entrance parity word for only 3 accelerated steps;
closest affine pseudo-cycle X = 1599 has one-word real displacement ≈ 0.048503904462;
the pseudo-cycle has the wrong first parity bit.
```

This is useful conceptually.  It shows that endpoint/carry arithmetic can come
close to an integer admissibility event while the AB/parity word constraint
breaks the realization almost immediately.

### 31.6 Small-Row Status And Limiting Expectation

The current panels remain small by the intended theorem scale: mostly the
$10^3$ regime, with some stabilization beginning around and above that range.
The expectation for the next handoff should be cautious:

```text
The reflected structure may already be visible at n ~ 10^3,
but the full closure theorem may require limiting or scale-dominance work,
possibly stabilizing only by n ~ 10^4 or n ~ 10^5 on comparable branches.
```

This is not yet a proved threshold.  It is a working expectation motivated by
the observed pattern:

```text
small rows: reflected structure survives but closure can have exceptions;
larger sampled rows: good-sign and closure behavior become more uniform;
transport spikes / Pi-change cases remain the main exceptional mechanism.
```

### 31.7 Current T1--T5 Landscape

The next handoff should frame the hard-branch theorem package as five linked
targets:

```text
T1. Reflected minimizer theorem:
    r_Delta = p + kappa - h on the positive-defect parent-anchor handoff class.

T2. Reflected interval-balance / good-sign theorem:
    A_Delta < B_h < 1, interpreted as two-sided negative interval discrepancy,
    at least beyond a finite small-row regime.

T3. Exponential transported source-mass theorem:
    closure is controlled by Green-transport-weighted flip sums, not raw flip
    counts.

T4. Transport spike / Pi-change classification:
    explain and bound cases where the parent-anchor segment transport changes,
    especially large T_drift cancellation events.

T5. Small-row boundary cancellation / finite-exception handling:
    isolate cases like (4701,2965), h=32, and determine whether they disappear
    by scale, are finitely auditable, or require a separate local lemma.
```

The current best big-picture statement is:

```text
Layer 2 hard-branch obstruction is no longer an opaque global profile/carry
problem.  It has narrowed to reflected minimizer geometry, reflected interval
balance, exponential Green-weighted word-flip response, and transport-spike
exception control.
```