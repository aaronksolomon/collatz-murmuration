# Integer Admissibility Directions 14.5 — Coupled Slack Survivor Game

Date: 2026-09-02

Status: active theorem-delta IA strategy; `SG-0P` symbolic audit and the
authorized `SG-1` compute completed; `SG-1M` outcome recorded pending an
explicit strategy reconciliation; neutral recurrence remains theory-gated

Frozen predecessor:
[`IA Direction 14.4`](./ia-directions-14.4.md)

Active compute companion:
[`IA14.5-CDIR-13`](../compute-directions/IA14.5-CDIR-13.md)

Recorded branch: `SG-1`, now completed with a mixed finite outcome pending
reconciliation. The target-covariant binary-lift completeness, suffix
missing-lift law, and normalized two-budget envelope recurrence in Entries
30--31 of the
[XRS work ledger](../cross-row-structure/cross-row-structure-work.md) passed the
independent [`SG-0` audit](../IA14.5-slack-audit.md). The audit clarified that
a strictly positive prefix debit requires both legal bit-children to be
nonempty. The completed `SG-1` probe outcome is recorded in the
[XRS work ledger](../cross-row-structure/cross-row-structure-work.md) and its
[factual compute return](../cross-row-structure/compute-returns/2026-09-02-XRS-sg1-01.md);
no `SG-2` compute or strategy reconciliation is authorized by that outcome.

Theorem basis:
[`XRS-R22` and `XRS-R30`--`XRS-R32`](../cross-row-structure/cross-row-structure-results.md),
[`RWZ-R20`, `RWZ-R29`--`RWZ-R34`](../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
and
[`EIS-R35a`--`EIS-R36`](../endpoint-image-tractability/endpoint-image-results.md).

Maintained heuristic boundary:
[`IA structural principles and heuristics`](../ia-structural-heuristics.md).

## 1. Reconciliation Decision

Direction 14.4 reached a proper finite severity event: on the complete
canonical $(27,17,10)$ row, zero resolved before global reconstruction along
all three declared paths. The path margins alone did not identify a theorem.
The exact terminal audit now separates two mechanisms:

1. suffix refinement omits one of the three possible ternary lifts; and
2. prefix refinement realizes both binary lifts, but the quotient-selected
   child can lose the target from its legal completion envelope.

The second mechanism admits an exact signed-slack recurrence. The program now
asks whether a controller choosing prefix or suffix refinements can force a
budget failure while nontrivial legal freedom remains, against an adversary
that chooses any state-compatible surviving child. Average thinning and three
fixed paths no longer answer the active question.

## 2. Exact Symbolic State

Assume

```math
n=u+z,
\qquad
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1.
\tag{IA-14.5.1}
```

For a carrier $C$, target residue $a$, modulus $M=2^b3^c$, and candidate
quotient $x\equiv s_M(C,a)\pmod M$, put $T=a+xD$ and

```math
\operatorname{LowSlack}_M(C;x,a)
:=
\frac{T-\rho^-(C)}{M},
\qquad
\operatorname{HighSlack}_M(C;x,a)
:=
\frac{\rho^+(C)-T}{M}.
\tag{IA-14.5.2}
```

Both are integers. The candidate is envelope-hard exactly when both are
nonnegative.

At a compatible prefix refinement with both legal bit-children nonempty,
exactly one budget is debited by a positive integer legal cost and both are
divided by $2$. The zero-bit cost is the weighted mass of the forward tight
run in the coordinatewise minimum; the one-bit cost is the loss from moving
the first free one in the coordinatewise maximum to the exposed prefix
position. If only one legal child exists, its debit can be zero; selection of
the absent child terminates the action. At a compatible suffix refinement,
endpoint shrinkage debits the two budgets by nonnegative integer costs and
both are divided by $3$. Before that update, one ternary lift is structurally
absent.

These identities use legal carrier extrema rather than all completions, but
iteration through the entire boundary can still become target-conditioned
reconstruction. Properness must therefore be measured at the first failed
budget, not inferred from the recurrence alone.

## 3. Exact Survivor Game

A game node is

```math
(b,c,C,a,x,
\operatorname{LowSlack}_M,
\operatorname{HighSlack}_M).
\tag{IA-14.5.3}
```

Only hard nodes occur.

- The controller chooses an available prefix or suffix refinement.
- The target state fixes the compatible prefix bit. On a suffix refinement it
  either meets the missing lift or fixes an allowed next-gap parity.
- If several compatible suffix children remain hard, the adversary chooses
  the successor.
- A node dies when no compatible child exists or a selected child's low or
  high budget is negative.
- Every death retains the largest legal child fiber and variable-coordinate
  count at the resolving refinement. These are the nonreconstructive payoff.
- A separate existential traversal retains the longest compatible survivor
  chain, regardless of controller choice.

The controller value measures how much legal freedom can be guaranteed at
loss. The existential value measures how close an adversarial path can remain
to reconstruction. Both are required: one-sided optimization would hide the
obstruction or the complexity boundary.

## 4. Active Outcome Tree

### `SG-0` — Symbolic audit gate

Independently verify the boundary-lift formulas, integer slack normalization,
prefix tight-run costs, and radix updates.

- **`SG-0P`:** all identities verify. Preserve a formula-level audit and open
  `SG-1`.
- **`SG-0A`:** any identity, divisibility, or scope claim fails. Preserve the
  minimal symbolic counterexample, correct or retire the recurrence, and do
  not run the game.

### `SG-1` — Exact finite minimax slack game

Run on the hash-pinned complete row and targets declared in its
preregistration.

- **`SG-1P` — forced proper loss:** every baseline zero candidate admits a
  controller policy forcing death with a non-singleton legal child partition.
  Preserve the policy DAG, minimum terminal freedom, normalized costs, and
  minimal cutset. Route to a bounded symbolic policy theorem.
- **`SG-1W` — reconstructive or near-reconstructive survivor:** some zero
  candidate has an adversarial chain whose first unavoidable death occurs at
  zero, one, or two remaining variable coordinates. Preserve the complete
  chain and its repeated local types. Route to `SG-2`, scalable survivor
  extraction.
- **`SG-1M` — mixed frontier:** proper forced losses and near-reconstructive
  survivors coexist by support or quotient class. Preserve the exact
  classifier and extremal representatives. Route to a conditional theorem or
  counterfamily indexed by that classifier.
- **`SG-1N` — non-firing statistic:** normalized width or slack is determined
  only after the carrier has become endpoint-singleton, or all policy values
  collapse to a tautological reconstruction count. Preserve the earliest
  reconstructive dependency and close this statistic as a proper severity
  route.
- **`SG-1A` — audit failure:** preserve the first failed state, nesting,
  divisibility, child-completeness, target-bearing, or dynamic-programming
  witness and stop.

Independently classify zero selectivity. If zero's game-value vector lies
inside the occupied-control envelope, record `SG-1G` and close any
zero-specific reading of this recurrence on the panel. Otherwise record
`SG-1Z` and preserve the separating coordinate; finite separation is not an
all-row theorem.

### `SG-2` — Scalable survivor or policy extraction

This phase is theory-first. A near-reconstructive finite chain must be reduced
to a repeated legal local type, recurrence, or finite automaton before any
larger-row test. A forced proper policy must be reduced to an inequality that
does not enumerate endpoint words. If neither compression exists, preserve
the growing type count or reconstruction dependency as the method-boundary
payload.

## 5. Active Debts

| ID | Debt | Exact discharge |
|---|---|---|
| `IA-14.5/S0` | One-step symbolic audit | **Discharged (`SG-0P`).** The formula-level audit verifies Entries 30--31 and restores the positive-debit both-child scope. |
| `IA-14.5/S1` | Zero-specific input | Supply an arithmetic restriction beyond target-covariant digit/slack updates, or prove zero cannot separate from controls in this model. |
| `IA-14.5/S2` | Forced proper loss | Prove a controller policy forces a negative oriented budget while a nontrivial fiber remains. |
| `IA-14.5/S3` | Adversarial survivor | Construct or exclude a scalable compatible lift/envelope chain. |
| `IA-14.5/S4` | Scale transfer | State a repeated local type or row-uniform inequality before any held-out scale probe. |
| `IA-14.5/I0` | Reconstructive boundary | Identify the first point at which slack evaluation determines the endpoint word or requires singleton carrier data. |
| `IA-14.5/R0` | Neutral recurrence connector | Prove that equality of a typed internal state yields a proper positive legal neutral child; this lane remains closed. |

## 6. Work Order And Stops

1. Independently audit the candidate symbolic recurrence.
2. Implement `SG-1` only after its exact preregistration is authorized.
3. Process the existential worst survivor before assigning favorable policy
   significance; complete occupied controls before a selectivity disposition.
4. Do not open a larger row merely because the finite policy is favorable.
5. Stop the lane at a reconstructive statistic, target-generic closure, exact
   scalable survivor, or failed symbolic identity, preserving the declared
   payload in each case.

Direction 14.5 claims no all-row zero exclusion, scale onset, complexity lower
bound, or generic computational hardness. Every run requires a separate
authorization.
