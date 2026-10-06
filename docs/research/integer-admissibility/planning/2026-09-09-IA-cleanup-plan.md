# IA workspace audit and cleanup plan

Date: 2026-09-09

Status: approved and implemented on 2026-09-09; see the
[reorganization record](2026-09-09-IA-reorg.md) for actual dispositions and
validation. The original audit and recommended sequence follow below.

## 1. Assessment

IA has accumulated a substantial reusable theorem library, but its active
navigation still exposes much of the process used to build it. The first
cleanup should separate current authority, retained source mathematics, and
historical process. Age alone is insufficient: an old theorem can remain a
current dependency, while yesterday's completed draft can already be archival.

The main costs are attention, duplicated reporting, and uncertain status.
The IA tree occupies about 21 MiB of logical file content; moving its compute
returns alone would remove only about 280 KiB from the tracked working tree.
Archiving inside the repository improves navigation but does not reduce Git
history or total tracked content. No history rewriting is proposed.

### Inventory before this plan

| Measure | Observed |
|---|---:|
| Files physically present under IA | 1,241 |
| Files present and tracked | 1,198 |
| Logical file bytes, including ignored/untracked artifacts | 22,023,740 |
| Markdown files | 1,047 |
| Files directly in IA root | 28, including `.DS_Store` |
| Root audit-name Markdown files | 15 |
| Files under all `compute-returns/` folders | 67 / 286,338 bytes |
| Direction epoch documents in IA `directions/` | 25 |
| Program compute companions | 17, plus their README |
| State-packet files, recursively | 87; 60 directly in the folder |
| Canonical consolidation files, recursively | 120 |
| Manuscript V5 files, recursively | 73; 47 directly in its root |
| PDFs physically present under IA | 4; none tracked |
| Tracked files anywhere in `working_data/` | Only `working_data/README.md` |

These are filesystem/index counts, not a Git-object-size measurement. They
include existing user edits and untracked TRA work. No nested `AGENTS.md` was
found under IA, or in its `docs/` and `docs/research/` ancestors.

## 2. Where IA currently stands

This is a document-authority evaluation, not a fresh proof audit or a proposal
to replace the research program.

| Layer | Evidence and assessment | Organization recommendation |
|---|---|---|
| IA strategy | [Direction 16.3](../directions/ia-directions-16.3.md) is the designated active epoch. It selects hidden connections, proper certificates, and scaling, while retaining broader open interfaces. It explicitly establishes neither generic row exclusion nor unrestricted analytic intractability. | Keep one visible active strategy; move historical detail out of the long stable pointer into historical navigation. |
| Local active laboratory | [TRA-05](../shared-research/tractable-row-atlas/directions/tra-directions-05.md) is marked user-adopted and active. Its TW interface concerns window-surviving base histories. | Keep TRA readily accessible; organize it first as the pilot workspace. |
| Latest research record | [TRA work](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work.md) reaches Entry 47. Entry 45 records `TRA-S63`–`S64`, the late successful tail, and unresolved physical transfer; Entries 46–47 record bounded supporting computations. | Preserve these entries and theorem sources. The work ledger is more recent than the direction's summary through Entries 32–34. Treat later proposals as ledger proposals until separately reconciled. |
| Program/local status mismatch | IA 16.3 and the [root pointer](../directions/integer-admissibility-directions.md) select TRA-04/CDIR-04. The edited [compute index](../compute-directions/README.md) and local navigation select TRA-05/CDIR-05. | Reconcile selection at a distinct program checkpoint; do not silently mark the TRA successor as adopted by rewriting a frozen epoch. |
| Theory handoff | [Packet 14](../state-packets/current/ia-state-packet-14.md) and [Delta 02](../state-packets/current/ia-state-delta-14-02.md) are the submitted baseline identified by IA 16.3. Navigation still describes Packet 13.4 as a live WIP predecessor. | Show the submitted baseline first. Review whether 13.4 remains intentionally editable; otherwise retire its WIP status in navigation/provenance without changing frozen packet bytes. |
| Retained theorem sources | RWZ, EIS, XRS, OAC, AOP and other constituent workspaces supply results and method boundaries cited by the current stack. | Dormant route does not imply obsolete mathematics. Keep reusable results/proofs accessible; archive completed process separately. |
| Manuscript | [V5 navigation](../manuscript-v5/navigation/README.md) identifies `manuscript-review.md` as sole canonical source. [Release metadata](../manuscript-v5/release/release.json) says 0.11.2, 2026-08-28. The IA README's disposition table still calls V2 current. | Correct the stale navigation during migration. Confirm submission/distribution status separately; local metadata does not establish current public release status. |

No probe, external theory call, manuscript build, or test suite was run for this
audit. The detailed mathematics and every historical claim were not reverified.

## 3. General workspace layout

The IA root and each research workspace root should contain directories only.
This includes nested research workspaces such as ABC layers. A document-type
folder is allowed to contain files: otherwise the rule would require infinite
nesting. There is no root README exception.

Create only folders actually needed; do not scaffold every workspace with
empty categories.

| Content | Destination within its owning workspace |
|---|---|
| README, current navigation and workspace status | `navigation/` |
| Current and sequential directions; stable direction pointer | `directions/` |
| Append-only research ledgers | `work/` |
| Theoretical results and promoted empirical findings | `results/` |
| Formal proofs and proof sequences | `proofs/` |
| Canonical symbol glossary and concept map | `reference/` |
| Literature source register | `references/` |
| Still-needed claim-verification audits | `audits/` |
| Explicitly requested local implementation/cleanup plans | `planning/` |
| Probe preregistrations | `preregistrations/` |
| Compute program companions | `compute-directions/` |
| Requested external handoff prompts | `prompts/` |
| Received theory returns and dated reconciliation snapshots | `snapshots/` |
| Superseded process material | `archive/<coherent-batch>/` |
| Routine compute reports, logs, data and operational provenance | Repository `working_data/<owner>/...` |

Proposed IA-root placements include `navigation/README.md`,
`directions/integer-admissibility-directions.md`,
`reference/ia-canonical-symbol-glossary.md`, and
`results/ia-canonical-results.md` with its provenance and historical companion.
These are destinations, not moves performed by this audit.

For manuscript V5 use `source/` for the canonical manuscript and bibliography,
`release/` for metadata and submission records, `navigation/` for its index,
and `archive/assembly/` for frozen assembly inputs. Preserve existing figure
bundles with their source dependencies. Update all consumers before changing
the canonical release path.

### Rules requiring coordinated path updates

The previous root-pointer, root-glossary and manuscript release paths are
explicitly named in `AGENTS.md`. The new directory-only rule supersedes that
layout prospectively; existing paths remain authoritative until migration.
The migration must update those instructions, result indexes, active links,
and code consumers together. `docs/research/priorities.md` stays a single-line
pointer to the IA directions folder.

`tools/build_ia_v5_manuscript.py`, `tools/package_ia_v5_arxiv.py`,
`tools/assemble_ia_v5_manuscript.py`, and the V5 figure generators contain
workspace/path assumptions. A blind Markdown-only move would break consumers.
Moving canonical sources without changing their mathematical/editorial content
does not itself justify a manuscript version bump; substantive revisions still
follow the release policy.

## 4. Compute-report disposition

The default is one condensed outcome per completed round in the work ledger,
with operational detail and any longer report in `working_data/`. Reports
should not be duplicated into tracked storage merely because Codex produced
them. Existing policy explicitly allowed intermediate tracked returns; their
presence is not by itself proof of a past rule violation. The prospective
default has now been tightened.

| Existing return folder | Files | Proposed disposition |
|---|---:|---|
| `endpoint-image-tractability/compute-returns/` | 29 | Review against ledger and empirical index, then relocate routine returns under existing owner in `working_data/`. |
| `cross-row-structure/compute-returns/` | 14 | Same; preserve any indispensable certificate dependency explicitly. |
| `target-fiber-testing/compute-returns/` | 9 | Same; retain underpowered/non-firing scope in ledger. |
| `root-word-zero-exclusion/compute-returns/` | 8 | Inspect certificate-named returns individually; a filename does not establish theorem-level promotion. |
| `order-apery-carry/compute-returns/` | 3 | Review each against proved result dependencies before relocation. |
| `fiberwise-rll/compute-returns/` | 1 | Relocate if routine supporting evidence. |
| `tractable-row-atlas/compute-returns/` | 1 | `TRA-finite-01.md` is about 47 KiB and explicitly unpromoted supporting evidence. Relocate after dependency mapping; stop expanding it in tracked storage. |
| IA `compute-returns/` | 2 | Keep `IA16-finite-report.md`: it contains indexed `XRS-E1`–`E2` and `TFT-E1`–`E2`. Move its empirical body to a tracked `results/` home if desired. Separate operational provenance into `working_data/` only after preserving necessary result traceability. |

Existing manifests are present in `working_data/tractable-row-atlas/`,
`working_data/endpoint-image-tractability/`,
`working_data/cross-row-structure/`, and `working_data/target-fiber-testing/`.
For example, TRA's `TRA-c01-01-summary.md` is already the operational home
linked by its recent work entries. Their existence was checked; complete
report-to-manifest-to-data coverage remains a migration acceptance check.

For each relocated report, preserve its exact bytes and original tracked path,
verify destination content, and map the relevant ledger entry and manifest.
If its condensed outcome is missing, append one factual retrospective entry;
do not rewrite earlier ledger entries. Do not promote routine data merely to
keep a tracked report. A reviewed theoretical or empirical result must retain
enough tracked statement, scope and derivation to be understood without local
`working_data/` access.

## 5. Archive candidates

| Batch | Evidence / discriminator | Recommended treatment |
|---|---|---|
| IA root intake audits and reviews | Packet-13.x and IA14/15 intake audits precede the current direction; there are 15 audit-name root files. | Archive completed intake by coherent episode after confirming its theorem/ledger disposition. Keep an unresolved claim audit in `audits/`. |
| Packet construction history | 60 direct files mix submitted packets, provenance, drafts, build notes, scope audits and old planning records. | Separate current packet bundle from `archive/packet-<id>/` and completed build bundles. Packet 13.4's WIP status needs an explicit disposition first. |
| Canonical consolidation | 120 files; an archive already exists, but root CSV inventories, topology tables and process reports remain. | Keep live crosswalks and dependencies used by canonical results; archive completed consolidation waves together. Do not classify all CSVs as probe output. |
| Manuscript V1–V4 | V5 is the declared canonical manuscript workspace. | After checking V5 dependencies, retain prior manuscript workspaces under a manuscript-history archive or clearly historical navigation. Preserve proof sources and source hashes. |
| V5 assembly inputs | Its README explicitly freezes section drafts, introduction variants, appendix drafts and `components/`. | Archive the complete assembly bundle with figures/checksums; keep canonical manuscript, release metadata and current submission material accessible. |
| Dormant method process | IA README identifies SZA as dormant, SSR as completed, AOP local direction as frozen, and BHC as on hold. | Archive closed audits, consumed prompts and completed planning artifacts inside each workspace. Retain results/proofs and necessary work history. Do not archive an entire source workspace based on age alone. |
| Long ledgers | TRA about 128 KiB / 47 entries; XRS about 108 KiB; EIS about 103 KiB; RWZ about 83 KiB. | Assess current seed usefulness. Close oversized active ledgers with an appended handoff and start a numbered successor in `work/`; retain predecessors unchanged. Do not rotate already historical ledgers unnecessarily. |
| Loose preregistrations | CTF, SZA, SSR and EIS contain root-level preregistration files. | Move to `preregistrations/` or a completed-run archive after checking the referenced run; retain preregistration identity. |
| Generated/cache artifacts | Four untracked PDFs, `.DS_Store`, and Python bytecode occur in the tree. | Inventory separately. Retain or relocate PDFs; remove generated-looking artifacts only in an explicitly approved cleanup batch. None is deleted here. |

Historical `TODO.md` files were not used as queues or read for task selection.
An archive review may classify them as provenance without reviving their tasks.

## 6. Ordered implementation checklist

- [x] Inventory IA, inspect repository rules, current pointers, recent TRA work,
  packet/manuscript status, return folders, representative local manifests,
  and explicit code path consumers.
- [x] Record directory-only research workspace roots and the local compute-report
  default in `AGENTS.md`, including the promoted-result exception.
- [x] **P0 — Freeze a migration baseline.** Record per-file status, source/destination
  map and hashes for the proposed batch. Preserve all pre-existing dirty work,
  including untracked TRA audits, snapshots, prompts, tools and preregistrations.
  Compare the baseline immediately before applying moves to detect ongoing edits.
- [x] **P0 — Resolve status separately from relocation.** Confirm the intended
  IA/TRA selection, Packet 13.4 disposition and manuscript navigation status.
  A changed active debt/order requires the governed successor direction;
  relocation alone does not authorize strategy adoption.
- [x] **P1 — Pilot TRA.** Move root navigation, work, result and audit files into
  their type folders. Relocate the supporting compute report with its dependency
  map. Validate the pilot before applying its pattern elsewhere.
- [x] **P1 — Organize IA program files.** Relocate root pointers, canonical
  references/results and reviews. Update rule paths and program-level consumers.
  Preserve one-way governance: local workspace navigation must not acquire IA
  epoch/debt/compute-gate links.
- [x] **P1 — Process routine compute returns.** Review all 67 files by evidence
  class; record retain/relocate and ledger/manifest mapping for each. Preserve
  the indexed IA16 empirical report. Verify local copies before removing tracked
  duplicates in the approved migration.
- [x] **P2 — Archive completed process.** Apply the discriminators above to
  packet builds, consolidation waves, intake bundles and manuscript assembly.
  Archive consumed prompts with their associated handoff identity where useful.
  Keep active navigation short; let archive indexes carry historical detail.
- [x] **P2 — Organize remaining workspace roots.** Cover nested ABC workspaces
  as well as immediate IA children. Move old root preregistrations and source
  registers into their purpose folders. Leave leaf document folders usable.
- [x] **P2 — Rotate active ledgers if needed.** Add a closing handoff and a
  compact successor seed; preserve entry numbers and prior content.
- [x] **P3 — Add a narrow layout check.** Explicitly register workspace roots
  and reject newly introduced direct files there. Do not infer that every
  directory is a workspace. Detect broken active links and new routine tracked
  returns; allow declared promoted findings and requested tracked handoffs.

### Migration acceptance criteria

1. Every in-scope workspace root contains directories only, with navigation
   reachable through its parent index. Leaf folders may contain documents.
2. Each moved file has a verified destination and a recorded old-to-new path.
   No generated artifact is silently discarded; no notebook is moved without
   its required reusable-code/test inventory.
3. Active relative links, result-index links, fragment anchors, code consumers,
   rule paths and manuscript dependencies resolve. Record pre-existing broken
   links separately from migration regressions.
4. Frozen packets, submitted prompts, source snapshots, historical directions
   and earlier ledger entries retain their bytes. Because changing directory
   depth can break their relative links, prefer moving dependency bundles with
   their topology intact; otherwise use an external relocation index for old
   paths. Do not add loose root redirect files or silently repair immutable text.
5. Routine reports have local manifests and condensed ledger outcomes. Promoted
   results remain tracked and understandable. Do not duplicate raw output between
   workspaces or delete a certificate needed by a proved claim.
6. Only one active direction/companion per governed scope is advertised. No
   archival step changes theorem status, adopts a proof route, or triggers a run.
7. Validate documentation paths and whitespace. If build code changes, run only
   relevant focused checks; no full test suite unless expressly requested.

## 7. Original audit scope and recommended first batch

This audit fully inventories paths and sizes, but samples document content and
operational manifests. It does not certify every historical result's status,
every link, all run authorization/streaming records, or external publication
state. The filesystem does not establish which artifacts were authored by
Codex versus the user, so candidates are classified by role and dependencies.

Recommended first execution batch: TRA layout plus routine report relocation,
followed by IA root layout. Treat packet/manuscript archival as a separate
dependency-sensitive batch. Keep this as a local cleanup plan; do not introduce
a global research queue or a second IA debt register.


## Execution disposition

The authorized organization work is complete; the execution record governs
current paths and validation status. Administrative navigation now distinguishes
the unchanged IA epoch from its adopted local successor. A substantive strategy
reconciliation was deliberately not folded into relocation. TRA received a
ledger successor; other ledgers were retained after the size/status assessment.
Canonical crosswalk inputs remain accessible under `reference/`. Frozen record
links use the relocation resolver where byte preservation prevents direct repair.
