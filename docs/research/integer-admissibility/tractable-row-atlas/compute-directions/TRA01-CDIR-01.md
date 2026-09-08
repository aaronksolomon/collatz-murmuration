# TRA01-CDIR-01 — Adversarial Tractable-Row Census

Date: 2026-09-06

Status: frozen; superseded by [TRA02-CDIR-02](./TRA02-CDIR-02.md). Initial `TRA-C0/C1` census and small
`TRA-C3` family games completed. Scope, outcomes and remaining gates are
recorded in [work entries 2--5](../tractable-row-atlas-work.md#entry-2-static-census-and-acceptance-replay).

Governing local direction:
[`TRA-01`](../directions/tra-directions-01.md).

Theorem basis:
[endpoint-image results](../../endpoint-image-tractability/endpoint-image-results.md),
[target-fiber results](../../target-fiber-testing/target-fiber-testing-results.md),
[root-word zero results](../../root-word-zero-exclusion/root-word-zero-exclusion-results.md),
[cross-row results](../../cross-row-structure/cross-row-structure-results.md),
and
[RLL results](../../../rho-local-ladder/rho-local-ladder-results-v3.md).

## 1. Structural Question

Determine, on the largest exactly manageable small-row domain, how every
target class interacts with absolute mass lifts, legal transitions, cyclic
roots, adaptive rejection, and three-root state synchronization.  The
adversarial hypotheses are:

```math
\boxed{
\begin{aligned}
&\text{zero is aliased with nonzero holes under most proper local data},\\
&\text{the three-root system survives until full-lap reconstruction},\\
&\text{and exact dynamic completion becomes output-limited well below }n=100.
\end{aligned}}
\tag{TRA-CD01.1}
```

Each of these outcomes must produce a useful certificate rather than a null
report.  The companion also admits an unexpected proper separator or generic
hole law.

### Branch-completeness audit

- Immediate zero/nonzero aliasing preserves the smallest complete alias and
  advances to transition and certificate comparisons.
- Immediate three-root survival preserves its free absolute phase and enters
  a scalable counterfamily search.
- No eligible triple or no policy attrition is a typed non-firing outcome.
- Rejection only at a decoded phase, singleton carrier, full word, or closing
  edge is a reconstruction outcome.
- Exhaustive output failure preserves exact lower layers, a rigorous output
  bound, and a sampled-only upper tier.
- Any disagreement among word, necklace, bridge, ideal, mass, and endpoint
  representations invalidates downstream interpretation.

## 2. Coordinate And Record Types

For every row, use the exact context of (TRA-D01.4)--(TRA-D01.8).  A row
record contains

```math
(n,u,z,D),\quad
\operatorname{status}_{\mathrm{prime}}(D),\quad
|P_{u,z}|,\quad
|J(P_{u,z})|=\frac1n\binom nu,\quad
W_{u,z},\quad
t_D(0),\quad
d_2(D),
\tag{TRA-CD01.2}
```

all applicable theorem gates, and independent cost estimates for target,
rooted-orbit, Hasse-edge, RLL, policy-state, and triple-state enumeration.

Define the local descriptive target label

```math
\operatorname{FlatTarget}_D(t):=[1+\kappa_Dt]_D.
```

An exact target record contains

```math
\left(
t,
\operatorname{FlatTarget}_D(t),
Q_{u,z}(t),
\operatorname{LiftOcc}_{u,z}(t;\cdot),
E_D^{-1}(\operatorname{FlatTarget}_D(t))
\right),
\tag{TRA-CD01.3}
```

its target class, zero mark, nearest attained masses, collision lags, exact
cut-index profile, and links to occupied-ideal marks.  Large consecutive
target classes are stored as exact runs with exceptions rather than expanded
to one row per residue when that is the smaller lossless representation.

An occupied ideal record retains its exact legal ideal, mass, endpoint, rank,
boundary antichains, and every declared structural mark.  A transition record
retains source and destination identifiers, the legal move, exact mass and
phase increment, lift carry, coordinate system, and root transport.

A three-root audit record retains the hidden replay witness

```math
([w],r_1,r_2,r_3),\quad
(B_i,\ell_i,v_i)_{i=1}^3,\quad
\operatorname{ctype}_D(w^{(r_i)}),\quad
(g_1,g_2),
\tag{TRA-CD01.4}
```

every candidate state tuple at `G1`--`G3`, the spanning tree, carrier
ambiguity, remaining free modes, the omitted-edge residual, and the first
unsatisfied core.  The full $[w]$ and arc words $B_i$ are never automatically
part of an observable carrier transcript.  The symbolic preflight must define
that transcript separately and audit the number of compatible hidden
necklaces and endpoint phases.  Quotient, residue, state, slack, and phase
variables must be separately typed.

## 3. Domain Policy

The concrete preregistration, not this companion, fixes exact panels, caps,
sample sizes, seeds, commands, schemas, resource ceilings, and launch names.
It must implement the following outcome-independent tiers:

1. **row registry:** every positive coprime row with $n\le100$, with no
   legal-object enumeration required;
2. **complete tier:** every row below preregistered object and edge caps,
   selected without inspecting target outcomes; and
3. **sample tier:** stratified rows outside the exact caps, using uniform legal
   necklace sampling in the primitive coprime domain.

The complete tier must include representatives, when they exist, from

```math
\{D\text{ prime},D\text{ composite}\}
\times
\{W<D,W\approx D,W>D\}
\times
\{\text{zero root-excluded},\text{zero root-allowed}\}.
\tag{TRA-CD01.5}
```

Primality or compositeness must be certified before a row enters either named
stratum; any pending row is reported separately and never pooled.  An empty
cell in (TRA-CD01.5) is reported exactly.  Sampling never adjudicates a
specific target fiber.

## 4. Phase `TRA-C0` — Artifact Reconciliation

Ingest, without blind re-enumeration, the reviewed finite endpoint artifacts
covering all positive coprime rows through $n=28$.  Recompute independent
checksums and small sentinel rows, reconcile target normalization, and build
the `L0`--`L7` completion matrix.

The fixed audit identities are

```math
31\text{ rows},\qquad
4{,}646{,}114\text{ ideals},\qquad
22\text{ root-excluded zeros},\qquad
9\text{ residual zero holes}.
\tag{TRA-CD01.6}
```

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C0E` | counts, maps, and independent sentinels agree | source manifest, hashes, completion matrix | `TRA-C1` |
| `TRA-C0D` | coverage is correct but an upper dynamic layer is absent | exact missing layer-by-row matrix | `TRA-C1`; schedule only absent layers |
| `TRA-C0A` | a representation or normalization disagrees | minimal mismatch and source pair | `TRA-0A`; stop affected rows |
| `TRA-C0B` | a source is incomplete or not reproducible | exact retained subset and missing obligation | preregister the smallest repair only |

## 5. Phase `TRA-C1` — All-Target Lift And Gap Atlas

Start with the hardest complete root-allowed and wrapped rows, but compute all
targets on each selected row.  Do not run a zero-only query.  Determine:

1. all target classes from (TRA-D01.7)--(TRA-D01.8);
2. exact phase runs of root exclusions and residual holes;
3. fiber multiplicity and collision-lag distributions;
4. zero's complete declared profile and every nonzero alias;
5. nearest occupied masses and cut-index boundaries for each hole; and
6. the legal flat-endpoint collision catalog, with one canonical
   representative per necklace.

Rooted $\rho$-collisions among rotations of one necklace are a separately
typed cyclic object and are deferred to `TRA-C4`; they are not cells of a
flat $E_D$ fiber.

The principal comparison is the exact equivalence relation

```math
t\equiv_{\mathcal F}t'
\iff
\mathcal F_{u,z}(t)=\mathcal F_{u,z}(t'),
\tag{TRA-CD01.7}
```

where $\mathcal F$ is each preregistered proper feature set in turn.  Raw
target identity is excluded from $\mathcal F$.

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C1Z` | zero alone occupies its replicated proper-feature class | complete class and closest controls | `TRA-1Z`; `TRA-C2`, `TRA-C3` |
| `TRA-C1A` | zero shares a class with a nonzero residual hole | smallest alias and whole class | `TRA-1A`; `TRA-C2`, `TRA-C3` |
| `TRA-C1G` | nonzero holes form exact repeated families | family partition, runs, extremizers | `TRA-1G`; theory extraction plus `TRA-C2` |
| `TRA-C1R` | separation occurs only when target identity or a decoder is added | earliest decoder and pre-decoder alias | `TRA-1R`; reconstruction audit |
| `TRA-C1N` | required matched-hole or replicated-row controls are absent | exact missing stratum and nearest controls | `TRA-1N`; underpowered, no uniqueness claim |
| `TRA-C1X` | lossless output exceeds the cap | exact completed ranges and representation lower bound | `TRA-1X`; compact DP or `TRA-C5` |
| `TRA-C1V` | mass-to-endpoint fibers fail independent replay | minimal failed target and ideal | invalid computation; stop |

Multiple nonexclusive structural branches may fire; the return reports all of
them. For a pure deterministic target-feature census, `TRA-C1Z` is only a
descriptive candidate: a singleton full target class decodes phase, while
uniqueness conditional on already knowing missingness is not an exclusion
certificate. Independent certificate force is required before a proper
connector claim. `TRA-C0E` (static replay) and `TRA-C0D` (missing upper
layers) are orthogonal flags and may both hold.

## 6. Gate `TRA-T4` — Three-Root Symbolic Preflight

No three-root compute begins until a local proof note or audited derivation
has established:

```math
\rho(w^{(j)})\equiv\rho(w)\pmod D
\iff
\frac{D}{\gcd(D,2^j-3^k)}\mid\rho(w),
\tag{TRA-CD01.8}
```

the algebraically permitted three-root subgroup formula, and the fact that
adding all three `XRS-R39` edges reconstructs the full-lap zero equation.  It
must also:

1. distinguish the `EIS-R22b.1` forced-triple gate from mere observed type
   repetition;
2. define the three critical prefixes, suffixes, and pairwise-distinct state
   universe;
3. separate capped `EIS-R29a` from uncapped `EIS-R29b`, checking
   `EIS-R29b.2` for each type before using the uncapped pair budget and using
   `EIS-R29b.4` only as its sufficient row-level certificate;
4. check `EIS-R23d.2` before replacing a CRT candidate set by one integer;
5. separate the local intrinsic positive window from any cycle-facing lower
   state window;
6. specify a relaxed carrier model containing every true zero case in its
   stated domain;
7. define, for every tree $T$ and tier $h$, an observation transcript
   $\sigma_h(T)$ and compatible hidden carrier set
   $\mathcal C_h(\sigma_h(T))$; and
8. define any tree-selection rule from observable data alone and audit the
   accumulated multi-tree transcript for reconstruction.

A record is proper only while its transcript leaves at least two compatible
full necklaces and at least two compatible full-$D$ endpoint phases.  The
exact full witness may be used for replay but cannot enter the transcript.

Failure to prove sound containment is `TRA-4M`, not authorization to test an
unsound approximation.

## 7. Phase `TRA-C4` — Two-Edge Three-Root Test

For every eligible same-necklace common-critical triple in the complete tier,
construct `G0`--`G3` and test `G3` first while logging survivor counts at all
lower tiers.  Audit every two-edge spanning tree separately.  Add `G4` only
as a labelled reconstructive control.  A tier is called proper only on the
records passing the transcript ambiguity test from `TRA-T4`.

For a geometric triple $\tau$, let $\mathcal S_{G3}(\tau,T)$ be the state
set surviving tree $T$.  The adversarial objective is

```math
\exists\tau\ \forall T,
\qquad
\mathcal S_{G3}(\tau,T)\ne\varnothing,
\tag{TRA-CD01.9}
```

allowing a different surviving tuple for each $T$.  The favorable selector
objective is

```math
\forall\tau\ \exists T,
\qquad
\mathcal S_{G3}(\tau,T)=\varnothing,
\tag{TRA-CD01.10}
```

with a proper transcript and residual carrier ambiguity.  One fixed tuple
surviving every tree would satisfy all three edges and already be in the
reconstructive `G4` intersection.

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C4U` | every eligible triple has a proper empty tree selector at `G1`--`G3` | minimal cores, selected trees, margins, carrier counts | `TRA-4U`; symbolic theorem attempt |
| `TRA-C4P` | survival depends exactly on triple type or arc stratum | full surviving/forbidden taxonomy | `TRA-4P`; targeted theorem or extension |
| `TRA-C4F` | some $\tau$ has a nonempty `G3` state set for every tree, allowing different tuples | one minimal and one maximum-freedom survivor per tree, free phases, closing residuals | `TRA-4F`; scalable survivor search |
| `TRA-C4V` | a complete row satisfying `EIS-R22b.1` has no `G0` triple | minimal necklace/type replay failure and gate proof | theorem or representation validation failure; `TRA-4M` |
| `TRA-C4I` | no `G0` triple occurs without the forced-triple gate, or none is observed under sampled coverage | exact failed gate and coverage type | `TRA-4I`; inapplicable or underpowered |
| `TRA-C4N` | eligible triples exist but no attrition occurs through `G3` | redundancy certificate | `TRA-4N`; close non-firing tier |
| `TRA-C4R` | rejection begins only at `G4` or earlier decoding | earliest decoder and reconstructed object | `TRA-4R`; method boundary |
| `TRA-C4X` | exact carrier or state enumeration exceeds its cap | completed triples, rigorous unresolved count, maximal-freedom frontier | `TRA-4X`; `TRA-0B` and `TRA-C5` |
| `TRA-C4M` | a true-case containment, theorem gate, or coordinate type fails | minimal typed failure | `TRA-4M`; repair before continuation |

Prime-$D$ rows test the zero-only resonance corner when the proper-multiplier
gate holds.  Composite rows with partial resonance are the natural nonzero
same-necklace controls.  Marginal triples assembled from different necklaces
are retained only as relaxation controls and never called same-necklace data.

## 8. Phase `TRA-C2` — Legal-Cover, Cyclic, And RLL Coupling

On the same adversarial rows, construct the exact legal-cover transition
graph and complete rooted-orbit marks.  Import existing FRLL graphs where
their hashes and coordinate maps agree; do not duplicate FRLL ownership.
For a declared ideal-labelled graph $G$, define the all-target neighborhood
filtration

```math
\operatorname{dist}_t(I)
:=\min_{q\in\mathbb Z}|S_+(I)-(t+qD)|,
\qquad
\mathcal N_t^G(r)
:=G[\{I:\operatorname{dist}_t(I)\le r\}].
\tag{TRA-CD01.11}
```

This is defined for holes and occupied targets; it is not fiber-internal
motion of a missing target.  On graph edges measure

```math
\Delta S_+=s_+(g),\qquad
\Delta t=[s_+(g)]_D,\qquad
\Delta q=\frac{S_+(I\cup\{g\})-[t+\Delta t]_D
              -(S_+(I)-t)}{D},
\tag{TRA-CD01.12}
```

with $t=[S_+(I)]_D$, together with the marked filtrations
$\mathcal N_t^G$, comparable and incomparable collision pairs, RLL
reachability, return cocycles, and cyclic critical-type changes.  Any quotient
of this graph must be checked for exact edge lifting.  A target-specific
claim must exclude the raw phase from its reported invariant and pass a
transcript-level decoder audit.

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C2S` | a proper target-neighborhood invariant uniquely marks residual zero across replicated controls | invariant and adversarial audit | `TRA-2S`; symbolic proof |
| `TRA-C2G` | invariant classifies a generic hole or collision family | exact quotient and family | `TRA-2G`; local theorem target |
| `TRA-C2A` | every proper declared mark leaves a zero/nonzero alias | smallest alias and feature entropy | `TRA-2A`; `TRA-C3` |
| `TRA-C2R` | successful separation begins at decoded phase, ideal, word, or endpoint | earliest decoder | `TRA-2R`; method boundary |
| `TRA-C2N` | every proper neighborhood statistic is constant, empty, or insensitive | complete non-firing profile and worst survivor | `TRA-2N`; close statistic class |
| `TRA-C2X` | graph exceeds the cap | exact completed graph, edge-growth bound, worst state | `TRA-2X`; quotient or `TRA-C5` |
| `TRA-C2V` | edge replay or cross-coordinate transport fails | minimal failed edge | invalid computation; stop |

Because the observed zero fibers are empty, no fiber-internal zero transition
is inferred.  Zero is compared as a target query; occupied fibers provide
transition controls.

## 9. Phase `TRA-C3` — Arbitrary-Width Adaptive Game

Partition targets by their exact full `TFT-R21` cut-index profile and solve
one policy problem per exact class.  Record fixed- and moving-pivot values,
worst survivors, policy depth, state merging, and the earliest accumulated
transcript that reconstructs a target phase or exact ideal.

Every abstraction must be observation-conditioned and sound: a child may
eliminate parent aliases, but its represented set must contain every concrete
state compatible with the accumulated transcript.  Test all-marginal policy
feasibility separately from optimal-policy structure.

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C3E` | zero is rejected at the root by `TFT-R6` | exact root certificate and row stratum | `TRA-3E`; baseline only |
| `TRA-C3P` | a root-allowed residual zero has a proper policy while matched residual-hole controls survive | policy, controls, transcript audit | `TRA-3P`; symbolic proof |
| `TRA-C3G` | one policy rejects an exact generic hole class | policy and full class | `TRA-3G`; generic theorem target |
| `TRA-C3A` | zero and a nonzero hole have identical game profiles | exact alias and worst shared survivor | `TRA-3A`; method boundary |
| `TRA-C3R` | rejection first uses singleton or reconstructive information | earliest reconstructing transcript | `TRA-3R`; reconstruction boundary |
| `TRA-C3N` | sound proper policies never reject some query | worst survivor and value certificate | `TRA-3N`; non-firing boundary |
| `TRA-C3X` | adaptive state count exceeds the cap | rigorous bounds and maximum-freedom frontier | `TRA-3X`; compression theory debt |
| `TRA-C3M` | abstraction drops a compatible concrete state | minimal lost state and transcript | invalid abstraction; stop |

## 10. Phase `TRA-C5` — Scale Audit

Build the exact row registry through $n\le100$ and evaluate
only features that survived `TRA-C1`--`TRA-C4`.  For exact low-cost features,
locate their first transitions and counterexamples.  For structural features
requiring legal objects, use complete rows where possible and stratified
uniform necklace samples otherwise.

| Branch | Discriminator | Preserved payload | Route |
|---|---|---|---|
| `TRA-C5T` | an exact formulation survives all declared hard strata | formulation, domain, smallest proof debt | `TRA-5T`; theory proof |
| `TRA-C5L` | exact law stops at a declared gate | maximal domain and first failed row | `TRA-5L`; local theory |
| `TRA-C5F` | exact counterexample occurs | smallest counterexample | `TRA-5F`; revise or close claim |
| `TRA-C5S` | only sampled stability is measurable | estimates, uncertainty, strata | `TRA-5S`; finite evidence only |
| `TRA-C5N` | statistic becomes vacuous or non-firing | sensitivity and worst survivor | `TRA-5N`; close statistic |

No sample absence is treated as a target-fiber observation.  No pooled trend
may conceal prime/composite, wrapped/unwrapped, or root-status differences.

## 11. Witness Preservation And Reporting

Every concrete phase requires a workspace-local preregistration and explicit
user authorization.  Every probe must launch detached, stream progress and
accepted records, flush partial witnesses, and leave an auditable operational
manifest under `working_data/tractable-row-atlas/`.

Preserve for every fired branch:

- the first and extremal witnesses;
- exact domain and completed/remaining counts;
- source and representation hashes;
- the earliest failed constraint or decoder;
- all surviving free modes;
- branch counts, including simultaneous branches; and
- enough state to resume or audit an interrupted run.

The compute return must remain factual: exact mathematical definitions,
domains, statistics, selected cases, and artifact links.  Interpretation and
route selection belong in the work ledger or a requested synthesis.

## 12. Program Boundary

This companion ends when every selected exact row has an `L0`--`L7`
disposition and every expected worst branch has exported its declared
certificate.  A new companion is required to enlarge the exact caps, change
the abstraction class, or pursue a theorem extracted from the atlas.

Nothing here authorizes an IA direction update or claims finite-to-infinite
transport.
