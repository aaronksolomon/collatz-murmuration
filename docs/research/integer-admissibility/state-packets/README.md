# Integer-Admissibility State Packets

This folder contains reusable state captures for theory agents. A state packet
supplies the critical mathematical state needed for a broad theory pass; the
request for that pass is supplied separately.

Packet 09 v4 established the target structure. Packet 10 governed the
2026-08-05 through 2026-08-08 adversarial-pseudocycle GPT theory round and is
now immutable. Packet 11 is the frozen baseline used in the subsequent SZA
theory round. Packet 12 is the frozen accepted handoff used for the first
post-SZA/post-SSR theory return. Packet 12.1 is the frozen pre-Direction-03
minor revision. Packet 12.2 is the frozen artifact used for an AOP handoff.
Packet 12.3 is the frozen corrected, AOP-refreshed, and reduction-audited
pre-Direction-11 handoff used with the IA Direction 10 open-theory prompt. It
selectively retains the exact AOP backbone needed for the surviving
residue-gap and proper-first-hit anti-concentration interfaces through
`AOP-R43`, while naming the omitted deprecated mechanisms only at their
stopping boundary. Its submitted bytes are immutable; any further packet
revision requires a successor number. Packet 12.2 remains byte-identical to
its recorded handoff identity.
Packet 13 is the audited broad-state draft used for the 2026-08-20 theory
return. Packet 13.1 attempted to restore omitted Frobenius typing and import
`RWZ-R29` and `EIS-R16`, but is withdrawn: it paired the reflected cell
$au-bz$ with the unreflected positive-mass weight, invalidating its
`RWZ-R29e` consequences. Neither Packet 13 nor Packet 13.1 is current.
Packet 13.2 is the coordinate-correct predecessor in the current packet line.
Packet 13.3 is the frozen audited promotion of the comparative v2
mathematical body supplied for the 2026-08-22 unification and direction-
discernment return. Packet 13.4 is the current live working minor successor;
it is not frozen, promoted for use, or used in an external handoff. It
restores the inherited `RE-R2` triangular-monodromy splitting theorem and now
imports the audited `EIS-R26`--`EIS-R30` rational carry-torsor, cyclic carry-
section, exact ternary-genealogy, and signed-rectification layer together with
the temporal-channel result `XRS-R19`. The Packet-13.3/13.4 line also retains
`RWZ-R30`, raises the supplied displayed-row containment floor to $k\ge23$,
and leaves cyclic inverse classification, positive one-sided rectification,
high-rank containment, and the endpoint zero fiber open. Its mutable audit
record is
[`ia-state-provenance-13.4.md`](./ia-state-provenance-13.4.md). Packet 13.3
remains immutable at its recorded theory-round identity.
The draft
[`post-13.4 delta`](./ia-state-delta-13.4.md) records the later
`EIS-R31`--`EIS-R34`, `XRS-R20`--`XRS-R24`, and `BHC-R1`--`BHC-R13`
theorem boundary only. Its
[`provenance companion`](./ia-state-delta-13.4-provenance.md) records sources,
exclusions, notation decisions, and validation. Neither artifact is part of
Packet 13.4 or an external handoff.
The packet line compresses
the exact theorem state
through `SZA-R22` and `SSR-R5`, retains the reviewed `SZA-E1` and `SSR-E1`
finite boundaries, and presents the current Direction 12 theorem interfaces
request-neutrally. Strategy, priorities, and work order stay outside the
packet. The goal is not
maximal compactness or exhaustive repository coverage. The goal is an
accurate, clear, self-contained account of the full current theorem spine, the
important open interfaces, and the historical routes whose failure still
shapes the problem.

## Current Target

A current state packet is:

- **self-contained:** every retained nonstandard symbol, hypothesis, domain,
  and conclusion is defined in the packet;
- **theory-first:** proved and conditional theoretical structure receives the
  fullest treatment; empirical material is retained only where it materially
  changes the theoretical state;
- **formula-first:** use compact mathematical statements whenever they express
  the result more clearly and economically than prose;
- **spine-complete:** retain the whole live theorem spine, including inherited
  results still used by the current layer; do not mistake historical age for
  mathematical obsolescence;
- **historically guarded:** retain false, closed, or insufficient routes at
  the weakest exact boundary needed to prevent their accidental reuse;
- **request-neutral and agnostic:** contain no work order, preferred next
  theorem, computational program, or instruction to preserve the current
  research architecture;
- **status-disciplined:** distinguish proved, imported proved,
  computer-assisted proved, conditional, empirical, open, and negative
  statements; and
- **internally consumable:** a theory agent need not inspect the repository,
  an earlier packet, a prior conversation, or the provenance companion to
  understand the mathematics.

Result codes provide provenance and stable addresses. They never substitute
for a result's mathematical content.

## Packet Structure

Use the smallest set of sections that presents the dependency spine
coherently. Packet 09's organization is the default model:

1. **Fast orientation.** State the problem, the principal equivalences or
   layers, the sign/domain split, and the current mathematical endpoint. When
   systematic misreading is likely, end the orientation with a compact
   reading-boundary subsection instead of repeating those qualifications at
   the end of the packet.
2. **Exact setting and dictionary.** Define the common domain, canonical
   notation, operators, normalizations, and recurring predicates once.
3. **Theorem spine.** Present common established results in dependency order. Preserve
   important inherited layers rather than showing only the newest workspace.
4. **Current research layers.** Give each coherent downstream workspace
   layer its own modular subsection, with its domain, imports, established
   exports, exact limitations, and exported open-interface address. Add new
   workspace layers here rather than embedding their results inside an open
   interface.
5. **Unresolved theoretical interfaces.** State exact open implications or
   missing relations. Do not turn them into priorities or work assignments.
   Reference established layer statements instead of repeating them here.
6. **Closed, false, or insufficient routes.** Give compact exact
   counterfamilies, nonimplications, or scope boundaries. Prefer formulas and
   one decisive witness over historical narrative.
7. **Promoted finite retention.** Keep empirical findings only after promotion
   to a workspace empirical-results file, with exact domain, predicate,
   result, and non-extrapolation boundary. Keep theorem-level exact finite
   certificates separately labeled $[\mathrm{CAP}]$. Probe outcomes and
   supporting evidence remain in workspace records.
The numbering and section names may vary when the mathematics requires it.
The dependency structure matters more than matching a rigid template.

## Statement Test

Review every independently meaningful line or result block before retaining
it. Ask:

1. Are all nonstandard symbols defined in the packet or in this statement?
2. Are the hypotheses and domain recoverable without opening another file?
3. Does the statement give an equation, inequality, cardinality, quantified
   existence or nonexistence claim, equivalence, or exact scope boundary?
4. Is its result code only provenance, rather than missing context?
5. Is it important to the current theorem spine, an open interface, or a
   route that must remain closed?

Use these dispositions:

| Disposition | Use |
|---|---|
| **Keep** | The statement is already compact and self-contained. |
| **Define** | Add the minimal local notation or hypotheses needed to make it meaningful. |
| **Symbolize** | Replace context-dependent prose with a compact formula. |
| **Merge** | Retain the content inside a stronger adjacent statement or shared definition. |
| **Deduplicate** | Keep the result once at its natural place in the spine. |
| **Remove** | Omit diagnostic-only data, obsolete vocabulary, implementation history, superseded statements, or results with no lasting state value. |

When an important result points outside the packet, the default response is to
define or symbolize it—not to preserve an opaque label and not to remove it
merely to shorten the document.

## Compression Rules

- Use the maintained IA canonical symbol glossary. Introduce a local symbol
  only when it reduces total context and cannot be confused with an existing
  symbol; consult the frozen project glossary only to interpret inherited
  pre-canonical material.
- A formula should carry its own typed variables and hypotheses. A concise
  prose sentence may state scope or interpretation when that is shorter.
- Preserve full statements for the active theorem spine. Compress supporting
  variants only when the retained formula logically contains their reusable
  content.
- Compress negative history aggressively, but retain the actual failed
  implication, counterfamily or witness, and the boundary not refuted.
- Do not retain a census merely because it was performed. Retain it only if
  its exact outcome constrains interpretation of a live theorem or prevents a
  false inference.
- Do not copy proofs systematically. Include only the algebra needed to state
  the result and make its dependencies or scope intelligible; canonical proofs
  remain in results and proof files.
- Do not include computation plans, probe designs, artifact inventories,
  reproduction commands, research priorities, or agent instructions.
- Do not optimize for the shortest possible packet. Accuracy, mathematical
  continuity, and clarity take precedence over marginal token savings.

## Packet And Provenance Companion

Each current packet has a same-number provenance companion:

```text
ia-state-packet-NN.md
ia-state-provenance-NN.md
```

Decimal suffixes are part of the packet number, so Packet 12.1 uses
`ia-state-packet-12.1.md` and `ia-state-provenance-12.1.md`.

The packet contains the mathematical state. The companion contains canonical
source links, repository navigation, construction or revision boundaries,
audit links, and validation records. A canonical-sources section belongs in
the companion, not the packet body.

The companion is not required to understand or use the packet. It exists so a
repository maintainer can audit, update, or trace the compact statements.

## Updating A Packet

Increment the integer packet number after a substantial change in theorem
state, compression architecture, or research framing. Use a decimal increment
for a minor state revision that preserves the preceding packet's architecture,
such as importing a bounded new result layer, correcting scope, or refreshing
routing. Thus `12.1`, `12.2`, and so on remain minor descendants of Packet 12;
the next major state packet is Packet 13.

For a new packet or substantial revision:

1. read the current packet, its predecessor, the canonical glossaries, and all
   result files governing the live theorem boundary;
2. construct a line-level disposition audit when the revision changes the
   compression strategy or imports a large earlier baseline;
3. reconcile every retained claim's notation, hypotheses, status, and scope
   against its canonical source;
4. preserve the complete current theorem spine and explicitly account for
   removed predecessor material;
5. move source navigation and construction history into the provenance
   companion;
6. verify equation-tag uniqueness, Markdown-fence balance, local notation,
   links, math formatting, and diff hygiene; and
7. update the folder and IA navigation pointers only when the packet is
   declared current.

The actual theory task remains separate. When using a packet, append or attach
a compact task prompt without editing the reusable packet body.

## Files

| File | Role |
|---|---|
| [`ia-state-packet-13.4.md`](./ia-state-packet-13.4.md) | Current live WIP task-neutral successor; not yet frozen or promoted for use. |
| [`ia-state-provenance-13.4.md`](./ia-state-provenance-13.4.md) | Mutable Packet-13.4 revision, lifecycle, sources, strategy boundary, and working validation record. |
| [`ia-state-delta-13.4.md`](./ia-state-delta-13.4.md) | Draft theory-only register of new proved results after Packet 13.4; separate from the unchanged packet body. |
| [`ia-state-delta-13.4-provenance.md`](./ia-state-delta-13.4-provenance.md) | Sources, exclusions, symbol reconciliation, and validation for the post-13.4 theory register. |
| [`ia-state-packet-13.3.md`](./ia-state-packet-13.3.md) | Frozen task-neutral mathematical baseline used for the 2026-08-22 unification theory return. |
| [`ia-state-provenance-13.3.md`](./ia-state-provenance-13.3.md) | Frozen Packet 13.3 identity, paired theory-round artifacts, and successor boundary. |
| [`ia-state-packet-13.3-v2.md`](./ia-state-packet-13.3-v2.md) | Comparative construction source carrying post-return repairs incorporated into the live Packet 13.4 WIP; not a separate handoff. |
| [`ia-state-packet-13.2.md`](./ia-state-packet-13.2.md) | Coordinate-correct predecessor retaining the pre-`RWZ-R30` $k\ge4$ boundary. |
| [`ia-state-provenance-13.2.md`](./ia-state-provenance-13.2.md) | Packet 13.2 corrective construction and validation record. |
| [`ia-state-packet-13.md`](./ia-state-packet-13.md) | Construction draft of the selective major successor to Packet 12.3; not yet frozen or current. |
| [`ia-state-provenance-13.md`](./ia-state-provenance-13.md) | Draft Packet-13 cutoff, source identities, predecessor reuse, theorem disposition, and validation record. |
| [`ia-state-packet-13-scope-audit.md`](./ia-state-packet-13-scope-audit.md) | Active release-gate crosswalk covering every Packet-12.3 tag and every August-delta, EIS, and RWZ result range; records live, merged, closed, finite, open, and provenance-only dispositions. |
| [`ia-state-packet-13-build-todo.md`](./ia-state-packet-13-build-todo.md) | Active Packet-13 baseline, post-12.3 theorem-intake map, selective EIS/RWZ disposition, and construction checklist. |
| [`ia-state-packet-13-build-note.md`](./ia-state-packet-13-build-note.md) | Required Packet-13 repair note for the full-cycle row bound, proper-first-hit distinction, and unconditional $z=u-1$ boundary. |
| [`ia-state-packet-12.3.md`](./ia-state-packet-12.3.md) | Frozen pre-Direction-11 IA Direction 10 handoff, with a selective AOP backbone through `AOP-R43` and the local mechanism boundary. |
| [`ia-state-provenance-12.3.md`](./ia-state-provenance-12.3.md) | Packet 12.3 frozen identity, paired-prompt identity, correction and reduction boundaries, source audit, and validation record. |
| [`ia-state-packet-12.2.md`](./ia-state-packet-12.2.md) | Frozen in-flight AOP handoff through `AOP-R27`, with optimizer transition compression, scale-aware matching loss, terminal-even first-hit classification, and Direction-03 completion interfaces. |
| [`ia-state-provenance-12.2.md`](./ia-state-provenance-12.2.md) | Packet 12.2 frozen identity, use boundary, delta, canonical sources, routing reconciliation, and validation record. |
| [`ia-state-packet-12.1.md`](./ia-state-packet-12.1.md) | Frozen pre-Direction-03 minor revision through `AOP-R18`. |
| [`ia-state-provenance-12.1.md`](./ia-state-provenance-12.1.md) | Packet 12.1 delta, source scope, routing reconciliation, and validation record. |
| [`ia-state-packet-12.md`](./ia-state-packet-12.md) | Frozen accepted task-neutral handoff used for the 2026-08-11 actual-orbit-packing theory return. |
| [`ia-state-packet-12-baseline.md`](./ia-state-packet-12-baseline.md) | Frozen byte-identical copy of the accepted 7,246-line pre-refresh Packet 12 for post-build comparison; not a current handoff packet. |
| [`ia-state-provenance-12.md`](./ia-state-provenance-12.md) | Packet 12 baseline identity, material-revision trace, source disposition, deterministic construction, and validation record. |
| [`../actual-orbit-packing/`](../actual-orbit-packing/) | Audited post-Packet-12 theory return, promoted results, source register, and byte-identical response snapshot. |
| [`ia-state-packet-12-refresh-todo.md`](./ia-state-packet-12-refresh-todo.md) | Completed staged construction and verification checklist for the material refresh. |
| [`ia-state-packet-11.md`](./ia-state-packet-11.md) | Frozen exact packet used in the SZA theory round; formula-first theorem boundary through `APS-R1`--`APS-R24`, `SZA-R1`--`SZA-R5`, and finite `APS-E1`--`APS-E2`. |
| [`ia-state-provenance-11.md`](./ia-state-provenance-11.md) | Packet 11 immutable Packet 10 baseline, APS/SZA source boundaries, notation corrections, and validation record. |
| [`ia-state-packet-11-relevance-audit-2026-08-08.md`](./ia-state-packet-11-relevance-audit-2026-08-08.md) | Post-Direction-08 theorem-retention, commentary, open-interface, and insufficient-route disposition audit. |
| [`ia-state-packet-10.md`](./ia-state-packet-10.md) | Frozen exact packet actually supplied to the 2026-08-05 through 2026-08-08 APS theory round. |
| [`ia-state-provenance-10.md`](./ia-state-provenance-10.md) | Packet 10 construction and query-use provenance. |
| [`ia-state-packet-09.md`](./ia-state-packet-09.md) | Frozen pre-ladder packet and reference implementation of the target structure. |
| [`ia-state-provenance-09.md`](./ia-state-provenance-09.md) | Packet 09 canonical sources and repository-navigation companion. |
| [`ia-state-packet-09-disposition-audit.md`](./ia-state-packet-09-disposition-audit.md) | Line-by-line self-containment audit used to construct Packet 09 v2. |
| [`ia-state-packet-09-coverage-context-review-2026-08-01.md`](./ia-state-packet-09-coverage-context-review-2026-08-01.md) | Coverage/context review whose repairs produced Packet 09 v3; v4 adds the later SDP-R18f and SDN-R1--SDN-R8 boundary. |
| [`ia-state-packet-08.md`](./ia-state-packet-08.md) and [`ia-state-provenance-08.md`](./ia-state-provenance-08.md) | Frozen predecessor and provenance companion under the earlier construction model. |
| [`ia-state-packet-07.md`](./ia-state-packet-07.md) and [`ia-state-provenance-07.md`](./ia-state-provenance-07.md) | Frozen predecessor and provenance companion; retained unchanged because Packet 07 was used in a substantial GPT assessment. |
| [`ia-state-packet-06.md`](./ia-state-packet-06.md) and [`ia-state-provenance-06.md`](./ia-state-provenance-06.md) | Frozen prior packet and its construction provenance. |
| [`archive/pre-06-and-packet-06-process/`](./archive/pre-06-and-packet-06-process/) | Frozen earlier packets and Packet 06 process material. |
