# Compact theory, packet and prompt building rules

Date: 2026-09-19. Status: accepted modular contract, including the user-approved
compact-companion production and focused-prompt selection workflow.
No new theory packet is drafted or declared current by this document.

Maintainer update, 2026-09-21: routine packet production and maintenance are
retired. The packet-family build/adoption provisions below are historical;
preserve existing artifacts as scoped transitional sources. Mathematical
fidelity, declared coverage, prerequisites and independent-review rules remain
applicable to local compact theory and directly assembled API inputs under the
[compact standard](../../../compact-theory-standard.md). Do not rebuild this
collection merely to populate a new compact interface.

## 0. Build compact theory at the source

The production chain is results/proofs → compact companions → packets →
focused prompts. Use the [compact theory standard](../../../compact-theory-standard.md)
for companion placement and maintenance. This document supplies the shared
mathematical compression rules; companions are not a second competing format.

Apply §2's mathematical content boundary, §3's explicit context/import checks,
§4's lossless accounting, §5's limitation-summary rules, and §8's semantic
review to the companion's **declared covered statements** as they are produced.
Preserve source IDs, statuses, domains and all reusable consequences. During
incremental adoption a companion may cover only named results, without claiming
whole-file or whole-packet completeness. Packet-family allocation and the
collection crosswalk remain at the packet level.

Results retain complete proofs and useful mathematical explanation. Companions
state their minimal precise mathematical interfaces, omitting derivations by
default. Independent source-to-statement review occurs when those interfaces
are created or changed. Packet construction then composes reviewed statements,
resolves shared setup and checks coverage; it does not routinely recompress
the source proofs. Older sources are converted on demand for an actual handoff.

## 1. Five composable theory packets

| Packet family | Owning folder | Mathematical scope |
|---|---|---|
| `SP15-DC` | `descent-completion/state-packets/` | Descent, completion, legal neutral sources, typed response and the exact limits of those mechanisms. |
| `SP15-DX` | `direct-exclusion/state-packets/` | Parent-only arithmetic/geometric restrictions, class exclusions and their precise model/coverage limitations. |
| `SP15-CC` | `certificate-closure/state-packets/` | Observation and certificate models, sound covers, policies, information boundaries and enriched incidence. |
| `SP15-SH` | `shared-research/state-packets/` | Shared Foundations: common setup and selected foundational definitions/results drawn from any authoritative workspace. |
| `SP15-SR` | `specialized-research/state-packets/` | Specialized theory outside the three main thrusts, including the complete primary TRA presentation and other assigned specialist workspaces. |

The union of these five families is the losslessly accounted successor
collection to SP14, its deltas and later reviewed theory. Shared Foundations
supplies reusable setup and foundational mathematics; specialized research
holds substantive libraries that are optional context for a thrust task.
Specialized placement is not research demotion.

**Workspace unity:** each source workspace has one primary packet home for
its complete retained mathematical presentation. Do not divide that workspace's
primary results among packets merely to shorten them. Source workspace folders,
proof files and stable result codes remain authoritative independently of
packet presentation. Packet allocation does not itself relocate source files.

**TRA's primary home is Specialized Research (`SP15-SR`).** Its definitions
and selected foundational results may also appear in Shared Foundations.
This does not move the rest of TRA into the compulsory setup or split its
primary presentation. Physical source-folder relocation is a separate layout
operation; the packet contract records the intended specialized ownership.

### Foundational imports from any workspace

Shared Foundations may pull from any workspace, regardless of where it is
nested or which packet owns its primary presentation. Two import types are
explicitly permitted:

- **Definition-only:** select a reusable object, notation, domain or coordinate
  convention, with all definitions and hypotheses needed to make it meaningful.
  No associated theorem family needs to be imported. A definition import does
  not silently assert existence, uniqueness, equivalence or a structural property;
  any such assertion needs its own proved import.
- **Foundational result:** select an exact reusable theorem or interface that
  supplies common mathematical prerequisites, retaining its full hypotheses,
  status and required definitions. Foundational does not mean merely useful,
  recent or large; record the common setup/dependency role justifying selection.

This is an exception to presentation deduplication, not to source authority.
The primary workspace packet may retain the same definitions/results in its
coherent presentation or use an explicit Shared Foundations import for their
content. In either case, its complete workspace module accounts for them.
Limited duplication is permitted when it serves foundational reuse: preserve
source result IDs, source versions, hypotheses and mathematical meaning.
Definitions without result codes receive stable source-section identities;
packet-local export IDs must not masquerade as new source theorems.

Record the primary presentation, every foundational duplicate, its exact
selected scope and its consumers in the collection crosswalk. Differences in
notation or specialization require an explicit equivalence/scope mapping.
On source revision, review every recorded copy and affected dependency; never
silently update one copy while treating another as the same theorem version.

Shared Foundations imports mathematics directly from authoritative sources,
not a dependency on the specialized or thrust packet that presents those
sources. It must supply its own setup and prerequisites. Thus a definition or
result extracted from TRA can be used by a thrust with Shared Foundations
alone, without attaching the entire specialized packet. Definitions/results
with unresolved prerequisite chains remain out of foundations until those
prerequisites are supplied and checked.

## 2. Content boundary

A theory packet contains only:

- definitions, domains, hypotheses and proved/imported/conditional statements;
- exact mathematical counterexamples, nonimplications and scope boundaries;
- enough local context to use every retained statement correctly; and
- compact limitation summaries satisfying §5.

It contains no research direction, open-interface segment, priority, proposed
next theorem, compute plan, work order, operational history or empirical
observation. A conditional theorem states its hypothesis explicitly; it does
not turn that hypothesis into an open-task list. Exact “does not imply”
statements may remain where needed to prevent misuse.

Open research questions remain in local and program directions. Every open
item inherited from an older packet receives an explicit source-to-directions
transfer in construction provenance. Leaving a packet is not closing or
demoting that question. No packet needs a directions file to interpret its
mathematics.

## 3. Versioned composition and self-containment

First release IDs: `SP15-DC-01`, `SP15-DX-01`, `SP15-CC-01`,
`SP15-SH-01`, and `SP15-SR-01`. Each family advances independently. The `15` identifies this
successor collection; revision numbers have no relation to IA direction epochs
or Python/manuscript versions. Stable source result codes are preserved.

Each packet is divided into stable, named mathematical modules. A module's
retained definitions and conclusions have unambiguous IDs. Renaming a module
requires an alias/disposition record; source theorem codes are not renumbered.

**Self-containment is checked on the declared assembly:** a packet either
stands alone or names exact versions and modules that must accompany it.
Dependencies are explicit, finite and acyclic. There are no implicit imports
from another packet, the repository, a prior chat or an unspecified “latest”
version. Thrust and specialized packets do not need to repeat shared setup;
they are complete when paired with the exact Shared Foundations modules they
import. Foundational duplicates follow §1; all other repetition requires an
explicit mathematical or self-containment justification.

Construction provenance records for each release:

- packet/module IDs and exact revisions;
- required imports, including the hypotheses actually used;
- exported statement IDs and authoritative source identities; and
- exact attachment files and content hashes at the reviewed/sent checkpoint.

The theory-facing module states the mathematical dependency by its exact
packet/module identity. Paths, hashes and build logs stay in provenance.
Every imported definition/theorem is available in the supplied assembly;
a code or link to an unattached file does not satisfy self-containment.

Typical assemblies are foundations + descent, foundations + direct,
foundations + certificates, or foundations + specialized. A task may add a
specialized packet/module when it needs its substantive theory. Foundational
extracts alone do not require that attachment. Shared Foundations has no
dependency on any thrust or specialized packet. If a cycle appears, include
the required authoritative prerequisite content in foundations or remove the
foundational extract; do not split a workspace's primary home to break the cycle.

Default focused prompts select the pertinent reviewed modules/statements and
their prerequisites for use, under §10. Attaching whole packets requires a
task-relevance justification and the same final review. Selective assemblies
have a provenance manifest and a fresh dependency/symbol check; they are not
advertised as complete packets. All omitted results remain accounted for in
the maintained five-packet collection.

Prerequisites for use are the definitions, hypotheses, coordinate maps and
referenced statements needed to interpret and apply a supplied theorem. Its
proof-only dependencies are recorded in source provenance; they need not all
be attached when its statement is already usable. A task auditing or extending
the proof may require a specifically selected derivation and its dependencies.

## 4. Lossless result accounting and removal

Begin with SP14 + cumulative Delta 02 + additive Delta 03. The baseline-only
revision-01 build remains preserved. The user subsequently authorized expanded
intake, method-limit/closure grouping and scope review for revision 02. Add
later reviewed results at a pinned cutoff, including named subresults,
untagged reusable claims and members of previously compacted groups. Do not
assume that the deltas, index headings or a keyword scan enumerate all results.
Canonical result files and their integration audits govern theorem status;
raw returns and work ledgers help locate missing intake but do not confer proof.

Maintain one collection-wide construction crosswalk under the program packet
workspace. Group-specific provenance references its rows; do not create separate
competing inventories. It is a result-accounting record, not a research queue
or debt register, and is never required as mathematical context for a handoff.

Every input receives exactly one primary disposition and destination within
its workspace's primary packet home. Foundational extracts/duplicates are
additional linked occurrences, not competing primary dispositions:

| Disposition | Requirement |
|---|---|
| Retain/restatement | Full reusable content and scope at a named packet/module location. |
| Merge/subsume | A retained statement logically contains the predecessor's reusable consequences under all its retained hypotheses/domains. Preserve weaker-hypothesis or different-domain cases separately. |
| Deduplicate or track a foundational duplicate | Exact identity/equivalence and one primary destination; other appearances are declared imports or explicit foundational copies under §1. |
| Compact limitation | The complete §5 test, an explicit list of affected inputs and the retained positive exports. |
| Remove as obsolete | One of the three evidence-backed conditions below, with its exact supporting theorem, correction or domain proof. |
| Transfer non-theory material | Inherited open interfaces go to directions; eligible promoted evidence goes to a separate empirical packet; excluded probe/process material receives its proper provenance/evidence classification. This is not theorem removal. |
| Await verification | Unreviewed or inconsistent claims remain visible in intake provenance. They cannot be silently omitted or promoted; an unresolved row prevents declaring intake complete. |

**Absent an explicit user-approved selection exception, only obsolete results
may be removed entirely from working theory-packet content.** For this contract, obsolete means:

1. **Proved superseded:** a retained replacement covers every independently
   reusable consequence and domain of the earlier statement.
2. **Inaccurate:** a verified correction or counterexample invalidates the
   earlier statement. Retain the corrected statement and any essential
   nonimplication needed to prevent reuse of the error.
3. **Unreachable:** a proved incompatibility or empty-domain theorem shows
   that the result's hypotheses cannot arise throughout its entire retained
   mathematical scope. An empty probe panel, inactive task, currently unused
   dependency or lack of a known construction is not unreachability. A
   surviving signed, noncoprime, auxiliary or weaker-hypothesis use prevents
   complete removal on this ground.

Every removal remains traceable in the crosswalk and preserved source/history.
“Old,” “paused,” “not currently selected,” “too long,” “method limited” and
“not in the current proof spine” are not removal justifications. A demoted
method with accurate, non-obsolete mathematics keeps an explicit or compact
working-packet presentation. Packet presentation and research activation are
separate decisions.

Minimum crosswalk fields: input ID/source and version; statement/status;
domain, hypotheses and quantifiers; dependencies; primary family/module/tag;
disposition; exact subsuming/limiting/correcting result; surviving scope;
review status; foundational definition/result selection reason; and every
duplicate/import occurrence with its pinned source identity. Each grouped range enumerates all its members, including named
subresults. No unexplained source-only bucket is allowed for valid theory.

## 5. Compact limitation summaries

A group summary must state:

- the exact object, observation model, move class or parameter family;
- what its retained mathematics does establish;
- the precise failed implication, reconstruction equivalence, counterfamily
  or proved limitation, including every material hypothesis;
- the remaining scope that the limitation does not refute; and
- every independently useful positive export, locally or through a declared
  supplied dependency.

Mathematical status and presentation disposition are distinct. A proved
identity remains proved when presented beside a limitation. “Conditional,”
“falsified,” “insufficient,” “superseded” and “unreachable” are not synonyms.
A limitation of a method does not logically subsume all its earlier algebra.
A title or list of result codes is not a mathematical summary.

For example, a finite periodic-carry obstruction keeps its specified orbit-
periodicity assumptions; fixed-channel information loss is not a theorem
against all scalar methods; complex occupied-phase minimal counterfamilies
do not exclude every zero-specific structural law. These scope checks are
mandatory even if retaining them reduces the compression gain.

This section records mathematical boundaries, not “next steps.” A compact
summary need not enumerate a research program; that interpretation belongs in
directions. It must, however, prevent a scoped limitation from being read as
unrestricted impossibility.

## 6. Separate empirical packets

Empirical state packets are optional, separately versioned companions. They
are not part of the five theory-packet deliverables and are not automatically
attached. Their content never serves as a proved theorem premise.

Eligibility requires a promoted, persistent empirical finding with an exact
source and still-relevant domain, not obsolete/superseded or retained solely
as evidence for a closed route. The empirical index and canonical report are
the starting registry; promotion alone does not establish current relevance.
Routine numerical/probe outcomes, raw panels, logs and operational manifests
remain excluded, including recent probes adjacent to promoted theory.

Each retained finding states its predicate, exact domain, essential values,
uncertainty or exhaustive scope, and non-extrapolation boundary. Mathematical
notation is shared consistently with the supplied theory packets. Reproduction
commands, paths and hashes belong in its separate provenance companion.

Numerical constants in proved bounds, explicit symbolic witnesses and
exceptional theorem-level certificates are classified by their mathematical
status and actual promotion basis. They are not automatically empirical
because they contain numbers, and exact arithmetic alone does not promote an
ordinary census into theory.

## 7. Folder and document conventions

Each owning group uses `state-packets/` as a directory-only packet container:

- `navigation/`: packet status and entry links;
- `planning/`: build scope and review briefs;
- `drafts/`: working theory packet, created when drafting starts;
- `provenance/`: per-release source/import/disposition records;
- `reviews/`: independent findings and their resolutions;
- `current/`: adopted packet revisions; and
- `archive/`: preserved predecessors, with `pilots/` for existing pilot material.

Create document folders as they become useful; do not create dummy packet,
result, review or output files. The initial scaffolds contain navigation and
build briefs. Draft/provenance/review/current content follows the reviewed
build rules, not placeholder claims of completeness.

Proposed file pair for the first descent release is `SP15-DC-01.md` and
`SP15-DC-01-provenance.md`; use the corresponding group code for the other
four. A draft lives under `drafts/` and is not current. Canonical theorem
sources remain in their existing results/proof files.

Packet-level draft/review/adoption status, dates and intake history belong in
provenance or navigation. Theory headers retain the packet identity and exact
required dependency identities. Mathematical claim status (proved, conditional,
falsified) remains with the statement.

Each theory packet has a small identity/import declaration, required setup,
reusable mathematical modules, and exact limitation/scope statements. It has
no open-questions section, canonical-source inventory or directions narrative.
References and imports must remain sufficient for every supported assembly.

The program packet workspace retains the baseline, shared building rules,
collection intake/crosswalk and assembly records. It does not acquire a sixth
theory packet or duplicate the Shared Foundations packet's mathematical content.

## 8. Build, review and release gates

1. Pin the baseline and source cutoff; inventory first, then allocate a primary
   packet home for each workspace across all five packets, then map every result
   within that home and record any foundational extracts. Preserve existing source and
   packet identities, including the narrow pilots.
2. Compose each packet from reviewed compact companions against the complete
   inventory. For needed legacy material, produce and review its compact
   statement first. Verify claims found only in work/returns before intake.
   Resolve shared definitions and dependency ownership before composition.
3. Perform claim-by-claim retention, grouping and obsolete-result review. Every
   removal needs evidence under §4; every grouped family passes §5. Check
   incoming theorem dependencies before removing a statement or definition.
4. Validate each packet with its declared dependencies: definitions, domains,
   quantifiers, status, sign/gcd branches, source fidelity, exact import versions,
   unique tags, balanced math, reference resolution and unchanged frozen bytes.
   Mechanically complete IDs are necessary but do not prove semantic coverage.
5. Independently review new/changed compact statements against their sources.
   Review each packet separately, then check the assembled collection for gaps,
   duplicates, incompatible definitions and cyclic imports. Independent review
   remains a promotion requirement for major rebuilt packets; it need not be
   one simultaneous review of five large bodies. Routine companion and prompt
   reviews are required workflow, not an additional user-permission step.
   Explicit packet adoption remains governed by step 7.
6. Individual packets may be adopted after their own scope/import review even
   while other families are unfinished. Declare the **collection** a lossless
   SP14 successor only after every input row and inherited open/evidence
   transfer is accounted for. Keep baseline attachments available during the
   transition; do not advertise partial builds as complete replacements.
7. Update current pointers on explicit adoption. Freeze exact packet bytes at
   the user-initiated send event; reviewed dependency versions are pinned even
   before sending. A changed import requires revalidation of affected consumers,
   not automatic relabeling of all five packet families.

## 9. Current build boundary

The four local families now have expanded revision-02 review drafts. Revision 01
and Shared Foundations SP15-SH-01 remain unchanged. The later user instruction
authorizes theory intake beyond SP14/deltas and conservative limitation/closure
compression, with the [scope audit](../provenance/SP15-scope-audit-02.md) recording
coverage and remaining independent review. No draft is adopted or sent.

A method limitation retains positive exports and non-refuted domains. A closure
heading is reserved for the exactly excluded domain or expressly conditional
closure theorem. Packet grouping is not adoption of a research demotion.

The [initial audit](../planning/SP15-contract-audit.md) and revision-01 intake
records remain historical construction context. Separate empirical packet
selection is not part of this theory expansion.


## Formula-first import and selection review

Import mathematical statements, not their accompanying discussion. Prefer
$\forall$, $\exists$, $\exists!$, $\nexists$, $\Rightarrow$, $\iff$,
cardinalities and explicit domains to equivalent prose. Retain words only
when they express a truth-critical scope condition, nonimplication or
mathematical statement more clearly. Extract any unique mathematical
conclusion from discussion before deleting its narrative; preserve its
hypotheses and tag. Never convert “not established” into “proved false.”
Provenance, review status, motivation and strategic interpretation remain
outside packet bodies. Renaming a discussion block is not compression.

Small finite examples are assessed by contribution, not size alone: preserve
counterexamples needed to prevent false imports and certificates discharging
named proof obligations. For each proposed exclusion record its contribution,
dependencies, exact domain, rationale and available general or stronger
replacement. A stronger bound does not imply a strict-gap witness unless
proved to do so. Cycle-scale applicability must be stated with the model and
hypotheses; a rational relaxation theorem is not integer-cycle exclusion.

An explicit user-approved selection exception may omit a valid finite
illustration while preserving its source and recording the lost illustrative
claim separately from retained general theory. This is not obsolescence or
a lossless subsumption claim. The current exception is GC-R6a: exclude its
single-row numerical display, retain qualified local evidence and GC-R6,
with GC-R6b/R7 supplying uniform bounds and exact height-one placement.
Other candidates require a separate selection decision; no blanket finite-
example exclusion is authorized.

This restriction concerns removal from the maintained packet collection.
Task-specific omission from a focused prompt follows §10 and needs no separate
theorem-removal decision. Companion compression also follows the formula-first
rules above within its declared coverage.

## 10. Focused prompt building and review

These rules apply equally to user-submitted and `tnh-gen` prompts. A packet is
the reusable theory object from which a prompt selects; the prompt is the
tailored task and its supplied mathematical foundation. Preserve source packets.

1. State the structural question and the adversarial alternatives it should
   discriminate. Apply the governing direction's research-investment rule to
   AI reasoning rounds as well as bounded probes; finite bound extension is
   not a default objective.
2. Select the strongest applicable theory. Each inclusion must support the
   target, define a used object, supply a necessary premise, or prevent a
   specific known false route. Retain weaker/different-domain results when
   their extra scope is needed. Recency, adjacency and available context space
   are not selection reasons. Prefer pertinent general statements to lists
   of row-specific specializations.
3. Supply the prerequisites for use defined in §3. Resolve common contexts and
   symbols once across the complete assembly. The receiving agent must need
   neither repository access nor earlier chat. A link or unexplained source
   code alone does not supply a missing premise.
4. Omit derivations by default. Include one only when the task needs its
   mechanism, requests its audit/extension, or otherwise cannot correctly use
   the statement. Select only the necessary passage. Preserve exact witness
   constructions and model restrictions when they are the result itself.
5. Separate the tailored questions from pure theory. Add empirical/probe
   material only when pertinent to the task's alternatives, with its exact
   finite scope and non-extrapolation boundary; do not silently promote it to
   a theorem premise. Keep operational history, paths, hashes and selection
   rationale in provenance unless they are the subject of the task.
6. Independently review the **final supplied assembly** for correctness,
   relevance, compactness and self-containment. The reviewer must be distinct
   from the author: a separate review agent or identified independent human.
   Existing statement reviews may be reused for unchanged imports; they do
   not replace this task-specific selection review. A single independent
   reviewer may cover both gates if both verdicts are explicit.
7. Record exact source/assembly versions, selected IDs and their roles, findings,
   corrections and verdict in concise existing workspace review/provenance
   records. Resolve material findings before marking the prompt ready. A
   mathematics or selection change requires review of the affected assembly;
   no unrelated unchanged work needs to be repeated. If independent review
   is unavailable, label the artifact an unreviewed draft.

There is no target compression ratio: retain everything needed for sound use,
then remove what does not serve the task. Mathematical abstraction should
reduce the reader's conceptual burden, not merely the character count.
Scope qualifications take priority over brevity. Prompt selection does not
delete or demote theory from the maintained packet collection.

Preserve frozen/sent payloads. Changed selections receive a new handoff
revision and affected review. Review is not authorization to invoke an external
model, run a probe, or send revised private material; `AGENTS.md` and the user's
existing task-specific authorization govern those actions.
