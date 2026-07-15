# Integer Admissibility — Current Directions

Date: 2026-07-15

Status: canonical interim directions; research program, not a proof claim

This document gives the current Integer Admissibility (IA) orientation after
the canonical AB-rooted isolation results.  It is an interim reset: the old
fixed proof sequence is no longer governing, but the final architecture should
remain revisable until a theory analysis produces a credible uniform
obstruction.

The compact live status register is
[`ia-current-debt-matrix.md`](./ia-current-debt-matrix.md).  Mathematical
claims remain governed by results and proof files; work ledgers preserve
derivations and computation history.

## 1. Objective And Research Discipline

The objective is expedient exclusion of nontrivial positive integer cycles.
The repository is an evidence and theorem library, not a boundary on future
proof strategy.  Existing results must be used under their proved hypotheses,
but any current architecture may be replaced by a stronger route.

The active research loop is

```math
\text{tractable exact data}
\Longrightarrow
\text{obstruction mechanics}
\Longrightarrow
\text{row-uniform algebraic theorem}
\Longrightarrow
\text{finite base-case certificate}
\Longrightarrow
\text{IA closure}.
```

Computation generates exact, neutral evidence.  It does not select the proof
program, interpret research priorities, or justify expanding a row range by
itself.

## 2. Two Scales And One Finite Certificate

Three quantities must remain distinct.

| Object | Meaning | Current status |
|---|---|---|
| $X_{\mathrm{known}}$ | Available imported verified-basin ceiling | $2^{71}$ from Barina |
| $X_{\mathrm{IA}}$ | Starting-value cutoff sufficient for the eventual IA obstruction | Open; working hypothesis approximately $10^4$ |
| $N_0$ | Row-length onset of a uniform algebraic obstruction | Open; working scale hypothesis $10^3$–$10^4$ |

The desired closure architecture is

```math
n\ge N_0
\Longrightarrow
\text{uniform obstruction or entry below }X_{\mathrm{IA}},
```

plus a complete finite certificate for $n<N_0$.  The imported basin finishes
the argument whenever

```math
X_{\mathrm{known}}\ge X_{\mathrm{IA}}.
```

The $10^4$ basin hypothesis is therefore a conjecture about how little the IA
theorem needs, not a proposed improvement or replacement of Barina's result.
A genuine Layer 0 survivor row is not a default compute target.  Such a run
requires a specific unresolved mechanism that the uniform-theorem plus
finite-certificate architecture cannot decide.

## 3. Established Canonical Fixed-Row Foundation

Fix a positive-denominator row $(n,u)$, put $z=n-u$, and define

```math
D=2^n-3^u>0.
```

For a rooted parity word $w$,

```math
2^nT_w(x)=3^ux+\rho(w).
```

The classical rational-cycle framework and the repository's cyclic Smith
normal form give one complete arithmetic obstruction:

```math
D\mid\rho(w).
```

Divisibility at one root propagates to every rotation.  IA may therefore use
one deterministic maximum-walk AB-floor root without discarding an integer
candidate.

At that root, the exact bridge coordinate is

```math
L_t
=
\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
\qquad
L_0=L_u=0,
```

with mechanical increments and weights

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

Legal maximum-rooted bridges are exactly

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t,
```

and reconstruct the rooted gap word by

```math
g_t=a_t+L_t-L_{t+1}.
```

With $M_{u,z}=Dm_A$, the canonical rooted loss is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
M_{u,z}-F_r
=
\sum_t\omega_t(1-2^{-L_t}),
```

and integer admissibility is equivalent to the single residue condition

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.
}
```

This representation is lossless on canonical rooted words.  Positive loss is
not exclusion; the target is nonattainment of the required residue by legal
primitive bridges.

## 4. Proved Isolation And Sparse-Family Structure

The current foundation includes:

- the universal nonzero-bridge and support walls;
- the laminar interval-token decomposition;
- the exact unrestricted rooted singleton minimum;
- scaling and arithmetic band-depth laws;
- exact one-interval and two-token syndromes;
- singleton primitivity;
- exact canonical rerooting of singleton bridges.

These results prove that low arithmetic bands have low bridge complexity.
They do not yet prove that residue-compatible primitive bridges lose the
complete Archimedean width.  Near criticality the unrestricted wall occupies
only an $O(1/u)$ fraction of the AB height scale.  The missing theorem must use
additional admissibility structure or a different global mechanism.

## 5. Principal Theorem Target — Structural Amplification

The strongest useful target is an admissibility-conditioned wall:

```math
\begin{gathered}
L\ne0,\quad
L\text{ legal and primitive},\quad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}
\\
\Longrightarrow
\text{$L$ is impossible or loses the complete surviving width.}
\end{gathered}
```

Candidate amplifiers include:

- primitivity and cyclic closure;
- the laminar legality of interval tokens;
- exact residue compatibility;
- equivalent carry or closure-gap representations;
- canonical-root constraints;
- repeated-factor descent;
- valuations or semigroup gaps in sparse loss families.

Residue, Smith-normal-form, and carry descriptions may be different
coordinates on the same obstruction.  They must not be counted as independent
filters without a proof of additional restriction.

The immediate sparse targets are singleton, one-interval, and two-token
nonattainment in exactly those arithmetic bands where the support theorem
makes these families exhaustive.  Canonical rank-one optimality is optional:
it should be pursued only if a family-exhaustion argument actually needs it.

## 6. Uniform Extension And Finite Closure

A successful finite obstruction pattern is not the endpoint.  It must be
expressed as a theorem with an explicit onset $N_0$ and a quantified basin
interface $X_{\mathrm{IA}}$.

Only after that statement is fixed should computation define the finite
certificate below $N_0$.  The certificate must specify:

- its complete row and word-family domain;
- the exact obstruction predicate being certified;
- the relation between the finite predicate and the uniform theorem;
- a standalone checker;
- streamed records, progress, metadata, and failure witnesses;
- one factual summary linked to raw outputs and logs.

Increasing a search limit without a theorem-defined remainder is not progress
toward this closure.

## 7. Replaceable Obstruction Modules

The following modules are available when a theorem imports an unresolved
family into their proved scope.

### 7.1 Canonical sparse-loss algebra

This is the primary current coordinate.  It directly retains the complete
divisibility criterion and has exact interval-token formulas plus compressed
exact/modular evaluation.

### 7.2 Carry and closure-gap coordinates

Parity-cylinder residues, bounded carry sources, and the periodic closure-gap
recurrence are proved exact infrastructure.  Their open interface is a theorem
showing that a sparse canonical-loss family forces an impossible carry
profile.  They do not supply a second lattice obstruction by themselves.

### 7.3 Low-entry and selector infrastructure

Zero-address tails and suffix singleton pinning are exact once a usable
low-entry root exists.  Low-entry supply for the original candidate family is
open.  Selector cells should be used only after such an import theorem.

### 7.4 ABC parent-anchor channel

ABC supplies exact parent, clearance, Green-response, and contact machinery in
an AB-derived channel.  It is a worked obstruction model, not the IA
architecture.  The canonical merged proof remains conditional; its precise
status is recorded in the debt matrix.

### 7.5 $\rho$ local ladder

RLL provides local transfer, monodromy, plateau, return, and selected repayment
results.  It may rigidify a residual family, but IA does not require the full
RLL theorem or a path of divisibility-preserving word mutations.

## 8. AB Parent-Anchor Proof Status

The narrow AB mechanical proof is not complete.  Layer 0 and Layer 1 may be
cited in their proved scopes, and individual proved Layer 2 identities may be
imported directly.  The final AB exclusion remains conditional.

Later Layer 2 results and the proof-sequence extraction present proofs of
Lemma N and Lemma P.  The canonical merged proof still lists N.a, N.b, and P.a
as open.  Until those later arguments are integrated and their hypotheses and
conventions audited in the merged proof, their reconciled status is:

> Claimed proved in later extraction; canonical integration audit pending.

LB, B0, and TC remain open or conditional.  General cycle-to-parent-anchor
coverage I01 is open globally and is not needed merely to state the narrow
hypothesis that the AB word itself is a cycle word.  No repository document
should cite AB mechanical exclusion as unconditional.

## 9. Directed Computation

Permitted computation should answer a stated structural question, for example:

1. evaluate exact interval syndromes in a support-exhaustive arithmetic band;
2. test a proposed recurrence, valuation, or nonattainment identity;
3. find a minimal counterexample to a proposed amplification lemma;
4. certify the finite domain left by a proved onset theorem.

The available exact infrastructure includes canonical bridge reconstruction,
compressed Christoffel evaluation, the universal singleton wall, and exact or
modular interval-weight sums.  A computation packet should report definitions,
domain, exact outputs, and failures without recommending the next proof route.

## 10. Immediate Work Order

1. Formulate the strongest explicit IA-G4 obstruction statement that the
   current sparse algebra could support.
2. Determine whether singleton, one-interval, and two-token nonattainment can
   be proved in the first support-exhaustive bands.
3. Identify the mechanism that could make the obstruction row-uniform and
   derive a candidate onset $N_0$.
4. Quantify the sufficient basin interface $X_{\mathrm{IA}}$.
5. Return a self-contained neutral evidence and theorem packet for external
   theory analysis.
6. Specify the finite certificate only after the uniform statement is fixed.
7. Integrate Lemma N/P into the canonical AB proof only if the ABC module
   remains useful to the surviving global route.

## 11. Guardrails

- Use every repository theorem only under its proved hypotheses.
- Distinguish rooted words from necklaces and canonical rooted loss from the
  rotation-minimum AB loss.
- Divisibility is rotation invariant; do not duplicate arithmetic cases by
  root after canonicalization.
- Positive rooted loss alone is not exclusion.
- Formal bridge convexity is not convexity of the legal bridge set.
- Do not infer full-width closure from the unrestricted singleton wall.
- Do not call a row or word a survivor without naming the filter it passed.
- Do not elevate an AB-derived obstruction into arbitrary-word coverage.
- Keep proved identities, certified computations, data-supported patterns,
  and conjectural implications visibly separated.
- Preserve old work ledgers and immutable snapshots; strategy changes belong
  in current directions and the debt matrix.

## 12. Governing Documents

### Current orientation

- [`ia-current-debt-matrix.md`](./ia-current-debt-matrix.md) — compact live
  theorem and interface debts.
- [`constrained-rho-families/constrained-rho-families-directions.md`](./constrained-rho-families/constrained-rho-families-directions.md)
  — canonical sparse-family directions.
- [`terminology-cleanup.md`](./terminology-cleanup.md) — active symbol and term
  propagation register.

### Results and proof scope

- [`constrained-rho-families/constrained-rho-families-results.md`](./constrained-rho-families/constrained-rho-families-results.md)
  — canonical rooted-loss results R1–R13 and certified computations.
- [`../ab-minimax/ab-minimax-proof.md`](../ab-minimax/ab-minimax-proof.md) — AB
  minimax theorem.
- [`ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md`](./ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md)
  — controlling canonical merged AB proof status.
- [`abc/layer2/abc-layer2-results.md`](./abc/layer2/abc-layer2-results.md) —
  detailed Layer 2 results and later N/P claims.
- [`closure-gap-results.md`](./closure-gap-results.md) — exact residue, carry,
  and closure-gap results.
- [`../theory-result-index.md`](../theory-result-index.md) — repository result
  status index.

### Work ledgers, snapshots, and archived provenance

- [`constrained-rho-families/constrained-rho-families-work.md`](./constrained-rho-families/constrained-rho-families-work.md)
  — active append-only sparse-family ledger.
- [`snapshots/ia-ab-isolation-synthesis-2026-07-14.md`](./snapshots/ia-ab-isolation-synthesis-2026-07-14.md)
  — immutable dated synthesis.
- [`archive/cycle-bridge-work-2026-07-15.md`](./archive/cycle-bridge-work-2026-07-15.md)
  — completed historical scope-and-coverage ledger; its live conclusions are
  maintained in this directions file and the debt matrix.
- [`../rho-local-ladder/rho-local-ladder-results-v3.md`](../rho-local-ladder/rho-local-ladder-results-v3.md)
  — RLL result library and open scope.
