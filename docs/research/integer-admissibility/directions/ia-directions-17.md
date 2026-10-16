# Integer Admissibility Directions 17 — Closure-Thrust Portfolio

Date: 2026-09-15. Status: active, user-adopted program architecture.

**Current selection amendment, 2026-10-09:** neutral-source existence / generic
MCC completion is **inactive and not to be pursued actively**. The
[warning addendum](#7-neutral-source-existence-warning-and-inactive-selection)
overrides earlier selection language for that route; proved mathematics and
other descent/direct-exclusion questions remain available.

Policy clarification: 2026-09-19, user-adopted research-investment and focused
handoff rules. The portfolio, node identities and retained open areas are
unchanged; this clarifies selection within the existing architecture.

[Adoption](../snapshots/ia17-adoption-2026-09-15.md) ·
[Workspace index](../navigation/workspaces.md) ·
[Canonical symbols](../reference/ia-canonical-symbol-glossary.md).

This direction supersedes [16.5](ia-directions-16.5.md), which is frozen at
its existing path with its original historical header. The program now selects
work through three closure thrusts. The completed phase-minimality request is
an input to that portfolio. Every open area in 16.5 is retained in §6; no new
closure or demotion is made by this reconciliation.

## 1. Common object and proof boundary

On the canonical positive coprime legal-bridge domain,

```math
n=u+z,\quad 0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,
\qquad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\}.
```

Here $L_0=L_u=0$, $L_t\ge0$, $L_{t+1}\le L_t+a_t$,
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$,
$g_t=a_t+L_t-L_{t+1}$, and $w(L)=\prod_t10^{g_t}$.
$I(L)$ is the corresponding semigroup-gap ideal. For raw residue $a$,

```math
\operatorname{MinPhase}_a
=\{L\in\mathcal L_{u,z}:[\rho(w(L))]_D=a,\
\nexists K\in\mathcal L_{u,z}:K<L,\ [\rho(w(K))]_D=a\},\qquad
\mathcal Z_{u,z}=\varnothing
\iff\operatorname{MinPhase}_0=\varnothing.
```

$K<L$ means strict coordinatewise containment, not minimum cardinality.
Every occupied phase has minimal representatives; phase fibers need not be
lattices. Raw numerator residues and normalized $E_D$ labels differ, although
their equality fibers and zero fibers agree. A canonical root is not generally
the orbit minimum.

A full-row exclusion needs both a sound rejecting argument and proof that
its domain contains every hypothetical zero. A legal descendant requires
actual integrality, legality, containment and strict progress. Admission,
exposure, rational identities, source-span constraints and finite absence of
counterexamples do not supply those implications. Uniform strict same-phase
descent from every zero is already equivalent to exclusion by finite
minimality; it is not a weaker intermediate lemma.

This common domain does not restrict all research to positive coprime rows.
Signed, noncoprime and sheet-domain streams remain separately typed. Transfer
into the common domain is an additional theorem, not an organizational assumption.

### 1.1 Research investment and the theoretical objective

The objective is structural progress toward unrestricted exclusion/descent,
or a sharp limit on a precisely defined method class. Prioritize the hardest
surviving theoretical obstruction, elegant constructions and reductions, and
adversarial tests of proposed mechanisms. A reusable counterfamily or proved
method limit can be the principal achievement of a round; a positive exclusion
is not required to justify the investment.

**Research investment** includes AI reasoning tokens and repeated theory
requests, human attention, verification and documentation, as well as bounded
numerical probes. The rule applies to selecting an AI theory assignment even
when no numerical computation is proposed.

Finite row exclusions and larger numerical bounds are calibrations of the
theory, not independent program objectives. Use them to falsify a mechanism,
expose a missing hypothesis or extremal structure, compare theoretical strength,
or discharge a named finite obligation in a general argument. Do not commission
successive AI rounds or probes merely to enlarge the excluded range. A finite
certificate can be mathematically valid and worth preserving without becoming
a continuing research priority. A specifically user-commissioned bounding task
is an explicit exception, not a default interpretation of “continue the push.”

Before another research investment, state the general theoretical alternatives
it can distinguish and the preserved structure each outcome contributes:

| Outcome | Required continuation or conclusion |
|---|---|
| A finite specialization succeeds | Identify the exact hypothesis preventing generalization; pursue its structural removal or an adversarial family that explains the barrier. No automatic enlargement of the numerical range. |
| The mechanism is absorbed by existing theory | Preserve the equivalence or sharper baseline, and target the first remaining nonredundant condition. A repackaged bound is not a new mechanism. |
| The test does not fire or the adversary saturates it | Preserve the exact surviving constraints/witness and formulate the next distinguishing lemma, or prove a limit of the declared method class. |
| Stronger observations reconstruct the object | Specify the observation/algorithm class and prove the information requirement. An expensive search does not establish that all analytic simplification requires reconstruction. |

Prefer mathematical reach and explanatory compression over theorem count,
number of excluded examples, or use of the available context/token budget.
These selection rules do not remove finite results from the theory record,
demote retained research areas, or presume that the adversarial outcome is true.

## 2. Portfolio ownership and current selection

Node names below are program routing labels, not mathematical notation or
new identifiers to insert into constituent workspaces. Local directions retain
their own node names. Shared sources have one maintained home and explicit
imports; choosing an owner does not duplicate a proof or retire another use.

| Home | Contract and retained scope | Current bounded interface |
|---|---|---|
| **D — [Descent/completion](../descent-completion/navigation/README.md)** | Legal neutral sources, higher-skip completion, MCC, first-defect arithmetic, typed recurrence, cap return, relative response and zero-specific minimality. | D-SOURCE: distinguish carry admission from attained proper legal neutral sources; D-STRUCT retains additional phase/zero-sensitive structural laws despite the known occupied-phase counterfamilies. |
| **X — [Direct exclusion](../direct-exclusion/navigation/README.md)** | Parent-only support/factor/run bounds, root and head–tail restrictions, legal-spectrum avoidance, arithmetic compatibility, repayment and global scale laws. | X-GEOM imports the completed geometric-complexity round's discrete-placement and integer-realization questions; X-ANCESTRY retains the uniform integer-trace remainder. The other portfolio mechanisms remain available without needing either route to succeed first. |
| **C — [Certificates/method limits](../certificate-closure/navigation/README.md)** | Sound rejecting covers, proper partitions versus implementable policies, saturated boundaries, target-sensitive observations, enriched incidence and model-specific limits. | C-MODEL: declare the permitted observations, accumulated transcript and nonvacuous domain before selecting a new policy or enriched certificate task. This thrust is retained, not automatically launched. |
| **Shared — [Shared research](../shared-research/navigation/README.md)** | TRA joint admission/repair and physical-realization laboratory; resonant structures, scale/coercivity questions, shared bounds and independent signed/noncoprime streams. | H-ADMIT/H-REPAIR/H-COORD/H-TYPE below preserve their local questions. Ownership of a new export follows its requested conclusion; exploratory structure need not already have a closure connector. |

The [D direction and ledger](../descent-completion/directions/DC-directions-01.md),
[X portfolio](../direct-exclusion/directions/direct-exclusion-directions.md),
[C direction and ledger](../certificate-closure/directions/CC-directions-01.md),
and [TRA local direction](../shared-research/tractable-row-atlas/directions/tractable-row-atlas-directions.md)
govern the detailed local contracts. The X portfolio retains preimage/common
history, state-window/cyclic compatibility, geometric complexity, full-$D$
cofactor arithmetic, reciprocal cuts/repayment, selector alignment and global
target avoidance. Its prospective names do not silently replace populated
specialist workspaces.

There is no imposed serial prerequisite between thrusts. D can import a
parent-only rejection without constructing a child; X can reject a class
without proving MCC; C can establish a valuable method limit independently
of an immediate exclusion theorem. Every full-row claim still owns its
coverage proof. This epoch selects these interfaces for further assignments;
it does not commission an external theory round or authorize a probe.

## 3. Established inputs and the consequences of completed rounds

### 3.1 Exact structure and retained controls

Legal bridges form a finite distributive lattice, with

```math
\rho(w(K))-\rho(w(L))=4S_+(I(L)\setminus I(K)),\qquad K\le L.
```

[RR-R2/R8](../descent-completion/relative-response/results/relative-response-results.md)
identify legal neutral removal with integral dyadic response. RR-R4–R7
supply composition, positive averaging, reversal and laminar identities;
RR-R9–R12 supply precision transcripts and correlated cell-mass certificates.
They do not force a source. Coarea is the exact weighted sum over nested
levels; temporal-to-Knight conversion permutes both levels and weights.
It is the same endpoint target, not an independent second obstruction.

The cycle-facing support/bottom floors $1867/934$ and asymptotic Knight
plateau floor $(\sqrt{\log_2 3}-o(1))\sqrt u$ retain their hypothetical
nontrivial positive coprime cycle hypotheses. They are not universal occupied-
phase minimality bounds. Knight plateau count is not height-weighted boundary
variation. OAC-R21's failed exposed-bottom reduction is ambient, not an actual-
zero counterexample, and does not require every future route to use global
compensation.

[TRA-S90–S97](../shared-research/tractable-row-atlas/results/tra-sync-results.md)
retain negative-history/renewal restrictions and the fixed-endpoint loss of
interior numerator information. All indexed adjacent lengths reconstruct the
bridge. Actual realization, terminal control and complete-history hypotheses
remain essential; these statements do not exhaust scalar or segment methods.

### 3.2 The phase-minimality round has returned

[TRA Entries 29–32](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md#entry-29-full-phase-minimal-counterfamilies)
record the completed theory sequence:

- [S98–S104](../shared-research/tractable-row-atlas/results/tra-phase-minimal-results.md):
  fully phase-minimal occupied-phase counterfamilies can retain large geometric
  complexity under the stated row/threshold hypotheses. This defeats specific
  simplification hopes, not all structural laws or zero-specific restrictions.
- [S105–S112](../shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md)
  and [S113–S119](../shared-research/tractable-row-atlas/results/tra-head-closure-results.md):
  scoped cofactor, state, head and adjacent-root restrictions retain explicit
  family-inclusion and zero-coverage debts.
- [S120–S126](../shared-research/tractable-row-atlas/results/tra-mcc-results.md):
  MCC remains open. Its equivalence to full-row exclusion requires independent
  no-wrap exclusion. Crossing arithmetic, parity mismatch and admitted carry
  progressions do not construct legal completion. Parent-only support, exposure
  and height-one rejection bounds are proved under their displayed hypotheses.

Thus the old M1 adverse branch has substantial proved input. D-STRUCT asks
for additional phase/boundary consequences that survive those controls;
X-COMPAT asks whether independently necessary restrictions are incompatible.
Neither branch is removed, and zero need not be uniquely separated from every
other hole if a whole containing class can be excluded.

### 3.3 Direct exclusion and geometric complexity

The [preimage-cover ledger, Entry 19](../direct-exclusion/preimage-cover/work/DX-work-01.md#entry-19--ancestry-boundary-and-remaining-direct-exclusion-methods)
closes that laboratory round with a scoped ancestry boundary. DX-R1–DX-R16
retain factor/cylinder, root-cover, shared-history, legal-ancestry and integer-
residual conclusions in their [source workspace](../direct-exclusion/preimage-cover/navigation/README.md).
A substantial finite mandatory-source class does not prove an asymptotic
primitive density. The fixed-cylinder obstruction does not give a globally
safe finite-cylinder description of the residual. X-ANCESTRY retains the
uniform integer-trace estimate at $B\asymp2^h$ with long-word return-to-window
remainder controlled. Common analytic rejection of many sources, sharper
cyclic state constraints, repayment and global avoidance remain independent.

[GC-R1–R6/R6a](../direct-exclusion/geometric-complexity/results/GC-response-results.md)
supply histogram/response, joint-assignment and legal-envelope bounds, plus a
proved strict fractional gap. [GC Entry 8](../direct-exclusion/geometric-complexity/work/GC-work-01.md#entry-8--symbolic-fractional-mechanism-and-branch-disposition)
identifies discrete placement beyond adjacent expected-value legality as a
remaining interface. The singleton cut is not automatically valid for larger
support. X-GEOM retains multiple-site/multiple-height assignment constraints
and the distinct integer-transition debt on surviving high-complexity controls.
An all-real reciprocal product identity is not an added integer obstruction.
These are model-specific boundaries, not a rejection of geometric research.

### 3.4 Finite calibration remains supporting evidence

TRA Entries 18 and 21–26 retain the segment and strengthened-scalar controls
supplied to 16.5. For $M(w)$, the maximum Delta-03 distinct score over all
cyclic segments of lengths $1$ through $n$, the complete panels of $9690$
necklaces at $(n,u)=(21,13)$ and $22610$ at $(22,13)$ give

```math
\min_w M(w)=52/27\quad\text{and}\quad28/15,
```

respectively, with the mechanical necklace the unique minimizer in each row.
These are finite composition observations, not actual negative realizations,
zero samples or phase-minimality computations. Row-22 policy advantages were
absorbed by stronger power-of-two scalar capture; earlier segment panels
retain low-score mechanical survivors. This does not establish asymptotic
scalar dominance, zero indistinguishability or a universal policy limit.
The source is [TRA work 02](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md);
reusing a score on another population requires its own membership and terminal
hypotheses. Completed local programs remain evidence, not a run queue.

## 4. Program outcome tree and surviving debts

Expected adverse case: admitted, geometrically complicated controls survive
several restrictions, while stronger observations either reconstruct the full
object or expose a precise missing legal/integer condition. Each branch below
preserves that outcome before a favorable closure outcome is pursued. Scoped
refutation or a proved model limit is a productive terminal conclusion; failure
of one mechanism does not retire its research area.

### 4.1 Descent and structural minimality

| Node/discriminator | Durable payload | Successor or terminal conclusion |
|---|---|---|
| D-STRUCT: candidate is exactly minimality, coarea re-encoding or endpoint decoding | Equivalence/decoder and retained information | Terminal no additional restriction from that formulation; D-REFINE asks for an explicit extra phase/boundary premise on the same class. |
| D-STRUCT: complex fully minimal representatives violate a proposed law | Exact counterfamily, minimality certificate, failed bound and phase dependence | D-REFINE tests a distinguishing phase/boundary hypothesis; absent one, terminal refutation of that law only. |
| D-STRUCT: nontrivial uniform restriction proved | Quantifiers, geometry, equality cases and effective parameters | X-COMPAT compares it with independently zero-necessary restrictions; V-TRANSFER audits the shared domain. |
| D-REFINE: only bounded-rule irreducibility or a conditional lemma is available | Exact rule class, omitted legal removals or named lemma and free parameters | D-SOURCE tests composition/realization of the omitted moves; the lemma remains conditional. A special-family premise goes to COVER. |
| D-SOURCE: admission holds but no legal proper source is forced | Carry progression, parent constraints, failed integrality/legality and excluded source class | D-REFINE characterizes the nonrealization class or proves an explicit additional source-existence lemma; a universal rule counterfamily terminates only that rule. |
| D-SOURCE: admission fails at a boundary | Exact boundary, modulus and root interval | Terminal rejection of that repair class; H-REPAIR tests other allowed boundaries on the preserved parent. |
| D-SOURCE: legal strict same-phase descent holds throughout a declared class | Integral legal map, decreasing rank and terminal domain | COVER proves zero-witness inclusion; X-COMPAT proves independent terminal rejection. On an asserted minimal zero, one proper descendant is already a contradiction. |
| D-REFINE: finite trend only, or full minimality is unaffordable | Domain, available certificates, worst survivor and untested removals | D-CERT formulates an analytic all-removals certificate or a uniform conjecture with exact debt; no minimality inference from sampled survivors. |
| D-CERT: certificate proves full minimality or fails on an omitted move | Certificate/family or explicit legal move | Return the certified family to D-STRUCT, or terminate the defective certificate claim with that move. |

### 4.2 Direct exclusion

| Node/discriminator | Durable payload | Successor or terminal conclusion |
|---|---|---|
| X-COMPAT: zero-necessary restrictions coexist | Symbolic survivor conditions and unresolved arithmetic/geometry compatibility | D-SOURCE for legal neutral realization; X-GEOM for discrete geometry; X-ARITH for a named arithmetic/repayment inclusion. Choose by the missing condition, retaining the other interfaces. |
| X-GEOM: marginal or adjacent-mean constraints leave a fractional assignment gap | Legal controls, relaxation witness, exact gap and permitted assignments | X-PLACE: derive cuts coupling histogram cardinalities and legal transitions beyond separate expectations, starting from GC-R6's singleton base case. |
| X-PLACE: stronger assignments still survive or recover the full profile | Surviving discrete class or decoder and earliest singleton | X-INTEGER tests the first missing integer edge/cyclic condition; decoder also goes to C-MODEL as a scoped certificate-cost boundary. |
| X-INTEGER: integer domains coexist despite tight profile ceilings | Rational profile, integer marginals and missing edge/seam relation | Seek a nonredundant cyclic compatibility lemma on those domains. Imposing all transitions merely to recover the unique rational fixed profile is a terminal reformulation outcome for that formulation. |
| X-ANCESTRY: finite cover is large and global cylinder descriptions fail | Certified finite bracket, escaping cylinder witnesses and long-word remainder | X-TRACE: estimate integer traces at $B\asymp2^h$ including returns; common analytic rejection of the mandatory source class remains X-ARITH. |
| X-TRACE: uniform integer-trace/remainder control is proved | Exact scaling, constants, source domain and return bound | X-ARITH tests whether that bound yields a common rejection; COVER if a zero-necessary class is already excluded. A trace estimate alone is not row closure. |
| X-TRACE: tail bounds are too loose or uniform control fails | Exact overcount/overlap or surviving return family | Terminal insufficiency of that bound; X-ARITH asks for a common zero-necessary obstruction on the preserved residual rather than enumerating every source. |
| X-ARITH: arithmetic/repayment/selector/spectral condition has a conditional rejection | Exact class, modulus/factor/grammar hypotheses and uncovered parameters | COVER supplies inclusion. Prime/full-$D$ survivors remain explicit; a factor assumption cannot be silently added. |
| X-ARITH: condition aliases an existing identity or fails to fire | Algebraic absorption or survivor with all retained constraints | Terminal limit of that primitive; C-OBS asks what missing observable could distinguish the same class. Broader legal/global arithmetic remains retained. |
| Any X mechanism rejects its entire declared class | Theorem or exact certificate with complete terminal cases | COVER, then V-TRANSFER; sampled emptiness gives only its finite scoped outcome. |

X-ARITH includes cofactor avoidance, prime-local coordination, reciprocal cuts
and unit normalization, sparse/dense repayment alternatives, AB/ABC grammar,
selector alignment, legal-cover/RLL, split covers and target-sensitive Fourier/
semigroup or global spectral mechanisms. Each activated assignment must name
its actual primitive and adverse witness before compute. A broad label does
not supply an unproved arithmetic connector.

### 4.3 Certificates, shared laboratories and transfer

| Node/discriminator | Durable payload | Successor or terminal conclusion |
|---|---|---|
| C-MODEL: semantics undefined or abstraction unsound | Missing conditioned transformer or soundness counterexample | C-DEFINE supplies exact observation/conditioning semantics; no method boundary is inferred from an invalid model. |
| C-DEFINE: repaired sound model or another counterexample | Declared domain and permitted transcript, or failed rule | C-COVER on the sound model; otherwise terminal refutation of that abstraction. |
| C-COVER: proper sound rejecting partition exists | Full cover and accumulated transcript information | C-POLICY proves implementability and candidate coverage; partition feasibility is not a decision tree. |
| C-COVER: alias, non-firing fiber or saturated baseline absorbs gain | Opposite-label alias, unrejected transcript fiber or exact strongest baseline | Terminal failure of that observation class; C-OBS identifies a specific missing permitted observable. |
| C-POLICY: an implementable sound policy covers the declared domain | Policy/tree, budget, complete transcript and soundness proof | COVER proves hypothetical-zero inclusion, then V-TRANSFER. |
| C-POLICY: budget or policy cannot implement the cover | Partition/tree gap, adversary and quantitative lower bound | Terminal budget/model limit; C-OBS tests a declared enlarged primitive class. |
| C-OBS: enrichment re-encodes the same information or transcript reconstructs the full phase | Equivalence or decoder with complete accumulated transcript | Terminal no added information or failure of claimed properness; full-information analytic exclusion remains available under X. |
| C-OBS: enrichment adds sound distinguishing power | Exact observable, transformer and surviving uncertainty | C-COVER on the enlarged model. Enriched incidence/Borel–Hall certificates need not be adaptive query games. |
| H-ADMIT: headroom/progressions/component windows/genealogy have empty intersection | Uniform inequality or exact finite first-lift-versus-cap witness | COVER for a uniform family theorem; finite emptiness retains its inequality without extrapolation. |
| H-ADMIT: a hard formally admitted baseline survives | Complete admission conditions and unresolved actual realization | H-REPAIR tests affordable complete head images/growing carries on that baseline; formal admission is not an actual zero. |
| H-REPAIR: repair succeeds or an entire declared rule/budget fails | Uniform admission/realization map, or exhaustive omitted/forbidden move boundary | D-SOURCE for an actual legal neutral map; terminal scoped repair limit otherwise. Selected-head or forbidden-tail failure cannot reject the original baseline. |
| H-COORD: cross-root/two-component/multiseam/history coupling beats scalar marginals | Exact independent connector and strongest licensed baseline | D-SOURCE, X-COMPAT or C-COVER according to its conclusion. Absorption instead terminates only that coupling claim with its identity/counterfamily. |
| H-TYPE: signed, noncoprime, resonant or sheet-domain statement proved | Exact sign/gcd, class/representative and realization hypotheses | Retain as an independent theorem; V-TRANSFER if a positive-coprime consequence is claimed. Failed transfer exports the missing gluing/inverse-realization or positivity lemma. |
| COVER: zero-witness inclusion or terminal coverage fails | Uncovered legal class and exact missing inclusion | X-COMPAT/D-REFINE for that class, or C-COVER when the debt is observation/selection coverage; retain only the conditional family theorem. |
| COVER: every hypothetical zero lies in a sound rejected class | Inclusion, rejection and all common hypotheses | V-TRANSFER. |
| V-TRANSFER: legal/full-$D$/sign/gcd/cycle-window transfer succeeds | Complete scoped implication and licensed imported bounds | Terminal exclusion in exactly the proved domain. |
| V-TRANSFER: any transfer hypothesis fails | Conditional theorem, failed hypothesis and missing connector | H-TYPE for domain/realization transfer or COVER for missing population inclusion; no generic exclusion or universal intractability follows. |
| Any: zero-dependent calibration empty, matched targets absent or statistic vacuous | Exact domain, labels and absent bridges/automatic statistic | Terminal calibration limitation; D-STRUCT uses occupied-phase controls, or C-DEFINE supplies a target-indexed analytic predicate without fitting a zero classifier. |
| Any: apparent zero or inconsistent identity | Full legal word, exact numerator/divisibility and competing identities | AUDIT: independent exact arithmetic checks. A corrected identity returns to its originating node; a confirmed witness is preserved for theorem-level review before any downstream exclusion claim. |

H-COORD includes relative response, terminal renewal, negative-history and
scalar/segment comparisons; each keeps its actual-realization and complete-
history hypotheses. H-TYPE also retains representative complexity, sheet gluing
and class–cone/positive-first-return questions. Shared structural exploration
may preserve a useful invariant before a closure application is known.

## 5. Scale, handoff and compute selection

Every thrust distinguishes:

1. **Discovery/mechanism scale:** tractable exact rows and, when certificates
   permit, $n\sim10^2$–$10^3$. Do not empty the experiment by importing the
   verified-basin floor. An unaffordable census can route to an analytic
   certificate or uniform counterfamily.
2. **Frontier scale:** surviving rows under the strongest licensed global
   imports, including the large record row; preserve canonical-root versus
   orbit-minimum distinctions.
3. **Uniform scale:** effective constants or explicit asymptotic hypotheses;
   prime determinants remain allowed. No infinite prime supply is assumed.

For the retained Layer-0 corner only,

```math
0<n-u\log_2 3\le z/2^{71},\qquad
2^{71}\le x_{\min}\le\lfloor m_{\rm mech}(n,u)\rfloor.
```

These hypotheses are not a license to discard small-row mechanism controls.
Proper-factor carry arguments remain conditional on composite structure.
Surrogates require typed legal transfer; runtime, parameter growth and
mathematical complexity are distinct. Reconstruction defeats claimed lossiness,
not the possibility of analytic full-information theorems.

Process reconciliation, 2026-09-21: use the
[coordination protocol](../coordination/README.md) and
[compact/selection standard](../../compact-theory-standard.md). Connected theory
reads authoritative sections or useful reviewed compacts directly; companions are
task/reuse-triggered. Routine packet maintenance is retired. Packet 14/deltas
and modular drafts preserve their original identities and may supply checked,
scoped fallback selections; they do not implicitly contain later work. Disconnected
inputs require selected definitions/imports, pertinent limitations/finite scope
and independent assembly review. This updates process only, not IA17's portfolio.
The research-investment test in §1.1 governs theory requests as well as probes.

[Compute selection](../compute-directions/README.md): no new IA17 companion
or concrete run is activated by this reconciliation. Completed TRA, preimage
and GC rounds remain evidence. A new run needs explicit authorization,
owner-local preregistration, exact row/phase predicate and certificate,
matched controls when meaningful, durable streamed witnesses, and a mapped
adverse/null/favored disposition in the outcome tree. Retain prime/composite
controls and a reconstruction audit where relevant. A sampled survivor is
not a full-fiber minimality certificate.

[Structural heuristics](../reference/ia-structural-heuristics.md) inform the
expected worst case; near-worst resistance is falsifiable, not a prescribed
answer. Before any assignment launches, its first maximal-failure, immediate-
threshold and non-firing outcomes must each have a preserved payload and a
named next question or explicit scoped terminal conclusion.

## 6. Continuity audit: every open area from 16.5

This is the embedded migration of open scope, not a second debt register.
"Retained" includes areas without a currently commissioned task. No row below
is a new demotion or closure. A finished task or falsified candidate is
identified separately from the larger research question it leaves open.

| 16.5 area or outcome nodes | IA17 home and successor | Preserved open scope/status |
|---|---|---|
| §1 first structural question; M0/M1 | D-STRUCT/D-REFINE; X-COMPAT | The first requested round returned, but phase-sensitive, zero-specific and additional uniform structural laws remain open. Nested coarea, directional boundary, support, height, correlated cell mass and integral response remain instruments. |
| M1 adverse complex minima; M1R | D-STRUCT/D-REFINE | S98–S104 sharpen the controls; they do not close all geometry. Preserve exact phase/boundary hypotheses, omitted moves and surviving free parameters. |
| M1 bounded-rule, conditional and finite/underpowered branches | D-REFINE/D-SOURCE/D-CERT | Legal composition beyond a rule class, exact missing lemmas and analytic certificates for all removals remain live. |
| M2 compatible/incompatible restrictions | X-COMPAT/COVER/V-TRANSFER | Independent zero-necessary incompatibility and complete terminal cases; coexistence routes to legal source or a named extra condition. |
| N, including §4 typed neutral descent | D-SOURCE/D-REFINE; H-REPAIR | MCC, higher-skip completion, recurrence, relative response, compensated legal removal and second-zero-to-containment. Repeated labels, multiplicity, incoming moves and other holes do not force strict legal descent. |
| J — joint admissibility/scale | H-ADMIT, TRA retained laboratory | Canonical headroom, integer progressions, component windows and state genealogy; actual realization and uniform first-lift/cap inequalities remain distinct. |
| G — scalable repair/method limits | H-REPAIR; C-MODEL for information limits | Complete affordable head images, growing carries and small escapes on admitted baselines; no rejection by a selected-head or forbidden-tail failure. |
| C — certificates/coverage | C-MODEL/C-COVER/C-POLICY/C-OBS; COVER | Unavoidable sound rejecting classes, proper policies, full accumulated transcripts, saturated-boundary coverage and partition/tree gaps. Enriched incidence and nonlinear certificates remain broader than adaptive games. |
| Z — zero-selectivity/holes | X-COMPAT/X-ARITH/COVER; D-STRUCT | Zero membership in an excluded class, target-sensitive phase laws and scoped symmetry obstructions. Zero need not be separated from every other excluded target. |
| S — severity/capacity | X-GEOM/X-PLACE/X-ARITH; D-STRUCT | Support, bottom spectrum, height, coarea, path covers, packing and correlated genealogy; scarcity alone does not reject one fiber. |
| Independent coordination | H-COORD; D/X/C imports by conclusion | Two components, cross-root alignment, multiseams, relative response and comparison with the strongest scalar/marginal baseline. |
| Legal/global arithmetic | X-ARITH; D-SOURCE for containment; C-OBS for information bounds | Legal-cover/RLL, split covers, target-sensitive Fourier/semigroup structure, global coercivity/spectral/scale questions and typed surrogate transfer. Prior local mechanism retirement does not close broader questions. |
| Typed scope | H-TYPE/V-TRANSFER | Prime/full-$D$ branches, composite-only proper-factor conditions, signed and noncoprime research, resonant class/representative and sheet gluing. Independent typed streams need no immediate positive-coprime application. |
| §2 renewal/negative history and scalar/segment comparisons | H-COORD/H-ADMIT; C-MODEL | Actual negative realization, terminal control, complete history and scalar/segment improvements remain open beyond the finite absorbed policy comparisons. |
| V — full-scale transfer | V-TRANSFER/COVER | Canonical legality, full determinant phase, prime and composite rows, actual cycle windows, orbit-minimum distinction and licensed Layer-0 bounds. |
| Any empty-target, unaffordable, inconsistent-identity or apparent-zero branch | D-CERT/C-DEFINE/AUDIT | Explicit null domains, occupied-phase controls, exact arithmetic review and no classifier trained on absent zeros. |
| §5 theory-to-compute gate and scale freedoms | §5; each owning node above | Theory-only formulations, precise falsifiers, analytic alternatives to enumeration, discovery/frontier/uniform scales, matched controls and no sampled-minimality inference. |

The broader [workspace coverage map](../planning/IA-thrust-coverage.md) retains
specialist source dispositions, including AB/ABC, selector alignment,
reciprocal repayment, Borel–Hall enrichment and previously scoped method
retirements. It does not override this direction's current questions. Any
newly discovered omitted open area must receive an explicit home before a
future reconciliation is accepted; it cannot be retired by omission.

## 7. Neutral-source existence: warning and inactive selection

Date: 2026-10-09. **Maintainer-directed strategy amendment.** This addendum
changes effort selection within IA17; it does not falsify positive MCC, amend
proved results, or retire the entire descent/completion thrust. Earlier portfolio
and continuity statements preserve historical scope, not current authorization
to reactivate the route described here.

### Evidence and logical boundary

[RR-R16 — signed exposed zero without a neutral descendant](../descent-completion/relative-response/results/relative-response-results.md#rr-r16-signed-exposed-zero-without-a-neutral-descendant)
gives an exact counterexample on the actual negative cycle rooted at $-17$:
$(n,u,z)=(11,7,4)$, $D=-139$, positive cell mass $351$ and exposure
$287>|D|$. No proper legal upper-filter removal has mass $139$ or $278$.
Thus integer zero, exposure, legal-poset structure and sufficient total
removable mass do **not** force neutral-source existence when both signs are
allowed. This is an exhaustive symbolic filter-mass certificate, not sampled
failure. The positive cell/poset representation itself does not distinguish
the two signs sufficiently to rescue that implication.

Positive MCC remains an open, sign-specific assertion. The positive cyclic
inverse supplies useful inequalities **after an appropriate source is supplied**;
it does not currently force an attained legal removal mass. The negative example
does not formally disprove positive MCC, but there is no established general
source-forcing consequence of positivity in the retained theory. Positivity
must be used in a specific new argument, not offered as a reason to expect the
source to exist.

[TRA-S120 — MCC and minimal-zero reduction](../shared-research/tractable-row-atlas/results/tra-mcc-results.md#tra-s120--mcc-and-minimal-zero-reduction)
identifies MCC with every inclusion-minimal positive zero being unexposed.
Where an independent no-wrap-zero exclusion is established, MCC is equivalent
to full row exclusion on that domain. A counterexample to the nontrivial
positive MCC claim would require an actual positive exposed zero and a complete
no-child certificate. Absence of such a known parent does not support the
conjecture; empty zero fibers satisfy it vacuously. Rational, negative or local
controls can falsify proposed sufficient mechanisms, but cannot silently
falsify positive MCC itself.

### Effort disposition and reactivation

- **Inactive:** generic MCC/neutral-source existence campaigns, survivor
  occupancy from exposure alone, and further rounds that merely characterize
  necessary completion conditions while leaving the same existence implication
  unsupported. Do not use source existence as an assumed premise in another
  closure argument. This overrides the earlier D-SOURCE/MCC selection where
  it selects that existential route.
- **Retained inputs:** exact response, cell-mass, landing, conditional completion
  and source-obstruction theorems, their counterexamples and useful typed scopes.
  They may support independently justified direct incompatibility or a scoped
  method-limit argument without asserting a neutral source exists. No deletion
  or blanket rejection of relative-response/positive-cell methods is implied.
- **Other routes remain open:** parent-only exclusion, additional zero-sensitive
  structural laws, direct integer/path compatibility, and other legal descent
  mechanisms with explicit hypotheses. An empty survivor description is not a
  new restriction merely because it has been renamed.
- **Reactivation requires an explicit maintainer decision** based on a concrete
  proposed positive-domain source-forcing mechanism, its strongest-prior and
  $-17$ comparison, and an independently assessable implication beyond the
  neutrality/minimality/exclusion equivalence. More admitted carries, exposure,
  root headroom, formal saturation or a finer decoder do not by themselves
  meet that condition. This addendum authorizes no new runs or assignments.

## 8. Proposed investigation: return precision and closure freedom

Date: 2026-10-16. **Maintainer-requested proposal, recorded for selection; not
an activated round or replacement architecture.** The detailed
[CPR1/19 proposal](../coordination/rounds/cr14/2026-10-16-cr14-CPR1-19-prop.md)
owns the source comparison, diagnostics, experiment designs and adverse/null
outcome tree. Direction 17 remains active; a decimal successor is deferred until
an accepted development changes the active interfaces or theorem debts.

The proposed question is where arithmetic, physical size and indexed attachment
remove the freedom to turn locally admissible integer segments into an exact
return to the **same** integer root. Return precision means actual endpoint
agreement; it is distinct from congruence precision, many correct edges in a
broken vector, or aggregate product/moment balance. Existing pilots do not
establish that optimal return precision deteriorates with trajectory length.

Candidate work compares (1) actual return quality after controlling source scale
and near-neutral multiplier, (2) loss of feasible integer assignments as seams
are joined, and (3) forward/backward attachment on a shared root. XRS-R20 and
XRS-R23–R24 already supply exact trace matching and reconstruction boundaries;
re-encoding the endpoint condition is not a new obstruction. The first proposed
investment is a saved-path analysis and a small seam study, with no execution
authorized by this addendum. CR controls and the FR occupied-capacity target
retain their different domains and missing transfer obligations.

This sits within X-INTEGER/X-ARITH and H-COORD, with C-MODEL available for a
precisely scoped method limit. It does not assume a universal local cost or
coverage mechanism exists. Whole-target coverage remains necessary for an
exclusion claim; a proof need not locate a fatal local packet. Useful outcomes
include a new coupling, a lawful repair family, a scoped obstruction or a
demonstrated diagnostic limitation. Continued nonresolution is also possible.
Progress is judged by what is learned about exact closure, not by accumulating
restrictions or presuming that they must eventually conflict. The inactive
neutral-source selection in §7 remains in force.

**Study-design refinement, 2026-10-16:** the maintainer requested incorporation
of [LYRA16's constructive review](../coordination/rounds/cr14/2026-10-16-cr14-LYRA16-01-rev.md).
The [CPR1/20 bounded-probe assignment](../coordination/rounds/cr14/2026-10-16-cr14-CPR1-20-prop.md)
accepts its nearest-cylinder, parity, telescoping, component-count and cut-rescaling
baselines. The first study must distinguish an interaction beyond these known
effects. Two builders and an independent checker prepare runnable configurations
for maintainer-authorized bounded local execution by Codex after review; this
does not change the portfolio or adopt a new exclusion mechanism.

**Current objective refinement, 2026-10-16 — maintainer-adopted:**
[CPR1/21](../coordination/rounds/cr14/2026-10-16-cr14-CPR1-21-int.md)
now governs the investigation's measurement priorities. Joint incompatibility,
lawful repair trade-offs and activation of established restrictions are primary;
return precision is calibration. This supersedes earlier first-study wording
where it makes increasingly accurate returns the principal objective. The
question is which interaction prevents the remaining admissible choices from
repairing a failed connection, rather than how small an endpoint error can be.

Preserve exact joint survivors or certified incompatible predicate sets,
rechecked repairs within a declared move class, and the verified/failed/unknown
hypotheses of a named existing theorem. Minimality and unavoidable cost require
proof or complete coverage of the declared finite family; search failure supplies
neither. These diagnostics must be compared with the existing analytic nulls
and strongest completion/repair results. They add no independent budget merely
by receiving separate names. For the FR04-R7 route, the population-facing target
remains occupied matching weight on its licensed original carrier; a sampled
capacity or near return cannot substitute for its uniform upper.

The existing three-agent construction assignment and bounded local-run authority
remain unchanged. No additional search or exhaustive diagnostic is required
beyond those limits. Scoped failure, surviving repairs and continued nonresolution
remain legitimate outcomes; Direction 17 and its other retained routes stay active.
