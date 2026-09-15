# Integer Admissibility Directions 16.5 — Phase-Minimal Structure

Date: 2026-09-11. Status: active, user-adopted successor within Direction 16.

[Adoption record](../snapshots/ia-phase-minimality-2026-09-11.md).
[16.4](ia-directions-16.4.md) is superseded and frozen without rewriting its
historical header. This adopts a new theory emphasis, not a closure claim.
This file is the canonical source for the round's direction, branch dispositions and scope;
the task prompt selects only the first requested deliverable.
Editorial/source-coverage audit: 2026-09-11; no change of architecture.
The theory reading stack is [Packet 14](../state-packets/current/ia-state-packet-14.md),
[Delta 02](../state-packets/current/ia-state-delta-14-02.md) and the additive
[Delta 03](../state-packets/current/ia-state-delta-14-03.md).
[Compute selection](../compute-directions/README.md): no active new companion
or queued run; CDIR-18 remains frozen history.

## 1. Global Object And Next Question

For the canonical legal bridge domain, retain

```math
n=u+z,\quad 0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,
\qquad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

Legal bridges satisfy $L_0=L_u=0$, $L_t\ge0$ and
$L_{t+1}\le L_t+a_t$, where
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$.
They reconstruct $g_t=a_t+L_t-L_{t+1}$ and
$w(L)=\prod_t10^{g_t}$; $I(L)$ is the corresponding semigroup-gap ideal.
For raw residue $a$, use Delta 03's inclusion-minimal phase representatives:

```math
\operatorname{MinPhase}_a
=\{L\in\mathcal L_{u,z}:[\rho(w(L))]_D=a,\
\nexists K\in\mathcal L_{u,z}:K<L,\ [\rho(w(K))]_D=a\},\qquad
\mathcal Z_{u,z}=\varnothing
\iff\operatorname{MinPhase}_0=\varnothing.
```

Here $K<L$ means coordinatewise containment with strict inequality somewhere,
not minimum cardinality. Every occupied phase has such representatives;
arbitrary phase fibers need not be lattices. Uniform strict descent from
every hypothetical zero is already equivalent to exclusion by finite
minimality; it is not an intermediate lemma. Occupied-phase minimal
representatives are essential controls for any proposed generic restriction.

**First question:** does minimality within a phase fiber force a further,
uniform structural restriction? Seek a theorem about its legal geometry or
admissible removals, not merely the restatement that no neutral removal exists.
Nested coarea levels, directional boundary, support, height, correlated cell
mass and integral response are possible instruments, not a prescribed proof.

This begins on the full legal domain rather than a selected TRA family.
It removes that particular family-selection debt, not the need to prove
every additional hypothesis for hypothetical zeros. A general restriction
may suffice if its terminal class is independently zero-excluded; zero need
not be uniquely separated from every other hole.

## 2. Established Leverage And Remaining Gap

- **Global exact interface:** legal bridges form a finite distributive lattice;
  $\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K))$ for $K\le L$.
  Phase-neutral legal removal is equivalent to an integral dyadic response
  (RR-R2/R8). RR-R4–R7 give composition, positive averaging, state reversal
  and laminar removal identities. RR-R9–R12 give exact precision transcripts
  and correlated cell-mass certificates: different coordinates can improve
  a coarse root box but encode the same pointwise full-$D$ obstruction.
  None forces a proper neutral removal.
- **Coarea:** $\rho_{\rm mech}-\rho(w(L))$ is the exact weighted sum over
  nested height levels. Temporal-to-Knight conversion permutes both levels
  and weights. This is the existing endpoint target, not a second obstruction.
- **Cycle-facing severity:** the support/bottom floors $1867/934$ and
  asymptotic Knight plateau floor
  $(\sqrt{\log_2 3}-o(1))\sqrt u$ retain their hypothetical nontrivial
  coprime positive-cycle hypotheses. They are not universal bounds on all
  occupied-phase minimal representatives.
- **Recent theory boundaries:** TRA-S97 loses interior numerator information
  at fixed channel endpoints, but all indexed adjacent lengths reconstruct
  $L$. TRA-S90–S96 supply negative-history and renewal restrictions;
  actual realization, terminal control and complete-history hypotheses remain
  essential. Neither chain exhausts scalar or segment methods.
- **Finite calibration:** the latest row-22 policy advantages disappear after
  strengthening scalar controls by power-of-two capture. Earlier segment
  panels have low-score mechanical survivors. These are scoped supporting
  outcomes, not statistical zero indistinguishability or an asymptotic
  dominance theorem. See [TRA work 02](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md),
  Entries 21–26.

**Finite calibration supplied to the round.** For each cyclic binary
necklace $w$ of length $n$, weight $u$, let $M(w)$ be the maximum of
$\operatorname{DistinctScore}(N,U)$ (Delta 03 §5) over all cyclic segments
with $1\le N\le n$, where $U$ is the segment weight. The completed
[segment audit](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md#entry-18-complete-segment-allowance-audit)
covered all $9690$ necklaces at $(21,13)$ and all $22610$ at $(22,13)$:

```math
\min_w M(w)=52/27\quad\text{and}\quad28/15,
```

respectively, with the mechanical necklace the unique minimizer in each
row. These are finite composition observations, not actual negative
realizations, zero-fiber samples, or a computation of phase-minimality.
The same score on another retained population requires its own domain;
these data do not transfer membership or terminal bounds.

OAC-R21's failed exposed-bottom reduction is ambient, not an actual-zero
counterexample; it does not mandate global compensation. Knight plateau
count is not height-weighted boundary variation. Raw numerator residue and
normalized $E_D$ labels differ, although equality fibers and zero fibers agree.

The [reviewed proposal](ia-phase-coarea-proposal.md) supplies context.
The new emphasis narrows its first intermediate task; it does not assert
that phase–coarea incompatibility or neutral descent is already closer
than the original exclusion problem.

## 3. Outcome Tree: Minimality First

Expected adverse case: large, geometrically complicated phase-minimal
representatives survive; a coarse statistic or restricted move class misses
the full determinant relation. Preserve that case before designing a larger
census. The following nodes govern this theory evaluation.

| Node/discriminator | Durable payload | Successor or terminal conclusion |
|---|---|---|
| **M0:** proposed restriction is exactly minimality or endpoint decoding | Equivalence/decoder and exact retained information | Terminal: no additional restriction from that formulation. M1 asks for a quantitative or geometric consequence on the same minimal class. |
| **M1:** uniform nontrivial restriction on phase-minimal ideals | Theorem, row/phase hypotheses, equality cases and effective parameters | M2 compares its permitted class with independently proved zero-necessary conditions. |
| **M1:** a candidate bound fails on large complex minimal representatives | Verified counterfamily, minimality certificate and violated bound; retain phase dependence | M1R: determine which explicit phase or boundary hypothesis the family violates; absent such a distinction, terminal refutation of that bound, not all geometry. |
| **M1:** only bounded-rule irreducibility is certified | Exhausted rule class and admissible removals omitted from it | M1R asks whether legal composition of those omitted moves enlarges the certified class; otherwise terminal restricted-rule boundary, not full phase-minimality. |
| **M1:** conditional derivation without a proof or counterfamily | Exact missing lemma, retained hypotheses and unresolved parameters | M1R tests that lemma on the same declared class; retain only the conditional statement until discharged. |
| **M1:** finite trend only or full minimality test unaffordable | Exact domain, certificates available, worst survivor and missing comparison | M1R exports the precise bound/conjecture or an analytic certificate for absence of all neutral removals; no uniform conclusion from a sample. |
| **M1R:** stronger hypothesis merely selects a special family | Exact inclusion required and a surviving free parameter | C: prove zero-witness coverage; without it retain only the conditional family theorem. |
| **M2:** structural restriction conflicts with a proved zero-necessary condition | Both implications, common hypotheses and complete terminal cases | V: audit generic cycle-facing transfer. |
| **M2:** restrictions coexist, or phase dependence remains unconstrained | Surviving symbolic conditions and exact unresolved compatibility | N: attempt a legal neutral move on this surviving class using the retained source intersection; otherwise terminal insufficiency of this particular restriction pair. |
| **N:** strict same-phase legal descendant forced for every nonterminal candidate | Legal/integral map, decreasing rank, stated terminal class | M2 on the terminal class; C if the move's hypotheses cover only a subclass. |
| **N:** no move in the declared class, or integrality/legality fails | Exact failed condition and preserved candidate; distinguish actual from formal | Terminal boundary for that rule; M1R may use its certified irreducibility as a structural hypothesis. |
| **Any:** zero-dependent population empty or matched targets supply no bridges | Exact empty domain and target labels | Terminal calibration failure. M1 uses occupied-phase minimal elements or a target-indexed analytic predicate; no zero classifier is fitted. |
| **Any:** apparent zero witness or inconsistent identity | Full legal word, exact numerator/divisibility and competing identities | Independent arithmetic audit before any downstream claim. |

If N is applied to an asserted phase-minimal representative, one forced
proper same-phase descendant is already a contradiction. Iterated descent
with terminal cases instead concerns a larger, not-yet-minimized candidate
class; its decreasing rank and coverage must be explicit.

A law need not compress the entire bridge to be useful. Reconstruction defeats
a claimed *lossy method* only; it does not prohibit an analytic theorem about
the full geometry. Complexity, parameter growth and runtime are not interchangeable.

## 4. All Other Fronts Remain Open

The first request evaluates one uniform structural lemma, or an explicit
counterexample/family delimiting a stated candidate. The answer should give
row, phase and move-class quantifiers, a proof or exact proof debt, and its
M-tree disposition. A different abstraction is welcome when it adds a
precise consequence beyond the phase equation. Mark proved, conditional
and conjectural claims separately. Near-worst-case resistance is a
falsifiable expectation, not a required answer.

M is the next requested theory round, not a monopoly on future work.

| Front | Retained question and productive branch |
|---|---|
| **J — Joint admissibility/scale** | Couple canonical headroom, integer progressions, component windows and state genealogy. Uniform empty intersection gives a family theorem then C; an admitted hard baseline goes to G. Finite empties export the first-lift-versus-cap inequality, not a larger census by default. |
| **G — Scalable repair/method limits** | Test complete affordable head images, growing carries and small escapes on an admitted baseline. A correction needs a uniform admission theorem; complete failure gives a scoped rule/budget boundary. Selected-head or forbidden-tail failure does not reject the original baseline. |
| **C — Certificates/coverage** | Prove unavoidable sound rejecting classes and permitted selection policies. Retain every answer's accumulated transcript. Alias, non-firing, nonproper or reconstructive answers export an exact adversary and the missing observable; partition feasibility is not tree implementability. |
| **Z — Zero-selectivity/holes** | Prove zero membership in an excluded class, target-sensitive phase restrictions or a scoped symmetry obstruction. Failure preserves the first unproved inclusion; other excluded targets need not be separated from zero. |
| **S — Severity/capacity** | Support, bottom spectrum, height, coarea, path covers and correlated genealogy remain available. A uniform bound goes to Z/M2; an adversarial capacity family delimits that bound. Scarcity alone does not reject one fiber. |
| **N — Typed neutral descent** | Retain recurrence, relative response and compensated legal removal. Repeated labels, multiplicity, incoming moves and other holes do not by themselves give a strict legal zero descendant. |
| **Independent coordination** | Two components, cross-root alignment, multiseams and relative response must beat the strongest licensed scalar/marginal baseline or establish their precise absorption. |
| **Legal/global arithmetic** | Legal-cover/RLL, split covers, containment, target-sensitive Fourier/semigroup methods and global arithmetic remain open. Every surrogate needs a typed transfer; failure gives the exact missing connector. |
| **Typed scope** | Proper-factor carry is conditional on composite structure. Prime determinants remain allowed in generic exclusion. Signed and noncoprime extensions keep separate hypotheses; auxiliary signed dynamics need a positive-domain transfer. |

Prior completed local programs remain evidence, not an automatic run queue.
The [TRA results](../shared-research/tractable-row-atlas/results/tra-sync-results.md),
[RR results](../descent-completion/relative-response/results/relative-response-results.md),
[OAC results](../descent-completion/order-apery-carry/results/order-apery-carry-results.md)
and Packet 14's indexed sources retain their full proved scope.

**V — Full-scale transfer.** Audit full-$D$ phase, canonical legality, prime
as well as composite rows, and the actual cycle window. In the retained
Layer-0 corner,
$0<n-u\log_2 3\le z/2^{71}$ and
$2^{71}\le x_{\min}\le\lfloor m_{\rm mech}(n,u)\rfloor$.
The orbit minimum $x_{\min}$ is not automatically the canonical root state.
A failed transfer preserves the conditional theorem and names the missing
implication; it does not establish generic exclusion or universal intractability.
No infinite prime supply is assumed.

## 5. Theory-To-Compute Gate

The [fresh-context request](../shared-research/tractable-row-atlas/prompts/2026-09-11-TRA-phase-minimality.md)
asks first for a structural lemma or a precise counterfamily. It is theory-only.
Computation becomes useful once the claim specifies a row domain, phase
quantifier, minimality certificate and falsifying predicate. Then prepare an
owner-local program with M1/M1R/M2 dispositions, occupied controls, matched
holes when meaningful, prime/composite cases and a reconstruction audit.

Start with tractable exact rows; $n\sim10^2$–$10^3$ remains a discovery scale
when certificates make it affordable, not a demand for full enumeration.
Distinguish minimality in the full fiber from minimality in a sampled subset.
A sampled survivor is not a certified minimal element. Efficient analytic
certificates and uniform families can be more useful than a larger row census.

[Heuristics](../reference/ia-structural-heuristics.md) guide pre-run forecasts.
Near-worst structure is an expectation, worst-case coverage a proof obligation.
No new probe, new empirical result or unrestricted method limit is claimed here.
