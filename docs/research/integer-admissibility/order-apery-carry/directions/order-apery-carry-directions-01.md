# Order-Apéry Carry Directions 01

Date: 2026-08-03

Status: active workspace direction under IA Direction 07; not a proof claim

Governing results:
[`order-apery-carry-results.md`](../order-apery-carry-results.md)

Governing ledger:
[`order-apery-carry-work.md`](../order-apery-carry-work.md)

## 1. Objective

Exclude every cycle-facing order-Apéry atom on the positive loss-ladder
strip $0<z=n-u<u$, $D=2^n-3^u>1$. The common proved reduction is

```math
\text{cycle-facing decoded full-zero ideal}
\Longrightarrow
\begin{cases}
\text{no-wrap atom on rung }0\text{ or }1,\\
\text{exposed parent with a first-crossing core}.
\end{cases}
```

The lead theorem pair is extremal rigidity (`ER`) plus monotone carry
completion (`MCC`). `OAC-R6` proves that the pair closes the positive cycle
problem; neither member is presently proved.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm E]$ means empirical on a declared finite or sampled domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a strategic interpretation or proposed mechanism.
- $[\mathrm N]$ means a falsified or insufficient mechanism.

Directions do not broaden SDP, SDN, or imported cycle-scale hypotheses.

## 3. Established Spine

1. $[\mathrm P]$ `OAC-R1` gives one full-row weighted reverse-product
   triangle and one scalar full-$D$ neutrality test on every positive gcd
   branch.
2. $[\mathrm P]$ `OAC-R2` puts every decoded ideal on mass $G+jD$ and
   identifies lower-rung descent with deletion of an upper filter of mass
   $rD$.
3. $[\mathrm P]$ `OAC-R3` gives the strict-code dyadic front and ternary
   rear contact. `SDP-R18k` and `SDN-R7f` are the exact comparable-rung
   applications.
4. $[\mathrm P]$ `OAC-R4` splits every parent into no-wrap or exposed and
   confines every cycle-facing no-wrap survivor to rung zero or one.
5. $[\mathrm P]$ `OAC-R5` makes every nonprincipal first-crossing core
   either an exact $D$ hit or a filter of mass strictly between $D$ and
   $2D$, with overshoot below $D/(r-1)$.
6. $[\mathrm P]$ `SDN-R7`/`SDN-R7a` reduce proper sheet periods and force a
   least-period noncoprime survivor to be a genuinely new cofactor decoding.
7. $[\mathrm P]$ `SDN-R7c` imposes a transverse loss on every
   non-one-sheet-repeated cofactor-admissible legal profile, hence on every
   least-period full-zero sheet profile; `SDN-R3b` excludes seam-only
   neutrality.

## 4. P0 — Extremal Rigidity

### OAC-01/D1 — ER

$[\mathrm O]$ Prove that no cycle-facing decoded no-wrap ideal exists:

```math
S_{+}(I_j)-\kappa_{\min}^{\mathrm{bot}}(I_j)<D
\Longrightarrow
\bot.
```

By OAC-R4, only $j\in\{0,1\}$ remains.

#### Coprime subproblem

Use the exact row residue, first-phase pin, and at least $934$ bottom cells.
The theorem-facing object is the weighted variational problem

```math
\mathcal E_b(n,u)
:=
\min\left\{
S_{+}(I):I\text{ legal},\ b_{\min}(I)\ge b
\right\}.
```

Classify exact and near-minimizing packed shapes, then compare their front
and rear decoder data with the row-specific residues $G$ and $G+D$. A larger
coarse lower bound without equality-case control is secondary.

#### Noncoprime subproblem

Prove that every least-period noncoprime no-wrap order atom on rung zero or
one is excluded or has a proper sheet stabilizer. Apply first:

1. the SDN-R7e first-sheet phase lock;
2. the SDN-R7g two-bottom component classification;
3. the SDN-R7h two-sheet three-bottom floor;
4. the SDN-R7i last-sheet localization; and
5. the SDN-R7c transverse loss and SDN-R7d seam carries.

The stronger assertion that every decoded noncoprime full-zero profile with
$S_{+}<2D$ is sheet-periodic is sufficient but not necessary and is not
assumed.

## 5. P0 — Monotone Carry Completion

### OAC-01/D2 — MCC

$[\mathrm O]$ Let $I_j$ be a cycle-facing exposed decoded ideal. Prove that
some proper upper filter satisfies

```math
S_{+}(F)=rD,
\qquad
1\le r\le j,
```

or directly exclude the parent under the same hypotheses.

Choose an inclusion-minimal first-crossing core. There are two independent
axes.

#### Corner axis

- **Principal:** attack the one-cone equation directly.
- **Bounded corner rank:** use the exact at-most-$2r-1$ principal-token path,
  scoped resultants, prime-order arguments, and factorization.
- **Large corner rank:** use OAC-R5's near-$D$ overshoot and prove a legal
  exchange/completion or reduction to bounded corner rank.

#### Carry axis

- **Carry-locked parent:** the parent's dyadic/ternary divisor exceeds every
  allowed rung drop; direct decoder exclusion is required.
- **Carry-open parent:** arithmetic permits a drop; construct an
  order-contained lower decoding through the OAC-R3 corridor.

Bounded versus large corner rank is not the same partition as locked versus
open. Every proof must state both coordinates.

## 6. P1 — Typed Noncoprime Connector

### OAC-01/D3 — Two-Rung New-Decoding Rigidity

$[\mathrm O]$ On the no-wrap branch only, prove

```math
j\in\{0,1\},
\quad
\text{the full rung-}j\text{ target decodes to a least-period legal word}
\Longrightarrow
\text{exclusion or a proper sheet stabilizer}.
```

A counterexample must simultaneously satisfy the exact cofactor ground
content, new-decoding gate, nonconstant cleared sheet vector, transverse
loss floor, prefix carries, no pure-seam explanation, and the no-wrap mass
budget. A full no-new-decoding theorem on every rung is stronger than needed.

### OAC-01/D4 — Mixed Sheet Carry Completion

$[\mathrm O]$ In the exposed branch, coordinate a full-$D$ interior carry
with the transverse sheet data. The target is still one legal upper filter of
mass $rD$, not separate congruences modulo $D_{\mathrm{red}}$ and
$D_{\mathrm{cof}}$.

## 7. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| OAC-01/D1 | P0 | Extremal rigidity | Exclude every cycle-facing no-wrap decoded ideal on rungs zero and one. |
| OAC-01/D2 | P0 | Monotone carry completion | Produce an exact legal $rD$ filter on every exposed survivor, or exclude the parent. |
| OAC-01/D3 | P1 | Two-rung new-decoding rigidity | Exclude or period-reduce every least-period noncoprime no-wrap rung-zero/one decoding. |
| OAC-01/D4 | P1 | Mixed sheet carry connector | Coordinate sheet and interior data into one full-$D$ legal carry. |
| OAC-01/D5 | P2 | Scoped arithmetic/geometric support | Prove a resultant, cap, prime-power, or variational theorem that discharges D1--D4. |

## 8. Immediate Work Order

1. Formulate the bottom-antichain variational recurrence for
   $\mathcal E_b(n,u)$ and prove its packed-shape exchange rule before
   considering a probe.
2. Apply SDN-R7e--SDN-R7i to the exact noncoprime rung-zero/one no-wrap
   population; do not reopen already excluded seam-only or one-bottom cases.
3. For an exposed parent, record both first-crossing corner rank and
   carry-lock status; attack principal and bounded-corner equations first.
4. Develop the large-corner exchange only from OAC-R5's exact overshoot
   bound and legal Ferrers moves.
5. Use cap paths, complementary resultants, and prime-power gates only when
   they return an exact legal full-$D$ filter or a direct exclusion.

## 9. Computation Gate

No broad profile census is authorized by this direction. A probe is
meaningful only after a precise candidate lemma supplies:

1. a falsification predicate;
2. the exact decoded or first-crossing population;
3. an exhaustive or sampled domain;
4. streamed rows, counters, extrema, and metadata;
5. a detached `screen` launcher and auditable log; and
6. one factual multi-run summary.

Priority probes would test a proposed packed-shape exchange, enumerate a
proved finite bounded-corner reduction, or falsify a precise two-rung sheet
rigidity statement. Finite absence does not select ER or MCC.

## 10. Retained And Demoted Routes

- Adjacent-rung monotonicity is demoted; exact carries may be nonlocal.
- Exterior descent rank remains a cycle-facing complexity floor, not a
  neutral-filter selector.
- Cap-specific closure remains a stronger construction of MCC, not the
  final theorem statement.
- Independent reduced/cofactor CRT cancellation is not a top-level route;
  the full positive character remains one modulus-$D$ condition.
- Pure seam-only neutrality is closed; mixed seam--interior cancellation is
  open inside D4.
- Further period/support constants are secondary to equality-case and shape
  rigidity.
- The positive program does not change the separate all-rank negative
  determinant classification debt.

## 11. Charged-Open Boundary

The unbounded-trajectory fixed-charge rows are not cyclic OAC instances.
`UT-R30` gives $D_{\mathrm{cof}}\nmid S_c$ for the physical charged mass
$S_c$, so SDN-R7c's cyclic transverse floor does not transfer. Closure-free
bottom and decoder mechanics may be imported only through the separately
proved UT results.
