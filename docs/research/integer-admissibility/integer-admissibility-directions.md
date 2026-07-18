# Integer Admissibility — Current Directions

Date: 2026-07-16

Status: canonical interim directions; research program, not a proof claim

This document gives the current Integer Admissibility (IA) orientation after
the canonical AB-rooted isolation results. The old fixed proof sequence is no
longer governing. This revision sharpens the existing obstruction-first
program into a theorem ladder; it is a refinement rather than a new program
reset, and the architecture remains revisable until a credible uniform
obstruction is proved.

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
\text{cycle-domain algebraic theorem}
\Longrightarrow
\text{IA closure}.
```

Computation generates exact, neutral evidence.  It does not select the proof
program, interpret research priorities, or justify expanding a row range by
itself.

## 2. Cycle-Facing Import Package

The current problem begins on a far stronger domain than an arbitrary
positive-denominator row.  A hypothetical least-period nontrivial positive
integer cycle satisfies

```math
\boxed{
\begin{aligned}
&D=2^n-3^u>0,
\qquad [w]\text{ primitive},
\\
&u>1.375\times10^{11},
\qquad m(w)\ge2^{71},
\\
&0<n-u\log_2 3\le\frac{n-u}{2^{71}},
\\
&\sum_{j:N_j\text{ odd}}
\log_2\left(1+\frac1{3N_j}\right)
=\log_2\left(1+\frac{D}{3^u}\right).
\end{aligned}}
```

The odd-count bound is Hercher's imported result conditional on Barina's
verification through $2^{71}$; the minimum-coordinate bound follows directly
from that verified basin.  The last identity is the proved torus closure
equation.

The primary basin target is therefore the available one:

```math
X_{\mathrm{IA}}=X_{\mathrm{known}}=2^{71}.
```

A smaller cutoff would be a stronger theorem but is not imposed as a research
requirement. Likewise, there is no preset onset near $10^3$–$10^4$. The desired
uniform theorem should be stated directly on $u>1.375\times10^{11}$. A new
finite certificate is needed only if its natural onset lies above that
imported threshold.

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
\gamma_t=a_t+L_t-L_{t+1}.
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

The zero bridge is no longer part of that missing theorem.  Its one-positions
are $\lfloor tn/u\rfloor$. Knight excludes the coprime upper-Christoffel case,
and the non-coprime mechanical necklace is imprimitive. Thus F7 excludes
$L=0$ for a least-period nontrivial cycle independently of the unfinished ABC
parent-anchor proof.

## 5. Principal Theorem Target — Total Basin Loss

The canonical root is the correct arithmetic coordinate, but basin exclusion
uses the minimum over all rotations.  Put

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\qquad
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
=F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma])\ge0.
```

The proved exact decomposition is

```math
\boxed{
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
}
```

For any finite certified basin cutoff $X$, a hypothetical cycle outside that
basin obeys the governing wall

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
+\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
\le D\left(m_A-X\right).
}
```

The available numerical instantiation is $X=X_{\mathrm{known}}=2^{71}$, but
the response mechanism should be derived with $X$ symbolic. Its value belongs
in the final finite closure certificate, not in the Green or clearance
identity.

The final target is to contradict this inequality for every nonzero legal
primitive bridge satisfying the canonical rooted residue. That final target
is deliberately split into an actionable theorem ladder:

1. **Wall A — Rank-zero closure.** Proved as F7.
2. **Wall B — Universal first-defect and contact-cut pinning.** R16–R19 prove
   exact valuation, arithmetic-band and first-loss-cylinder pinning, plus the
   exact prefix-completion residual and support reduction at an early return.
3. **Wall C — Singleton total response.** Compute the complete rotated
   numerator profile of $L=e_p$ and seek a repointed Green sign, empty
   clearance, or rigid equality classification.
4. **Wall D — Rank propagation.** Extend the same response to one interval and
   two laminar tokens; prove positive superposition with controlled overlap or
   classify the genuinely new cancellation.
5. **Wall E — Generalized contact clearance.** If the boundary-source
   mechanism persists, use a long mechanical contact to define an excluding
   clearance cell for the response-rigid residual family.
6. **Wall F — Two-front meeting and total basin wall.** On the same singleton
   or proved bounded-rank family, identify the Layer-2-style clearance gate
   with the quarter/modular arithmetic progression, cylinder, or residual
   scalar and prove their intersection empty. Then force some coordinate below
   the symbolic finite cutoff $X$.

### 5.1 Two Active Fronts And Their Common Interface

The singleton and bounded-rank program should be worked from two ends in
parallel.

| Front | Primary output | Theorem role |
|---|---|---|
| **Archimedean response / clearance** | An exact cyclic Green response, repointed minimum, and real or integer clearance gate for the candidate entrance. | Prove an excluding sign, or classify the near-zero response into a rigid contact/equality family. |
| **Quarter / modular integer supply** | A pinned loss progression, binary/ternary cylinder image, carry condition, or scalar residual such as $K_B$ or $\Xi(U,V)$. | Describe exactly which integer entrances can realize the same singleton or bounded-rank bridge. |

The intended meeting theorem is an exact empty intersection:

```math
\boxed{
\text{Archimedean clearance gate}
\;\cap\;
\text{arithmetic supply set}
=\varnothing.
}
```

Equivalently, seek a common scalar identity that evaluates a generalized
clearance numerator at the entrance selected by the pinned loss, $K_B$, or
$\Xi(U,V)$ and forces the wrong sign. This is stronger than accumulating two
apparently selective tests. Divisibility, carry, cylinder, and Smith-normal-
form descriptions may encode the same lattice obstruction and must not be
multiplied as independent evidence.

Layer 2 supplies the proof model for the first front. In its established
parent-anchor channel, word perturbations become finite forcing sources, the
cyclic Green kernel transports those sources to the comparison phase, and
repointing accounts for movement of the candidate minimum. The resulting
clearance functional either closes an integer entrance gate by sign or forces
contact and endpoint-root rigidity. The existing conclusion is not imported
globally: it is tied to the AB-derived parent, selected phase, and stated row
and low-entry hypotheses, and the canonical merged proof retains named debts.

For a singleton bridge $L=e_p$, only two adjacent gap boundaries change. R34
now gives its exact complete cyclic response:

```math
M_{u,z}-\rho_{\min}([e_p])=\max_{i\ne p}C_i^{(p)},
\qquad
\Delta_{\mathrm{rot}}(e_p)
=\max_{i\ne p}C_i^{(p)}-\frac{\omega_p}{2}.
```

R35 identifies the same object as one positive point source after diagonal
gauge conjugation, and R36 shows that its relative floor loss is only
$O(1/u)$ near criticality. Thus the response front supplies an exact narrow
coordinate range but cannot by itself force a fixed finite-basin entry. The
integer-supply front must constrain the same $(n,u,p)$ through R16–R33 and the
justified quarter contact. Progress occurs when those arithmetic coordinates
are identified with the actual minimizing Green coordinate.

Knight's reversal argument supplies the decisive singleton arithmetic filter,
not a stability margin. R38 reduces its coprime condition to

```math
\gamma^{\delta+1}-\gamma+1\equiv0\pmod D,
\qquad
1\le\delta<z.
```

R42–R45 now close the entire singleton family, conditional on Barina's
verified basin. R42 excludes noncoprime rows by an exact geometric cofactor.
R43's dual coprime resultants, the explicit two-log denominator bound CC-R11,
and CB-R8 give complete coprime exclusion with asymptotic onset $n=3423$ and
finite coverage below it. The intrinsic two-arc cylinder and singleton argmax
classification are no longer closure debts. The next sparse gate is rank two:
one interval or two laminar sources under R35's exact superposition.

Candidate cooperating mechanisms include:

- primitivity and cyclic closure;
- the laminar legality of interval tokens;
- exact residue compatibility;
- equivalent carry or closure-gap representations;
- canonical-root constraints;
- root competition;
- repeated-factor descent;
- valuations or semigroup gaps in sparse loss families.

Residue, Smith-normal-form, and carry descriptions may be different
coordinates on the same obstruction.  They must not be counted as independent
filters without a proof of additional restriction.

R16 proves the universal valuation theorem. For first positive bridge phase
$p$, put

```math
e=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

Then

```math
v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)=e
```

for every nonzero legal maximum-rooted bridge, without a sparse-family
hypothesis. Writing $r_{u,z}=2r_0$ and
$\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}$, R17 gives

```math
j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e}
```

when $e\ge1$, excludes $p=1$ in the IA AB strip, and gives the equivalent
first-loss-cylinder congruence

```math
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
```

The large modulus does not imply that its least nonnegative band
representative is large. The next arithmetic debt is the representative and
odd cofactor: apply the existing singleton, interval, and rank-two syndromes,
then study the pinned representative along continued-fraction or determinant
rays. Canonical rank-one optimality remains optional unless family exhaustion
needs it.

## 6. Route To Uniformity

A successful finite obstruction pattern must become a theorem on the imported
large-$u$ cycle domain.  The preferred parameterization is by continued-
fraction convergents, semiconvergents, and determinant rays, using recurrences
for

```math
D_k,
\qquad M_k,
\qquad \omega_{p,k},
\qquad W_k[p,q),
```

and for their sparse syndromes and R17 pinned representatives modulo
$2^aD_k$. The desired form is

```math
\text{sparse syndrome nonattainment for every }k\ge k_0,
```

with only the finitely many initial ray parameters checked exactly.

Only if the resulting theorem begins above $u=1.375\times10^{11}$ should
computation define a new finite certificate for the intervening domain. Such
a certificate must specify:

- its complete row and word-family domain;
- the exact obstruction predicate being certified;
- the relation between the finite predicate and the uniform theorem;
- a standalone checker;
- streamed records, progress, metadata, and failure witnesses;
- one factual summary linked to raw outputs and logs.

Increasing a search limit without a theorem-defined remainder is not progress.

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

F8 now supplies an aligned interface at the canonical bridge root. For every
fixed linear cap, sufficiently large integer-cycle candidates have canonical
root residue below $2^B$ and hence a zero-address tail there. If
$3B+C<n$, in particular for a fixed cap fraction below $1/3$ and suitably
short terminal deficit, the suffix entrance is pinned to its unique integer
residue. No transport from the minimum-coordinate root is required.

The low-entry onset is now explicit: the Rhin two-logarithm import and
$u<n/\log_2 3$ give $m_A<0.211n^{14.3}$. Canonical lift-zero holds from
$n=91$, and the quarter-cap interface holds from $n=505$.
The remaining debt is downstream: prove that the pinned suffix obstructs the
residual contact family. For late first loss $e\ge B$, F8 and R17 pin or
exclude the starting integer. For an early return to $L=0$, the pinned suffix entrance must also
satisfy the exact prefix and suffix affine equations. The resulting target is
a prefix–bulk–suffix wall rather than an isolated low-entry module.
Selector cells should be used only after that family interface is established.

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

The canonical ABC parent-anchor proof is not complete. Layer 0 and Layer 1 may
be cited in their proved scopes, and individual proved Layer 2 identities may
be imported directly. Its final contradiction remains conditional.

This no longer leaves the zero bridge open for IA: F7 independently excludes
the AB mechanical necklace using Knight plus least-period primitivity. ABC
remains valuable only as an obstruction module for a residual family imported
into its hypotheses.

Later Layer 2 results and the proof-sequence extraction present proofs of
Lemma N and Lemma P.  The canonical merged proof still lists N.a, N.b, and P.a
as open.  Until those later arguments are integrated and their hypotheses and
conventions audited in the merged proof, their reconciled status is:

> Claimed proved in later extraction; canonical integration audit pending.

LB, B0, and TC remain open or conditional.  General cycle-to-parent-anchor
coverage I01 is open globally and is not needed merely to state the narrow
hypothesis that the AB word itself is a cycle word.  Cite F7 and Knight for
unconditional zero-bridge exclusion; do not cite the unfinished canonical ABC
proof as its source.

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

### Compute-scope gate

Computation is primarily a tractable structural instrument: discover a basic
principle, falsify a proposed identity, validate a recurrence, or check the
finite domain left by a theorem. It is not a default attempt to approach the
enormous cycle-facing row frontier.

Before any run, record:

1. one theorem-local predicate or certificate being tested;
2. the smallest row domain capable of deciding that question;
3. a rough tractability judgment at the intended scale; and
4. any known need for compression, sampling, or a smaller diagnostic panel.

Formal complexity analysis is not required from a theory proposal. During
implementation, Codex must check the actual representation and resource scale,
then narrow, sample, or redesign the run if the requested domain is not
practical while preserving the stated structural question.

Do not build a composite survivor funnel by stacking several open obstruction
modules, and do not request exact hot-row numerators, cylinder states, word
enumerations, or factor frontiers whose cost grows with the astronomical row
length. Such a run cannot close the missing interfaces and usually cannot
finish. A large-row computation is admissible only when a credibly compressed
representation or derived certificate makes its cost depend on a small state,
recurrence depth, or theorem-defined finite domain; Codex validates that
tractability before launch. Large-row samples never substitute for a
row-uniform obstruction theorem.

## 10. Immediate Work Order

1. Treat the legal singleton bridge $L=e_p$ as the decisive first research
   gate. Derive its complete rotated numerator profile and an exact uniform
   formula for $\Delta_{\mathrm{rot}}(e_p)$.
2. Repoint that one-source response from the AB trough to the candidate
   minimum and seek a Layer-2-style sign, empty-clearance, or rigid equality
   theorem. Import no existing parent-anchor conclusion beyond its proved
   hypotheses.
3. Test propagation, not repetition: extend the same response identity to one
   interval and two laminar tokens, and determine whether positivity survives
   superposition with a controlled overlap term.
4. Apply R32 as a row-level router into these exact support-one and support-two
   families. Use the symbolic finite basin parameter $X$ in theorem design;
   instantiate $X=X_{\mathrm{known}}$ only for a final numerical corollary.
5. If a stable response mechanism exists, generalize contact-to-clearance from
   the two boundary sources of a long mechanical interval.
6. Pursue the quarter-cut scalar tuple
   $(\Xi,K_B,v_2(K_B),p,4K_B/3^{k-1})$, R33, carry, and cylinder machinery as a
   parallel integer-supply front on the same declared singleton or bounded-rank
   families. Seek an exact identity with the response/clearance scalar; do not
   resume broad neighboring modular search.
7. Build an intercept-aware Ostrowski/return-word recurrence only if the
   response theorem leaves a deterministic quarter-factor family.
8. Extract any numerical onset or finite certificate only after the uniform
   obstruction is explicit.

This singleton-first order is a diagnostic for the AB program, not a proved
closure theorem. If the exact one-source response yields a sign or rigidity
mechanism that propagates to bounded rank, AB remains plausible as a global
coordinate system. If singleton exclusion remains row-specific modular
arithmetic, or successive ranks require unrelated obstructions, AB should be
treated as an extremal and finite-bound coordinate rather than the main proof
engine. The preserved synthesis is
[`snapshots/ia-singleton-green-reorientation-2026-07-15.md`](./snapshots/ia-singleton-green-reorientation-2026-07-15.md).

The earlier quarter implementation included a bounded ordered-Christoffel
excursion through R28–R31. It tracks the signed monomial
$\Omega(U,V)=\pm2^\alpha3^\beta$ and tests favorable-node coverage using only
grammar metadata. R30 and the completed audit close this neighboring
standard-pair version: $\beta=u(U_{\mathrm L})-1$ makes valuation domination
incompatible with the required size orientation. R31 confines the standard
orientation's residual to one ternary digit but leaves two possible signs.
No further neighboring-pair modular search is scheduled. It is the bounded
route's compact failure classification and boundary datum.

R32 remains the row-specific support router and R33 remains an explicit
divisibility filter. The quarter-cut scalar pipeline is a parallel front, but
its ceiling/contact and clearance interfaces are open theorem debts, not
assumed identifications.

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
- Apply the compute-scope gate before combining modules or naming a row
  frontier as a compute target.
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

- [`../cycle-bounds/cycle-bounds-results.md`](../cycle-bounds/cycle-bounds-results.md)
  — canonical rational-cycle, cyclic lattice, and finite cycle-bound results.
- [`constrained-rho-families/constrained-rho-families-results.md`](./constrained-rho-families/constrained-rho-families-results.md)
  — canonical foundations F1–F8, proved constrained-$\rho$ results R1–R26 and
  R28–R47, deferred proposed R27, and certified computations.
- [`../ab-minimax/ab-minimax-results.md`](../ab-minimax/ab-minimax-results.md) —
  canonical AB minimax results; the expanded proof remains in
  [`ab-minimax-proof.md`](../ab-minimax/ab-minimax-proof.md).
- [`ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md`](./ab-mechanical-obstruction-proof/ab-obstruction-proof-full.md)
  — controlling canonical merged AB proof status.
- [`abc/layer2/abc-layer2-results.md`](./abc/layer2/abc-layer2-results.md) —
  detailed Layer 2 results and later N/P claims.
- [`closure-gap-results.md`](./closure-gap-results.md) — exact residue, carry,
  and closure-gap results.
- [`../theory-result-index.md`](../theory-result-index.md) — repository result
  status index.

### Work ledgers, snapshots, and archived provenance

- [`constrained-rho-families/constrained-rho-families-work-03.md`](./constrained-rho-families/constrained-rho-families-work-03.md)
  — active append-only singleton-dipole and boundary-source ledger.
- [`constrained-rho-families/constrained-rho-families-work-02.md`](./constrained-rho-families/constrained-rho-families-work-02.md)
  — closed continuation ledger, Entries 25–29.
- [`constrained-rho-families/constrained-rho-families-work.md`](./constrained-rho-families/constrained-rho-families-work.md)
  — prior append-only ledger, Entries 1–24.
- [`snapshots/ia-ab-isolation-synthesis-2026-07-14.md`](./snapshots/ia-ab-isolation-synthesis-2026-07-14.md)
  — immutable dated synthesis.
- [`archive/cycle-bridge-work-2026-07-15.md`](./archive/cycle-bridge-work-2026-07-15.md)
  — completed historical scope-and-coverage ledger; its live conclusions are
  maintained in this directions file and the debt matrix.
- [`../rho-local-ladder/rho-local-ladder-results-v3.md`](../rho-local-ladder/rho-local-ladder-results-v3.md)
  — RLL result library and open scope.
