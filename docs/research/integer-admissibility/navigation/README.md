# Integer admissibility

Updated: 2026-09-21. Entry point for the IA research program.

IA studies the arithmetic and structural conditions under which Collatz cycle
candidates can be integer-admissible. Research is organized by three closure
questions, with a separate home for shared laboratories and independent
signed-domain work. Each specialist workspace retains its own theorem sources,
proofs and chronological work record.

## Research groups

| Group | Main question | Where to begin |
|---|---|---|
| [Descent and completion](../descent-completion/navigation/README.md) | Can a hypothetical zero force a proper legal descendant, or can the exposed minimal parent required by completion be excluded? | [Latest local directions](../descent-completion/directions/DC-directions-02.md); common-parent barriers. Program selection remains in the IA pointer below. |
| [Direct exclusion](../direct-exclusion/navigation/README.md) | Can zero-necessary arithmetic or geometric restrictions reject a legal class without constructing another zero? | [Portfolio direction](../direct-exclusion/directions/direct-exclusion-directions.md); [preimage cover](../direct-exclusion/preimage-cover/navigation/README.md) and [geometric complexity](../direct-exclusion/geometric-complexity/navigation/README.md), alongside the retained specialist libraries. |
| [Certificates and method limits](../certificate-closure/navigation/README.md) | Can sound rejection certificates cover every required candidate under an explicit observation model, and what limits does that model impose? | [Local directions](../certificate-closure/directions/CC-directions-01.md); target-sensitive observations, incidence, partitions and decision versus reconstruction. |
| [Shared research](../shared-research/navigation/README.md) | Which structures, laboratories and separately typed domains support work across the thrusts? | [Tractable row atlas](../shared-research/tractable-row-atlas/navigation/README.md), resonant structures, scale questions, signed domains and shared bound proofs. |

The [workspace index](workspaces.md) lists every constituent workspace.
The shared group is not a fourth closure thrust. A workspace's location gives
it a primary home; results remain available to other groups under their proved
hypotheses. Folder placement neither activates a dormant route nor retires its
source mathematics.

## Cross-agent coordination

The [cross-agent coordination protocol](../coordination/README.md) governs
substantial research rounds between the human maintainer, repository-connected
theory agents, local Codex, and optional API agents. It uses the repository as
the shared memory while leaving mathematical truth in the owning results/work
files and current priorities in directions.

## Program direction and current records

The [program direction pointer](../directions/integer-admissibility-directions.md)
selects the active epoch and is the authority for program selection.
The selected direction contains its continuity audit; local revisions below do
not silently change that selection.
Read that direction for program-level interfaces and selection, then the
relevant group and workspace directions for their detailed local contracts.

Recent research records are available through the [direct-exclusion portfolio](../direct-exclusion/directions/direct-exclusion-directions.md),
[preimage-cover ledger](../direct-exclusion/preimage-cover/work/DX-work-01.md),
[geometric-complexity ledger](../direct-exclusion/geometric-complexity/work/GC-work-01.md),
and [TRA ledger](../shared-research/tractable-row-atlas/work/tractable-row-atlas-work-02.md).
These records preserve later local work without implying that every proposal
has become program direction.

## Theory library and handoffs

- [Canonical results](../results/ia-canonical-results.md) and
  [historical/negative companion](../results/ia-canonical-historical-results.md).
- [Theory result index](../../theory-result-index.md) and
  [empirical result index](../../empirical-result-index.md) for promoted sources
  across workspaces; [IA16 empirical report](../results/IA16-finite-report.md).
- [Canonical symbols](../reference/ia-canonical-symbol-glossary.md),
  [concept map](../reference/ia-canonical-concept-map.md) and
  [structural heuristics](../reference/ia-structural-heuristics.md).
- [Compact/selection standard](../../compact-theory-standard.md): read source
  sections directly; create reviewed compacts only for task/reuse needs.
- [Preserved state-packet navigation](../state-packets/navigation/README.md): submitted
  Packet 14 and Delta 02, prepared additive Delta 03, and the modular pilot
  selections. Routine packet maintenance is retired. Packets preserve their stated scope and submission identities;
  they do not automatically include later ledger work.
- [Canonical consolidation](../canonical-results-consolidation/navigation/README.md)
  for the shared proof-library crosswalks and provenance.

## Manuscript and storage

[Manuscript V5](../manuscript-v5/navigation/README.md) owns the manuscript source
and release metadata. Its release version is independent of research direction
and packet numbering.

Research-group roots contain specialist workspaces and purpose-specific
folders. Program-level `directions/`, `results/`, `reference/`, `state-packets/`
and other infrastructure remain shared. Navigation lives in `navigation/`;
chronological research records live in `work/`. Routine probe outputs and
operational manifests stay under their existing `working_data/` owners.

## Organization and history

- [IA17 reconciliation](../snapshots/ia17-adoption-2026-09-15.md).
- [Thrust adoption](../snapshots/ia-thrust-adoption-2026-09-11.md) and
  [coverage map](../planning/IA-thrust-coverage.md).
- [Workspace relocation record](../planning/IA-thrust-moves-01.md) and
  [layout registry](../planning/IA-layout.json).
- [Earlier cleanup and preservation record](../planning/2026-09-09-IA-reorg.md).
- [Historical program material](../archive/README.md),
  [direction sequence](../directions/) and
  [compute-program history](../compute-directions/README.md).

Frozen records retain their original text, including historical paths. Resolve
an old repository path with `tools/ia_layout.py --resolve OLD_PATH`; resolve a
relative link in a frozen record with
`tools/ia_layout.py --resolve SOURCE --link RELATIVE_TARGET`.
