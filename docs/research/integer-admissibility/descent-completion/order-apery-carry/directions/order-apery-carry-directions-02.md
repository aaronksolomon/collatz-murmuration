# Order-Apéry Carry Directions 02

Date: 2026-08-04

Status: superseded local epoch; retained as provenance, not a proof claim

Successor: [`order-apery-carry-directions-03.md`](./order-apery-carry-directions-03.md).

Governing results:
[`order-apery-carry-results.md`](../order-apery-carry-results.md)

Governing ledger:
[`../order-apery-carry-work.md`](../order-apery-carry-work.md)

## 1. Objective

Exclude every cycle-facing order-Apéry atom on the positive loss-ladder strip
$0<z=n-u<u$, $D=2^n-3^u>1$. The common proved reduction is

```math
\text{cycle-facing decoded full-zero ideal}
\Longrightarrow
\begin{cases}
\text{no-wrap atom on rung }0\text{ or }1,\\
\text{exposed parent with a first-crossing core}.
\end{cases}
```

After the new push, the lead pair becomes a sharper two-axis split:

1. **Extremal rigidity (ER)** now targets a deterministic spectrum crossing
   at the decoded bottom set (`\mathrm{CER}` below).
2. **Monotone carry completion (MCC)** now targets primitive normalization and
   carry-lock/open geometry across all corner ranks.

## 2. Status Discipline

- $[\mathrm P]$ means repository-proved under the named hypotheses.
- $[\mathrm C]$ means computer-assisted proved on an exact finite domain.
- $[\mathrm E]$ means empirical on a declared finite or sampled domain.
- $[\mathrm O]$ means an open theorem interface.
- $[\mathrm H]$ means a strategic interpretation or proposed mechanism.
- $[\mathrm N]$ means a falsified or insufficient mechanism.

## 3. Notation Hygiene

The push uses `$q_k$` for ambient bottom weights. The canonical symbol table
already uses `$q_k$` for reduced-polynomial coefficients, so the promoted
results now use:

- `$\widetilde q_k$` for ambient bottom weights,
- `$\widetilde q_{[k]}` for those weights in increasing order,
- `$\widehat q_t$` for one-step temporal increments, and
- `$\widetilde\mathcal E_b^{\mathrm S}$` for the ordered bottom minimizer values.

When quoting the verbatim snapshot, these are interpreted by
`$q_k\equiv\widetilde q_k$` and
`$\mathcal E_b^{\mathrm S}\equiv\widetilde\mathcal E_b^{\mathrm S}`,
`$\mathcal E_b^{\mathrm S,(2)}\equiv\widetilde\mathcal E_b^{\mathrm S,(2)}`.

The audit supersedes the provisional notation above: the promoted results use
$\vartheta_k$ and $\vartheta_{[k]}$ for the ambient spectrum, and reserve
$\widehat q_t$ for its established temporal-polynomial meaning.  The received
second-minimum formula is retained only as an unpromoted audit target.

## 4. Established Spine

1. $[\mathrm P]$ `OAC-R1` gives one full-row weighted reverse-product
   triangle and one scalar full-$D$ neutrality test on every positive gcd
   branch.
2. $[\mathrm P]$ `OAC-R2` puts every decoded ideal on mass $G+jD$ and
   identifies lower-rung descent with deletion of an upper filter of mass $rD$.
3. $[\mathrm P]$ `OAC-R3` gives the strict-code dyadic front and ternary
   rear contact. `SDP-R18k` and `SDN-R7f` are the exact comparable-rung
   applications.
4. $[\mathrm P]$ `OAC-R4` splits every parent into no-wrap or exposed and
   confines every cycle-facing no-wrap decoded rung to $j\in\{0,1\}$.
5. $[\mathrm P]$ `OAC-R5` makes every nonprincipal first-crossing core either
   exact or in $(D,2D)$ with overshoot below $D/(r-1)$.
6. $[\mathrm P]$ `OAC-R7` gives exact bottom variational values and unique
   minimizers on ambient minima for all finite positive rows.
7. $[\mathrm P]$ `OAC-R7a` rewrites the variational geometry through
   mechanical depth and a critical-slope multiplicative bottom walk.

## 5. P0 — Extremal Rigidity

### OAC-02/D1 — Boundary-Crossing ER (`CER-0` / `CER-1`)

$[\mathrm O]$ Let $L_0,L_1$ be the unique decoded profiles on rungs
$0,1$.

```math
L_0\text{ legal and cycle-facing}
\Longrightarrow
\exists t\in B(L_0):\vartheta_t\ge G,
```

```math
L_1\text{ legal, no-wrap, and cycle-facing}
\Longrightarrow
\exists t\in B(L_1):\vartheta_t\le G.
```

That is, a decoded no-wrap/rung-one target cannot keep all bottom support on
one side of the critical level.

The push reduces the target from minimizer asymptotics to a **deterministic
bottom-spectrum crossing** statement.

### OAC-02/D2 — Coprime ER Continuation

$[\mathrm O]$ Classify every decoder with a bottom spectrum crossing through
the mixed-radix order and one-dimensional slope order:

- temporal phase order, and
- exact row threshold order via
  $\varepsilon_{n,u}\tau_k-r_k$, with
  $\tau_k=\lceil ku/z\rceil$ and $r_k=z\tau_k-ku$.

Any counterexample must survive both orders simultaneously.

## 6. P0 — Monotone Carry Completion

### OAC-02/D3 — Exposed Parent Reduction

$[\mathrm O]$ Let $I_j$ be a cycle-facing exposed decoded parent, and let
$F\subsetneq I_j$ be an inclusion-minimal first-crossing core.

Prove that every exposed parent is discharged by one of:

1. **Principal normalization**

   - prove arithmetic-principal carries are impossible when possible,
   - or deduce direct contradiction via non-compatibility with the existing
     cycle-scale hypotheses;

2. **Bounded-corner primitive completion**

   - reduction to the `\gcd(m,6)=1` two-corner case when applicable;
   - canonical exchange of one of the `2r-1` principal-token factors.

3. **Carry normalization**

   - strip common powers $2^\alpha3^\beta$ from exact filters,
   - prove either legal primitive realization or a boundary-lock contradiction
     for the parent.

### OAC-02/D4 — Carry-Locked versus Carry-Open Parent Split

$[\mathrm O]$ Every exposed parent must be recorded with both:

- first-crossing corner rank $r$, and
- carry-lock status.

The same parent may be carry-locked or carry-open at the same $r$.

## 7. P1 — Typed Noncoprime Connector

### OAC-02/D5 — Noncoprime Two-Rung Support

$[\mathrm O]$ On least-period noncoprime rung $0/1$ no-wrap branches, prove the
sheet-constant conclusion only for one-sided boundary cases and route all other
cases through noncoprime-period reductions (`SDN-R7a`) plus transverse loss.

### OAC-02/D6 — Mixed-Sheet Carry Completion

$[\mathrm O]$ In exposed parents, enforce that full-$D$ carry completion and
sheet-symmetry compatibility are satisfied in one statement using the mixed-rung
row and sheet profile data.

## 8. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| OAC-02/D1 | P0 | Extremal rigidity | Exclude every cycle-facing no-wrap decoded ideal on rungs zero and one by `CER-0/CER-1`. |
| OAC-02/D3 | P0 | Monotone carry completion | Show every exposed surviving parent is either directly excluded or gives a legal exact carry through principal/bounded/imprimitive normalization. |
| OAC-02/D4 | P1 | Parent typing | Record and use both corner rank and carry-lock status as independent coordinates at each exposed step. |
| OAC-02/D5 | P1 | Two-rung noncoprime | Prove the codified two-rung, least-period, cycle-facing noncoprime no-wrap cases directly, then reduce larger-sheet cases by period. |
| OAC-02/D6 | P2 | Mixed-sheet carry connector | Coordinate scalar carry normal forms with sheet incompatibility/compatibility in one closed argument. |

## 9. Immediate Work Order

1. Finalize the $\widetilde\mathcal E_b^{\mathrm S}$ exact proof path with a
   self-contained `OAC-R7` write-up and dependency map.
2. Convert `CER-0/CER-1` into one theorem on deterministic bottom-spectrum
   crossing.
3. Separate exposed parents first by
   $(r,\text{carry-lock})$, then by principal/primitivity.
4. Route imprimitive carries through exact normalization; do not branch on
   ad hoc principal vs non-principal until normalization is stated.
5. For noncoprime cases, apply existing least-period reduction and transverse
   loss before introducing new combinatorics.

## 10. Computation Gate

No broad profile census is authorized by this direction.

A probe is meaningful only after one precise candidate lemma provides:

1. a falsification predicate,
2. exact decoded or first-crossing population descriptors,
3. an exact or sampled domain,
4. streamed rows, counters, extrema, and metadata,
5. detached `screen` launcher plus auditable log,
6. one factual multi-run summary.

Priority probes would test:

1. a falsifiable CER crossing predicate,
2. finite imprimitive-carry normalization in a fixed corner rank,
3. a falsifiable two-corner primitive carry completion rule.

## 11. Retained And Demoted Routes

- Adjacent-rung monotonicity remains demoted, with carry-completion now
  mediated through first-crossing normalization and carry-lock typing.
- Exterior descent rank remains a cycle-facing lower bound, not an exact neutral
  filter selector.
- Cap-specific closure remains a constructive proof target inside D3/D4,
  not a replacement for the exact MCC core.
- Independent reduced/cofactor CRT cancellation is not a top-level route; the
  full positive condition is one modulus-$D$ selector.
- Pure seam-only neutrality is closed; mixed seam--interior completion remains
  open inside exposed completion.
- The positive program does not alter the separate all-rank negative
  determinant debt.
