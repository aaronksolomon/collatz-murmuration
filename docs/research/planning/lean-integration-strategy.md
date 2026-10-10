# Repository Lean Integration Strategy Proposal

Date: 2026-10-09. Status: maintainer-approved strategy; initial round in preparation.
Codex owner: **LCR1**, this continuing Lean integration conversation.
Revision disposition: [LCR1/01](2026-10-09-lean-LCR1-01-int.md), responding to
[GLR1/01](2026-10-09-lean-GLR1-01-rev.md).
Source baseline: `8afadfc86dd796ec17dd210ea2ee15c18a88fba1`.

Integrate Lean into the repository's mathematical core in dependency-ordered waves,
starting with foundations that support current coordination work. The end state
is repository-wide formal coverage of mathematical definitions, established
results and proof-relevant computational interfaces. Lean should become the
checked mathematical backbone used by continuing research.

The maintainer has directed that this integration supersede the manuscript-focused
Lean plan. The manuscript inventory and publication value no longer determine
the target list or schedule, and manuscript release is no longer a prerequisite
for integration planning. The maintainer approved this strategy and initial
[LEAN01 setup](../integer-admissibility/coordination/rounds/lean01/lean01-direct.md).
The round contract resolves implementation details and launch gates; strategy
approval and preparation do not invoke researchers.

## Lean as the shared mathematical language

The maintainer-approved destination is:

> Lean is the canonical language for established mathematical definitions,
> claims and dependencies. Mathematical notation and prose remain the shared
> language of discovery, explanation and interpretation, for both humans and
> agents.

This integration should make Lean the repository's mathematical lingua franca:
agents import accepted definitions and theorem interfaces directly, compose
proofs against them, and check their obligations. The purpose is precise,
checkable reuse and coordination. We do not assume Lean is generally easier
for agents to reason in or that formal syntax improves every stage of discovery.

Exploration can use conventional notation, prose, examples and diagrams alongside
Lean experiments. These remain substantive working tools for agents as well as
human explanations. As a result stabilizes, its accepted Lean declaration should
anchor downstream use; its mathematical exposition should explain the idea,
significance and proof architecture while linking to that declaration.

Lean checks the statement encoded, so independent semantic review must still
establish that the encoding captures the intended mathematics. The pilot should
evaluate whether shared interfaces reduce ambiguity and repeated reconstruction,
while recording representation and proof-engineering costs. The transition to
formal authority occurs through the acceptance gates below, family by family.

## Scope and authority

This proposal replaces the Lean selection and sequencing in
[release strategy L1 and L2](../../release/release-strategy.md#5-milestone-l1--lean-target-map-and-repository-skeleton).
Manuscript publication, Zenodo, Palomar and outreach retain their separate
release controls. Public distribution can consume reviewed Lean milestones;
it does not control which foundations active research needs first.

“Whole repository” means every mathematical family eventually receives a Lean
disposition: checked theorem, explicitly conditional theorem, formal open
statement, rejected claim with preserved correction, or historical duplicate
mapped to its maintained successor. It also includes specifications and
correctness proofs for mathematical software where its behavior supports a
claim. It does not mean translating prose, historical conversations, figures
or every interface script into Lean syntax. Python experiments and notebooks
can remain useful clients; replacing their implementations is a later decision
based on mathematical need and performance.

Preserve original sources, frozen coordination returns and notebook outputs.
During integration, existing results/proofs retain their current authority until
their formal counterparts pass review and adoption. The destination above is
agreed; implementation must record the authority transition for each accepted
family. Accepted Lean statements then govern formal scope, while source documents
retain explanations, attribution and provenance. Unconverted or unresolved
families keep their existing status. A mismatch requires resolution, not an
automatic preference for whichever statement compiles.

## Select from current coordination dependencies

Use round directions, current lead maps, relevant latest owned returns and
independent review receipts to discover what active work actually imports.
Boards indicate last reported activity, not mathematical acceptance or live
execution. Neither the old canonical consolidation nor the coordination README's
historical exchange list is a complete inventory of current research.

The initial dependency intake should include these concrete entry points:

| Entry point | Initial formalization interest | Boundary to preserve |
|---|---|---|
| [CR13 direction](../integer-admissibility/coordination/rounds/cr13/cr13-direct.md) and [prior map](../integer-admissibility/coordination/rounds/cr13/cr13-prior-map.md) | Same-cycle state recurrence, legal profiles, quotient coordinates and exact endpoint attainment | Generic positive integer target; no silent coprime, fixed-row or minimum-root restriction |
| [IAQH results](../integer-admissibility/results/IA-quotient-closure-results.md) | R1–R3 legal quotient reconstruction, endpoint equation and root ladder; later R4–R7 interfaces | Divisor versus exact alphabet gcd; rational versus actual integer cycle; zero mass and modulus-one branches |
| [IARR results](../integer-admissibility/results/IA-rare-return-results.md) | Rare returns, counting and local mechanicality, with their arithmetic imports | Basin assumptions, least period, fixed shells and local-window quantifiers remain explicit |
| [FR03 current board](../integer-admissibility/coordination/rounds/fr03/fr03-role-status.md) and [MAPLE03/14 map](../integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-MAPLE03-14-rev.md) | Common source/root, incoming words, selected populations, capture and shared paths | Reviewed components, promotion proposals and held compositions have different statuses; fixed-row conclusions stay fixed-row |
| [FR02 results revision 2](../integer-admissibility/coordination/rounds/fr02/2026-10-08-fr02-CPR1-01-files/results/FR02-results.md) | Reusable fixed-row specifications and transfer interfaces | Do not generalize constants, heads or selected populations into all-row premises |
| [Canonical IA families](../integer-admissibility/results/ia-canonical-results.md), [relative response](../integer-admissibility/descent-completion/relative-response/results/relative-response-results.md) and [cycle bounds](../cycle-bounds/cycle-bounds-results.md) | Earlier transfer, integrality, rooting and legal-domain foundations reached by tracing these imports | The canonical consolidation explicitly covers a frozen baseline; original source statements and later corrections still matter |

These are starting points, not a complete ranking or a new research direction.
Before each wave, refresh the selected source revisions and walk their actual
dependency closure. Prioritize shared use across active lanes, consequences of
scope mistakes, statement stability and tractability of a complete proof chain.
Do not maximize theorem count or begin by formalizing an isolated easy leaf.

Coordination results need not wait for a folder move before statement design
or candidate formalization begins. Pin their owner, claim ID, revision, review
and correction chain. Acceptance into the trusted library still requires the
ordinary mathematical review and integration disposition. Lean compilation
alone does not promote an unreviewed coordination claim.

## Shared representations

Use one Lean 4 library with Mathlib and explicit modules for arithmetic, words,
cycles, rooting, legal profiles, quotient coordinates, endpoint identities,
counting, response and certificates. Add specialist modules as dependency
intake justifies them. Prefer a standalone Lake package under `lean/` in this
repository initially, so a source correction and its formal counterpart can be
reviewed together. A public export can later consume exact accepted commits;
do not maintain two independently edited foundational libraries. This replaces
the earlier public-repository-first preference as the proposed working layout.

Build general word and recurrence definitions before adding positive,
coprime, least-period or fixed-row hypotheses. Represent an actual cycle once
and derive its root, phases, word and profiles from that witness. This makes
same-witness obligations visible when combining results across lanes. Keep
formal/legal profiles separate from integer-realized cycles and prove the
transfer; do not assume it in a shared structure constructor.

Resolve representation choices in the first pilot: finite cyclic indices versus
lifted intervals; natural versus integer differences; rational profile values;
root choice with ties; and raw versus normalized residue labels. In particular,
natural subtraction must not silently replace a signed determinant or height
difference. A quotient profile and an ordinary profile need distinct definitions
and a proved conversion. Canonical rooting must not imply orbit minimality.

Define the finite-word numerator once and prove equality with profile-based
expressions. Distinguish the empty-word numerator from the quotient-mechanical
baseline in Lean names. Prefer balance equations where natural subtraction
would hide a needed bound, with explicit conversions to signed forms. Start
with a rooted indexed word and a chosen legal cut, proving cut existence and
rotation transfer without assuming uniqueness. Derive useful interface fields
from raw recurrence assumptions; a common structure does not itself establish
same-witness alignment. Do not require a nontrivial positive cycle as a witness
of nonemptiness. Check general foundations on signed/trivial examples, repeated
words, divisor-versus-exact-gcd cases and licensed degenerate cases.

Use standard Mathlib structures where suitable, checking the pinned library
before creating parallel arithmetic infrastructure. Module boundaries should
follow reusable mathematics, not round names or manuscript section numbering.

## Integration waves and completion gates

| Wave | Deliverable | Gate for completion |
|---|---|---|
| 0 — Dependency intake and pilot design | Small source-to-Lean crosswalk for CR13 and FR03 dependency chains; exact source pins, corrections, external imports and proposed shared definitions | One complete pilot chain selected; statement/domain choices reviewed; missing dependencies named |
| 1 — Shared foundations | Pinned build, finite words, branch/odd-step recurrence, numerator composition, cyclic transfer, root/profile foundations and scoped integrality bridge needed by the pilot | A complete source-matched chain builds without proof holes; a CR13 endpoint corollary is proved using it |
| 2 — Active core interfaces | IAQH R1–R3 and dependencies, followed by the audited response, rare-return and source/word interfaces most needed by current rounds | Selected chains include all required imports or expose named assumptions; two current consumers reuse common definitions without duplicate models |
| 3 — Reviewed coordination results | Accepted CR/FR result families, adverse constructions and method limits in dependency order; proposed statements can develop separately | Independent scope review and explicit adoption for each accepted target; all same-root, population, coverage and conditional interfaces checked |
| 4 — Remaining canonical mathematics | Remaining IA families, cycle bounds, AB minimax and other workspaces, including signed/noncoprime and unbounded-trajectory developments | Every maintained canonical family has a recorded disposition and dependency coverage; external theorem gaps remain visible |
| 5 — Repository completion and maintenance | Proof-relevant algorithms/certificate checkers, remaining established mathematics and historical crosswalks; formal counterparts for new work as normal practice | No maintained established claim lacks a checked counterpart or explicit unresolved exception; whole-repository completion is withheld while exceptions remain |

Waves are dependency gates, not calendar promises. Once shared interfaces are
stable, independent families may advance concurrently under separately assigned
work. A difficult analytic import should not block unrelated finite algebra.
Wave 2 order must follow Wave 0 findings rather than the order of names above.

The first pilot has two acceptance checkpoints. First prove chronological
composition for one finite exponent-word numerator, IAQH-R1 reconstruction in
both directions, the weighted-mass identity and endpoint equivalence in
IAQH-R2.2–R2.3, and the cyclic one-root integrality bridge. Finish with a proved
CR13 endpoint corollary. Integer closure must produce the positive odd cyclic
profile with the prescribed exponents; least period is a separate conclusion.
Coverage labels name these substatements, not all of IAQH-R2.

The second checkpoint proves the generic finite incoming-word congruence and
local converse from
[WILLOW03/23 BF54.3–4](../integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-WILLOW03-23-work.md),
reviewed in
[MAPLE03/14 section 2](../integer-admissibility/coordination/rounds/fr03/2026-10-09-fr03-MAPLE03-14-rev.md).
It must reuse the accepted word/numerator definitions. A local predecessor path
does not supply global closure, canonical heights, basin bounds or original
FR03 population membership. A proposition merely restated in Lean does not
satisfy either consumer gate. The first chain may be adopted independently;
expansion beyond the pilot waits for the second consumer and measured costs.

Wave 0 pins these exact source statements and dependencies. Modular-inverse
forms, physical-root ladders and primitivity can follow in the next batch;
logarithmic bounds, verified-basin imports and rare-return asymptotics are outside
the initial endpoint chain. Certificate work moves earlier whenever an actual
dependency requires it. Resolve the CC-R1/CC-R5 proof-text issues recorded in
GLR1 section 4 through source review before claiming matching coverage.

## Five agent Lean teams and Codex integration

Start with a team of five Lean agents, in addition to the integrating Codex
instance. The team writes and checks actual Lean code, develops reusable lemmas,
tests representations against downstream consumers, and reviews statement
fidelity. Codex retains overall repository management, final integration and
acceptance review. Five is the initial team size to evaluate through the pilot;
later waves may use successive teams without creating separate core libraries.

Use the existing [coordination protocol](../integer-admissibility/coordination/README.md)
and [agent contract](../integer-admissibility/coordination/AGENTS.md), adapted in
an explicitly adopted Lean round contract before launch. Each round has one
bounded mathematical objective, a pinned source/toolchain baseline, a direction,
one role/status board, and owned work/review/proposal records. Use the integration
crosswalk for declaration dependencies and formal coverage; the round's lead
map links to it rather than maintaining a competing theorem inventory.

One of the five serves as mathematical team lead while also developing proofs.
All five first inspect the common target and its vulnerable statement and
representation choices. They then take distinct contributions with fluid roles:
foundational definitions, dependent proofs, alternate constructions, consumer
integration tests and independent semantic review. These are functions to cover,
not permanent one-person lanes. Rotate review to avoid self-approval, and keep
useful independent work moving when one dependency or review is pending.

### Code ownership and delivery

Codex assigns module ownership and a shared interface baseline for each batch.
Agents develop in isolated branches/worktrees or owned candidate artifacts;
they do not concurrently edit the same canonical Lean file. Shared-definition
changes receive an explicit proposal describing affected consumers before
integration. Agents can test compositions against exact peer commits, but
candidate imports remain candidate dependencies until accepted. Avoid merging
unrelated peer work into a delivery merely to make a local build pass.

At substantive checkpoints, publish the exact declaration/source revisions,
proof and review status, dependency changes, failures and next obligation.
A delivery includes explicit changed paths, source-to-declaration mappings,
build commands and outcomes, axiom-audit output, independent review receipts,
and remaining assumptions. Record routine Lean build/check commands and limits
once in the round contract; its authorization should cover repeated in-scope
proof iteration. Larger searches, dependency upgrades and resource expansion
retain their separate authorization boundaries.

Codex checks the patch against current sources, verifies ownership and review
independence, reproduces the relevant build and axiom checks, and tests affected
accepted consumers before integrating to main. Codex may rely on a qualified
independent semantic review at the exact delivered revision, while retaining
responsibility for resolving concrete integration and acceptance issues.
Neither a successful local build nor team agreement alone makes a delivery
canonical. Reconcile concurrent advances and preserve unrelated work.

### Proposals and delegated repository changes

Lean agents may be asked to propose general integration, workflow, package,
CI or repository improvements for Codex to consider. Keep the proposed change,
reason, affected surfaces and verification together in an owned proposal.
Codex records an accept, revise, defer or reject disposition when considering it;
submitting a proposal does not itself authorize its execution.

Where the workflow is clear, Codex or the maintainer may explicitly delegate a
direct repository change to a Lean agent. The delegation names the task, paths,
base revision, checks and publication authority, and whether final acceptance
remains pending. A round contract can grant standing authority for a bounded
class of routine changes, avoiding repeated permission requests within that
scope. Coordinate one writer per affected surface and require fetch/inspection,
explicit-path commits, non-force publication and a delivery receipt. Direct
write authority does not waive independent semantic review or transfer overall
repository ownership from Codex. Broader policy or mathematical changes outside
the delegation return as proposals.

## Formal acceptance and trust

Keep independent crosswalk fields for source identity/revision, Lean declaration/
revision, proof/check state, semantic-review receipt, adoption disposition, and
source freshness/unresolved premises. These are not exclusive stages of one
status field: a theorem can remain checked and adopted at its old revision while
coverage of a corrected source is stale. A checked conditional theorem does not
discharge its unproved premises or establish the intended application.

Each adopted result needs:

1. Exact source path, section/result ID and source commit or blob, linked to
   the Lean declaration and revision; split or merged declarations retain all
   source mappings.
2. Independent comparison of definitions, domains, quantifiers, degeneracies,
   imported assumptions and conclusion. The proof author cannot be the sole
   semantic reviewer. A formal theorem with stronger premises is not automatically
   a formalization of the original theorem.
3. A reproducible build using pinned Lean and Mathlib revisions and a committed
   Lake manifest. Lake uses the manifest to resolve dependency versions;
   see the official [Lake reference](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/).
4. A transitive axiom audit for exported declarations, plus an import boundary
   separating candidate modules from accepted modules. Reject `sorryAx`, custom
   unproved mathematical axioms and unapproved computational trust extensions.
   Use the explicit ordinary allowlist `propext`, `Classical.choice` and
   `Quot.sound`; reject every other transitive axiom unless a separate trust-policy
   decision licenses it. Do not rely on version-specific native-axiom names.
5. A clean build of the accepted library and affected consumers, with retained
   statement-review and axiom-audit evidence at the accepted revision.

Provide an explicit accepted root/build target and a separate candidate target.
Automate checks that accepted imports exclude candidates and every adopted
crosswalk declaration exists, lies in the accepted build closure and is audited.
A successful default build alone does not establish this coverage. Supply a
reproducible acceptance command and CI enforcement when the package is created.
Replay accepted proofs at adoption checkpoints with a checker supported by the
pinned toolchain, following the official
[proof-validation guidance](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).
Record replay scope and trusted dependencies; measure the cost in the pilot.
Heavier independent-checker workflows remain a milestone-specific option.

A text search for `sorry` is insufficient. Lean's official
[axiom reference](https://lean-lang.org/doc/reference/latest/find/?domain=Verso.Genre.Manual.section&name=axiom-declarations)
describes `#print axioms`, `sorryAx`, and the additional axioms introduced by
native evaluation. Default to proof-producing computation within the declared
trust boundary; any expanded trust policy must be a separate explicit decision.

External published bounds may initially be explicit theorem parameters in a
conditional interface. Record the exact import and formal coverage gap instead
of introducing a project axiom. Existing external Lean developments require
statement matching, dependency/license inspection and a local pinned build
before reuse. The recorded [Eliahou companion assessment](../references/README.md#eliahou-formal-verification-companion)
is a useful lead, not an already completed local verification.

Python computations provide comparisons and witnesses. To support a formal
claim, prove the relevant algorithm or implement a proved certificate checker
and supply its exact input. Require both checker soundness and a checked proof
that the particular input/certificate is accepted. Executing a checker or
`#eval` alone does not supply that second proof. Exhaustive claims additionally
need a proved coverage argument for the advertised domain. A hash of unavailable
data is insufficient.
Finite exhaustive checks retain their finite domain; sampled checks never
become universal proofs. Imported verified-basin hypotheses remain hypotheses
until their own computational certificate chain is covered.

## Provenance and continuing research

Maintain one integration crosswalk in the Lean package once implementation starts.
It should record the independent fields above, trust assumptions and active
consumers. Derive formal dependency and coverage views where practical; do not
create a second global research queue or mirror IA debts.
Existing work ledgers continue to own research chronology. At first family
adoption, clarify the existing results-file standard's relationship to accepted
Lean scope; do not create another authority document.

New coordination work should reuse accepted definitions where practical and
identify any new definition or stronger premise. Exploratory mathematics can
continue before formalization catches up. On a source correction, mark affected
crosswalk entries and downstream claims stale, retain their prior baseline,
and recheck the changed dependency closure. Compilation against an old source
does not establish coverage of the corrected statement.

Measure progress by completed dependency chains, active consumers covered,
unresolved assumptions, semantic discrepancies found and downstream rebuild
cost. Raw declaration counts are supporting statistics. Estimate later wave
effort from the first pilot's actual implementation and review costs, separating
routine algebra, representation work and missing external infrastructure.

## Build discipline and repository footprint

Pin compatible Lean/Mathlib versions and record the effective toolchain. Review
upgrades separately from ordinary acceptance. A clean acceptance build rebuilds
project outputs against identified dependencies; it need not rebuild all Mathlib
on every delivery. Separate mutable outputs per worktree and use supported
pinned caches instead of a shared writable build directory. Cache keys must
respect toolchain, dependency revisions and platform. Do not introduce a new
cache service without a measured need.

Before the first build, exclude `.lake/`, compiled products, local worktrees,
generated documentation and routine logs while preserving source, package pins,
`lake-manifest.json` and required evidence. Keep acceptance receipts compact.
Retain large essential certificates at immutable retrievable locations with
verification instructions; ignored inaccessible data cannot support adoption.
Track package growth and flag new ordinary source/metadata files above a proposed
1 MiB warning threshold, with justified certificate exceptions. This is a review
trigger, not a hard limit or permission for historical cleanup. Ordinary Python
imports/tests should not require Lean; run affected Python checks only where an
interface changes.

Measure setup, incremental proof iteration, clean project rebuild, affected
consumers and replay separately, including memory where practical and aggregate
storage/resource use. Track representation repair, semantic review and integration
waiting as well as proof work. Five agents are an initial capacity choice, not a
throughput claim. The decisive reuse test is whether the second consumer uses
the core without reopening its definitions; do not add an all-agent barrier.

## Failure branches and next actions

| Discriminator | Durable payload | Next action |
|---|---|---|
| Source and formal statement agree; complete proof succeeds | Reviewed statement, proof and dependency closure | Adopt the interface and port the next dependent consumer |
| Proof needs an unstated premise or an implication fails | Smallest missing hypothesis or counterexample, affected source/dependents | Route a source correction through its owner; retain only the restricted formal theorem until reviewed |
| Existing representations cannot express both active consumers faithfully | Concrete mismatch and minimal conversion obligations | Revise the shared representation before expanding; prove adapters for already accepted modules |
| External theorem or certificate is unavailable | Exact conditional interface and missing import/checker obligation | Continue independent algebra; select a dedicated import or certificate task when authorized |
| A target is unstable, absorbed by a stronger result or non-firing | Source disposition and reusable proved sublemmas | Map the accepted replacement or preserve the scoped negative result; do not spend a wave on obsolete premises |
| Build or proof cost exceeds the agreed pilot budget | Reproducible slow obligation, partial checked library and cost record | Reduce the next batch to an identified dependency or propose a different proof/checker architecture before expansion |

## Proposed first implementation assignment

Begin with Wave 0 and the bounded Wave 1 pilot, delivered by the five-agent Lean
team. Codex owns package setup and integration policy, assigns code ownership,
and performs final repository review and integration. The team owns its assigned
Lean implementation and peer reviews; maintainer/GPT resolve substantive
mathematical representation choices. Before launch, prepare the round contract,
agent assignments, build/resource allowance and independent review routing,
then obtain the existing protocol's operations and semantic reviews. This
proposal does not invoke agents.

The pilot return should contain the small dependency crosswalk, shared
definitions, the checked endpoint chain and second consumer, their independent
scope reviews, and a measured recommendation for the next batch. An intermediate
return may adopt the first chain at its own checkpoint. Each return identifies any
source correction and unresolved imported premise. The implementation assignment
can settle toolchain version and resource limits without treating approval of
this long-term strategy as blanket authorization for all later work.
