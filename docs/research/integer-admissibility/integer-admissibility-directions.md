# Integer Admissibility — Current Directions

Date: 2026-07-14  
Status: canonical current directions; research program, not a proof claim

This document is the forward-looking synthesis for the Integer Admissibility
(IA) program.  It replaces the archived general IAP directions as the current
orientation file and incorporates the 2026-07-09 scope correction, the AB
minimax bridge analysis, the valid ABC obstruction mechanics, and the newer
canonical AB-rooted constrained-$\rho$ branch.  The earlier generalized
$\rho$ local-ladder (RLL) program is retained as supporting infrastructure,
not as a prerequisite theorem.

The authoritative mathematical claims remain in results and proof files.
Work ledgers record derivations and experiments.  This file states how the
pieces currently fit together, which implications are proved, and which
bridges remain research targets.

## 1. Scope Correction And Current Thesis

The earlier layered IA program did not prove that an arbitrary hypothetical
cycle word enters the AB mechanical parent-anchor channel.  The corrected
proved scope is:

- Layer 0 gives genuine cycle-facing row restrictions.
- AB minimax proves a symbolic fixed-row ceiling for every word.
- ABC Layers 1–2 give a detailed obstruction for the AB mechanical necklace
  and selected AB-derived parent-anchor channels.
- Those channels are not known to cover arbitrary cycle words.

Thus the missing implication is

```math
\text{hypothetical integer cycle word}
\Longrightarrow
\text{an addressable obstruction channel}.
```

The current thesis is a floor-loss / rigidity dichotomy:

```math
\text{arbitrary primitive row word}
\Longrightarrow
\begin{cases}
\text{substantial AB-relative floor loss},\\
\text{or a classified rigid near-equality family}.
\end{cases}
```

The first branch should be discharged by Archimedean bounds and verified-basin
entry.  The second should be routed into a finite or low-complexity obstruction
atlas using integer carry, parent-anchor, contact-rank, or affine-monodromy
mechanisms.

**Status:** This dichotomy is the organizing conjecture, not a theorem.

The 2026-07-14 branch sharpens the arithmetic side of this thesis.  By the
classical Lagarias integer-cycle criterion, equivalently the repository's
cyclic Smith normal form presentation, divisibility at one root propagates to
every rotation.  IA can therefore choose one canonical maximum-walk AB-floor
root without losing any arithmetic candidate.  The active floor-loss problem
is the attainable spectrum of that canonical rooted numerator, not a proof of
global ascent for $\rho_{\min}$.

## 2. Canonical Fixed-Row Setup

Fix a row $(n,u)$ with

```math
D=2^n-3^u>0.
```

For a rooted parity word $w$,

```math
2^nT_w(x)=3^ux+\rho(w).
```

Let $\rho_j(w)$ be the translation numerator of the rotation rooted at phase
$j$, and define

```math
\rho_{\min}(w)=\min_j\rho_j(w),
\qquad
m(w)=\frac{\rho_{\min}(w)}{D}.
```

Let $w_A$ be the AB mechanical necklace in the row and

```math
m_A=m(w_A).
```

AB minimax proves

```math
m(w)\le m_A
```

for every cyclic word in the row.  Define the exact AB-relative losses

```math
\Delta_{\rho,\min}(w)
=
\rho_{\min}(w_A)-\rho_{\min}(w),
```

and

```math
\Delta_m(w)
=
m_A-m(w)
=
\frac{\Delta_{\rho,\min}(w)}{D}.
```

The direct floor-loss implication is

```math
\Delta_m(w)>\{m_A\}
\quad\Longrightarrow\quad
\lfloor m(w)\rfloor<\lfloor m_A\rfloor.
```

Therefore the exact near-equality entrance window is

```math
0\le\Delta_m(w)\le\{m_A\}.
```

This window, not an unspecified notion of being “close to AB,” is the natural
domain for the missing coverage theorem.

### Survivor terminology

The word *survivor* is always qualified in this program because several
inequivalent filters occur:

- A **Layer 0 survivor row** passes the global row-level cycle bounds.  This
  says nothing by itself about which words in the row remain admissible.
- A **relative weighted-loss survivor** passes an experimental budget such as
  $\log_2(m_A/m(w))\le b$.  Unless the budget is tied to $\{m_A\}$, this need
  not preserve even the AB integer floor.
- An **exact floor-window survivor** satisfies
  $0\le\Delta_m(w)\le\{m_A\}$, equivalently
  $\lfloor m(w)\rfloor=\lfloor m_A\rfloor$ under the AB ceiling.
- An **integer near-return survivor** passes a stated endpoint or return
  threshold only; it may lie far below the AB floor.
- An **IA or cycle survivor** has passed the named arithmetic necessary
  conditions.  None of the preceding symbolic or experimental labels implies
  this status.

Unqualified claims about “survivors” should therefore be avoided in results,
directions, and probe summaries.

## 3. Current Program Architecture

### IA-0 — Survivor-row import

Use the established cycle-length and verified-basin bounds to restrict a
hypothetical nontrivial cycle to the near-critical positive-$D$ survivor
strip.  This is the clean global import and should remain separate from all
word-classification conjectures.

**Imported status:** Proved within the hypotheses of the cycle-bound results.

### IA-1 — Global AB-relative response

For every symbolic word in a Layer 0 survivor row, seek an exact representation
or lower bound for $\Delta_m(w)$ from a root-aligned defect description relative
to $w_A$.
The useful object is weighted and cyclic; raw Hamming distance, centered range,
or defect count is not sufficient.

The strongest candidate architecture is an exact Green response

```math
\Delta_m(w)=\langle K,\mathcal F(e)\rangle
```

or a finite sum of interacting responses, where $e$ records directed defects
and $K$ propagates their weighted effect on the cyclic floor.

**Status:** Open.  Existing weighted-defect formulas and RLL Green kernels are
models, not a general AB-relative theorem.

### IA-2 — Near-equality entrance classification

Classify all words in the residual window

```math
0\le\Delta_m(w)\le\{m_A\}.
```

The working taxonomy is:

```math
\text{near-equality word}
\Longrightarrow
\begin{cases}
\text{finite directed-defect / move-template family},\\
\text{nontrivial return or contact system},\\
\text{imprimitive quotient},\\
\text{terminal-full affine-monodromy family},\\
\text{or an additional finite-state class found by census}.
\end{cases}
```

This is the proposed **RLL entrance theorem**.  RLL begins after extremal and
return geometry has appeared; IA-2 must explain why failure of substantial
AB-relative loss forces a word into such geometry.

**Status:** Open and taxonomy-forming.  A classifier should not assume in
advance that exact floor-window survivors have small Hamming distance from a
distinguished AB root.  However, the currently recorded far-from-AB samples
are only relative weighted-loss survivors and do not establish that such words
enter this exact window.  The saved exact near-null examples are localized
one-exchange defects; whether exact floor-window survivors can be far from AB
remains open.

### IA-3 — Obstruction atlas

Attach each classified residual family to a necessary integer-admissibility
object.  The existing AB parent-anchor interval is one model cell, not a
universal cell.  The target coverage statement is

```math
\mathcal B(n,u)
\subseteq
\bigcup_{i=1}^{M(n,u)}\mathcal C_i(n,u),
```

where $\mathcal B(n,u)$ is the zero- or low-floor-loss survivor set and each
$\mathcal C_i$ carries a proved obstruction.

Desirable atlas data include:

- a rotation-invariant word-class descriptor;
- a canonical parent, anchor, or finite parent set;
- an active phase or contact set;
- a necessary integer residue/carry interval;
- a theorem discharging the cell.

**Status:** Open.  ABC Layer 2 supplies one worked AB-derived model.

### IA-4 — Closure modules

The atlas may use several independent closure mechanisms.

1. **Archimedean floor loss.**  Show the cell lies below the required floor or
   verified basin threshold.
2. **Parent-anchor / clearance obstruction.**  Import a proved Layer 2 sign or
   endpoint exclusion inside an AB-derived or generalized cell.
3. **Carry / corridor obstruction.**  Show that an actual parity-cylinder
   residue cannot shadow the forced corridor to the required $2$-adic depth.
4. **RLL structural descent.**  Use primitive-root descent, return rank, or a
   zero-transversal stabilizer.
5. **RLL affine repayment.**  Use the cyclic Green inequality, including the
   closed $N=2$ branch and known $N=4$ family.
6. **Finite exact discharge.**  Isolate a compatible exceptional family and
   rule it out arithmetically or prove direct repayment.

**Status:** Individual modules have proved results, but no proved atlas covers
all arbitrary cycle words.

## 4. Selector-Phase Infrastructure

The selector-phase proof program is frozen as a universal proof route after
the scope correction, but it contains reusable exact integer-admissibility
infrastructure.  Its most valuable surviving component is the low-entry chain.

### 4.1 Low entry and the triangular address

For a rooted word $w$, let $R\in[0,2^n)$ be its canonical parity-cylinder
residue and write

```math
R=\sum_{t=0}^{n-1}\ell_t2^t,
\qquad
\ell_t\in\{0,1\}.
```

For an entry cap $B$,

```math
\boxed{
R<2^B
\quad\Longleftrightarrow\quad
\ell_t=0\text{ for every }t\ge B.
}
```

When this zero-address tail holds, the triangular correction vanishes and the
integer shadow follows the ordinary accelerated branch recurrence throughout
the suffix:

```math
q_{t+1}=C_{w_t}(q_t)
\qquad(t\ge B).
```

**Status:** Exact.  This is a representation theorem for a parity-cylinder
residue; it does not prove that an arbitrary cycle candidate has low entry.

### 4.2 Suffix singleton

Let $s=w_B\cdots w_{N-1}$ have length $L=N-B$.  There is a unique suffix
residue $r_2(s)\pmod{2^L}$.  Every integer suffix entrance satisfies

```math
q_B\equiv r_2(s)\pmod{2^L}.
```

If $R<2^B$ and $L>2B$, then $q_B<2^L$, so the congruence pins the entrance to
one integer:

```math
\boxed{q_B=r_2(s).}
```

**Status:** Exact under the displayed low-entry and length hypotheses.  This
turns a long zero-address suffix from a residue family into a deterministic
entrance state.

### 4.3 Affine suffix and global shadow identities

On the zero-address suffix, the rational fixed-coordinate profile and the
integer shadow follow the same affine maps.  Thus

```math
X_{B+t}=P_tX_B+H_t,
\qquad
q_{B+t}=P_tq_B+H_t,
```

and

```math
X_{B+t}-q_{B+t}=P_t(X_B-q_B).
```

Globally, with normalized return gap $E$,

```math
\boxed{X_t=q_t+A_tE.}
```

At a cyclic root, the cycle-lift relation gives

```math
X_j=R_j+2^nk_j,
\qquad
k_j\in\mathbb Z_{\ge0}.
```

Consequently, an independent bound

```math
0<X_j<2^B\le2^n
```

forces $k_j=0$, hence $E=0$ at that root and

```math
R_j=X_j<2^B.
```

**Status:** The affine and global shadow identities and the cycle-lift
corollary are exact.  Obtaining the independent upper bound for a root of an
arbitrary cycle word is a separate supply/import theorem.

### 4.4 Closure-gap and carry coordinates

For cyclic rotations, canonical residues lose one bit of modulus under one
branch step.  With $H=2^{n-1}$,

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_jH,
```

where

```math
\kappa_j\in\{0,1\}
\quad\text{on a zero branch},
```

and

```math
\kappa_j\in\{-2,-1,0,1\}
\quad\text{on a one branch}.
```

The normalized closure gap

```math
g_j=\frac{R_j-X_j}{H}
```

satisfies the exact periodic forced recurrence

```math
g_{j+1}=a_{w_j}g_j+\kappa_j,
\qquad
g_{j+n}=g_j.
```

**Status:** Proved exact infrastructure.  This is a natural integer-facing
companion to the RLL affine monodromy, but no theorem currently identifies the
two forcing systems or makes one imply the other.

### 4.5 Role in the current IA architecture

The selector-phase material should enter after, or as part of, IA-2/IA-3:

```math
\text{near-equality or integer-supply hypothesis}
\Longrightarrow
\text{a low-entry root}
\Longrightarrow
\text{zero-address suffix and singleton entrance}
\Longrightarrow
\text{carry/selector or closure-gap obstruction}.
```

The first implication is the principal open interface.  The remaining arrows
contain exact algebra once their hypotheses hold.

Useful selector-phase targets are:

1. **Low-entry supply.**  Determine which IA-2 residual families force a root
   with $X_j<2^B$ for a usable cap $B$.
2. **Singleton-family classification.**  Classify the suffix states $r_2(s)$
   emitted by near-equality, return-rigid, or RLL families.
3. **RLL/closure-gap interface.**  Relate plateau contacts and affine forcing
   to the carry word $(\kappa_j)_j$ or the periodic closure-gap profile.
4. **Selector atlas cells.**  Retain harmful-window/selector alignment only
   when the cell is proved necessary for the original word class, not merely
   for the AB comparison word.

Primary sources:

- [`selector-phase/README.md`](./selector-phase/README.md) — frozen program
  scope and index.
- [`selector-phase/proof-outline-v4.md`](./selector-phase/proof-outline-v4.md)
  — detailed source for low-entry, singleton, shadow, and selector formulas.
- [`closure-gap-results.md`](./closure-gap-results.md) — promoted exact
  parity-cylinder and closure-gap results.

## 5. Green-Response Dichotomy

The broader interpretation of the current RLL monodromy work is:

```math
\text{large Green response}
\Longrightarrow
\text{AB-relative floor loss},
```

while

```math
\text{anomalously small Green response}
\Longrightarrow
\text{cancellation identities and return rigidity}.
```

In the rigid branch, cancellation should produce contacts, return equations,
low-rank orbit constants, or a finite affine forcing word.  The terminal-full
column-floor system is the current model:

```math
Y_{j+1}=aY_j+C_j,
```

with constant $a$, cyclic Green solution, and optimized forcing target

```math
\Gamma_j>0
\quad\Longrightarrow\quad
\mathcal R_j>\Theta(a,H,N).
```

The optimized Green-margin implication held in all $150$ tested abstract
optimized edges satisfying $\Gamma_j>0$, but remains empirical.  Raw
predecessor dominance is too strong and is not the general target.

Two separate theorems are required:

1. an AB-relative response/near-equality theorem that creates the rigid
   structure;
2. an RLL Green-margin theorem that closes the resulting terminal-full family.

Proving the second without the first strengthens a closure module but does not
solve IA coverage.

RLL is used here as comparison geometry for the original potential admissible
word, not as a sequence of admissible mutations.  A unit transfer need not
preserve $D\mid\rho$, and no IA implication requires it to do so.  The entrance
theorem must place the original word into an RLL-addressable structural family;
integer supply and closure conditions remain attached to that original word.

The post-review exact simplifications are now proved in the RLL results file:

- all aligned $\tau$-blocks share one positive baseline-tail kernel;
- terminal-full slack is an explicit active-height repayment minus
  zero-return debt;
- the exact $\Gamma>0$ condition is
  $2p+d\log_2\lambda>N$, where $p$ is active orbit occupancy.

These simplify the RLL closure module but do not change the IA entrance debt.

## 6. Main Open Targets

### IA-T1 — Exact AB-relative defect response

Derive an exact root-aligned formula for $\Delta_{\rho,\min}$ or $\Delta_m$ in
terms of directed defects from the mechanical word.  Identify the interaction
terms that make raw defect counts fail.

### IA-T2 — Quantitative floor-loss branch

Find verifiable conditions on the response that force

```math
\Delta_m(w)>\{m_A\}
```

or a stronger basin-entry bound.

### IA-T3 — Near-equality entrance theorem

Prove a finite or theorem-controlled classification of the complementary
window $0\le\Delta_m\le\{m_A\}$.

### IA-T4 — Atlas coverage

Construct obstruction cells $\mathcal C_i$ for every family emitted by IA-T3
and prove that each cell expresses necessary conditions on the original cycle
witness, not only on an AB comparison word.

### IA-T5 — Layer 2 channel theorem upgrade

Within the existing AB-derived channel, promote the clearance/Green-response
identities to a clean theorem and state its exact scope.  This remains valuable
as an atlas-cell closure even though it is not global coverage.

### IA-T6 — Optimized RLL Green margin

For plateau-optimized terminal-full edges, prove or delimit

```math
\Gamma_j>0
\quad\Longrightarrow\quad
\mathcal R_j>\Theta(a,H,N).
```

Use the proved common height kernel and the full family of plateau-selector
barycentric inequalities to seek a nonnegative dual certificate.  Classify
the exact complementary region $2p+d\log_2\lambda\le N$ rather than relying
on the stronger sufficient target $H\ge1$.

### IA-T7 — Integer-supply separation

Determine whether parity-cylinder, low-entry, carry-depth, or closure-gap
constraints force actual integer-supplied near-returns away from the symbolic
AB frontier before a detailed atlas is needed.

### IA-T8 — Low-entry import and singleton routing

Prove a cycle-facing or IA-2-family-specific route to a usable low-entry root,
then classify the deterministic suffix entrance $r_2(s)$ and its carry/
closure-gap evolution.

## 7. Directed Computational Program

The first new artifact should be an exact AB-relative near-equality census on
selected convergent and theorem-scope rows.  For each accepted word, record:

| Field | Purpose |
|---|---|
| `n`, `u`, `D`, row class | Row arithmetic and Layer 0 row status |
| `rho_min`, `rho_min_AB` | Exact translation-numerator floors |
| `delta_rho_min`, `delta_m` | Exact AB-relative loss |
| `floor_loss` | Entrance-window classification |
| root-aligned defect/move word | Weighted structural comparison |
| discrepancy and move-template class | Secondary geometry, not sole classifier |
| return/contact rank | Rigidity signal |
| primitive root / repetition index | Quotient routing |
| terminal-full flag and orbit order $N$ | RLL family routing |
| stabilizer | Structural descent route |
| optimized $\Gamma$, $\mathcal R-\Theta$ | Affine Green closure diagnostic |
| minimum-root $R_j$, entry cap $B$, zero-tail flag | Low-entry import diagnostic |
| suffix length $L$, singleton $r_2(s)$ | Deterministic selector-phase routing |
| integer-supply / carry fields when available | Cycle-facing filter |

The census should answer:

1. Do exact zero-floor-loss words concentrate in known structural families?
2. Which descriptors separate low-loss words when Hamming distance does not?
3. Does small Green response predict return rank or terminal-full geometry?
4. Which residual families are realizable integer words rather than rational
   abstract artifacts?
5. Which residual families force low entry, and when does the long suffix pin
   a singleton entrance?

Negative results are useful: a missing family should be added to the taxonomy
rather than filtered away by an ad hoc statistic.

Any implemented census is a probe and must follow the repository's streaming,
checkpoint, detached-run, log, and summary rules.

## 8. Priority Order

1. **Formalize the legal canonical bridge language.**  Give necessary and
   sufficient constraints on the AB-floor defect bridge and verify exact
   reconstruction of rooted gap words.
2. **Compute the exact canonical floor-loss spectrum.**  Start with small rows,
   retain residues modulo $2D$, and group equal losses by legal word family.
3. **Classify the lowest-loss primitive families.**  Use weighted support,
   excursions, AB/Sturmian factors, contacts, and return skeletons rather than
   raw Hamming distance alone.
4. **Derive familywise congruence and recursion laws.**  Target nonattainment
   of the single required residue class, not positivity of floor loss.
5. **Finish the Layer 2 channel theorem upgrade in parallel.**  Treat it as an
   already-addressed atlas cell that may accept emitted canonical families.
6. **Build the broader obstruction atlas after the residual loss-family
   taxonomy stabilizes.**
7. **Invoke RLL, selector/corridor, closure-gap, or low-entry machinery only on
   residual families whose canonical loss spectrum does not already close.**

This order keeps the global coverage problem and the local closure modules in
parallel without confusing either one for a complete Collatz proof.

## 9. Guardrails From Existing Evidence

- AB minimax is a symbolic ceiling, not an import theorem for cycle words.
- Strict non-AB loss can be only row-scaled; no fixed relative gap is expected.
- Small Hamming distance is one shell descriptor, not the definition of
  near-equality.
- Existing sampled panels contain words far from the distinguished AB root
  that pass loose or moderate **relative weighted-loss** budgets.  Those
  samples were not shown to satisfy the exact floor window
  $0\le\Delta_m\le\{m_A\}$, and they are not IA or cycle survivors.  The
  particular far-word samples were summarized only in aggregate, so their
  exact word strings are not presently recorded.
- Existing exact near-null records are much more local: the nearest saved
  non-AB examples are one-exchange defects.  Scale-relative loss can still
  hide substantial integer-floor loss; in the recorded $(233,147)$ example,
  a very small relative loss nevertheless lowers the AB floor by $16$.
- Integer near-return samples far from AB form a separate endpoint-selected
  population and generally lie well below the AB floor.
- No current data establishes an exact floor-window survivor far from AB.
- Broad $\rho\bmod D$ supply looks too diffuse for a generic modular-bias proof.
- Divisibility is rotation invariant; do not carry every rooted rotation as a
  separate arithmetic case after canonicalization.
- Positive canonical floor loss is not itself exclusion; the target is
  nonattainment of $M_{u,z}-D$ modulo $2D$.
- Raw predecessor dominance fails on some optimized abstract RLL edges;
  distributed Green repayment is the surviving target.
- Rational abstract terminal-full states are diagnostics, not automatically
  realizable integer gap words.
- A proved obstruction on an AB-derived coordinate is not cycle-facing until a
  coverage theorem imports the original cycle witness into that coordinate.
- Low-entry equivalence and singleton pinning are exact conditional tools;
  low-entry supply for an arbitrary cycle word is not imported automatically.

## 10. Governing Documents

### Current directions and queue

- [`integer-admissibility-directions.md`](./integer-admissibility-directions.md)
  — this canonical IA direction synthesis.
- [`../priorities.md`](../priorities.md) — repository-wide active mathematical
  queue.
- [`../ab-minimax/ab-minimax-integer-obstruction-direction-note.md`](../ab-minimax/ab-minimax-integer-obstruction-direction-note.md)
  — source direction note for the post-scope-correction bridge framing.

### Results and formal proof scope

- [`../constrained-rho-families/constrained-rho-families-results.md`](../constrained-rho-families/constrained-rho-families-results.md)
  — standalone canonical AB-rooted $\rho$ problem and established loss
  identities.
- [`../ab-minimax/ab-minimax-proof.md`](../ab-minimax/ab-minimax-proof.md) — AB
  minimax ceiling.
- [`ab-mechanical-obstruction-proof/README.md`](./ab-mechanical-obstruction-proof/README.md)
  — narrow AB mechanical obstruction proof and scope.
- [`abc/layer0/abc-layer0-results.md`](./abc/layer0/abc-layer0-results.md)
- [`abc/layer1/abc-layer1-results.md`](./abc/layer1/abc-layer1-results.md)
- [`abc/layer2/abc-layer2-results.md`](./abc/layer2/abc-layer2-results.md)
- [`../rho-local-ladder/rho-local-ladder-results-v3.md`](../rho-local-ladder/rho-local-ladder-results-v3.md)
  — standalone RLL results and open targets.
- [`closure-gap-results.md`](./closure-gap-results.md) — exact closure-gap and
  carry-source results.

### Work ledgers and specialized directions

- [`../constrained-rho-families/constrained-rho-families-directions.md`](../constrained-rho-families/constrained-rho-families-directions.md)
  — active constrained-family strategy.
- [`../constrained-rho-families/constrained-rho-families-work.md`](../constrained-rho-families/constrained-rho-families-work.md)
  — active append-only work ledger.
- [`cycle-bridge-work.md`](./cycle-bridge-work.md) — scope correction and
  coverage ledger.
- [`abc/abc-program-directions.md`](./abc/abc-program-directions.md) —
  AB-derived ABC layer directions.
- [`../rho-cascade/rho-collatz-connection-directions.md`](../rho-cascade/rho-collatz-connection-directions.md)
  — RLL-to-cycle bridge directions.
- [`../rho-local-ladder/rho-ll-directions.md`](../rho-local-ladder/rho-ll-directions.md)
  — parked RLL directions and IA interface.
- [`../rho-local-ladder/rho-ll-work.md`](../rho-local-ladder/rho-ll-work.md)
  — RLL work ledger through the constrained-family branch.
- [`../rho-cascade/rho-monodromy-work.md`](../rho-cascade/rho-monodromy-work.md)
  — historical monodromy-phase ledger through the selector/Green audit.

### Archived directions

- [`archive/integer-admissability-program-directions.md`](./archive/integer-admissability-program-directions.md)
  — former general IAP directions; filename retains the historical spelling.
