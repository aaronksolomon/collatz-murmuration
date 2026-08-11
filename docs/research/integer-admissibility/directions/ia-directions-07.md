# Integer Admissibility Directions 07 — Order-Apéry Carry Closure

Date: 2026-08-03

Status: frozen 2026-08-08; superseded by
[`ia-directions-08.md`](./ia-directions-08.md); not a proof claim

Supersedes:
[`ia-directions-06.md`](./ia-directions-06.md)

Reconciliation snapshot:
[`ia-order-apery-carry-program-reconciliation-2026-08-03.md`](../snapshots/ia-order-apery-carry-program-reconciliation-2026-08-03.md)

Active synthesis workspace:
[`order-apery-carry/`](../order-apery-carry/)

## 1. Objective And Epoch Change

The objective remains exclusion of every nontrivial positive integer cycle.
The unified positive layer below is scoped to $0<z=n-u<u$ and
$D=2^n-3^u>1$.
Direction 06 correctly isolated decoded-rung descent and ground exclusion,
but it kept coprime and noncoprime closure as consecutive top-level branches.
The latest SDP/SDN results and the audited unification return now support one
common positive full-$D$ order-ideal problem.

Every cycle-facing decoded ideal is either:

1. **no-wrap**, so no proper upper filter reaches mass $D$ and OAC-R4 confines
   it to rung zero or one; or
2. **exposed**, so a proper upper filter crosses $D$ and OAC-R5 supplies a
   first-crossing core: it is principal when $r=1$, while $r\ge2$ gives
   $D\le S_{+}(F)<rD/(r-1)$ and at most $2r-1$ OAC path tokens.

The accepted program is therefore:

> Prove extremal rigidity for the no-wrap two-rung boundary and monotone
> mixed-radix carry completion for exposed parents. Use sheet period,
> transverse loss, seam carries, and genuinely new decoding as typed
> noncoprime constraints inside those common branches.

This is a new strategy epoch, not a claim that ER or MCC has been proved.
SDP and SDN remain the authoritative branch-specific theorem sources.

[`State Packet 09`](../state-packets/ia-state-packet-09.md) remains the
pre-ladder task-neutral handoff. Direction 07, the OAC results, and the live
SDP/SDN files govern the post-packet theorem state until a later packet is
explicitly prepared.

## 2. Status And Sources

This document uses $[\mathrm P]$ for proved, $[\mathrm C]$ for
computer-assisted proved on an exact finite domain, $[\mathrm E]$ for
empirical, $[\mathrm O]$ for open, $[\mathrm H]$ for heuristic, and
$[\mathrm N]$ for falsified or insufficient.

| Source | Role |
|---|---|
| [`order-apery-carry-results.md`](../order-apery-carry/order-apery-carry-results.md) | Common full-row weighted triangle, atom, decoder, exposure/no-wrap theorem, first-crossing lemma, and conditional closure criterion. |
| [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md) | Coprime semimodule, positive ladder, exact residues, carry corridor, support floor, and no-wrap localization. |
| [`signed-descent-noncoprime-results.md`](../signed-descent-noncoprime/signed-descent-noncoprime-results.md) | Sheet semimodule, full-$D$ character, periods, new decoding, transverse loss, seam gates, carry corridor, and ground localization. |
| [`order-apery-unification-proof-audit-2026-08-03.md`](../order-apery-carry/order-apery-unification-proof-audit-2026-08-03.md) | Claim, scope, overlap, notation, and promotion audit. |
| [`theory-result-index.md`](../../theory-result-index.md) | Repository-wide theorem discovery layer. |

Directions select work; they do not broaden a theorem's hypotheses.

## 3. Established Positive Spine

1. $[\mathrm P]$ `OAC-R1` gives one weighted reverse-product full-row
   triangle and one scalar full-$D$ filter-neutrality criterion on every
   positive gcd branch. The sheet structure still retains period and
   decoding.
2. $[\mathrm P]$ `OAC-R2` gives

   ```math
   S_{+}(I_j)=G+jD,
   \qquad
   0<G<D,
   ```

   and identifies an order-Apéry atom with an inclusion-minimal nonzero
   full-zero legal ideal.
3. $[\mathrm P]$ A lower decoded child exists exactly when a proper upper
   filter has mass $rD$, $1\le r\le j$.
4. $[\mathrm P]$ `OAC-R3`, `SDP-R18k`, and `SDN-R7f` pin every comparable
   carry at its dyadic front and ternary rear. `SDN-R7d` separately pins the
   binary carry at each internal sheet seam.
5. $[\mathrm P]$ `OAC-R4` proves the exact no-wrap/exposed dichotomy and
   confines every cycle-facing no-wrap survivor to $j\in\{0,1\}$ on every
   gcd branch.
6. $[\mathrm P]$ `OAC-R5` puts a nonprincipal first-crossing core below
   $2D$ and within $D/(r-1)$ of an exact $D$ carry.
7. $[\mathrm P]$ `SDN-R7a` makes every least-period noncoprime survivor a
   genuinely new cofactor decoding. `SDN-R7c` supplies its transverse loss,
   and `SDN-R3b` excludes seam-only neutrality.
8. $[\mathrm P]$ `OAC-R6` proves that ER and MCC together exclude all
   nontrivial positive cycles, using proper-period reduction when necessary.

## 4. P0 — Extremal Rigidity

### IA-07/D1 — ER

$[\mathrm O]$ Exclude every cycle-facing decoded ideal satisfying

```math
S_{+}(I_j)-\kappa_{\min}^{\mathrm{bot}}(I_j)<D.
```

Only rungs zero and one remain.

#### Coprime interface

Prove a weighted mechanical-extremizer stability theorem using the primitive
ground residue, exact first-phase pin, and the cycle-facing floor of at least
$934$ bottom cells. Determine or recursively characterize the minimizing and
near-minimizing legal shapes for a prescribed bottom antichain, then rule out
the exact residues $G$ and $G+D$ by their front/rear decoder data.

#### Noncoprime interface

Exclude or period-reduce every least-period no-wrap order atom on rungs zero
and one. Apply SDN-R7e--SDN-R7i before developing new machinery: the ground
first phase lies inside the first reduced sheet, one bottom is impossible,
two-bottom supports are two disconnected height-one components, the
two-sheet ground case requires at least three bottoms, and the remaining
two-bottom case is last-sheet localized.

The conjecture that every decoded noncoprime full-zero profile of mass below
$2D$ is sheet-periodic is a stronger sufficient target, not the definition
of ER.

## 5. P0 — Monotone Carry Completion

### IA-07/D2 — MCC

$[\mathrm O]$ For every cycle-facing exposed decoded ideal, produce a proper
upper filter $F$ with

```math
S_{+}(F)=rD,
\qquad
1\le r\le j,
```

or directly exclude the parent under the same full-zero and row-specific
residue hypotheses.

Select an inclusion-minimal first-crossing core and record two independent
axes.

| Axis | Branches | Exact task |
|---|---|---|
| Corner rank | principal; bounded; large | Solve the principal equation, use the at-most-$2r-1$ token path, or convert near-$D$ overshoot into a legal exchange/completion. |
| Carry access | locked; open | Exclude a parent whose required divisor exceeds all rung drops, or realize an allowed drop as an order-contained lower decoding. |

The row-specific ground residue is essential. SDP-R18k's row $(8,5)$
countermodel proves that positive weights, exposure, and order alone do not
force a multiple hit.

## 6. P1 — Noncoprime Connector Inside ER/MCC

### IA-07/D3 — Two-Rung New-Decoding Rigidity

$[\mathrm O]$ On the ER branch, prove that every least-period noncoprime
rung-zero/one decoding is excluded or has a proper sheet stabilizer. A full
no-new-decoding theorem on every rung is stronger than required.

### IA-07/D4 — Mixed Sheet Carry Completion

$[\mathrm O]$ On the MCC branch, coordinate the transverse sheet data and
the strict-interior carry into one legal filter of mass $rD$. Independent
conditions modulo $D_{\mathrm{red}}$ and $D_{\mathrm{cof}}$ are not a
substitute for the full-$D$ filter.

Pure seam-only cancellation is already excluded. Mixed seam--interior
cancellation remains open only as part of this common carry problem.

## 7. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-07/D1 | P0 | Extremal rigidity | Exclude every cycle-facing no-wrap order atom on rungs zero and one. |
| IA-07/D2 | P0 | Monotone carry completion | Produce an exact legal $rD$ filter on every exposed survivor, or exclude the parent. |
| IA-07/D3 | P1 | Two-rung new-decoding rigidity | Exclude or period-reduce every least-period noncoprime ER survivor. |
| IA-07/D4 | P1 | Mixed sheet carry connector | Coordinate sheet and interior data into one full-$D$ legal carry. |
| IA-07/D5 | P2 | Supporting exact mechanism | Prove a variational, resultant, cap, prime-power, or local theorem that discharges D1--D4. |
| IA-07/D6 | Separate | Negative all-rank atomic classification | Classify the remaining negative-determinant atoms without importing the positive cone. |

## 8. Immediate Work Order

1. Develop the bottom-antichain variational recurrence and packed-shape
   exchange rule for the coprime ER branch.
2. Exhaust the symbolic consequences of SDN-R7e--SDN-R7i on noncoprime
   rung-zero/one no-wrap atoms before proposing a new sheet invariant.
3. On exposed parents, classify principal and bounded-corner first-crossing
   equations with carry-lock status recorded separately.
4. Formulate the large-corner legal exchange from OAC-R5's exact overshoot
   bound.
5. Use cap flux, resultants, and prime-power gates only when they return an
   exact full-$D$ child or a direct parent exclusion.
6. Prepare a later task-neutral state packet only after this theorem state
   stabilizes; do not rewrite Packet 09.

## 9. Computation And Promotion Gates

No broad profile, rank, residue, or filter census is a priority. A new probe
must test a precise packed-shape exchange, a proved finite bounded-corner
reduction, or a typed two-rung sheet claim. It must follow the repository's
streaming, checkpoint, detached-run, log, and single-summary rules.

Finite absence does not prove ER or MCC and cannot select between their proof
mechanisms. The current synthesis supplies no new empirical result, so the
OAC workspace opens without an empirical-results file.

## 10. Retained And Demoted Routes

- Adjacent-rung monotonicity is no longer a lead target.
- Exterior descent rank remains a cycle-facing floor, not a neutral-filter
  selector.
- Cap-specific closure is a stronger possible construction of MCC, not the
  final theorem statement.
- Independent reduced/cofactor cancellation is not the statement-level
  architecture; the full positive character remains one modulus-$D$
  condition.
- Pure seam-only neutrality is closed at its exact scope.
- Better period, support, or separation constants are secondary to
  equality-case and shape rigidity.
- The positive ladder does not alter the separate negative-determinant debt.

## 11. Scope Firewall

The cyclic OAC cofactor and transverse-loss theorems do not transfer to the
unbounded-trajectory fixed-charge fiber. There `UT-R30` proves
$D_{\mathrm{cof}}\nmid S_c$ for the physical charged mass $S_c$. Import
closure-free bottom and decoder mechanics only through their separately
proved UT statements.

## 12. Governance

Substantial theory pushes enter the OAC, SDP, or SDN active ledger before
promotion. Proved statements enter their governing results file and the
theory result index. Strategy documents are reconciled only at explicit
checkpoints such as this one.

Directions 06--07 remain frozen provenance. Direction 08 is the active IA
strategy authority; mathematical status remains governed by the named results
files.
