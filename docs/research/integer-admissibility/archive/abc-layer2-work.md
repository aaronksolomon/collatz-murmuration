# ABC Layer 2 Work

Date: 2026-07-02  
Status: initial handoff seed for Layer 2 coding and theory agents  
Primary inputs:
[`abc-program-directions.md`](./abc-program-directions.md),
[`abc-layer15-main-results.md`](./abc-layer15-main-results.md),
[`abc-layer1-work.md`](./abc-layer1-work.md),
[`theory-result-index.md`](../theory-result-index.md),
[`abc_layer1_session_20260701_03.md`](../../../working_data/abc_layer1_notes/abc_layer1_session_20260701_03.md)

This document is the working handoff from ABC Layer 1 / 1.5 to Layer 2.  It is
intended to be self-contained enough for a coding agent or theory agent that does
not have broad repository context.

Layer 1.5 has compressed the main geometric branch to a parent-anchor endpoint
interface.  Layer 2 is responsible for the remaining profile/cocycle and
carry/selector analysis: endpoint dominance, finite-residue behavior of the
dominant slack, contiguous entrance blocks, defect penalties, and ultimately the
2-adic selector/transducer obstruction.

---

## 1. Program Position

ABC means **Archimedean--Beatty--Carry**.

- Layer 0 removes cold/off-critical rows by the AB envelope and Barina-scale
  survivor funnel.
- Layer 1 / 1.5 classifies the relevant AB/Sturmian support geometry, the
  radius-3 wall neighborhood, determinant-one parent rays, positive-defect
  arrivals, and the active/cap endpoint compression.
- Layer 2 begins where local Sturmian geometry is no longer decisive: the
  wide-window same-cylinder branch and the negative-selector active cells require
  transport/carry/profile analysis.

The near-critical row regime uses

```math
\varepsilon(n,u)=n-u\log_2 3,
\qquad
z=n-u,
\qquad
0<\varepsilon(n,u)\le \frac{z}{2^{71}}
```

after the Layer 0 survivor funnel.  Positive-denominator rows have

```math
D=2^n-3^u>0.
```

Below about $n\approx 10^{22}$, the survivor band contains only the top boundary
row $\Delta=0$; positive-$\Delta$ rows become relevant only at much larger scale.

---

## 2. Established Layer 1.5 Algebra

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
$I_w(s)=[A_w(s),B_w(s))$, and $w$ occurs at $j$ iff
$\{jr\}\in I_w(s)$.

### 2.2 Main cylinder and wall neighborhood

The main active radius-3 word is

```text
2212121
```

and its cylinder is

```math
I_{2212121}(s)=[s,3-4s).
```

Define the wall depth and margin

```math
\delta=d_j-(n-u),
\qquad
M=8u-5n.
```

Then

```math
2212121\iff 0\le\delta<M.
```

Writing $J=j-1$ and $P=q_j-1$ gives the intrinsic determinant identity

```math
\delta=Jn-Pu.
```

The complete radius-3 wall neighborhood around the main cylinder is

```math
\begin{aligned}
2122121 &\iff 3u-2n\le \delta<0,\\
2212121 &\iff 0\le \delta<8u-5n,\\
2212122 &\iff 8u-5n\le \delta<5u-3n.
\end{aligned}
```

Thus active-context finiteness near the main wall reduces to proving that the
active/carry endpoint system localizes $\delta$ into this wall-neighborhood
triple, and into $0\le \delta<M$ for the negative-selector main branch.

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

Support adjacency and the active-main wall class are therefore algebraic
consequences of $Qn-Pu=1$ plus $p=P+2$, not empirical coincidences.

For a seed $(A,B)$ with $QA-PB=1$, the semiconvergent chain

```math
(n_k,u_k)=(A+kP,B+kQ)
```

preserves $Qn_k-Pu_k=1$.  The cylinder margin is

```math
M_k=(8B-5A)+k(8Q-5P),
```

which grows linearly because $P/Q<8/5$.

### 2.4 Positive-defect arrivals

Starting from a determinant-one row and replacing $u$ by $u-\Delta$ gives

```math
\delta_{\Delta}=1+P\Delta,
\qquad
M_{\Delta}=M_0-8\Delta.
```

Same-cylinder survival in the no-wrap branch is

```math
(P+8)\Delta<M_0-1.
```

Along the chain, the predicted same-cylinder onset and CF-small onset are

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

The wide-window handoff region is

```math
k_{\mathrm{cyl}}(\Delta)\le k<k_{\mathrm{CFsmall}}(\Delta).
```

For good parents near $\log_2 3$,
$k_{\mathrm{cyl}}(\Delta)\approx 21.08\Delta$ while
$k_{\mathrm{CFsmall}}(\Delta)\approx P\Delta$.  For large parents this is a
long parametric region.  Layer 1.5 classifies its symbolic arrival geometry, but
Layer 2 must decide the carry/selector obstruction.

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

It also puts the occurrence on a fixed Diophantine ray.  The wide-window
complement, where $\delta J\ge u$ but $\delta<M$, is the main Layer 2 branch.

---

## 3. Active-Cell Mechanics

This section records the active/cap/floor/order mechanics that Layer 2 agents
need without assuming access to the implementation.

For a row and entrance $b$, each phase $p$ has transport data

```math
\ell_p=(b-p)\bmod n,
\qquad
o_p=\text{number of AB odd bits on the cyclic segment }p\to b,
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

The centered gate parameter used in active-cell construction gives

```math
\epsilon=\frac{\text{centered\_gate}}{n},
\qquad
h_t=(x_t-m_A)-\epsilon m_A=x_t-(1+\epsilon)m_A.
```

The comparison phase $t$ ranges over all cyclic phases $0,\ldots,n-1$; phase
$2$ is not built into the constructor.

The cap endpoint for phase $p$ is

```math
\beta_p=
\left\lfloor
\frac{\Pi_p m_A+c_p}{2^{\ell_p}}
\right\rfloor.
```

The lower endpoint $\alpha_p$ is the maximum of floor/order/center lower
constraints.  The upper endpoint is the minimum of cap/order/center upper
constraints.  A cell is emitted only when the resulting integer interval is
nonempty after residue compatibility.

The 3-adic selector residue is

```math
r_Q\equiv 2^{-\ell_p}c_p \pmod{\Pi_p}.
```

The selector/harmful interval is

```math
H_p=[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb{Z}).
```

With

```math
W_p=\beta_p-\alpha_p+1,
\qquad
\tau_p=[\beta_p-r_Q]_{\Pi_p},
```

the selector gap condition is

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

When $A_{p,t}>0$, the comparison contributes a lower endpoint.  When
$A_{p,t}<0$, it contributes an upper endpoint.  The zero case is a feasibility
constraint.

If the center lower endpoint for $t$ dominates and the cap upper endpoint
dominates, active emission reduces to the integer slack

```math
\Phi^{\mathbb{Z}}_{p,t}
=
A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_t\ge 0.
```

The equivalent real form is

```math
\Phi_{p,t}
=
\Pi_p\Pi_t
\left(q_t(Q_p^{\mathrm{cap}})-x_t+\epsilon m_A\right).
```

---

## 4. Layer 1.5 To Layer 2 Handoff Object

The handoff object is:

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
For positive-defect rows, $\delta=1+P\Delta$ can still lie in the same symbolic
cylinder, but the selector/carry behavior changes.

The observed dominant branch has

```text
window_type = center-to-cap
winning lower endpoint = center
winning upper endpoint = cap
winning comparison t = 2
active phase p = P+2
p-1 is an AB support coordinate
local wall class = active-main 2212121
```

This is evidence, not yet a theorem.  Layer 2 must prove the endpoint dominance
and the bridge from active-cell emission to support adjacency.

---

## 5. Parent-Anchor Factorization

For the determinant-one branch, write

```math
p=P+2,
\qquad
b=p+h.
```

Then the transport from the anchor comparison $t=2$ to entrance $b$ factors as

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
A_{P+2,2}
=
2^h\Pi_{P+2}(2^P-\Pi_*).
```

Therefore the sign of the $t=2$ endpoint is controlled by the parent-anchor
comparison $2^P$ versus $\Pi_*$, independent of $h$ except for the positive
prefactor.

The likely Layer 2 normal form is

```math
\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
```

with $C_1,C_2>0$ and $\rho(h,\delta)$ bounded or finite-state.  This is not yet
proved.  Establishing, disproving, or refining this normal form is a primary
Layer 2 target.

---

## 6. Evidence Ledger

The following observations are from targeted probes, not broad scans.

### 6.1 Arrival atlas and local words

Targeted parent/ray arrival checks were run for parents including $84/53$ and
$1054/665$, with $\Delta\in\{1,2,4,8,16\}$.

Observed pattern:

- before same-cylinder onset: local word $2212122$;
- at and after same-cylinder onset: local word $2212121$;
- branch sequence matches the predicted order
  `outside-cylinder -> wide-window -> cf-small`.

The P2 local-context panel found only the two words $2212122$ outside and
$2212121$ in the wide-window/CF-small portions of the targeted panel.

### 6.2 Determinant-one negative entrance blocks

For determinant-one baseline rows, exact active-cell probes found contiguous
negative-selector $h$-blocks:

| Parent | Row | Negative $h$ block |
|---|---:|---:|
| $84/53$ | $(149,94)$ | $0..6$ |
| $84/53$ | $(485,306)$ | $0..10$ |
| $1054/665$ | $(1539,971)$ | $0..11$ |
| $1054/665$ | $(4701,2966)$ | $0..11$ |

### 6.3 Positive-defect same-cylinder rows

Positive-defect rows tested in comparable windows did not show negative
selector entries in the tested ranges:

| Row | Status |
|---:|---|
| $(1997,1259)$ | no negatives through tested $h\le 63$ window |
| $(3929,2477)$ | no negatives through tested $h\le 63$ window |
| $(7205,4545)$ | no negatives through tested $h\le 63$ window |
| $(14177,8943)$ | no negatives on sparse exact checkpoints |
| $(28373,17898)$ | no negatives on sparse exact checkpoints |
| $(22619,14270)$ | no negatives on sparse exact checkpoints |
| $(45807,28899)$ | no negatives on sparse exact checkpoints |

This supports a defect-penalty picture but does not prove it.

### 6.4 Dominant endpoint interface

The P6 exact endpoint probe found, on tested negative-selector active cells:

- 49/49 cells were `center-to-cap`;
- 49/49 had winning lower endpoint `center`;
- 49/49 had winning upper endpoint `cap`;
- 49/49 had winning comparison phase $t=2$;
- 49/49 satisfied $\Phi^{\mathbb{Z}}_{p,t}\ge 0$;
- 49/49 had $p-1$ as an AB support point;
- 49/49 landed in active-main wall class $2212121$.

A harder determinant-one row $(19457,12276)$ added 12 more negative-selector
cells with the same pattern.  In that row, $t-p=-1054$, hence $t=2$ for parent
$P=1054$.

Positive-defect comparison rows in the tested panel had zero negative-selector
cells, so the endpoint-interface statistics above are determinant-one baseline
evidence rather than evidence over all positive-defect rows.

---

## 7. Layer 2 Theory Targets

### L2-T0. Boundary-row closure below $n\approx 10^{22}$

R8 from Layer 1 / 1.5 proves that inside the Layer 0 survivor band, rows below
about $n\approx 10^{22}$ must satisfy

```math
\Delta=u_{\max}(n)-u=0.
```

This does not by itself exclude cycles, but it compresses the hard domain to
the boundary family.  A strong first Layer 2 trial target is therefore:

```text
close the survivor-band boundary family below n ~ 10^22.
```

The two currently relevant pathways are:

1. Prove that survivor-band boundary rows all fall into the determinant-ray /
   parent-ray structure isolated by Layer 1 / 1.5, or into a bounded explicit
   enlargement of that structure.
2. Close the parent-anchor endpoint interface on that boundary family:
   endpoint dominance, support adjacency, determinant-depth localization, and
   the resulting negative-selector obstruction.

If this succeeds, the ABC framework would not merely organize the remaining
rows; it would produce a genuine large-scale cycle-exclusion consequence far
beyond the current Hercher range, by reducing the theorem-scope rows below
$n\approx 10^{22}$ to a boundary family and then obstructing that family.

### L2-T1. Endpoint dominance theorem

Prove that for the parent-anchor active phase $p=P+2$, the lower endpoint is
won by the center comparison $t=2$ among all cyclic center/order lower
constraints, and the upper endpoint is won by the cap constraint.

Precise lower-dominance shape:

```math
L_{p,t}\le L_{p,2}
\qquad
\text{for all cyclic comparison phases }t.
```

This target must account for the fact that $t=2$ is not constructor-special.

### L2-T2. Dominant slack normal form

Derive an exact or bounded-error formula for

```math
\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)
```

as a function of entrance offset $h$, determinant defect $\delta$, and finite
residue/cocycle state.  The working target is the finite-state affine form

```math
\Phi^{\mathbb{Z}}_{P+2,2}(h,\delta)
=
C_0-C_1h-C_2(\delta-1)+\rho(h,\delta),
\qquad
C_1,C_2>0.
```

### L2-T3. Determinant defect penalty

Explain why positive-defect same-cylinder rows with

```math
\delta=1+P\Delta>1
```

do not automatically inherit determinant-one negative-selector blocks, even
when the symbolic local word remains $2212121$.

### L2-T4. Contiguous entrance block theorem

For determinant-one parent-anchor rows, prove or disprove that negative-selector
active cells form an initial contiguous block

```math
h=0,1,\ldots,h_{\max}.
```

The theorem should identify $h_{\max}$ in terms of parent-anchor transport,
profile slack, and residue state.

### L2-T5. Support-adjacency bridge

Prove that emitted negative-selector center-to-cap active cells force

```math
p-1=q_j
```

for an AB support coordinate $j$, or else fall into a bounded finite list of
support-adjacent translates.  Combined with the wall-depth theorem, this would
turn endpoint dominance into active-context finiteness.

### L2-T6. 2-adic singleton transducer

For AB-like suffix words $s$, study the suffix map

```math
s\mapsto r_2(s)\pmod{3^{o_p}}
```

through a finite transducer on AB/near-AB words.  The target is avoidance of the
harmful selector interval

```math
[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb{Z}).
```

This is the Layer 2 version of the ABC Target D transducer-avoidance theorem.

---

## 8. Coding Targets

Use `working_data/abc_layer2/` for new durable outputs.  Probe runs should write
CSV files, stream progress to logs, and use `screen -dmS NAME /bin/zsh SCRIPT`
for detached jobs.

Recommended first coding targets:

1. Build a parent-anchor slack extractor that emits one row per active cell:
   $(n,u)$, parent $P/Q$, entrance $b$, $h=b-p$, $p$, $t$, endpoint winners,
   $\alpha_p$, $\beta_p$, $A_{p,t}$, $B_{p,t}$,
   $\Phi^{\mathbb{Z}}_{p,t}$, support index if present, wall class, and
   determinant defect.
2. Add exact coefficient decomposition for $\Phi^{\mathbb{Z}}_{P+2,2}$ across
   $h$ and $\delta$, separating affine terms from residue/cocycle terms.
3. Run an endpoint-dominance audit over the full cyclic comparison set $t$ for
   the determinant-one baseline rows already used in P5/P6.
4. Extend the same audit to positive-defect same-cylinder rows, but keep it
   targeted to known arrival rows rather than broad scans.
5. Build a finite-state summary keyed by parent, local word, determinant defect,
   entrance $h$, comparison winner, selector residue, and support adjacency.
6. Start the $r_2(s)\bmod 3^{o_p}$ suffix-transducer extraction on AB/near-AB
   suffixes attached to the same active cells.

Runtime rule: prioritize 5--10 second targeted probes for iteration.  Longer
jobs are acceptable only when explicitly useful; they must be detached,
streaming, and recorded in the relevant summary note with command, log path,
CSV path, and status-check command.

---

## 9. Initial Target Rows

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

The known $1054/665$ seed case with $(A,B)=(485,306)$ and $\Delta=4$ should keep
the checkpoint rows $k=84,85,86$ and the deeper optional rows $k=4216,4217$ as
named regression targets.

---

## 10. Caution Boundaries

- Do not infer full carry/selector exclusion from the Layer 1.5 wall probes.
- Do not infer endpoint dominance from `window_type = center-to-cap`; dominance
  must be checked against the full cyclic comparison set.
- Do not treat phase $2$ as a constructor axiom.  It is an empirical and
  algebraically factorable parent anchor that still needs a dominance theorem.
- Do not treat positive-defect no-negative observations as proved absence; the
  tested windows and sparse checkpoints support the defect-penalty picture but
  do not close it.
- Do not run broad scans as the first Layer 2 move.  The current theory targets
  are local and parametric; targeted exact panels are more valuable.

---

## 11. Source Map

Human reference links:

- Program synthesis and original Layer 2 definition:
  [`abc-program-directions.md`](./abc-program-directions.md)
- Compact theorem-grade Layer 1.5 results:
  [`abc-layer15-main-results.md`](./abc-layer15-main-results.md)
- Full Layer 1 / 1.5 working ledger:
  [`abc-layer1-work.md`](./abc-layer1-work.md)
- Indexed results and active-cell mechanics:
  [`theory-result-index.md`](../theory-result-index.md)
- Latest Layer 1.5 session summary:
  [`abc_layer1_session_20260701_03.md`](../../../working_data/abc_layer1_notes/abc_layer1_session_20260701_03.md)
- P6 endpoint-interface summaries:
  [`abc_layer15_p6`](../../../working_data/abc_layer15_p6/)
- P5 entrance-block summaries:
  [`abc_layer15_p5`](../../../working_data/abc_layer15_p5/)
- P3 arrival atlas runs:
  [`abc_layer15_p3`](../../../working_data/abc_layer15_p3/)

---

